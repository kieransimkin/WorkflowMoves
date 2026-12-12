#!/usr/bin/env python3
"""Guarded EvoLink image/video workflow helper using only the Python stdlib."""

from __future__ import annotations

import argparse
import concurrent.futures
import ctypes
from ctypes import wintypes
import datetime as dt
import getpass
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request
import uuid


API_BASE = "https://api.evolink.ai"
FILES_BASE = "https://files-api.evolink.ai"
DOCS_INDEX = "https://evolink.ai/docs/llms.txt"
CACHE_HOURS = 6
USER_AGENT = "WorkflowMoves-EvoLink-Skill/1.0"
ACCEPTED_UPLOAD_MIME = {"image/jpeg", "image/png", "image/gif", "image/webp"}


class EvoLinkError(RuntimeError):
    pass


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def app_data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(base) / "EvoLinkCodex"


def credential_path() -> Path:
    return app_data_dir() / "credential.dpapi"


def cache_path() -> Path:
    return app_data_dir() / "models-cache.json"


class DataBlob(ctypes.Structure):
    _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]


CRYPT32 = ctypes.WinDLL("crypt32.dll", use_last_error=True) if os.name == "nt" else None
KERNEL32 = ctypes.WinDLL("kernel32.dll", use_last_error=True) if os.name == "nt" else None
if CRYPT32 is not None:
    CRYPT32.CryptProtectData.argtypes = [
        ctypes.POINTER(DataBlob), wintypes.LPCWSTR, ctypes.POINTER(DataBlob), ctypes.c_void_p,
        ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DataBlob),
    ]
    CRYPT32.CryptProtectData.restype = wintypes.BOOL
    CRYPT32.CryptUnprotectData.argtypes = [
        ctypes.POINTER(DataBlob), ctypes.POINTER(wintypes.LPWSTR), ctypes.POINTER(DataBlob),
        ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DataBlob),
    ]
    CRYPT32.CryptUnprotectData.restype = wintypes.BOOL
    KERNEL32.LocalFree.argtypes = [wintypes.HLOCAL]
    KERNEL32.LocalFree.restype = wintypes.HLOCAL


def _blob(data: bytes) -> tuple[DataBlob, Any]:
    buffer = ctypes.create_string_buffer(data, len(data))
    return DataBlob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_char))), buffer


def dpapi_protect(data: bytes) -> bytes:
    if os.name != "nt":
        raise EvoLinkError("DPAPI storage is Windows-only; use EVOLINK_API_KEY.")
    incoming, keepalive = _blob(data)
    outgoing = DataBlob()
    ok = CRYPT32.CryptProtectData(
        ctypes.byref(incoming), "EvoLink API key", None, None, None, 0x01, ctypes.byref(outgoing)
    )
    del keepalive
    if not ok:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        return ctypes.string_at(outgoing.pbData, outgoing.cbData)
    finally:
        KERNEL32.LocalFree(ctypes.cast(outgoing.pbData, wintypes.HLOCAL))


def dpapi_unprotect(data: bytes) -> bytes:
    if os.name != "nt":
        raise EvoLinkError("DPAPI storage is Windows-only; use EVOLINK_API_KEY.")
    incoming, keepalive = _blob(data)
    outgoing = DataBlob()
    description = wintypes.LPWSTR()
    ok = CRYPT32.CryptUnprotectData(
        ctypes.byref(incoming), ctypes.byref(description), None, None, None, 0x01, ctypes.byref(outgoing)
    )
    del keepalive
    if not ok:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        return ctypes.string_at(outgoing.pbData, outgoing.cbData)
    finally:
        KERNEL32.LocalFree(ctypes.cast(outgoing.pbData, wintypes.HLOCAL))
        if description:
            KERNEL32.LocalFree(ctypes.cast(description, wintypes.HLOCAL))


def configure_key(_: argparse.Namespace) -> int:
    if not sys.stdin.isatty():
        raise EvoLinkError("configure requires an interactive terminal so the key is not exposed in arguments or logs.")
    first = getpass.getpass("EvoLink API key (hidden): ").strip()
    second = getpass.getpass("Repeat EvoLink API key (hidden): ").strip()
    if not first or first != second:
        raise EvoLinkError("The two hidden values did not match; no credential was stored.")
    if len(first) < 20:
        raise EvoLinkError("The value is unexpectedly short; no credential was stored.")
    destination = credential_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    protected = dpapi_protect(first.encode("utf-8"))
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as handle:
        temp_path = Path(handle.name)
        handle.write(protected)
    os.replace(temp_path, destination)
    print(json.dumps({"configured": True, "source": "Windows DPAPI current-user credential", "path": str(destination)}, indent=2))
    return 0


def load_key() -> tuple[str, str]:
    value = os.environ.get("EVOLINK_API_KEY", "").strip()
    if value:
        return value, "EVOLINK_API_KEY process environment"
    path = credential_path()
    if path.is_file():
        try:
            value = dpapi_unprotect(path.read_bytes()).decode("utf-8").strip()
        except Exception as exc:
            raise EvoLinkError(f"Could not decrypt the current-user EvoLink credential: {exc}") from exc
        if value:
            return value, "Windows DPAPI current-user credential"
    raise EvoLinkError("No credential is configured. Run interactive `configure` or set EVOLINK_API_KEY securely.")


def request_json(
    url: str,
    *,
    method: str = "GET",
    body: bytes | None = None,
    authenticated: bool = False,
    content_type: str | None = None,
    timeout: int = 60,
) -> tuple[Any, bytes, dict[str, str]]:
    headers = {"Accept": "application/json, text/plain;q=0.9, */*;q=0.1", "User-Agent": USER_AGENT}
    if authenticated:
        key, _ = load_key()
        headers["Authorization"] = f"Bearer {key}"
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            raw = response.read()
            response_headers = {k.lower(): v for k, v in response.headers.items()}
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            parsed = json.loads(raw.decode("utf-8"))
            detail = parsed.get("error", parsed)
            message = detail.get("message", str(detail)) if isinstance(detail, dict) else str(detail)
            code = detail.get("code", exc.code) if isinstance(detail, dict) else exc.code
        except Exception:
            code, message = exc.code, raw[:500].decode("utf-8", errors="replace")
        raise EvoLinkError(f"EvoLink HTTP {exc.code} ({code}): {message}") from exc
    except urllib.error.URLError as exc:
        raise EvoLinkError(f"Network request failed for {url}: {exc.reason}") from exc
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise EvoLinkError(f"Expected JSON from {url} but received an invalid response.") from exc
    return parsed, raw, response_headers


def fetch_text(url: str, timeout: int = 60) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.read().decode("utf-8")
    except (urllib.error.URLError, UnicodeDecodeError) as exc:
        raise EvoLinkError(f"Could not read official documentation at {url}: {exc}") from exc


def resolve_ref(document: dict[str, Any], value: Any) -> Any:
    if not isinstance(value, dict) or "$ref" not in value:
        return value
    ref = value["$ref"]
    if not isinstance(ref, str) or not ref.startswith("#/"):
        return value
    current: Any = document
    for part in ref[2:].split("/"):
        current = current[part.replace("~1", "/").replace("~0", "~")]
    return current


def extract_spec_entry(spec_url: str) -> list[dict[str, Any]]:
    spec, raw, _ = request_json(spec_url)
    if not isinstance(spec, dict):
        return []
    entries: list[dict[str, Any]] = []
    for endpoint, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        post = path_item.get("post")
        if not isinstance(post, dict) or not endpoint.endswith("/generations"):
            continue
        content = post.get("requestBody", {}).get("content", {}).get("application/json", {})
        schema = resolve_ref(spec, content.get("schema", {}))
        if not isinstance(schema, dict):
            continue
        model_schema = schema.get("properties", {}).get("model", {})
        candidates: list[Any] = []
        if isinstance(model_schema, dict):
            candidates.extend(model_schema.get("enum", []) or [])
            candidates.extend([model_schema.get("default"), model_schema.get("example")])
        for example in (content.get("examples", {}) or {}).values():
            if isinstance(example, dict) and isinstance(example.get("value"), dict):
                candidates.append(example["value"].get("model"))
        model_ids = sorted({item for item in candidates if isinstance(item, str) and item.strip()})
        kind = "image" if "/images/" in endpoint else "video" if "/videos/" in endpoint else "unknown"
        for model_id in model_ids:
            entries.append({
                "kind": kind,
                "model": model_id,
                "models_in_spec": len(model_ids),
                "title": spec.get("info", {}).get("title", ""),
                "endpoint": endpoint,
                "spec_url": spec_url,
                "spec_sha256": sha256_bytes(raw),
                "required": schema.get("required", []),
                "fields": sorted(schema.get("properties", {}).keys()),
            })
    return entries


def documentation_spec_urls() -> list[str]:
    index = fetch_text(DOCS_INDEX)
    paths = re.findall(r"(?:https://evolink\.ai)?(/docs/en/api-manual/(?:image|video)-series/[^\s)]+\.json)", index)
    return sorted({urllib.parse.urljoin("https://evolink.ai", path) for path in paths})


def write_cache(catalogue: dict[str, Any]) -> None:
    path = cache_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp_path = Path(handle.name)
        handle.write(json_bytes(catalogue))
    os.replace(temp_path, path)


def read_cache() -> dict[str, Any] | None:
    path = cache_path()
    if not path.is_file() or time.time() - path.stat().st_mtime > CACHE_HOURS * 3600:
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return value if isinstance(value, dict) else None


def discover_models(refresh: bool = False) -> dict[str, Any]:
    if not refresh:
        cached = read_cache()
        if cached:
            cached["cache"] = "fresh local cache"
            return cached
    urls = documentation_spec_urls()
    entries: list[dict[str, Any]] = []
    failures: list[dict[str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        futures = {pool.submit(extract_spec_entry, url): url for url in urls}
        for future in concurrent.futures.as_completed(futures):
            url = futures[future]
            try:
                entries.extend(future.result())
            except Exception as exc:
                failures.append({"spec_url": url, "error": str(exc)})
    best_entries: dict[tuple[str, str], dict[str, Any]] = {}
    for entry in entries:
        key = (entry["kind"], entry["model"])
        score = (
            entry.get("models_in_spec", 999),
            "overview" in entry["spec_url"].casefold() or "all models" in entry["title"].casefold(),
            entry["spec_url"],
        )
        previous = best_entries.get(key)
        if previous is None:
            best_entries[key] = entry
            continue
        previous_score = (
            previous.get("models_in_spec", 999),
            "overview" in previous["spec_url"].casefold() or "all models" in previous["title"].casefold(),
            previous["spec_url"],
        )
        if score < previous_score:
            best_entries[key] = entry
    entries = sorted(best_entries.values(), key=lambda item: (item["kind"], item["model"]))
    catalogue = {
        "fetched_at": utc_now(),
        "source": DOCS_INDEX,
        "cache": "live refresh",
        "spec_count": len(urls),
        "models": entries,
        "failures": failures,
    }
    if not entries:
        raise EvoLinkError("Official documentation was reachable but no image/video model IDs were extracted.")
    write_cache(catalogue)
    return catalogue


def command_models(args: argparse.Namespace) -> int:
    catalogue = discover_models(refresh=args.refresh)
    needle = (args.contains or "").casefold()
    rows = [row for row in catalogue["models"] if (not args.kind or row["kind"] == args.kind)
            and (not needle or needle in row["model"].casefold() or needle in row["title"].casefold())]
    if args.json:
        print(json.dumps({**catalogue, "models": rows}, ensure_ascii=False, indent=2))
    else:
        print(f"fetched_at: {catalogue['fetched_at']} ({catalogue['cache']})")
        print(f"source: {catalogue['source']}")
        print(f"matched_models: {len(rows)}; spec_fetch_failures: {len(catalogue.get('failures', []))}")
        for row in rows:
            print(f"{row['kind']:5}  {row['model']}  [{row['title']}]")
    return 0 if rows else 4


def find_model(model_id: str, refresh: bool = False) -> dict[str, Any]:
    catalogue = discover_models(refresh=refresh)
    matches = [row for row in catalogue["models"] if row["model"] == model_id]
    if not matches and not refresh:
        return find_model(model_id, refresh=True)
    if not matches:
        raise EvoLinkError(f"Model ID is not in EvoLink's current official image/video documentation: {model_id}")
    return matches[0]


def load_request_schema(entry: dict[str, Any]) -> tuple[dict[str, Any], bytes]:
    spec, raw, _ = request_json(entry["spec_url"])
    path_item = spec.get("paths", {}).get(entry["endpoint"], {})
    content = path_item.get("post", {}).get("requestBody", {}).get("content", {}).get("application/json", {})
    schema = resolve_ref(spec, content.get("schema", {}))
    if not isinstance(schema, dict):
        raise EvoLinkError(f"The official spec for {entry['model']} has no readable JSON request schema.")
    return schema, raw


def command_schema(args: argparse.Namespace) -> int:
    entry = find_model(args.model, refresh=args.refresh)
    schema, raw = load_request_schema(entry)
    print(json.dumps({**entry, "fetched_at": utc_now(), "spec_sha256": sha256_bytes(raw), "request_schema": schema}, ensure_ascii=False, indent=2))
    return 0


def load_payload(path_text: str) -> tuple[dict[str, Any], bytes]:
    path = Path(path_text).resolve()
    try:
        raw = path.read_bytes()
        payload = json.loads(raw.decode("utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise EvoLinkError(f"Payload must be readable strict UTF-8 JSON: {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise EvoLinkError("Payload root must be a JSON object.")
    return payload, raw


def type_matches(value: Any, expected: str) -> bool:
    checks = {
        "object": lambda v: isinstance(v, dict),
        "array": lambda v: isinstance(v, list),
        "string": lambda v: isinstance(v, str),
        "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
        "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
        "boolean": lambda v: isinstance(v, bool),
    }
    return checks.get(expected, lambda _: True)(value)


def validate_value(value: Any, schema: dict[str, Any], path: str, errors: list[str]) -> None:
    expected = schema.get("type")
    if isinstance(expected, str) and not type_matches(value, expected):
        errors.append(f"{path}: expected {expected}, got {type(value).__name__}")
        return
    enum = schema.get("enum")
    if isinstance(enum, list) and value not in enum:
        errors.append(f"{path}: value is not one of {enum}")
    if isinstance(value, str) and isinstance(schema.get("maxLength"), int) and len(value) > schema["maxLength"]:
        errors.append(f"{path}: length {len(value)} exceeds {schema['maxLength']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: {value} is below minimum {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: {value} exceeds maximum {schema['maximum']}")
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for index, item in enumerate(value):
            validate_value(item, schema["items"], f"{path}[{index}]", errors)
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        if isinstance(properties, dict):
            for required in schema.get("required", []) or []:
                if required not in value:
                    errors.append(f"{path}.{required}: required field is missing")
            for key, item in value.items():
                if key in properties and isinstance(properties[key], dict):
                    validate_value(item, properties[key], f"{path}.{key}", errors)


def validated_payload(kind: str, payload_path: str, refresh: bool = False) -> tuple[dict[str, Any], bytes, dict[str, Any], bytes]:
    payload, payload_raw = load_payload(payload_path)
    model_id = payload.get("model")
    if not isinstance(model_id, str) or not model_id:
        raise EvoLinkError("Payload requires a non-empty string `model` field.")
    entry = find_model(model_id, refresh=refresh)
    if entry["kind"] != kind:
        raise EvoLinkError(f"Model {model_id} is documented as {entry['kind']}, not {kind}.")
    schema, spec_raw = load_request_schema(entry)
    errors: list[str] = []
    validate_value(payload, schema, "$", errors)
    properties = schema.get("properties", {})
    if isinstance(properties, dict) and properties:
        unknown = sorted(set(payload) - set(properties))
        if unknown:
            errors.append(f"$: undocumented top-level fields for this model: {unknown}")
    if errors:
        raise EvoLinkError("Payload does not match the current official model schema:\n- " + "\n- ".join(errors))
    return payload, payload_raw, entry, spec_raw


def command_validate(args: argparse.Namespace) -> int:
    payload, raw, entry, spec_raw = validated_payload(args.kind, args.payload, refresh=args.refresh)
    print(json.dumps({
        "valid": True, "kind": args.kind, "model": payload["model"],
        "payload_sha256": sha256_bytes(raw), "spec_url": entry["spec_url"],
        "spec_sha256": sha256_bytes(spec_raw), "validated_at": utc_now(),
    }, indent=2))
    return 0


def redact_url(value: str) -> str:
    parsed = urllib.parse.urlsplit(value)
    if parsed.scheme in {"http", "https"} and (parsed.query or parsed.fragment):
        return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", "")) + " [query/fragment redacted]"
    return value


def redact_for_record(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: "[REDACTED]" if key.casefold() in {"authorization", "api_key", "apikey", "token", "bearer"}
                else redact_for_record(item) for key, item in value.items()}
    if isinstance(value, list):
        return [redact_for_record(item) for item in value]
    return redact_url(value) if isinstance(value, str) else value


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(json_bytes(value))


def command_generate(args: argparse.Namespace) -> int:
    if not args.confirm_chargeable_request:
        raise EvoLinkError("Refusing a potentially chargeable request without --confirm-chargeable-request after action-time approval.")
    payload, payload_raw, entry, spec_raw = validated_payload(args.kind, args.payload, refresh=True)
    endpoint = f"{API_BASE}/v1/{'images' if args.kind == 'image' else 'videos'}/generations"
    response, _, _ = request_json(
        endpoint, method="POST",
        body=json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
        authenticated=True, content_type="application/json", timeout=args.timeout,
    )
    task_id = response.get("id") if isinstance(response, dict) else None
    if not isinstance(task_id, str) or not task_id:
        raise EvoLinkError("The generation endpoint returned no task ID; preserve the response and do not assume success.")
    record_dir = Path(args.output_dir).resolve() / task_id
    record_dir.mkdir(parents=True, exist_ok=False)
    write_json(record_dir / "request.redacted.json", redact_for_record(payload))
    write_json(record_dir / "submission.json", response)
    write_json(record_dir / "provenance.json", {
        "submitted_at": utc_now(), "kind": args.kind, "model": payload["model"],
        "payload_sha256": sha256_bytes(payload_raw), "spec_url": entry["spec_url"],
        "spec_sha256": sha256_bytes(spec_raw), "task_id": task_id,
        "credential_source": load_key()[1],
    })
    print(json.dumps({"task": response, "record_dir": str(record_dir)}, ensure_ascii=False, indent=2))
    return 0


def status_value(task_id: str) -> dict[str, Any]:
    if not re.fullmatch(r"task-unified-[A-Za-z0-9_-]+", task_id):
        raise EvoLinkError("Task ID must start with task-unified- and contain only letters, digits, underscores, or hyphens.")
    value, _, _ = request_json(f"{API_BASE}/v1/tasks/{urllib.parse.quote(task_id, safe='')}", authenticated=True)
    if not isinstance(value, dict):
        raise EvoLinkError("Task endpoint returned an unexpected non-object response.")
    return value


def command_status(args: argparse.Namespace) -> int:
    value = status_value(args.task_id)
    if args.record_dir:
        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        write_json(Path(args.record_dir).resolve() / f"status-{stamp}.json", value)
    print(json.dumps(value, ensure_ascii=False, indent=2))
    status = value.get("status")
    return 0 if status == "completed" else 2 if status in {"pending", "processing"} else 5


def unique_destination(folder: Path, name: str) -> Path:
    candidate = folder / name
    if not candidate.exists():
        return candidate
    for index in range(2, 10000):
        candidate = folder / f"{Path(name).stem}-{index}{Path(name).suffix}"
        if not candidate.exists():
            return candidate
    raise EvoLinkError(f"Could not allocate a unique output name in {folder}")


def download_url(url: str, destination: Path, timeout: int = 300) -> dict[str, Any]:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https":
        raise EvoLinkError(f"Refusing a non-HTTPS result URL: {redact_url(url)}")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response, destination.open("xb") as output:
            shutil.copyfileobj(response, output)
            content_type = response.headers.get_content_type()
    except Exception:
        if destination.exists() and destination.stat().st_size == 0:
            destination.unlink()
        raise
    return {"path": str(destination), "bytes": destination.stat().st_size,
            "sha256": sha256_file(destination), "content_type": content_type}


def command_download(args: argparse.Namespace) -> int:
    task = status_value(args.task_id)
    if task.get("status") != "completed":
        raise EvoLinkError(f"Task status is {task.get('status')!r}; download is allowed only after completed.")
    results = task.get("results")
    if not isinstance(results, list) or not results:
        raise EvoLinkError("Completed task has no result URLs.")
    folder = Path(args.output_dir).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    write_json(folder / "completed-status.json", task)
    saved = []
    for index, url in enumerate(results, start=1):
        if not isinstance(url, str):
            continue
        suffix = Path(urllib.parse.urlsplit(url).path).suffix.lower()
        if not re.fullmatch(r"\.[a-z0-9]{1,5}", suffix):
            suffix = ".bin"
        destination = unique_destination(folder, f"result-{index}{suffix}")
        saved.append(download_url(url, destination, timeout=args.timeout))
    write_json(folder / "download-manifest.json", {"task_id": args.task_id, "downloaded_at": utc_now(), "files": saved})
    print(json.dumps({"task_id": args.task_id, "output_dir": str(folder), "files": saved}, ensure_ascii=False, indent=2))
    return 0


def multipart_body(path: Path) -> tuple[bytes, str]:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if mime not in ACCEPTED_UPLOAD_MIME:
        raise EvoLinkError(f"Unsupported upload type {mime}; expected JPEG, PNG, GIF, or WebP.")
    if path.stat().st_size > 20 * 1024 * 1024:
        raise EvoLinkError("Upload exceeds the documented 20 MiB image limit.")
    boundary = "----EvoLinkCodex" + uuid.uuid4().hex
    safe_name = path.name.replace('"', "")
    header = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{safe_name}\"\r\n"
              f"Content-Type: {mime}\r\n\r\n").encode("utf-8")
    body = header + path.read_bytes() + f"\r\n--{boundary}--\r\n".encode("ascii")
    return body, f"multipart/form-data; boundary={boundary}"


def command_upload(args: argparse.Namespace) -> int:
    if not args.confirm_external_upload:
        raise EvoLinkError("Refusing to transmit a local file without --confirm-external-upload after action-time approval.")
    path = Path(args.file).resolve()
    if not path.is_file():
        raise EvoLinkError(f"Upload source is not a file: {path}")
    body, content_type = multipart_body(path)
    response, _, _ = request_json(
        f"{FILES_BASE}/api/v1/files/upload/stream", method="POST", body=body,
        authenticated=True, content_type=content_type, timeout=args.timeout,
    )
    record = {"uploaded_at": utc_now(), "source_path": str(path), "source_bytes": path.stat().st_size,
              "source_sha256": sha256_file(path), "response": redact_for_record(response)}
    if args.record_dir:
        write_json(Path(args.record_dir).resolve() / f"upload-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}.json", record)
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


def command_credits(_: argparse.Namespace) -> int:
    value, _, _ = request_json(f"{API_BASE}/v1/credits", authenticated=True)
    print(json.dumps(value, ensure_ascii=False, indent=2))
    return 0


def command_file_quota(_: argparse.Namespace) -> int:
    value, _, _ = request_json(f"{FILES_BASE}/api/v1/files/quota", authenticated=True)
    print(json.dumps(value, ensure_ascii=False, indent=2))
    return 0


def locate_ffmpeg() -> tuple[str, str | None]:
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg:
        raise EvoLinkError("ffmpeg was not found on PATH.")
    return ffmpeg, ffprobe


def command_first_frame(args: argparse.Namespace) -> int:
    source = Path(args.video).resolve()
    if not source.is_file():
        raise EvoLinkError(f"Video is not a file: {source}")
    folder = Path(args.output_dir).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    native = unique_destination(folder, f"{source.stem}-first-frame.png")
    phone = unique_destination(folder, f"{source.stem}-first-frame-phone.png")
    ffmpeg, ffprobe = locate_ffmpeg()
    first = subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", str(source),
                            "-vf", "select=eq(n\\,0)", "-frames:v", "1", str(native)],
                           capture_output=True, text=True)
    if first.returncode != 0 or not native.is_file():
        raise EvoLinkError(f"ffmpeg could not extract the first decoded frame: {first.stderr.strip()}")
    thumb = subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", str(native),
                            "-vf", "scale=390:-2:force_original_aspect_ratio=decrease", "-frames:v", "1", str(phone)],
                           capture_output=True, text=True)
    if thumb.returncode != 0 or not phone.is_file():
        raise EvoLinkError(f"ffmpeg could not create the phone-size first-frame check: {thumb.stderr.strip()}")
    probe: Any = None
    if ffprobe:
        completed = subprocess.run([ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(source)],
                                   capture_output=True, text=True)
        if completed.returncode == 0:
            probe = json.loads(completed.stdout)
    record = {
        "created_at": utc_now(), "source": str(source), "source_sha256": sha256_file(source),
        "native_first_frame": str(native), "native_first_frame_sha256": sha256_file(native),
        "phone_first_frame": str(phone), "phone_first_frame_sha256": sha256_file(phone),
        "probe": probe, "visual_inspection_required": True,
    }
    write_json(folder / f"{source.stem}-first-frame-evidence.json", record)
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


def command_doctor(_: argparse.Namespace) -> int:
    credential = "not configured"
    try:
        _, credential = load_key()
    except EvoLinkError:
        pass
    docs, error = "unreachable", None
    try:
        text = fetch_text(DOCS_INDEX, timeout=20)
        docs = "reachable" if "OpenAPI Specs" in text else "unexpected response"
    except EvoLinkError as exc:
        error = str(exc)
    print(json.dumps({
        "python": sys.version.split()[0], "platform": sys.platform, "credential": credential,
        "official_docs": docs, "docs_url": DOCS_INDEX, "docs_error": error,
        "credential_file": str(credential_path()), "checked_at": utc_now(),
    }, indent=2))
    return 0 if credential != "not configured" and docs == "reachable" else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    configure = commands.add_parser("configure", help="Store a key using a hidden prompt and Windows DPAPI")
    configure.set_defaults(func=configure_key)
    doctor = commands.add_parser("doctor", help="Check credential presence and official-doc reachability")
    doctor.set_defaults(func=command_doctor)
    models = commands.add_parser("models", help="Discover model IDs from official OpenAPI specs")
    models.add_argument("--kind", choices=["image", "video"])
    models.add_argument("--contains")
    models.add_argument("--refresh", action="store_true")
    models.add_argument("--json", action="store_true")
    models.set_defaults(func=command_models)
    schema = commands.add_parser("schema", help="Show a model's current official request schema")
    schema.add_argument("model")
    schema.add_argument("--refresh", action="store_true")
    schema.set_defaults(func=command_schema)
    validate = commands.add_parser("validate", help="Validate a strict UTF-8 payload")
    validate.add_argument("--kind", choices=["image", "video"], required=True)
    validate.add_argument("--payload", required=True)
    validate.add_argument("--refresh", action="store_true")
    validate.set_defaults(func=command_validate)
    generate = commands.add_parser("generate", help="Submit an approved generation request")
    generate.add_argument("--kind", choices=["image", "video"], required=True)
    generate.add_argument("--payload", required=True)
    generate.add_argument("--output-dir", required=True)
    generate.add_argument("--timeout", type=int, default=120)
    generate.add_argument("--confirm-chargeable-request", action="store_true")
    generate.set_defaults(func=command_generate)
    status = commands.add_parser("status", help="Read an asynchronous task state")
    status.add_argument("task_id")
    status.add_argument("--record-dir")
    status.set_defaults(func=command_status)
    download = commands.add_parser("download", help="Download completed task results")
    download.add_argument("task_id")
    download.add_argument("--output-dir", required=True)
    download.add_argument("--timeout", type=int, default=300)
    download.set_defaults(func=command_download)
    upload = commands.add_parser("upload", help="Upload one authorised local reference image")
    upload.add_argument("file")
    upload.add_argument("--record-dir")
    upload.add_argument("--timeout", type=int, default=120)
    upload.add_argument("--confirm-external-upload", action="store_true")
    upload.set_defaults(func=command_upload)
    credits = commands.add_parser("credits", help="Read current credit usage")
    credits.set_defaults(func=command_credits)
    quota = commands.add_parser("file-quota", help="Read current file quota")
    quota.set_defaults(func=command_file_quota)
    first = commands.add_parser("first-frame", help="Extract native and phone-size first decoded frames")
    first.add_argument("video")
    first.add_argument("--output-dir", required=True)
    first.set_defaults(func=command_first_frame)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return int(args.func(args))
    except EvoLinkError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("error: interrupted", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
