"""Musical timing guidance remains discoverable and preserves local customizations."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import install

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "beat-timed-transition-routes.json"
GUIDE = "workflows/beat-timed-transitions-and-effects.md"

class BeatTimingRoutes(unittest.TestCase):
    def test_default_and_portable_discoverability(self):
        for name in ("routes.json", "complete-library-routes.json", "portable-library-routes.json",
                     "fast-ai-zoom-routes.json", "video-transition-routes.json",
                     "framerudiments-1-10-routes.json"):
            rows = json.loads((ROOT / name).read_bytes())
            self.assertIn(GUIDE, {row["source"] for row in rows}, name)
        guide = (ROOT / GUIDE).read_text(encoding="utf-8")
        for phrase in ("16 DanceMoves ticks", "64 DanceRudiments pips", "not MIDI PPQ",
                       "stemlab.beat-timeline.v1", "Do not assume", "framerudiments timing --help",
                       "physical shutter/exposure", "unknown clock", "whole pinned interval"):
            self.assertIn(phrase, guide)
        self.assertIn('{"ticks":24}', guide)
        self.assertIn('{"pips":96}', guide)

    def test_installer_exact_predecessor_and_repeated_preview(self):
        rows = json.loads((ROOT / MANIFEST).read_bytes())
        self.assertEqual(len(rows), len({row["target"].casefold() for row in rows}))
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            original = "User-specific text.\n\n## Deliver generated outputs without duplicate notifications\n\nPreserve custom content.\n"
            (dest/"AGENTS.md").write_text(original, encoding="utf-8")
            for row in rows:
                predecessor = next((p for p in row.get("previous_sources", []) if p.startswith("previous/3d15b95-beat-timing/")), None)
                if predecessor:
                    target = dest / row["target"]
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes((ROOT / predecessor).read_bytes())
            argv = [sys.executable, str(ROOT/"install.py"), "--root", str(dest), "--routes", MANIFEST]
            subprocess.run(argv+["--check"], cwd=ROOT, check=True, capture_output=True)
            self.assertFalse((dest / "Workflows/beat-timed-transitions-and-effects.md").exists())
            custom = dest/"Workflows/framerudiments-fast-ai-zoom.md"
            before = custom.read_bytes()
            custom.write_bytes(before + b"\nLocal override.\n")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(dest, ROOT, manifest=MANIFEST)
            self.assertFalse((dest / "Workflows/beat-timed-transitions-and-effects.md").exists())
            self.assertTrue(custom.read_bytes().endswith(b"Local override.\n"))
            custom.write_bytes(before)
            subprocess.run(argv, cwd=ROOT, check=True, capture_output=True)
            self.assertTrue(all(row["status"] == "current" for row in
              install.install(dest, ROOT, check=True, manifest=MANIFEST)))
            self.assertIn("User-specific text.", (dest/"AGENTS.md").read_text())
            self.assertIn("Preserve custom content.", (dest/"AGENTS.md").read_text())
            self.assertIn("## Author musical transitions", (dest/"AGENTS.md").read_text())
            self.assertEqual(custom.read_bytes(), (ROOT/"workflows/framerudiments-fast-ai-zoom.md").read_bytes())
            self.assertEqual((dest/".agents/skills/author-beat-timed-effects/SKILL.md").read_bytes(),
                             (dest/"skill-source/author-beat-timed-effects/SKILL.md").read_bytes())

if __name__ == "__main__":
    unittest.main()
