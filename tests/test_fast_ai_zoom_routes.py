import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import install

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "fast-ai-zoom-routes.json"

class FastAIZoom(unittest.TestCase):
    def test_default_and_complete_discovery_install_real_selector(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 4)
        for name in ("routes.json", "complete-library-routes.json"):
            routes = json.loads((ROOT / name).read_text(encoding="utf-8"))
            for row in rows:
                self.assertIn(row, routes)
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            preview = install.install(project, ROOT, check=True, manifest=MANIFEST)
            self.assertEqual({r["status"] for r in preview}, {"pending"})
            self.assertFalse((project / "Tools").exists())
            install.install(project, ROOT, manifest=MANIFEST)
            self.assertEqual({r["status"] for r in install.install(
                project, ROOT, check=True, manifest=MANIFEST)}, {"current"})
            for target in ("skill-source/render-fast-ai-zoom/SKILL.md",
                           ".agents/skills/render-fast-ai-zoom/SKILL.md"):
                self.assertIn("fast AI zoom workflow", (project / target).read_text(encoding="utf-8"))
            command = [sys.executable, str(project / "Tools/select_fast_ai_zoom.py"),
                       "--fps", "60", "--push-frames", "120", "--pull-frames", "120",
                       "--hold-frames", "12", "--peak-zoom", "131072"]
            actual = json.loads(subprocess.check_output(command))
            self.assertEqual(actual["profile"], "fast_ai_zoom")
            self.assertFalse(actual["changes_camera_or_generation"])
            self.assertEqual(actual["camera"]["hold_frames"], 12)
            self.assertEqual(actual["display"]["shutter_degrees"], 216)
            self.assertAlmostEqual(actual["display"]["exposure_seconds"], .01)
            self.assertEqual(actual["display"]["subinterval_weights"], [.26, .48, .26])
            self.assertEqual(actual["display"]["sharp_apex_radius_frames"], 9)
            self.assertFalse(actual["review_15_doubling_variant"])
            frozen = json.loads(subprocess.check_output(command + ["--frozen"]))
            self.assertEqual(frozen["profile"], "preserve_frozen")
            self.assertNotIn("display", frozen)

    def test_short_and_explicit_intent_and_slow_and_invalid(self):
        tool = [sys.executable, str(ROOT / "tools/select_fast_ai_zoom.py"), "--fps", "60",
                "--peak-zoom", "262144"]
        quick = json.loads(subprocess.check_output(tool + ["--push-frames", "45"]))
        self.assertTrue(quick["review_15_doubling_variant"])
        self.assertEqual(quick["camera"]["peak_zoom"], 262144)
        slow = json.loads(subprocess.check_output(tool + ["--push-frames", "600"]))
        self.assertEqual(slow["profile"], "integrated_standard")
        fast = json.loads(subprocess.check_output(tool + ["--push-frames", "600", "--intent", "fast"]))
        self.assertEqual(fast["profile"], "fast_ai_zoom")
        failed = subprocess.run(tool + ["--push-frames", "0"], capture_output=True)
        self.assertNotEqual(failed.returncode, 0)

    def test_prior_guide_upgrade_and_local_edit_protected(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            target = project / "Workflows/framerudiments-depth-workflow.md"
            target.parent.mkdir()
            old = (ROOT / "previous/0.1.95/workflows/framerudiments-depth-workflow.md").read_bytes()
            target.write_bytes(old)
            route = "framerudiments-depth-routes.json"
            self.assertEqual(install.install(project, ROOT, check=True, manifest=route)[0]["status"], "pending")
            self.assertEqual(target.read_bytes(), old)
            install.install(project, ROOT, manifest=route)
            self.assertIn(b"framerudiments-fast-ai-zoom.md", target.read_bytes())
            target.write_bytes(old + b"\ncustom pan settings\n")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(project, ROOT, manifest=route)
            self.assertEqual(target.read_bytes(), old + b"\ncustom pan settings\n")

if __name__ == "__main__":
    unittest.main()
