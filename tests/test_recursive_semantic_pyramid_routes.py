import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
MANIFEST="recursive-semantic-pyramid-routes.json"

class SemanticPyramidRoutes(unittest.TestCase):
    def test_discoverable_all_manifests_and_guarded_cli(self):
        rows=json.loads((ROOT/MANIFEST).read_text(encoding="utf-8"))
        for name in ("routes.json","complete-library-routes.json","portable-library-routes.json"):
            data=json.loads((ROOT/name).read_text(encoding="utf-8"))
            for row in rows:self.assertIn(row,data)
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);argv=[sys.executable,str(ROOT/"install.py"),"--root",str(root),"--routes",MANIFEST]
            subprocess.run(argv+["--check"],check=True,capture_output=True)
            self.assertFalse((root/"Workflows").exists())
            subprocess.run(argv,check=True,capture_output=True)
            for row in rows:self.assertEqual((root/row["target"]).read_bytes(),(ROOT/row["source"]).read_bytes())
            result=subprocess.run(argv+["--check"],check=True,capture_output=True,text=True)
            self.assertEqual(json.loads(result.stdout)["states"]["current"],3)
            guide=root/rows[0]["target"];guide.write_bytes(b"customized guide")
            self.assertNotEqual(subprocess.run(argv,capture_output=True).returncode,0)
            self.assertEqual(guide.read_bytes(),b"customized guide")
            self.assertEqual((root/rows[1]["target"]).read_bytes(),(ROOT/rows[1]["source"]).read_bytes())

if __name__=="__main__":unittest.main()
