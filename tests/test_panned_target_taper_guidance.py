"""Panned target taper guidance updates only known exact predecessors."""
from pathlib import Path
import tempfile
import unittest
import install

ROOT=Path(__file__).resolve().parents[1]


class PannedTargetTaperGuidance(unittest.TestCase):
    def test_guarded_route_upgrade(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            target=p/"Workflows/framerudiments-fast-ai-zoom.md"
            target.parent.mkdir()
            old=(ROOT/"previous/364e25b-panned-target-taper/workflows/framerudiments-fast-ai-zoom.md").read_bytes()
            target.write_bytes(old)
            route="fast-ai-zoom-routes.json"
            dry=install.install(p,ROOT,check=True,manifest=route)
            self.assertTrue(any(x["status"]=="pending" for x in dry))
            self.assertEqual(target.read_bytes(),old)
            install.install(p,ROOT,manifest=route)
            self.assertIn(b"historic-parent-matched-registered-target-taper-v2",target.read_bytes())
            self.assertTrue(all(x["status"]=="current" for x in install.install(p,ROOT,check=True,manifest=route)))
            target.write_bytes(old+b"\ncustom local instructions\n")
            with self.assertRaisesRegex(ValueError,"destination differs"):
                install.install(p,ROOT,manifest=route)
            self.assertEqual(target.read_bytes(),old+b"\ncustom local instructions\n")
