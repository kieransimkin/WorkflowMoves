"""Check a registered art ledger against its local inputs. Read only."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from PIL import Image


def check(rows, base):
    seen, families, pins = set(), {}, {}
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty manifest array")

    def pinned(row, key, digest):
        path = (base / row[key].replace("\\", "/")).resolve()
        if not path.is_relative_to(base):
            raise ValueError(f"Asset outside art directory: {key}")
        if path not in pins:
            pins[path] = hashlib.sha256(path.read_bytes()).hexdigest()
        if pins[path] != row[digest]:
            raise ValueError(f"Pin mismatch: {path.name}")
        return path

    for row in rows:
        name = row["name"]
        if not name or name in seen:
            raise ValueError(f"Missing or duplicate part: {name}")
        seen.add(name)
        source = pinned(row, "source", "source_sha256")
        asset = pinned(row, "file", "sha256")
        with Image.open(source) as sheet:
            left, top, right, bottom = row["cell"]
            if not (0 <= left < right <= sheet.width and 0 <= top < bottom <= sheet.height):
                raise ValueError(f"{name}: cell outside sheet")
        with Image.open(asset) as part:
            if part.format != "PNG" or part.mode != "RGBA":
                raise ValueError(f"{name}: expected RGBA PNG")
            alpha = part.getchannel("A")
            if not alpha.getbbox() or alpha.getextrema()[0] != 0:
                raise ValueError(f"{name}: empty or missing transparency")
            x, y = row["pivot"]
            if not (math.isfinite(x) and math.isfinite(y)
                    and 0 <= x < part.width and 0 <= y < part.height):
                raise ValueError(f"{name}: pivot outside canvas")
            family = row.get("slot")
            if family:
                geometry = (part.size, x, y)
                if families.setdefault(family, geometry) != geometry:
                    raise ValueError(f"{name}: registration differs in {family}")
    return {"parts": len(seen), "matched_slots": len(families),
            "without_slot": sum(not r.get("slot") for r in rows),
            "pins": len(pins), "visual_review": "required"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, help="Base for source and output paths")
    args = parser.parse_args()
    print(json.dumps(check(json.loads(args.manifest.read_text(encoding="utf-8-sig")),
                           (args.root or args.manifest.parent).resolve())))
