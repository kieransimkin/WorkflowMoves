import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
MANIFEST = "stemlab-optional-model-routes.json"
spec = importlib.util.spec_from_file_location("optional_model_installer",PACKAGE/"install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class StemLabOptionalModelRoutes(unittest.TestCase):
    def test_known_upgrade_preserves_project_bytes_and_holds_edited_predecessor(self):
        routes = json.loads((PACKAGE/MANIFEST).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as name:
            workspace = Path(name)
            originals, expected = {}, {}
            for route in routes:
                target = workspace/route["target"]
                target.parent.mkdir(parents=True,exist_ok=True)
                source = PACKAGE/route["source"]
                previous = PACKAGE/route.get("previous_source",route["source"])
                if route["mode"] == "copy":
                    before,after = previous.read_bytes(),source.read_bytes()
                else:
                    prefix = b"\xef\xbb\xbf# Existing project policy\r\n\r\n"
                    suffix = route["anchor"].encode()+b"\r\nKeep this local decision.\r\n"
                    def block(path):
                        return path.read_text(encoding="utf-8-sig").strip().replace("\n","\r\n").encode()
                    before = prefix+block(previous)+b"\r\n\r\n"+suffix
                    after = prefix+block(source)+b"\r\n\r\n"+suffix
                target.write_bytes(before)
                originals[target],expected[target] = before,after
            preview = installer.install(workspace,PACKAGE,check=True,manifest=MANIFEST)
            self.assertEqual(sum(row["status"]=="pending" for row in preview),4)
            self.assertEqual({p:p.read_bytes() for p in originals},originals)
            altered = workspace/"Workflows/lyric-timing-review.md"
            altered.write_bytes(originals[altered].replace(b"active resource ownership",b"local reviewed policy"))
            with self.assertRaisesRegex(ValueError,"Existing managed block differs"):
                installer.install(workspace,PACKAGE,manifest=MANIFEST)
            self.assertEqual({p:p.read_bytes() for p in originals if p!=altered},
                             {p:data for p,data in originals.items() if p!=altered})
            altered.write_bytes(originals[altered])
            installer.install(workspace,PACKAGE,manifest=MANIFEST)
            self.assertEqual({p:p.read_bytes() for p in expected},expected)
            repeat = installer.install(workspace,PACKAGE,check=True,manifest=MANIFEST)
            self.assertTrue(all(row["status"]=="current" for row in repeat))
