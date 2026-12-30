import json
from pathlib import Path
import tempfile
import unittest

import install


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "framerudiments-1-10-routes.json"


class FrameRuntimeUpgrade(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))

    def test_integrated_zoom_guide_preserves_prior_edits_and_launcher(self):
        manifest = "framerudiments-depth-routes.json"
        [guide] = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
        for other in (MANIFEST, "complete-library-routes.json"):
            routes = json.loads((ROOT / other).read_text(encoding="utf-8"))
            self.assertIn(guide, routes)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / guide["target"]
            target.parent.mkdir(parents=True)
            launcher = root / "Tools/FrameRudiments.ps1"
            launcher.parent.mkdir()
            launcher.write_bytes(b"# project renderer")
            for version in ("0.1.92", "0.1.94"):
                prior = (ROOT / "previous" / version / guide["source"]).read_bytes()
                target.write_bytes(prior)
                [preview] = install.install(root, ROOT, check=True, manifest=manifest)
                self.assertEqual(preview["status"], "pending")
                self.assertEqual(target.read_bytes(), prior)
                install.install(root, ROOT, manifest=manifest)
                self.assertEqual(target.read_bytes(), (ROOT / guide["source"]).read_bytes())
                [repeat] = install.install(root, ROOT, check=True, manifest=manifest)
                self.assertEqual(repeat["status"], "current")

            local = prior + b"\nCustom pan and crop settings\n"
            target.write_bytes(local)
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(root, ROOT, manifest=manifest)
            self.assertEqual(target.read_bytes(), local)
            self.assertEqual(launcher.read_bytes(), b"# project renderer")

    def test_scoped_route_uses_one_version_and_matches_other_installers(self):
        release = json.loads((ROOT / "workflows/danceflow/releases.json").read_text(
            encoding="utf-8"))["framerudiments"]
        version = release["tag"].removeprefix("v")
        scoped = {row["source"]: row for row in self.rows if row.get("previous_source")}
        self.assertEqual(len(scoped), 9)
        additive = [row for row in self.rows if not row.get("previous_source")]
        self.assertEqual([row["source"] for row in additive], ["workflows/beat-timed-transitions-and-effects.md"])
        for source, row in scoped.items():
            content = (ROOT / source).read_text(encoding="utf-8")
            self.assertIn(version, content, source)
            self.assertEqual(row["previous_source"], "previous/0.1.92/" + source)
        starter = (ROOT / "tools/FrameRudiments.ps1").read_text(encoding="utf-8")
        self.assertIn(f"/runtimes/{version}/Scripts/python.exe", starter)
        for manifest in ("complete-library-routes.json", "current-runtime-routes.json"):
            rows = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
            for row in rows:
                if row["source"] in scoped:
                    route = scoped[row["source"]]
                    self.assertEqual(route["target"], row["target"])
                    self.assertIn(route["previous_source"],
                                  [row.get("previous_source"), *row.get("previous_sources", [])])

    def test_upgrade_detects_custom_launcher_before_updating_any_guide(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            before = {root / row["target"]: (ROOT / row["previous_source"]).read_bytes()
                      for row in self.rows if row.get("previous_source")}
            for target, data in before.items():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
            preview = install.install(root, ROOT, check=True, manifest=MANIFEST)
            self.assertTrue(all(row["status"] == "pending" for row in preview))
            self.assertEqual({path: path.read_bytes() for path in before}, before)

            launcher = root / "Tools/FrameRudiments.ps1"
            launcher.write_bytes(before[launcher] + b"# project-specific work cache\n")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(root, ROOT, manifest=MANIFEST)
            self.assertTrue(launcher.read_bytes().endswith(b"# project-specific work cache\n"))
            launcher.write_bytes(before[launcher])
            self.assertEqual({path: path.read_bytes() for path in before}, before)
            self.assertFalse((root / "Workflows/beat-timed-transitions-and-effects.md").exists())

            install.install(root, ROOT, manifest=MANIFEST)
            for row in self.rows:
                self.assertEqual((root / row["target"]).read_bytes(),
                                 (ROOT / row["source"]).read_bytes())
            repeat = install.install(root, ROOT, check=True, manifest=MANIFEST)
            self.assertTrue(all(row["status"] == "current" for row in repeat))
