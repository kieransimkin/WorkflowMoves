"""Model-free journal observer tests, never real producer notification."""
import hashlib, importlib.util, json, sqlite3, tempfile, types, unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch

SRC=Path(__file__).resolve().parents[1]/"tools"/"notify_generated_outputs.py"
spec=importlib.util.spec_from_file_location("observer_tool",SRC); tool=importlib.util.module_from_spec(spec);spec.loader.exec_module(tool)

class Subscriber:
    def wait(self,_):return True

class Fixture:
    def __init__(self,root):
        self.root=root;self.plan=root/"plan.json";self.plan.write_text("current synthetic plan")
        self.plan_sha=tool.output_identity(self.plan)["sha256"];self.rows=[];self.events=[];self.db=root/"tray.sqlite3";self.journal=root/"journal"
        with closing(sqlite3.connect(self.db)) as db:
            db.execute("CREATE TABLE cue_progress (producer,kind,update_id,revision,event_id,metadata,PRIMARY KEY(producer,kind,update_id))");db.commit()
        self.moves=types.SimpleNamespace(ensure_service=lambda **kw:types.SimpleNamespace(cue_interested=Subscriber()))
        self.cues=types.SimpleNamespace(publish_cue=self.publish,flush_cues=lambda **kw:True)
    def add(self):
        i=len(self.rows)+1;p=self.root/f"checkpoint-{i}.json";p.write_text(f"accepted test fixture {i}")
        self.rows.append(dict(ordinal=i,accepted=True,receipt_path=p,receipt_sha256=tool.output_identity(p)["sha256"],plan_sha256=self.plan_sha))
    def publish(self,**event):
        self.events.append(event.copy());details={**event["details"],"progress":event["progress"]};event={**event,"details":details}
        with closing(sqlite3.connect(self.db)) as db:
            p=event["progress"];db.execute("INSERT OR REPLACE INTO cue_progress VALUES (?,?,?,?,?,?)",(event["producer"],event["kind"],p["update_id"],p["revision"],len(self.events),json.dumps(event)));db.commit()
        return True
    def make(self):
        return tool.AcceptedCheckpointObserver(producer="FrameRudiments",kind="render.depth.progress",subject="Synthetic test",plan=self.plan,plan_sha256=self.plan_sha,maximum=3,verify=lambda:self.rows,history_db=self.db,journal=self.journal,moves=self.moves,cues=self.cues)

class Observer(unittest.TestCase):
    def test_current_receipts_monotonic_no_replay_and_holds(self):
        with tempfile.TemporaryDirectory() as d:
            f=Fixture(Path(d));f.add();f.add()
            o=f.make();self.assertEqual(o.run(current_job_verified=True,once=True),2)
            self.assertEqual(len(f.events),1);self.assertEqual(f.events[0]["progress"]["value"],2)
            self.assertEqual(f.make().run(current_job_verified=True,once=True),2)
            self.assertEqual(len(f.events),1)
            f.add();self.assertEqual(f.make().run(current_job_verified=True,once=True),3)
            self.assertEqual([e["progress"]["revision"] for e in f.events],[2,3]);self.assertEqual(f.events[-1]["progress"]["state"],"completed")
            self.assertEqual(f.events[0]["progress"]["update_id"],f.events[1]["progress"]["update_id"])
            self.assertEqual(len(list(f.journal.glob("*.receipt.json"))),2)
            f.rows[0]["receipt_path"].write_text("tampered")
            with self.assertRaisesRegex(ValueError,"changed"):f.make().run(current_job_verified=True,once=True)
    def test_unconfirmed_intent_is_not_replayed_or_implicitly_authorized(self):
        with tempfile.TemporaryDirectory() as d:
            f=Fixture(Path(d));f.add();o=f.make()
            with self.assertRaisesRegex(ValueError,"Verified current job"):o.run(current_job_verified=False,once=True)
            f.cues.publish_cue=lambda **kw:False
            with self.assertRaisesRegex(ValueError,"send unconfirmed"):o.run(current_job_verified=True,once=True)
            f.cues.publish_cue=f.publish
            with self.assertRaisesRegex(ValueError,"no replay"):f.make().run(current_job_verified=True,once=True)
            self.assertEqual(f.events,[])
    def test_optional_preview_is_actual_bounded_and_receiver_confirmed(self):
        import sys
        class Image:
            width,height,mode=32,16,"RGB"
            def __enter__(self):return self
            def __exit__(self,*args):pass
        with tempfile.TemporaryDirectory() as d:
            f=Fixture(Path(d));f.add();preview=f.root/"accepted.png";preview.write_bytes(b"synthetic test image")
            f.rows[0].update(preview_path=preview,preview_sha256=tool.output_identity(preview)["sha256"])
            with closing(sqlite3.connect(f.db)) as db:
                db.execute("CREATE TABLE frames(id,instance_id,stage,metadata)");db.commit()
            f.moves.ensure_service=lambda **kw:types.SimpleNamespace(cue_interested=Subscriber(),interested=Subscriber(),instance_id="synthetic")
            def publish(image,stage,**kw):
                self.assertEqual(stage,"preview");self.assertEqual(kw["frame_index"],1)
                with closing(sqlite3.connect(f.db)) as db:
                    db.execute("INSERT INTO frames VALUES(1,'synthetic',?,?)",(stage,json.dumps(kw)));db.commit()
            f.moves.publish_bitmap=publish
            with patch.dict(sys.modules,{"PIL":types.SimpleNamespace(Image=types.SimpleNamespace(open=lambda _:Image()))}):
                self.assertEqual(f.make().run(current_job_verified=True,once=True),1)
            row=json.loads(next(f.journal.glob("*.receipt.json")).read_text());self.assertEqual(row["preview"],{"frame_id":1})

    def test_contiguous_verifier_and_duplicate_lock(self):
        with tempfile.TemporaryDirectory() as d:
            f=Fixture(Path(d));f.add();o=f.make();f.rows[0]["ordinal"]=2
            with self.assertRaisesRegex(ValueError,"contiguous"):o.run(current_job_verified=True,once=True)
            f.rows[0]["ordinal"]=1
            owner=f.journal/(o.update_id+".owner");owner.write_text("other worker")
            with self.assertRaises(FileExistsError):o.run(current_job_verified=True,once=True)
            self.assertEqual(owner.read_text(),"other worker")
            self.assertEqual(f.events,[])

if __name__=="__main__":unittest.main()
