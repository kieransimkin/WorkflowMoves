#!/usr/bin/env python3
"""Create a release-local EPK effect harness without overwriting existing work."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
from pathlib import Path


SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--effect-slug", required=True)
    result.add_argument("--title", required=True)
    result.add_argument("--page-id", required=True, type=int)
    result.add_argument("--root-selector", required=True)
    result.add_argument("--output-root", required=True, type=Path)
    result.add_argument("--bpm", type=float)
    result.add_argument("--production-css", action="append", default=[])
    result.add_argument("--production-js", action="append", default=[])
    result.add_argument("--input-mode", action="append", choices=["pointer", "touch", "keyboard", "orientation", "scroll", "cue"], default=[])
    return result


def asset_hash(asset: str, target: Path) -> str:
    candidate = Path(asset)
    if not candidate.is_absolute():
        candidate = (target / candidate).resolve()
    return sha256(candidate) if candidate.is_file() else "PENDING"


def main() -> int:
    args = parser().parse_args()
    if not SLUG.fullmatch(args.effect_slug):
        raise SystemExit("--effect-slug must contain lowercase letters, digits and internal hyphens")
    if args.page_id < 1:
        raise SystemExit("--page-id must be positive")
    if args.bpm is not None and not 20 <= args.bpm <= 400:
        raise SystemExit("--bpm must be between 20 and 400")
    if not args.title.strip() or not args.root_selector.strip():
        raise SystemExit("--title and --root-selector must not be blank")

    template = Path(__file__).resolve().parent.parent / "assets" / "harness-template"
    target_root = args.output_root.resolve()
    target = target_root / args.effect_slug
    if target.exists():
        raise SystemExit(f"Refusing to overwrite existing harness: {target}")
    target_root.mkdir(parents=True, exist_ok=True)
    shutil.copytree(template, target)

    manifest_path = target / "effect-harness.manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["effect"].update({
        "slug": args.effect_slug,
        "title": args.title.strip(),
        "pageId": args.page_id,
        "rootSelector": args.root_selector.strip(),
        "productionCss": args.production_css,
        "productionJs": args.production_js,
        "inputModes": args.input_mode or ["pointer", "keyboard", "cue"],
    })
    hashes = {}
    for asset in [*args.production_css, *args.production_js]:
        hashes[asset] = asset_hash(asset, target)
    manifest["effect"]["productionHashes"] = hashes
    manifest["selectors"]["owned"] = [args.root_selector.strip()]
    if args.bpm is not None:
        manifest["release"]["bpm"] = args.bpm
        manifest["release"]["bpmSource"] = "explicit"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    candidate_path = target / "candidate.html"
    candidate = candidate_path.read_text(encoding="utf-8")
    css_markup = "\n  ".join(f'<link rel="stylesheet" href="{html.escape(path, quote=True)}">' for path in args.production_css)
    js_markup = "\n  ".join(f'<script src="{html.escape(path, quote=True)}"></script>' for path in args.production_js)
    candidate = candidate.replace("<!-- EPK_PRODUCTION_CSS -->", css_markup or "<!-- EPK_PRODUCTION_CSS: none declared -->")
    candidate = candidate.replace("<!-- EPK_PRODUCTION_JS -->", js_markup or "<!-- EPK_PRODUCTION_JS: none declared -->")
    candidate = candidate.replace("EPK effect candidate", f"{html.escape(args.title)} test candidate")
    candidate_path.write_text(candidate, encoding="utf-8")

    print(target)
    print(f"Manifest: {manifest_path}")
    print("Next: integrate exact candidate markup and production adapter, then validate in scaffold mode.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
