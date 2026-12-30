import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("reconciliation_installer", ROOT / "install.py")
INSTALLER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INSTALLER)
MANIFEST = "installed-workflow-reconciliation-routes.json"


class InstalledReconciliationTests(unittest.TestCase):
    def test_fresh_install_and_repeat(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            self.assertTrue(all(r["status"] == "pending" for r in INSTALLER.install(dest, ROOT, check=True, manifest=MANIFEST)))
            self.assertFalse((dest / "Workflows").exists())
            self.assertTrue(all(r["status"] == "updated" for r in INSTALLER.install(dest, ROOT, manifest=MANIFEST)))
            self.assertTrue(all(r["status"] == "current" for r in INSTALLER.install(dest, ROOT, check=True, manifest=MANIFEST)))

    def test_known_predecessor_upgrade_and_custom_hold(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            for row in rows:
                previous = [p for p in row.get("previous_sources", []) if p.startswith("previous/6666fef-reconciliation/")]
                if not previous:
                    continue
                path = dest / row["target"]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((ROOT / previous[0]).read_bytes())
            custom = next(row for row in rows if row.get("previous_sources"))
            path = dest / custom["target"]
            original = path.read_bytes()
            path.write_bytes(original + b"\nPrivate local amendment.\n")
            with self.assertRaises(ValueError):
                INSTALLER.install(dest, ROOT, manifest=MANIFEST)
            self.assertEqual(path.read_bytes(), original + b"\nPrivate local amendment.\n")
            self.assertFalse((dest / "Workflows/installed-workflow-reconciliation.md").exists())
            path.write_bytes(original)
            self.assertTrue(all(r["status"] == "updated" for r in INSTALLER.install(dest, ROOT, manifest=MANIFEST)))

    def test_canonical_routes_keep_exact_predecessors(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        updated = {r["source"] for r in rows if r.get("previous_sources")}
        for manifest in ROOT.glob("*routes.json"):
            for row in json.loads(manifest.read_text(encoding="utf-8")):
                if row["source"] in updated and row["mode"] == "copy":
                    self.assertIn("previous/6666fef-reconciliation/" + row["source"], row["previous_sources"], manifest.name)
        for manifest in ("complete-library-routes.json", "portable-library-routes.json"):
            targets = {r["target"] for r in json.loads((ROOT / manifest).read_text(encoding="utf-8"))}
            self.assertIn(".agents/skills/audit-installed-workflows/SKILL.md", targets)
            self.assertIn("skill-source/audit-installed-workflows/SKILL.md", targets)
            self.assertIn("Workflows/installed-workflow-reconciliation.md", targets)


if __name__ == "__main__":
    unittest.main()
