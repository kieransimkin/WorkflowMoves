import json
import copy
import hashlib
import struct
import zlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import install

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "fast-ai-zoom-routes.json"

class FastAIZoom(unittest.TestCase):
    def test_default_and_complete_discovery_install_real_selector(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 5)
        for name in ("routes.json", "complete-library-routes.json"):
            routes = json.loads((ROOT / name).read_text(encoding="utf-8"))
            for row in rows:
                self.assertIn(row, routes)
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            preview = install.install(project, ROOT, check=True, manifest=MANIFEST)
            self.assertEqual({r["status"] for r in preview}, {"pending"})
            self.assertFalse((project / "Tools").exists())
            install.install(project, ROOT, manifest=MANIFEST)
            self.assertEqual({r["status"] for r in install.install(
                project, ROOT, check=True, manifest=MANIFEST)}, {"current"})
            for target in ("skill-source/render-fast-ai-zoom/SKILL.md",
                           ".agents/skills/render-fast-ai-zoom/SKILL.md"):
                self.assertIn("fast AI zoom workflow", (project / target).read_text(encoding="utf-8"))
            command = [sys.executable, str(project / "Tools/select_fast_ai_zoom.py"),
                       "--fps", "60", "--push-frames", "120", "--pull-frames", "120",
                       "--hold-frames", "12", "--peak-zoom", "131072"]
            actual = json.loads(subprocess.check_output(command))
            self.assertEqual(actual["profile"], "fast_ai_zoom")
            self.assertFalse(actual["changes_camera_or_generation"])
            self.assertEqual(actual["camera"]["hold_frames"], 12)
            self.assertEqual(actual["generation"]["overscan_linear"], 2)
            self.assertEqual(actual["generation"]["structure"]["controlnet_family"], "sd1.5-canny")
            self.assertFalse(actual["generation"]["detail"]["controlnet_applied"])
            self.assertFalse(actual["render_preflight"]["ready_for_render_preflight"])
            self.assertEqual(actual["display"]["shutter_degrees"], 216)
            self.assertAlmostEqual(actual["display"]["exposure_seconds"], .01)
            self.assertEqual(actual["display"]["subinterval_weights"], [.26, .48, .26])
            self.assertEqual(actual["display"]["sharp_apex_radius_frames"], 9)
            self.assertFalse(actual["review_15_doubling_variant"])
            frozen = json.loads(subprocess.check_output(command + ["--frozen"]))
            self.assertEqual(frozen["profile"], "preserve_frozen")
            self.assertNotIn("display", frozen)
            self.assertNotIn("generation", frozen)

    def test_short_and_explicit_intent_and_slow_and_invalid(self):
        tool = [sys.executable, str(ROOT / "tools/select_fast_ai_zoom.py"), "--fps", "60",
                "--peak-zoom", "262144"]
        quick = json.loads(subprocess.check_output(tool + ["--push-frames", "45"]))
        self.assertTrue(quick["review_15_doubling_variant"])
        self.assertEqual(quick["camera"]["peak_zoom"], 262144)
        slow = json.loads(subprocess.check_output(tool + ["--push-frames", "600"]))
        self.assertEqual(slow["profile"], "integrated_standard")
        fast = json.loads(subprocess.check_output(tool + ["--push-frames", "600", "--intent", "fast"]))
        self.assertEqual(fast["profile"], "fast_ai_zoom")
        failed = subprocess.run(tool + ["--push-frames", "0"], capture_output=True)
        self.assertNotEqual(failed.returncode, 0)

    def test_previous_fast_route_exact_upgrade_and_customization_hold(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            previous = [row for row in rows if row.get("previous_source")]
            self.assertEqual(len(previous), 4)
            for row in previous:
                path = project / row["target"]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((ROOT / row["previous_source"]).read_bytes())
            before = {row["target"]: (project / row["target"]).read_bytes() for row in previous}
            self.assertEqual({r["status"] for r in install.install(project, ROOT, check=True, manifest=MANIFEST)}, {"pending"})
            self.assertEqual(before, {name:(project/name).read_bytes() for name in before})
            install.install(project, ROOT, manifest=MANIFEST)
            self.assertEqual({r["status"] for r in install.install(project, ROOT, check=True, manifest=MANIFEST)}, {"current"})
            target = project / previous[0]["target"]
            original = before[previous[0]["target"]] + b"\ncustom settings\n"
            target.write_bytes(original)
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(project, ROOT, manifest=MANIFEST)
            self.assertEqual(target.read_bytes(), original)

    def test_actual_proof_contract_and_coverage_fail_closed(self):
        # Small synthetic, internally consistent proof data for a validator unit
        # test only. These receipts are not an actual model-backed render.
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            install.install(project, ROOT, manifest=MANIFEST)
            tool = [sys.executable, str(project / "Tools/select_fast_ai_zoom.py"),
                    "--fps","60","--push-frames","2","--pull-frames","2",
                    "--hold-frames","1","--wide-zoom","64","--peak-zoom","256"]
            actual = json.loads(subprocess.check_output(tool))
            def ref(name, data):
                (project / name).write_bytes(data)
                return {"path":name,"sha256":hashlib.sha256(data).hexdigest()}
            def png(n, value=32):
                def chunk(kind, raw):
                    return struct.pack(">I",len(raw))+kind+raw+struct.pack(">I",zlib.crc32(kind+raw))
                return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",n,n,8,2,0,0,0))
                        +chunk(b"IDAT",zlib.compress((b"\0"+bytes([value])*(n*3))*n))+chunk(b"IEND",b""))
            note = ref("synthetic-test-receipt.json",b'{"synthetic_test_only":true}')
            root_crop = ref("root.png",png(4))
            world = [.4921875,.4921875,.015625,.015625]
            children = []
            previous_crop, previous, zoom = root_crop, world, 64
            for i in range(1,3):
                x,y,w,h = previous
                nominal = [x+w/4,y+h/4,w/2,h/2]
                crop = ref(f"crop{i}.png",png(4,32+i))
                child={
                    "ordinal":i,"zoom":2*zoom,"full_bounds":previous,"nominal_bounds":nominal,
                    "nominal_crop":[2,2,6,6],"output_px":[8,8],
                    "parent_accepted_crop_sha256":previous_crop["sha256"],
                    "output":ref(f"overscan{i}.png",png(8,32+i)),"accepted_crop":crop,
                    "central_crop_verified":True,"crop_receipt":note,
                    "structure":{"base_family":"sd1.5","controlnet_family":"sd1.5-canny",
                        "base_sha256":"a"*64,"controlnet_sha256":"b"*64,"whole_parent_field":True,
                        "safety_checker_ran":True,"safety_flagged":False,"controlnet_calls":3,
                        "timesteps":[101,51,1],"global_px":2,"configured_steps":20,"denoise":.15,
                        "seed":2047,"canny_thresholds":[30,90],"conditioning_scale":1.2,"guidance_scale":4.5,"receipt":note},
                    "learned_baseline":{"family":"SPAN","provider":"CPU","precision":"fp32",
                        "model_sha256":"c"*64,"registered_transport":True,"output_px":8,"tile_px":4,"overlap_px":2,"padding_px":1,"receipt":note},
                    "detail":{"family":"sd-turbo","controlnet_applied":False,"separate_pass":True,
                        "provider":"CUDA","precision":"fp16","model_sha256":"d"*64,"timesteps":[499],
                        "requested_steps":2,"denoise":.5,"seed":2035,"prompt_embedding_strength":.8,"model_offload":True,"tile_px":4,"nominal_overlap_px":2,"actual_min_overlap_px":2,
                        "all_tiles":25,"completed_tiles":25,"detail_band":[.25,.40],"receipt":note},
                    "qa":{"accepted":True,"edge_recall":.9981,"forward_correspondence":.99,
                        "reverse_correspondence":.99,"detail_band_fraction":.9444,
                        "regions_total":16,"regions_passed":16,"receipt":note},
                }
                children.append(child)
                previous_crop,previous,zoom=crop,nominal,2*zoom
            sample_bounds = children[1]["nominal_bounds"]
            def exposure(frame):
                return {"frame":frame,"sharp":False,"samples":[
                        {"interval":i,"offset_frames":offset,"weight":weight/2,
                         "viewport":world,"alpha":{"0":.5,"1":.5,"2":0}}
                        for i,(weight,offsets) in enumerate(zip((.26,.48,.26),
                            ((-.29,-.21),(-.08,.08),(.21,.29)))) for offset in offsets]}
            def sharp(frame):
                return {"frame":frame,"sharp":True,"samples":[{"interval":None,"offset_frames":0,
                        "weight":1,"viewport":sample_bounds,"alpha":{"2":1}}]}
            proof={"schema":"workflowmoves.fast-ai-zoom-overscan-proof.v1","camera":actual["camera"],
                "same_registered_push_pull_path":True,"recursive_feedback":False,"unaligned_dissolve":False,
                "scale_driven_full_viewport_blend":True,"nominal_px":4,
                "camera_path_receipt":note,"runtime_receipt":note,
                "root":{"zoom":64,"nominal_bounds":world,"accepted_crop":root_crop},
                "children":children,"coverage":{"frame_count":5,"receipt":note,
                    "frames":[exposure(0),sharp(1),sharp(2),exposure(3),exposure(4)]}}
            manifest=project/"proof.json"
            def run(obj):
                manifest.write_text(json.dumps(obj))
                return subprocess.run(tool+["--proof",str(manifest)],capture_output=True,text=True)
            good=run(proof)
            self.assertEqual(good.returncode,0,good.stderr)
            self.assertTrue(json.loads(good.stdout)["render_preflight"]["ready_for_render_preflight"])
            for change in (
                lambda p:p["coverage"]["frames"][0]["samples"][0].update(alpha={"2":1}),
                lambda p:p["children"][0].update(full_bounds=[0,0,.01,.01]),
                lambda p:p["children"][1].update(parent_accepted_crop_sha256="0"*64),
                lambda p:p["children"][0]["structure"].update(controlnet_family="sd-turbo"),
                lambda p:p["children"][0]["detail"].update(controlnet_applied=True),
                lambda p:p["children"][0]["detail"].update(completed_tiles=24),
                lambda p:p["coverage"]["frames"].pop(),
                lambda p:p["children"][0]["output"].update(sha256="0"*64),
                lambda p:p.update(recursive_feedback=True),
                lambda p:p["children"][0].update(central_crop_verified=False),
            ):
                bad=copy.deepcopy(proof);change(bad)
                self.assertNotEqual(run(bad).returncode,0)
            alternate=json.loads(subprocess.check_output(tool+["--fallback-reason","artist requested prior recipe"]))
            self.assertFalse(alternate["render_preflight"]["ready_for_render_preflight"])
            self.assertEqual(alternate["generation"]["recipe"],"explicit_artist_legacy_registered_override")
            self.assertNotEqual(subprocess.run(tool+["--proof",str(manifest),"--fallback-reason","legacy"],
                                               capture_output=True).returncode,0)

    def test_prior_guide_upgrade_and_local_edit_protected(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            target = project / "Workflows/framerudiments-depth-workflow.md"
            target.parent.mkdir()
            old = (ROOT / "previous/0.1.95/workflows/framerudiments-depth-workflow.md").read_bytes()
            target.write_bytes(old)
            route = "framerudiments-depth-routes.json"
            self.assertEqual(install.install(project, ROOT, check=True, manifest=route)[0]["status"], "pending")
            self.assertEqual(target.read_bytes(), old)
            install.install(project, ROOT, manifest=route)
            self.assertIn(b"framerudiments-fast-ai-zoom.md", target.read_bytes())
            target.write_bytes(old + b"\ncustom pan settings\n")
            with self.assertRaisesRegex(ValueError, "destination differs"):
                install.install(project, ROOT, manifest=route)
            self.assertEqual(target.read_bytes(), old + b"\ncustom pan settings\n")

if __name__ == "__main__":
    unittest.main()
