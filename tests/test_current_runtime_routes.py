import json
from pathlib import Path
import tempfile
import unittest

import install


ROOT = Path(__file__).resolve().parents[1]


class RuntimeRoutes(unittest.TestCase):
    def test_upgrade_and_customised_launcher_guard(self):
        manifest = "current-runtime-routes.json"
        rows = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for row in rows[1:]:
                dest = root / row["target"]
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / row["previous_source"]).read_bytes())
            preview = install.install(root, ROOT, check=True, manifest=manifest)
            self.assertEqual(len(preview), 7)
            self.assertTrue(all(x["status"] == "pending" for x in preview))
            install.install(root, ROOT, manifest=manifest)
            self.assertTrue(all(x["status"] == "current" for x in
                                install.install(root, ROOT, check=True, manifest=manifest)))
            dest.write_bytes(b"custom worker")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(root, ROOT, manifest=manifest)
            self.assertEqual(dest.read_bytes(), b"custom worker")

    def test_scoped_rastermoves_upgrade_accepts_previous_release(self):
        manifest = "rastermoves-0-8-routes.json"
        rows = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for row in rows:
                dest = root / row["target"]
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / row["previous_source"]).read_bytes())
            preview = install.install(root, ROOT, check=True, manifest=manifest)
            self.assertTrue(all(row["status"] == "pending" for row in preview))
            install.install(root, ROOT, manifest=manifest)
            self.assertTrue(all(row["status"] == "current" for row in
                                install.install(root, ROOT, check=True, manifest=manifest)))

    def test_insert_upgrades_the_previous_release_once(self):
        row = next(r for r in json.loads((ROOT / "framerudiments-feature-routes.json").read_text())
                   if r["mode"] == "insert")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / row["target"]
            path.parent.mkdir(parents=True)
            old = (ROOT / row["previous_sources"][-1]).read_text(encoding="utf-8")
            path.write_text("Local policy\n" + old + "\n" + row["anchor"], encoding="utf-8")
            (root / "one.json").write_text(json.dumps([row]))
            for key in ["source", "previous_source", *range(len(row["previous_sources"]))]:
                name = row[key] if isinstance(key, str) else row["previous_sources"][key]
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_bytes((ROOT / name).read_bytes())
            install.install(root, root, manifest="one.json")
            self.assertTrue(path.read_text(encoding="utf-8").startswith("Local policy\n"))
            self.assertEqual(install.install(root, root, check=True, manifest="one.json")[0]["status"], "current")
