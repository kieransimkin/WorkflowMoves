"""End-to-end checks for additive stand-alone installs."""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("portable_installer", ROOT / "install.py")
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)
LIBRARY = "portable-library-routes.json"
RIG = "sprite-rig-routes.json"


def rows(name):
    return json.loads((ROOT / name).read_bytes())


class PortableLibrary(unittest.TestCase):
    def test_empty_install_is_complete_and_repeatable(self):
        for name in (RIG, LIBRARY):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                dest = Path(temp)
                routes = rows(name)
                self.assertEqual(len(routes), len({r["target"].casefold() for r in routes}))
                preview = installer.install(dest, check=True, manifest=name)
                self.assertEqual({r["status"] for r in preview}, {"pending"})
                self.assertFalse(list(dest.iterdir()))
                installer.install(dest, manifest=name)
                for row in routes:
                    target = dest / row["target"]
                    self.assertEqual(target.read_bytes(), (ROOT / row["source"]).read_bytes())
                    if target.name == "SKILL.md":
                        body = target.read_text(encoding="utf-8")
                        self.assertIn("name: " + target.parent.name + "\n", body)
                        for ref in re.findall(r"Workflows/[\w.-]+\.md", body):
                            self.assertTrue((dest / ref).is_file(), ref)
                        self.assertEqual(target.read_bytes(),
                                         (dest / "skill-source" / target.parent.name / "SKILL.md").read_bytes())
                repeat = installer.install(dest, check=True, manifest=name)
                self.assertEqual({r["status"] for r in repeat}, {"current"})
                self.assertTrue((dest / "Workflows/media/rigged-sprites.mp4").read_bytes()[4:8] == b"ftyp")
                self.assertTrue((dest / "Workflows/media/rigged-sprites.png").read_bytes().startswith(b"\x89PNG"))
                if name == LIBRARY:
                    subprocess.run([sys.executable, str(dest / ".agents/skills/epk-effect-test-harness/scripts/test_workflow.py")],
                                   check=True, capture_output=True, text=True)

    def test_existing_edit_prevents_partial_install(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp)
            conflict = dest / rows(LIBRARY)[-1]["target"]
            conflict.parent.mkdir(parents=True)
            conflict.write_bytes(b"user content")
            with self.assertRaisesRegex(ValueError, "Existing destination differs"):
                installer.install(dest, manifest=LIBRARY)
            self.assertEqual(conflict.read_bytes(), b"user content")
            self.assertFalse((dest / rows(LIBRARY)[0]["target"]).exists())

    def test_document_links_and_rig_subset(self):
        for row in rows(RIG):
            self.assertIn(row, rows(LIBRARY))
        for source in ("docs/portable-library.md", "workflows/body-fragment-sprites.md"):
            path = ROOT / source
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link:
                    self.assertTrue((path.parent / link).is_file(), link)

    def test_unapproved_media_actions_stop_before_input_or_network(self):
        client = runpy.run_path(str(ROOT / "skills/evolink-media-generation/scripts/evolink_media.py"))
        for action, flag in (("generate", "confirm_chargeable_request"), ("upload", "confirm_external_upload")):
            with self.assertRaises(client["EvoLinkError"]):
                client["command_" + action](argparse.Namespace(**{flag: False}))

    def test_registered_variant_must_match(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow required for optional sprite validation")
        import hashlib
        check = runpy.run_path(str(ROOT / "skills/generate-body-fragment-sprites/scripts/check_parts.py"))["check"]
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp).resolve()
            png = base / "part.png"
            sprite = Image.new("RGBA", (8, 8))
            sprite.putpixel((3, 4), (10, 20, 30, 255))
            sprite.save(png)
            sha = hashlib.sha256(png.read_bytes()).hexdigest()
            row = dict(name="hand", file=png.name, source=png.name, sha256=sha,
                       source_sha256=sha, pivot=[3, 4], cell=[0, 0, 8, 8], slot="hand")
            alt = dict(row, name="fist")
            self.assertEqual(check([row, alt], base)["matched_slots"], 1)
            for change in (dict(pivot=[2, 4]), dict(sha256="bad"), dict(cell=[0, 0, 9, 9]),
                           dict(file="../outside.png"), dict(name="hand")):
                with self.assertRaises(ValueError):
                    check([row, {**alt, **change}], base)
