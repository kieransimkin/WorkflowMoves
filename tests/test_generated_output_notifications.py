import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from contextlib import contextmanager
from unittest.mock import patch

import install

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("generated_outputs", ROOT / "tools/notify_generated_outputs.py")
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)

class Receiver:
    def __init__(self):
        self.jobs = []
        self.files = []
        self.scopes = []
        self.progress = []
        self.started = []
        self.subscriber = True

    def ensure_service(self, **kw):
        self.started.append((kw, os.environ.get("VIBEFLOW_AUTOSTART")))
        return object()

    def bitmap_job(self, operation, **kw):
        self.jobs.append((operation, kw))
        return lambda fn: fn

    @contextmanager
    def workflow_scope(self, *args, **kw):
        self.scopes.append((args, kw))
        yield

    def has_subscribers(self, **kw):
        return self.subscriber

    def publish_file(self, path, **kw):
        self.files.append((Path(path).read_bytes(), kw))
        return True

    def publish_cue(self, **kw):
        self.progress.append(kw)
        return True

    def flush_cues(self, **_):
        pass

    def modules(self):
        pkg = types.ModuleType("danceflow_vibeflow")
        pkg.moves = self
        pkg.cues = self
        return {"danceflow_vibeflow": pkg}

class GeneratedOutputs(unittest.TestCase):
    def test_real_child_new_outputs_exact_receipts_and_single_producer(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "deliverable.bin"
            other = root / "other.bin"
            report = root / "notify.json"
            receiver = Receiver()
            old_env = os.environ.get("VIBEFLOW_AUTOSTART")
            with patch.dict(sys.modules, receiver.modules()):
                result = tool.run_generator(
                    [sys.executable, "-c",
                     "from pathlib import Path;import sys;Path(sys.argv[1]).write_bytes(b'first');Path(sys.argv[2]).write_bytes(b'second')",
                     str(output), str(other)],
                    [("file", output), ("file", other)], report, "Fresh deliverables")
            self.assertEqual(result, 0)
            self.assertEqual(os.environ.get("VIBEFLOW_AUTOSTART"), old_env)
            self.assertTrue(all(value == "0" for _, value in receiver.started))
            self.assertEqual(len(receiver.jobs), 1)
            self.assertEqual([x[0] for x in receiver.files], [b"first", b"second"])
            self.assertTrue(all(x[1]["producer"] == "WorkflowMoves" for x in receiver.files))
            data = json.loads(report.read_bytes())
            self.assertEqual(data["state"], "completed")
            self.assertEqual(data["popup_visibility"], "not_observed")
            self.assertEqual([item["delivery"] for item in data["outputs"]], ["receiver_acknowledged"]*2)
            self.assertEqual(data["outputs"][0]["sha256"], hashlib.sha256(b"first").hexdigest())
            self.assertEqual([x[0][0] for x in receiver.scopes], [data["workflow_id"]]*2)
            self.assertEqual([x["progress"]["revision"] for x in receiver.progress], [0, 1])
            with self.assertRaises(ValueError):
                tool.run_generator(["unused"], [("file", output)], root/"new.json", "No replay")
            self.assertEqual(len(receiver.files), 2)

    def test_failure_missing_output_and_no_subscriber(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receiver = Receiver()
            with patch.dict(sys.modules, receiver.modules()):
                for index, code in enumerate(["raise SystemExit(3)", "pass"]):
                    path = root / f"output{index}"
                    report = root / f"receipt{index}.json"
                    result = tool.run_generator([sys.executable, "-c", code], [("file", path)], report, "New")
                    self.assertNotEqual(result, 0)
                    self.assertEqual(json.loads(report.read_bytes())["state"], "failed")
                self.assertFalse(receiver.files)
                receiver.subscriber = False
                path = root / "valid.bin"
                report = root / "valid.json"
                self.assertEqual(tool.run_generator([sys.executable, "-c",
                   "from pathlib import Path;import sys;Path(sys.argv[1]).write_bytes(b'new')", str(path)],
                   [("file", path)], report, "New"), 0)
                self.assertEqual(json.loads(report.read_bytes())["outputs"][0]["delivery"], "no_asset_subscriber")
                self.assertFalse(receiver.files)

    def test_native_dry_run_and_existing_paths_refused(self):
        for argv in [["framerudiments","encode-video"], ["python","-m","rastermoves"],
                     ["RasterMovesCLI.exe","generate"], ["x","--dry-run"], ["x","--check"],
                     ["x","--resume"]]:
            with self.subTest(argv=argv), self.assertRaises(ValueError):
                tool.validate_command(argv)

    def test_registry_mismatch_without_start(self):
        with patch.object(tool, "probe_runtime", return_value={"file_api": True, "ipc_imports_available": True, "registry": "/new"}):
            self.assertEqual(tool.compatibility("python", "/old")["status"], "registry_mismatch_check_tray_discovery_support")
            self.assertEqual(tool.compatibility("python", "/new")["status"], "same_registry_not_delivery_proof")
            self.assertEqual(tool.compatibility("python")["status"], "tray_registry_unobserved")

    def test_importable_api_without_transport_is_not_ready(self):
        runtime = {"file_api": True, "registry": "/new", "ipc_imports_available": False,
                   "ipc_import_errors": {"aiohttp": "ModuleNotFoundError"}}
        with patch.object(tool, "probe_runtime", return_value=runtime):
            result = tool.compatibility("python", "/new")
        self.assertEqual(result["status"], "producer_ipc_dependencies_unavailable")
        self.assertEqual(result["producer_runtime"]["ipc_import_errors"], runtime["ipc_import_errors"])

    def test_installer_entrypoint_preview_apply_repeat_and_actual_child(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root/"AGENTS.md").write_text("## Preflight temporary-directory access\n\nUser data remains.\n")
            manifest = "generated-output-notification-routes.json"
            argv = [sys.executable, str(ROOT/"install.py"), "--root", str(root), "--routes", manifest]
            subprocess.run(argv+["--check"], cwd=ROOT, check=True, capture_output=True)
            self.assertFalse((root/"Tools").exists())
            subprocess.run(argv, cwd=ROOT, check=True, capture_output=True)
            self.assertTrue(all(r["status"]=="current" for r in install.install(root, ROOT, check=True, manifest=manifest)))
            self.assertIn("User data remains.", (root/"AGENTS.md").read_text())
            script = root/"Tools/WorkflowMoves/notify_generated_outputs.py"
            path = root/"new.bin"
            report = root/"receipt.json"
            env = dict(os.environ, VIBEFLOW_AUTOSTART="0", PYTHONPATH="")
            result = subprocess.run([sys.executable, "-S", str(script), "run",
                "--label", "Local output", "--output", f"file={path}", "--receipt", str(report), "--",
                sys.executable, "-c", "from pathlib import Path;import sys;Path(sys.argv[1]).write_bytes(b'fresh')", str(path)],
                env=env, check=True, capture_output=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(report.read_bytes())["outputs"][0]["delivery"], "unavailable")
            self.assertEqual(path.read_bytes(), b"fresh")

if __name__ == "__main__":
    unittest.main()
