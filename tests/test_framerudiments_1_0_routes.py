"""Exercise the real 0.1.78 upgrade, local preservation and conflict boundary."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import install


PACKAGE = Path(__file__).resolve().parents[1]
MANIFEST = "framerudiments-1-0-routes.json"


class FrameRudimentsOneUpgrade(unittest.TestCase):
    def fixture(self, workspace):
        routes = json.loads((PACKAGE / MANIFEST).read_text(encoding="utf-8"))
        inserted = {}
        for row in routes:
            target = workspace / row["target"]
            target.parent.mkdir(parents=True, exist_ok=True)
            if row["mode"] == "insert":
                prior = PACKAGE / row.get("previous_source", row["source"])
                block = prior.read_text(encoding="utf-8-sig").strip().replace("\n", "\r\n")
                before = b"\xef\xbb\xbfPrivate frozen job, source clock and quality.\r\n\r\n"
                after = ("\r\n\r\n" + row["anchor"] + "\r\nKeep local controls and approvals.\r\n").encode()
                target.write_bytes(before + block.encode() + after)
                inserted[row["target"]] = (before, after)
            else:
                predecessors = [row.get("previous_source"), *row.get("previous_sources", [])]
                previous = next((p for p in predecessors if p and p.startswith("previous/0.1.78/")), None)
                if previous:
                    target.write_bytes((PACKAGE / previous).read_bytes())
        return routes, inserted

    @staticmethod
    def tree(workspace):
        return {str(p.relative_to(workspace)): p.read_bytes()
                for p in workspace.rglob("*") if p.is_file()}

    def test_released_upgrade_preserves_surrounding_bytes_and_is_current(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            routes, inserted = self.fixture(workspace)
            before = self.tree(workspace)
            preview = install.install(workspace, PACKAGE, check=True, manifest=MANIFEST)
            self.assertEqual(self.tree(workspace), before)
            self.assertTrue(any(row["status"] == "pending" for row in preview))
            install.install(workspace, PACKAGE, manifest=MANIFEST)
            for row in routes:
                target = workspace / row["target"]
                source = (PACKAGE / row["source"]).read_bytes()
                if row["mode"] == "copy":
                    self.assertEqual(target.read_bytes(), source)
                else:
                    prefix, suffix = inserted[row["target"]]
                    block = source.decode("utf-8").strip().replace("\n", "\r\n").encode()
                    self.assertEqual(target.read_bytes(), prefix + block + suffix)
            current = install.install(workspace, PACKAGE, check=True, manifest=MANIFEST)
            self.assertTrue(all(row["status"] == "current" for row in current))
            media = json.loads((workspace / "Workflows/media/framerudiments-1-0-type-choreography.json").read_text())
            for name, identity in media["files"].items():
                actual = workspace / "Workflows/media" / name
                self.assertEqual(hashlib.sha256(actual.read_bytes()).hexdigest(), identity["sha256"])

    def test_unknown_skill_edit_stops_before_any_write(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            self.fixture(workspace)
            target = workspace / ".agents/skills/verify-rendered-music-video/SKILL.md"
            target.write_bytes(target.read_bytes() + b"\nLocal review requirement.\n")
            before = self.tree(workspace)
            with self.assertRaisesRegex(ValueError, "Existing destination differs"):
                install.install(workspace, PACKAGE, manifest=MANIFEST)
            self.assertEqual(self.tree(workspace), before)

    def test_exact_adopted_crlf_predecessors_upgrade_without_weakening_guards(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            routes, _ = self.fixture(workspace)
            adopted = []
            for row in routes:
                if row["mode"] != "copy":
                    continue
                previous = next((p for p in row.get("previous_sources", [])
                                 if p.startswith("previous/0.1.78/local-adopted/")), None)
                if previous:
                    target = workspace / row["target"]
                    target.write_bytes((PACKAGE / previous).read_bytes())
                    adopted.append(row)
            self.assertTrue(adopted)
            install.install(workspace, PACKAGE, manifest=MANIFEST)
            for row in adopted:
                self.assertEqual((workspace / row["target"]).read_bytes(),
                                 (PACKAGE / row["source"]).read_bytes())

    def test_modified_effect_block_is_not_silently_replaced(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            _, inserted = self.fixture(workspace)
            target = workspace / next(iter(inserted))
            target.write_bytes(target.read_bytes().replace(b"Preflight", b"Privately amended preflight", 1))
            before = self.tree(workspace)
            with self.assertRaisesRegex(ValueError, "Existing managed block differs"):
                install.install(workspace, PACKAGE, manifest=MANIFEST)
            self.assertEqual(self.tree(workspace), before)


if __name__ == "__main__":
    unittest.main()
