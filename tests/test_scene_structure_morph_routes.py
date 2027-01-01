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
            self.assertIn("edge_mesh_morph",text)
            self.assertIn("mesh_match_mode",text)
            self.assertIn("edge_mesh_strong_morph",text)
            self.assertIn("bidirectional pixel constraints",text)
            self.assertIn("Do not generate intermediate scene images",text)
            self.assertIn("bunch on the same detected structural line",text)
            # Exact old workflow and old managed discovery block upgrade,
            # preserving adjacent user text.
            (root/"Workflows/framerudiments-scene-structure-morph.md").write_bytes(
                (ROOT/"previous/5bda253-scene-bridge/workflows/framerudiments-scene-structure-morph.md").read_bytes())
            old=(ROOT/"previous/5bda253-scene-bridge/rules/scene-structure-morph.md").read_text()
            (root/"AGENTS.md").write_text("CUSTOM\n"+old+"\n## Author musical transitions and effects in beat units\n")
            self.assertEqual({r["status"] for r in install.install(root,ROOT,check=True,manifest=MANIFEST)},{"pending","current"})
            install.install(root,ROOT,manifest=MANIFEST)
            self.assertIn("CUSTOM",(root/"AGENTS.md").read_text())
            self.assertIn("edge_mesh_morph",(root/"AGENTS.md").read_text())
            self.assertEqual({r["status"] for r in install.install(root,ROOT,check=True,manifest=MANIFEST)},{"current"})

    def test_prior_continuous_mesh_install_upgrades_without_user_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"Workflows").mkdir()
            old=ROOT/"previous/5df307b-edge-mesh"
            (root/"Workflows/framerudiments-scene-structure-morph.md").write_bytes(
                (old/"workflows/framerudiments-scene-structure-morph.md").read_bytes())
            managed=(old/"rules/scene-structure-morph.md").read_text()
            (root/"AGENTS.md").write_text("CUSTOM\n"+managed+"\n## Author musical transitions and effects in beat units\n")
            self.assertEqual({r["status"] for r in install.install(root,ROOT,check=True,manifest=MANIFEST)},{"pending"})
            install.install(root,ROOT,manifest=MANIFEST)
            self.assertIn("CUSTOM",(root/"AGENTS.md").read_text())
            self.assertEqual({r["status"] for r in install.install(root,ROOT,check=True,manifest=MANIFEST)},{"current"})
