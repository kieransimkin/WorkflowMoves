"""Direct-world guide upgrades are guarded and discoverable."""
import tempfile
from pathlib import Path
import unittest
import install

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "fast-ai-zoom-routes.json"


class DirectWorldGuideTest(unittest.TestCase):
    def test_exact_predecessor_update_and_custom_edit_protection(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            guide = root / "Workflows/framerudiments-fast-ai-zoom.md"
            guide.parent.mkdir()
            previous = (ROOT / "previous/6e24dc3-direct-world-attribution/workflows/framerudiments-fast-ai-zoom.md").read_bytes()
            guide.write_bytes(previous)
            changes = install.install(root, ROOT, check=True, manifest=MANIFEST)
            self.assertTrue(any(x["status"] == "pending" for x in changes))
            self.assertEqual(guide.read_bytes(), previous)
            install.install(root, ROOT, manifest=MANIFEST)
            self.assertIn(b"resampling_attribution_sha256", guide.read_bytes())
            self.assertTrue(all(x["status"] == "current" for x in install.install(root, ROOT, check=True, manifest=MANIFEST)))
            guide.write_bytes(previous + b"\ncustom local text\n")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(root, ROOT, manifest=MANIFEST)
            self.assertEqual(guide.read_bytes(), previous + b"\ncustom local text\n")
