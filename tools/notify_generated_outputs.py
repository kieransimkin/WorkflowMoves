"""Run a non-notifying generator and hand off only its newly committed outputs.

Native DanceFlow producers keep their own sockets; do not use this adapter for
them. No tray startup, historical file replay, folder scan, or runtime install.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import uuid

PRODUCER = "WorkflowMoves"
KINDS = ("image", "audio", "video", "file")
NATIVE = ("framerudiments", "rastermoves", "pixelcue", "stemlab", "tunemoves",
          "dancerudiments", "prismmoves", "likenessforge", "sonicmoves", "danceflow")
FORBIDDEN = {"--dry-run", "--check", "--preview", "--help", "-h", "--version",
             "--validate", "--resume", "--replay", "--plan-only"}

def parse_output(value):
    kind, sep, name = value.partition("=")
    if not sep or kind not in KINDS or not name:
        raise argparse.ArgumentTypeError("output must be image|audio|video|file=PATH")
    path = Path(name).absolute()
    return kind, path

def validate_command(command):
    if not command:
        raise ValueError("Missing generator command after --")
    words = [str(x).lower() for x in command]
    if any(x.split("=", 1)[0] in FORBIDDEN for x in words):
        raise ValueError("Validation, preview, resume and replay do not generate fresh notifications")
    for word in words:
        basename = word.replace("\\", "/").rsplit("/", 1)[-1]
        if any(basename == name or basename.startswith(name + ".") or
               basename.startswith(name + "-") or basename.startswith(name + "cli")
               for name in NATIVE):
            raise ValueError("Native DanceFlow producers must notify directly; duplicate handoff refused")

def absent_path(path):
    if path.exists() or path.is_symlink():
        raise ValueError(f"Fresh output required, already exists: {path}")
    if not path.parent.is_dir():
        raise ValueError(f"Output parent must already exist: {path.parent}")

def output_identity(path):
    before = path.lstat()
    if path.is_symlink() or not stat.S_ISREG(before.st_mode) or before.st_size == 0:
        raise ValueError(f"Expected a new nonempty regular output: {path}")
    ident = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        if ident(os.fstat(handle.fileno())) != ident(before):
            raise ValueError("Output replaced before validation")
        for data in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(data)
        if ident(os.fstat(handle.fileno())) != ident(before) or ident(path.lstat()) != ident(before):
            raise ValueError("Output changed during validation")
    return {"path": str(path), "bytes": before.st_size, "sha256": digest.hexdigest()}

def receipt(path, data):
    with path.open("x", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())

def publish_outputs(workflow_id, label, entries, moves):
    """The generation completed; only committed exact files reach native IPC."""
    results = []
    for index, (kind, path, identity) in enumerate(entries):
        row = {"kind": kind, **identity, "delivery": "unavailable"}
        try:
            if output_identity(path) != identity:
                row["delivery"] = "changed_not_sent"
            elif moves is not None and moves.has_subscribers(producer=PRODUCER, assets=True):
                with moves.workflow_scope(workflow_id, f"output-{index}", label=label,
                                          title=path.name[:160], kind=kind, producer=PRODUCER):
                    row["delivery"] = ("receiver_acknowledged" if moves.publish_file(
                        path, producer=PRODUCER, kind=kind, stage="final") else "unconfirmed")
                    if row["delivery"] == "receiver_acknowledged" and output_identity(path) != identity:
                        row["delivery"] = "changed_after_send_unconfirmed"
            elif moves is not None:
                row["delivery"] = "no_asset_subscriber"
        except Exception as exc:
            row["delivery"] = "unconfirmed"
            row["error_type"] = type(exc).__name__
        results.append(row)
    return results

def run_generator(command, outputs, receipt_path, label):
    validate_command(command)
    if not label.strip() or len(label) > 160 or any(ord(c) < 32 for c in label):
        raise ValueError("Invalid workflow label")
    keys = [os.path.normcase(str(p.resolve())) for _, p in outputs]
    if not keys or len(set(keys)) != len(keys) or os.path.normcase(str(receipt_path.resolve())) in keys:
        raise ValueError("Declare unique output paths and a separate receipt path")
    for _, path in outputs:
        absent_path(path)
    absent_path(receipt_path)
    # Never change the user's desktop tray or its election. This only affects
    # service creation in this adapter process; the child inherits original env.
    child_env = os.environ.copy()
    old = os.environ.get("VIBEFLOW_AUTOSTART")
    os.environ["VIBEFLOW_AUTOSTART"] = "0"
    moves = None
    cues = None
    workflow_id = uuid.uuid4().hex
    report = {"schema": "workflowmoves.generated-output-receipt/1",
              "workflow_id": workflow_id, "producer": PRODUCER, "label": label,
              "state": "failed", "child_exit": None, "outputs": [],
              "popup_visibility": "not_observed"}
    try:
        try:
            from danceflow_vibeflow import moves as native_moves
            if native_moves.ensure_service(producer=PRODUCER) is not None:
                moves = native_moves
            from danceflow_vibeflow import cues as native_cues
            if moves is not None:
                cues = native_cues
        except Exception as exc:
            report["notification_error_type"] = type(exc).__name__
        def progress(revision, state, summary):
            if cues is not None:
                try:
                    cues.publish_cue(producer=PRODUCER, kind="workflow.progress", subject=label,
                                     evidence="metadata", summary=summary,
                                     progress={"update_id": workflow_id, "revision": revision,
                                               "state": state, "value": None, "maximum": None})
                except Exception:
                    pass  # advisory not delivery evidence
        progress(0, "running", "Generating declared outputs")
        try:
            child = subprocess.run(command, env=child_env, check=False)
            report["child_exit"] = child.returncode
            if child.returncode != 0:
                progress(1, "failed", "Generator exited unsuccessfully")
                return child.returncode
            entries = [(kind, path, output_identity(path)) for kind, path in outputs]
            # No output is published until every required output is verified.
            if moves is not None:
                @moves.bitmap_job("generated-output-handoff", producer=PRODUCER)
                def handoff():
                    return publish_outputs(workflow_id, label, entries, moves)
                report["outputs"] = handoff()
            else:
                report["outputs"] = publish_outputs(workflow_id, label, entries, None)
            report["state"] = "completed"
            progress(1, "completed", "Declared outputs generated; see asset delivery receipts")
            return 0
        except (OSError, ValueError) as exc:
            report["generation_error_type"] = type(exc).__name__
            progress(1, "failed", "Declared output validation failed")
            return 2
        finally:
            if cues is not None:
                try:
                    cues.flush_cues(timeout=3)
                except Exception:
                    pass
            receipt(receipt_path, report)
    finally:
        if old is None:
            os.environ.pop("VIBEFLOW_AUTOSTART", None)
        else:
            os.environ["VIBEFLOW_AUTOSTART"] = old

PROBE = '''
import json, importlib, importlib.metadata
from danceflow_vibeflow import moves
ipc_errors = {}
for name in ("aiohttp", "socketio", "engineio", "platformdirs"):
    try:
        importlib.import_module(name)
    except Exception as exc:
        ipc_errors[name] = type(exc).__name__
registry = legacy_registry = None
if not ipc_errors:
    try:
        registry = str(moves.registry_dir())
        legacy_registry = str(moves.election_dir()) if hasattr(moves, "election_dir") else None
    except Exception as exc:
        ipc_errors["registry"] = type(exc).__name__
print(json.dumps({"ipc_imports_available": not ipc_errors, "ipc_import_errors": ipc_errors,"version": importlib.metadata.version("danceflow-vibeflow"),
 "module": moves.__file__, "registry": registry,
 "legacy_registry": legacy_registry,
 "file_api": all(callable(getattr(moves, n, None)) for n in
 ("ensure_service", "publish_file", "workflow_scope", "has_subscribers"))}))
'''

def probe_runtime(python):
    try:
        result = subprocess.run([python, "-B", "-c", PROBE], capture_output=True,
                                text=True, timeout=20, check=True)
        return json.loads(result.stdout)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"available": False, "error_type": type(exc).__name__}

def compatibility(producer_python, tray_registry=None):
    report = {"producer_runtime": probe_runtime(producer_python),
              "observed_tray_registry": tray_registry, "popup_visibility": "not_observed"}
    runtime = report["producer_runtime"]
    if not runtime.get("file_api"):
        report["status"] = "producer_api_unavailable"
    elif runtime.get("ipc_imports_available") is not True:
        report["status"] = "producer_ipc_dependencies_unavailable"
    elif tray_registry is None:
        report["status"] = "tray_registry_unobserved"
    elif os.path.normcase(os.path.normpath(runtime["registry"])) != os.path.normcase(os.path.normpath(tray_registry)):
        report["status"] = "registry_mismatch_check_tray_discovery_support"
    else:
        report["status"] = "same_registry_not_delivery_proof"
    return report


class AcceptedCheckpointObserver:
    """Notification-only observer for a current, non-notifying native controller.

    The owner supplies its schema-specific read-only verifier, returning a
    contiguous prefix of exact accepted receipts. This utility never decides
    approval, generates imagery, scans arbitrary paths or replays a missed
    event. The receiver's persistent cursor, not a queued send, is authoritative.
    """
    def __init__(self, *, producer, kind, subject, plan, plan_sha256, maximum,
                 verify, history_db, journal, moves, cues):
        if producer.lower() not in NATIVE or not re.fullmatch(r"[a-f0-9]{64}", plan_sha256):
            raise ValueError("Explicit native owner and immutable plan SHA required")
        if type(maximum) is not int or not 1 <= maximum <= 10000:
            raise ValueError("Invalid checkpoint count")
        self.producer, self.kind, self.subject = producer, kind, subject
        self.plan, self.plan_sha, self.maximum = Path(plan), plan_sha256, maximum
        self.verify, self.history_db, self.journal = verify, Path(history_db), Path(journal)
        self.moves, self.cues = moves, cues
        self.update_id = hashlib.sha256((plan_sha256 + ":" + producer + ":" + kind).encode()).hexdigest()[:32]
        self.receipts = []

    def _db(self):
        import sqlite3
        from contextlib import closing
        if self.history_db.is_symlink() or not self.history_db.is_file():
            raise ValueError("Actual tray history unavailable")
        return closing(sqlite3.connect(self.history_db.absolute().as_uri() + "?mode=ro", uri=True, timeout=2))

    def cursor(self):
        with self._db() as db:
            return db.execute("SELECT revision,event_id,metadata FROM cue_progress WHERE producer=? AND kind=? AND update_id=?",
                              (self.producer, self.kind, self.update_id)).fetchone()

    def _verified_prefix(self):
        if output_identity(self.plan)["sha256"] != self.plan_sha:
            raise ValueError("Immutable checkpoint plan changed")
        rows = list(self.verify())
        if len(rows) > self.maximum:
            raise ValueError("Too many accepted checkpoints")
        hashes = []
        for i, row in enumerate(rows, 1):
            if row.get("accepted") is not True or row.get("ordinal") != i or row.get("plan_sha256") != self.plan_sha:
                raise ValueError("Checkpoint verifier did not return a contiguous accepted prefix")
            if output_identity(Path(row["receipt_path"]))["sha256"] != row["receipt_sha256"]:
                raise ValueError("Accepted checkpoint receipt changed")
            hashes.append(row["receipt_sha256"])
        if hashes[:len(self.receipts)] != self.receipts:
            raise ValueError("Previously accepted prefix changed")
        self.receipts = hashes
        return rows

    def _preview(self, row, service):
        if not row.get("preview_path"):
            return "not_requested"
        path = Path(row["preview_path"])
        if output_identity(path)["sha256"] != row.get("preview_sha256"):
            raise ValueError("Accepted preview changed")
        if not service.interested.wait(3):
            return "no_bitmap_subscriber"
        from PIL import Image
        with Image.open(path) as image:
            if image.mode not in ("RGB", "RGBA") or image.width * image.height > 2_000_000:
                raise ValueError("Preview must be an already bounded accepted image")
            self.moves.publish_bitmap(image, "preview", producer=self.producer,
                stream=self.update_id, frame_index=row["ordinal"], phase="checkpoint-accepted")
        with self._db() as db:
            stored = db.execute("SELECT id FROM frames WHERE instance_id=? AND stage='preview' AND json_extract(metadata,'$.stream')=? AND json_extract(metadata,'$.frame_index')=?",
                                (service.instance_id, self.update_id, row["ordinal"])).fetchone()
        return {"frame_id": stored[0]} if stored else "unconfirmed"

    def run(self, *, current_job_verified, timeout=3600, poll=15, once=False):
        """Run as one separate worker; only assert current_job_verified after owner proof.

        Use the same journal for this job across invocations. If an intent lacks
        a matching receiver acknowledgement, hold instead of retrying/replaying.
        An interrupted owner marker requires explicit manual discovery/cleanup.
        """
        import time
        if current_job_verified is not True or not 0 < timeout <= 24*3600 or poll <= 0:
            raise ValueError("Verified current job and bounded observer duration required")
        self.journal.mkdir(parents=True, exist_ok=True)
        if self.journal.is_symlink():
            raise ValueError("Unsafe observer journal")
        lock = self.journal / (self.update_id + ".owner")
        with lock.open("x", encoding="ascii") as marker:
            marker.write(str(os.getpid()))
        old = os.environ.get("VIBEFLOW_AUTOSTART")
        os.environ["VIBEFLOW_AUTOSTART"] = "0"
        try:
            deadline = time.monotonic() + timeout
            service = self.moves.ensure_service(producer=self.producer)
            if service is None or not service.cue_interested.wait(20):
                raise ValueError("Actual tray CUE subscriber unavailable")
            while time.monotonic() < deadline:
                rows = self._verified_prefix();count = len(rows)
                cursor = self.cursor();last = cursor[0] if cursor else 0
                if last > count:
                    raise ValueError("Accepted prefix regressed")
                if cursor:
                    metadata = json.loads(cursor[2]);progress = metadata["details"]["progress"]
                    if (metadata["details"].get("plan_sha256") != self.plan_sha or progress["value"] != last
                            or progress["maximum"] != self.maximum or (last and metadata["details"]["receipt_sha256"] != rows[last-1]["receipt_sha256"])
                            or metadata["details"].get("prefix_sha256") != hashlib.sha256(json.dumps(self.receipts[:last]).encode()).hexdigest()):
                        raise ValueError("Receiver cursor differs from current accepted prefix")
                pending = [p for p in self.journal.glob(self.update_id + "-*.intent.json") if int(p.name.split("-")[-1].split(".")[0]) > last]
                if pending:
                    raise ValueError("Previous send lacks verified receiver receipt; no replay")
                if count > last:
                    row = rows[-1]
                    intent = self.journal / f"{self.update_id}-{count}.intent.json"
                    receipt(intent, {"ordinal":count, "receipt_sha256":row["receipt_sha256"], "plan_sha256":self.plan_sha})
                    details = {"plan_sha256":self.plan_sha,"receipt_sha256":row["receipt_sha256"],
                               "prefix_sha256":hashlib.sha256(json.dumps(self.receipts).encode()).hexdigest()}
                    event = dict(producer=self.producer, kind=self.kind, subject=self.subject,
                        summary=f"{count}/{self.maximum} checkpoints accepted; " + ("stage complete; final deliverable may still require review" if count==self.maximum else "stage in progress"),
                        evidence="measurement", details=details, progress=dict(update_id=self.update_id,revision=count,
                            state="completed" if count==self.maximum else "running",value=count,maximum=self.maximum))
                    if not self.cues.publish_cue(**event) or not self.cues.flush_cues(timeout=12):
                        raise ValueError("CUE send unconfirmed; no replay")
                    for _ in range(15):
                        cursor = self.cursor()
                        if cursor and cursor[0] == count:
                            break
                        time.sleep(1)
                    if not cursor or cursor[0] != count:
                        raise ValueError("Actual tray receipt unavailable; no replay")
                    actual=json.loads(cursor[2]);expected={**details,"progress":event["progress"]}
                    if actual.get("details")!=expected or actual.get("producer")!=self.producer or actual.get("kind")!=self.kind:
                        raise ValueError("Actual tray receipt differs; no replay")
                    receipt(self.journal / f"{self.update_id}-{count}.receipt.json", {"event_id":cursor[1],
                        "metadata":json.loads(cursor[2]),"preview":self._preview(row,service),"popup_visibility":"not_observed"})
                if once or count == self.maximum:
                    return count
                time.sleep(min(poll, max(0, deadline-time.monotonic())))
            return len(self.receipts)
        finally:
            lock.unlink()
            if old is None:os.environ.pop("VIBEFLOW_AUTOSTART",None)
            else:os.environ["VIBEFLOW_AUTOSTART"]=old

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run", help="Run a new non-native generator; report only declared new files")
    run.add_argument("--output", action="append", type=parse_output, required=True)
    run.add_argument("--receipt", required=True, type=Path)
    run.add_argument("--label", required=True)
    run.add_argument("command", nargs=argparse.REMAINDER)
    probe = sub.add_parser("probe", help="Read-only runtime/registry comparison; never starts a service")
    probe.add_argument("--producer-python", default=sys.executable)
    probe.add_argument("--tray-registry", help="Registry observed from the actually running tray")
    args = parser.parse_args(argv)
    if args.action == "probe":
        print(json.dumps(compatibility(args.producer_python, args.tray_registry), indent=2))
        return 0
    try:
        command = args.command[1:] if args.command[:1] == ["--"] else args.command
        return run_generator(command, args.output, args.receipt.absolute(), args.label)
    except (OSError, ValueError) as exc:
        print(f"Output notification handoff refused: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
