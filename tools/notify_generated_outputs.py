"""Run a non-notifying generator and hand off only its newly committed outputs.

Native DanceFlow producers keep their own sockets; do not use this adapter for
them. No tray startup, historical file replay, folder scan, or runtime install.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import uuid

PRODUCER = "WorkflowMoves"
KINDS = ("image", "audio", "video", "file")
NATIVE = ("framerudiments", "rastermoves", "pixelcue", "stemlab", "tunemoves",
          "dancerudiments", "prismmoves", "likenessforge", "sonicmoves", "danceflow")
FORBIDDEN = {"--dry-run", "--check", "--preview", "--help", "-h", "--version",
             "--validate", "--resume", "--replay", "--plan-only"}

def parse_output(value):
    kind, sep, name = value.partition("=")
    if not sep or kind not in KINDS or not name:
        raise argparse.ArgumentTypeError("output must be image|audio|video|file=PATH")
    path = Path(name).absolute()
    return kind, path

def validate_command(command):
    if not command:
        raise ValueError("Missing generator command after --")
    words = [str(x).lower() for x in command]
    if any(x.split("=", 1)[0] in FORBIDDEN for x in words):
        raise ValueError("Validation, preview, resume and replay do not generate fresh notifications")
    for word in words:
        basename = word.replace("\\", "/").rsplit("/", 1)[-1]
        if any(basename == name or basename.startswith(name + ".") or
               basename.startswith(name + "-") or basename.startswith(name + "cli")
               for name in NATIVE):
            raise ValueError("Native DanceFlow producers must notify directly; duplicate handoff refused")

def absent_path(path):
    if path.exists() or path.is_symlink():
        raise ValueError(f"Fresh output required, already exists: {path}")
    if not path.parent.is_dir():
        raise ValueError(f"Output parent must already exist: {path.parent}")

def output_identity(path):
    before = path.lstat()
    if path.is_symlink() or not stat.S_ISREG(before.st_mode) or before.st_size == 0:
        raise ValueError(f"Expected a new nonempty regular output: {path}")
    ident = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        if ident(os.fstat(handle.fileno())) != ident(before):
            raise ValueError("Output replaced before validation")
        for data in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(data)
        if ident(os.fstat(handle.fileno())) != ident(before) or ident(path.lstat()) != ident(before):
            raise ValueError("Output changed during validation")
    return {"path": str(path), "bytes": before.st_size, "sha256": digest.hexdigest()}

def receipt(path, data):
    with path.open("x", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())

def publish_outputs(workflow_id, label, entries, moves):
    """The generation completed; only committed exact files reach native IPC."""
    results = []
    for index, (kind, path, identity) in enumerate(entries):
        row = {"kind": kind, **identity, "delivery": "unavailable"}
        try:
            if output_identity(path) != identity:
                row["delivery"] = "changed_not_sent"
            elif moves is not None and moves.has_subscribers(producer=PRODUCER, assets=True):
                with moves.workflow_scope(workflow_id, f"output-{index}", label=label,
                                          title=path.name[:160], kind=kind, producer=PRODUCER):
                    row["delivery"] = ("receiver_acknowledged" if moves.publish_file(
                        path, producer=PRODUCER, kind=kind, stage="final") else "unconfirmed")
                    if row["delivery"] == "receiver_acknowledged" and output_identity(path) != identity:
                        row["delivery"] = "changed_after_send_unconfirmed"
            elif moves is not None:
                row["delivery"] = "no_asset_subscriber"
        except Exception as exc:
            row["delivery"] = "unconfirmed"
            row["error_type"] = type(exc).__name__
        results.append(row)
    return results

def run_generator(command, outputs, receipt_path, label):
    validate_command(command)
    if not label.strip() or len(label) > 160 or any(ord(c) < 32 for c in label):
        raise ValueError("Invalid workflow label")
    keys = [os.path.normcase(str(p.resolve())) for _, p in outputs]
    if not keys or len(set(keys)) != len(keys) or os.path.normcase(str(receipt_path.resolve())) in keys:
        raise ValueError("Declare unique output paths and a separate receipt path")
    for _, path in outputs:
        absent_path(path)
    absent_path(receipt_path)
    # Never change the user's desktop tray or its election. This only affects
    # service creation in this adapter process; the child inherits original env.
    child_env = os.environ.copy()
    old = os.environ.get("VIBEFLOW_AUTOSTART")
    os.environ["VIBEFLOW_AUTOSTART"] = "0"
    moves = None
    cues = None
    workflow_id = uuid.uuid4().hex
    report = {"schema": "workflowmoves.generated-output-receipt/1",
              "workflow_id": workflow_id, "producer": PRODUCER, "label": label,
              "state": "failed", "child_exit": None, "outputs": [],
              "popup_visibility": "not_observed"}
    try:
        try:
            from danceflow_vibeflow import moves as native_moves
            if native_moves.ensure_service(producer=PRODUCER) is not None:
                moves = native_moves
            from danceflow_vibeflow import cues as native_cues
            if moves is not None:
                cues = native_cues
        except Exception as exc:
            report["notification_error_type"] = type(exc).__name__
        def progress(revision, state, summary):
            if cues is not None:
                try:
                    cues.publish_cue(producer=PRODUCER, kind="workflow.progress", subject=label,
                                     evidence="metadata", summary=summary,
                                     progress={"update_id": workflow_id, "revision": revision,
                                               "state": state, "value": None, "maximum": None})
                except Exception:
                    pass  # advisory not delivery evidence
        progress(0, "running", "Generating declared outputs")
        try:
            child = subprocess.run(command, env=child_env, check=False)
            report["child_exit"] = child.returncode
            if child.returncode != 0:
                progress(1, "failed", "Generator exited unsuccessfully")
                return child.returncode
            entries = [(kind, path, output_identity(path)) for kind, path in outputs]
            # No output is published until every required output is verified.
            if moves is not None:
                @moves.bitmap_job("generated-output-handoff", producer=PRODUCER)
                def handoff():
                    return publish_outputs(workflow_id, label, entries, moves)
                report["outputs"] = handoff()
            else:
                report["outputs"] = publish_outputs(workflow_id, label, entries, None)
            report["state"] = "completed"
            progress(1, "completed", "Declared outputs generated; see asset delivery receipts")
            return 0
        except (OSError, ValueError) as exc:
            report["generation_error_type"] = type(exc).__name__
            progress(1, "failed", "Declared output validation failed")
            return 2
        finally:
            if cues is not None:
                try:
                    cues.flush_cues(timeout=3)
                except Exception:
                    pass
            receipt(receipt_path, report)
    finally:
        if old is None:
            os.environ.pop("VIBEFLOW_AUTOSTART", None)
        else:
            os.environ["VIBEFLOW_AUTOSTART"] = old

PROBE = '''
import json, importlib, importlib.metadata
from danceflow_vibeflow import moves
ipc_errors = {}
for name in ("aiohttp", "socketio", "engineio", "platformdirs"):
    try:
        importlib.import_module(name)
    except Exception as exc:
        ipc_errors[name] = type(exc).__name__
registry = legacy_registry = None
if not ipc_errors:
    try:
        registry = str(moves.registry_dir())
        legacy_registry = str(moves.election_dir()) if hasattr(moves, "election_dir") else None
    except Exception as exc:
        ipc_errors["registry"] = type(exc).__name__
print(json.dumps({"ipc_imports_available": not ipc_errors, "ipc_import_errors": ipc_errors,"version": importlib.metadata.version("danceflow-vibeflow"),
 "module": moves.__file__, "registry": registry,
 "legacy_registry": legacy_registry,
 "file_api": all(callable(getattr(moves, n, None)) for n in
 ("ensure_service", "publish_file", "workflow_scope", "has_subscribers"))}))
'''

def probe_runtime(python):
    try:
        result = subprocess.run([python, "-B", "-c", PROBE], capture_output=True,
                                text=True, timeout=20, check=True)
        return json.loads(result.stdout)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"available": False, "error_type": type(exc).__name__}

def compatibility(producer_python, tray_registry=None):
    report = {"producer_runtime": probe_runtime(producer_python),
              "observed_tray_registry": tray_registry, "popup_visibility": "not_observed"}
    runtime = report["producer_runtime"]
    if not runtime.get("file_api"):
        report["status"] = "producer_api_unavailable"
    elif runtime.get("ipc_imports_available") is not True:
        report["status"] = "producer_ipc_dependencies_unavailable"
    elif tray_registry is None:
        report["status"] = "tray_registry_unobserved"
    elif os.path.normcase(os.path.normpath(runtime["registry"])) != os.path.normcase(os.path.normpath(tray_registry)):
        report["status"] = "registry_mismatch_check_tray_discovery_support"
    else:
        report["status"] = "same_registry_not_delivery_proof"
    return report

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run", help="Run a new non-native generator; report only declared new files")
    run.add_argument("--output", action="append", type=parse_output, required=True)
    run.add_argument("--receipt", required=True, type=Path)
    run.add_argument("--label", required=True)
    run.add_argument("command", nargs=argparse.REMAINDER)
    probe = sub.add_parser("probe", help="Read-only runtime/registry comparison; never starts a service")
    probe.add_argument("--producer-python", default=sys.executable)
    probe.add_argument("--tray-registry", help="Registry observed from the actually running tray")
    args = parser.parse_args(argv)
    if args.action == "probe":
        print(json.dumps(compatibility(args.producer_python, args.tray_registry), indent=2))
        return 0
    try:
        command = args.command[1:] if args.command[:1] == ["--"] else args.command
        return run_generator(command, args.output, args.receipt.absolute(), args.label)
    except (OSError, ValueError) as exc:
        print(f"Output notification handoff refused: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
