import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import install

ROOT=Path(__file__).resolve().parents[1]
MANIFEST="scene-structure-morph-routes.json"


class SceneMorphRoutes(unittest.TestCase):
    def test_route_and_real_planner(self):
        rows=json.loads((ROOT/MANIFEST).read_text())
        for name in ("routes.json","complete-library-routes.json"):
            routes=json.loads((ROOT/name).read_text())
            for row in rows:
                if name=="routes.json" or row["mode"]=="copy":
                    self.assertIn(row,routes)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"AGENTS.md").write_text("## Author musical transitions and effects in beat units\n")
            preview=install.install(root,ROOT,check=True,manifest=MANIFEST)
            self.assertEqual({r["status"] for r in preview},{"pending"})
            install.install(root,ROOT,manifest=MANIFEST)
            self.assertEqual({r["status"] for r in install.install(root,ROOT,check=True,manifest=MANIFEST)},{"current"})
            a,b=root/"a.png",root/"b.png"
            # Exact byte pins are the planner's concern; model input validation
            # and actual decode belong to the selected provider.
            a.write_bytes(b"source image");b.write_bytes(b"target image")
            cmd=[sys.executable,str(root/"Tools/scene_morph_plan.py"),"--left",str(a),"--right",str(b)]
            doc=json.loads(subprocess.check_output(cmd))
            self.assertEqual([r["position"] for r in doc["bridges"]],["1/3","2/3"])
            self.assertEqual(doc["references"]["A"]["sha256"],hashlib.sha256(a.read_bytes()).hexdigest())
            self.assertFalse(doc["ready_for_render"])
            refined=json.loads(subprocess.check_output(cmd+["--count","1","--right-position","1/3"]))
            self.assertEqual(refined["bridges"][0]["position"],"1/6")
            self.assertNotEqual(subprocess.run(cmd+["--count","7"],capture_output=True).returncode,0)
            text=(root/"Workflows/framerudiments-scene-structure-morph.md").read_text()
            self.assertIn("scene_morph_graph",text)
            self.assertIn("recursively generate another bridge",text)
