import json
from pathlib import Path
import tempfile
import unittest

import install

ROOT = Path(__file__).resolve().parents[1]


class CompleteLibrary(unittest.TestCase):
    def test_release_coverage(self):
        base = ROOT / "workflows/danceflow"
        pins = json.loads((base / "releases.json").read_text(encoding="utf8"))
        guides = base / "capabilities"
        self.assertEqual(len(pins), 18)
        self.assertEqual(set(pins), {p.stem for p in guides.glob("*.md")} - {"index"})
        for key, pin in pins.items():
            url = pin["repository"] + "/releases/tag/" + pin["tag"]
            for guide in ("index", key):
                self.assertIn(url, (guides / (guide + ".md")).read_text(encoding="utf8"))
        for name, key in [("FrameRudiments", "framerudiments"), ("DanceFlow", "toolkit"),
                          ("RasterMoves", "rastermoves"), ("StemLab", "stemlab"),
                          ("PixelCue", "pixelcue"), ("PrismMoves", "prismmoves")]:
            script = (ROOT / "tools" / (name + ".ps1")).read_text(encoding="utf8")
            self.assertIn(pins[key]["tag"].lstrip("v"), script)

    def test_complete_install(self):
        manifest = "complete-library-routes.json"
        rows = json.loads((ROOT / manifest).read_text(encoding="utf8"))
        sources = {r["source"] for r in rows}
        for directory in ("skills", "workflows"):
            for file in (ROOT / directory).rglob("*"):
                if file.is_file() and "__pycache__" not in file.parts and not file.name.startswith("."):
                    self.assertIn(file.relative_to(ROOT).as_posix(), sources)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            result = install.install(root, ROOT, manifest=manifest)
            self.assertEqual(len(result), len(rows))
            self.assertTrue(all(r["status"] == "current" for r in
                                install.install(root, ROOT, check=True, manifest=manifest)))
