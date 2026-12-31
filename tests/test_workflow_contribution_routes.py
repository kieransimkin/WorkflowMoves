import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "workflow-contribution-routes.json"

class WorkflowContributionRoutes(unittest.TestCase):
    def test_default_complete_and_portable_discovery(self):
        copy, rule = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        for manifest in ("routes.json", "complete-library-routes.json", "portable-library-routes.json"):
            self.assertIn(copy, json.loads((ROOT / manifest).read_text(encoding="utf-8")))
        self.assertIn(rule, json.loads((ROOT / "routes.json").read_text(encoding="utf-8")))
        self.assertIn((ROOT / rule["source"]).read_text(encoding="utf-8").strip(), (ROOT / "AGENTS.md").read_text(encoding="utf-8"))

    def test_exact_cli_install_and_conflict_hold(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            agents = root / "AGENTS.md"
            original = b"# Private local rule\r\n\r\n## Preflight temporary-directory access\r\n\r\nPreserve custom text.\r\n"
            agents.write_bytes(original)
            argv = [sys.executable, str(ROOT / "install.py"), "--root", str(root), "--routes", MANIFEST]
            subprocess.run(argv + ["--check"], check=True, capture_output=True)
            self.assertEqual(agents.read_bytes(), original)
            self.assertFalse((root / "Workflows").exists())
            subprocess.run(argv, check=True, capture_output=True)
            applied = agents.read_bytes()
            self.assertIn(b"# Private local rule\r\n", applied)
            self.assertIn(b"Preserve custom text.\r\n", applied)
            self.assertEqual(applied.count(b"## Contribute reusable skills and workflows via pull requests"), 1)
            guide = root / "Workflows/contribute-skills-and-workflows.md"
            self.assertEqual(guide.read_bytes(), (ROOT / "workflows/contribute-skills-and-workflows.md").read_bytes())
            repeat = subprocess.run(argv + ["--check"], check=True, capture_output=True, text=True)
            self.assertEqual(json.loads(repeat.stdout)["states"]["current"], 2)
            guide.write_bytes(b"custom guide")
            failed = subprocess.run(argv, capture_output=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertEqual(agents.read_bytes(), applied)
            self.assertEqual(guide.read_bytes(), b"custom guide")

if __name__ == "__main__":
    unittest.main()
