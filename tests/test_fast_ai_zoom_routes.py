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
from unittest.mock import patch

import install

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "fast-ai-zoom-routes.json"

class FastAIZoom(unittest.TestCase):
    def test_named_default_requires_frame_owned_striped_native_assembly(self):
        sys.path.insert(0,str(ROOT/"tools"))
        try:
            import fast_ai_zoom_native as native
            from unittest.mock import patch
            runtime={"available":True,"rastermoves":{"python":"rm-python"},"framerudiments":{"python":"fr-python"}}
            expected="global-order-float32-quantized-stripes-v1"
            profile={"profile":"raised-cosine-2beat-native-detail-swept-pan-v2","assembly_profile":expected,"swept_geometry":True}
            binding={"profile":expected,"provider":expected,"callable":True,"camera_profile":"raised-cosine-2beat-smooth-pan-v2","swept_api":True}
            with patch.object(native,"_json_command",side_effect=[profile.copy(),binding]):
                self.assertEqual(native.native_fast_profile(runtime)["frame_owned_assembly"],binding)
            with patch.object(native,"_json_command",return_value={"profile":profile["profile"],"swept_geometry":True}):
                with self.assertRaisesRegex(ValueError,"no fallback"):
                    native.native_fast_profile(runtime)
            with patch.object(native,"_json_command",side_effect=[profile.copy(),{"profile":"legacy"}]):
                with self.assertRaisesRegex(ValueError,"FrameRudiments"):
                    native.native_fast_profile(runtime)
        finally:
            sys.path.pop(0)

    def test_default_and_complete_discovery_install_real_selector(self):
        rows = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 7)
        self.assertIn("workflows/beat-timed-transitions-and-effects.md", {r["source"] for r in rows})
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
            self.assertEqual(actual["generation"]["structure"]["family"], "sd-turbo")
            self.assertTrue(actual["generation"]["structure"]["native_full_resolution_tiles"])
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
                path.write_bytes((ROOT / (row.get("previous_sources") or [row["previous_source"]])[-1]).read_bytes())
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
            self.assertFalse(json.loads(good.stdout)["render_preflight"]["ready_for_render_preflight"])
            self.assertIn("legacy normalized",json.loads(good.stdout)["render_preflight"]["reason"])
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

    def test_native_capability_gate_detects_missing_runtime_and_preserves_frozen(self):
        tool=[sys.executable,str(ROOT/"tools/select_fast_ai_zoom.py"),"--fps","60","--push-frames","120",
              "--peak-zoom","131072","--rastermoves-python","missing-rastermoves-interpreter",
              "--framerudiments-python","missing-framerudiments-interpreter"]
        result=json.loads(subprocess.check_output(tool))
        self.assertFalse(result["native_runtime"]["available"])
        self.assertFalse(result["render_preflight"]["ready_for_render_preflight"])
        self.assertIn("unavailable",result["native_runtime"]["reason"])
        self.assertEqual(result["native_commands"]["python_api"]["generation"],
                         "rastermoves.refinement.fast_native_recipe.run_native_tile_batch")
        self.assertNotEqual(subprocess.run(tool+["--require-native"],capture_output=True).returncode,0)
        frozen=json.loads(subprocess.check_output(tool+["--frozen"]))
        self.assertNotIn("native_runtime",frozen)
        self.assertNotIn("native_commands",frozen)

    def test_native_discovery_and_argument_vector_dry_run(self):
        # Mock subprocess only; actual package/API integration is tested
        # separately against the exact source by the independent verifier.
        sys.path.insert(0,str(ROOT/"tools"))
        try:
            import fast_ai_zoom_native as native
            shape={"zoom":128,"full_bounds":[.4921875,.4921875,.015625,.015625],
                   "nominal_bounds":[.49609375,.49609375,.0078125,.0078125],
                   "output_size":[128,128],"nominal_crop":[32,32,96,96]}
            report={"version":"test-only","module":"test-only","module_path":"test-only",
                    "module_sha256":"a"*64,"geometry":shape,"integrated_default":True,"integrated_module_sha256":"b"*64}
            def fake(argv, **kwargs):
                if "-c" in argv:
                    return subprocess.CompletedProcess(argv,0,native.MARKER+json.dumps(report)+"\n","")
                if "--help" in argv:
                    flags="--parent-zoom --parent-bounds --turbo-root --dry-run --resume --max-new-tiles --structure-prompt --detail-prompt --detail-tile --detail-overlap --nominal-size --doublings camera_manifest"
                    return subprocess.CompletedProcess(argv,0,flags,"")
                if "plan" in argv: value={"schema":native.FR_PLAN,"depths":[]}
                elif "prove" in argv: value={"schema":native.FR_COVERAGE,"geometry_only":True,"full_viewport_coverage":True}
                else:
                    self.assertIn("--dry-run",argv)
                    self.assertNotIn("--resume",argv)
                    value={"status":"geometry-only","geometry":shape}
                return subprocess.CompletedProcess(argv,0,json.dumps(value),"")
            with tempfile.TemporaryDirectory() as directory,patch.object(native.subprocess,"run",side_effect=fake) as call:
                root=Path(directory)
                compatible=native.discover("rm-python","fr-python")
                self.assertTrue(compatible["available"])
                self.assertTrue(compatible["geometry_compatible"])
                self.assertFalse(compatible["model_admission_checked"])
                requests=native.commands(compatible)
                self.assertEqual(requests["plan"][:4],["fr-python","-B","-m",native.FR_MODULE])
                self.assertIn("overscan-layer",requests["layer_geometry_only"])
                self.assertIn("--dry-run",requests["layer_geometry_only"])
                p=root/"plan.json"
                p.write_text(json.dumps({"parent_zoom":64,"parent_bounds":shape["full_bounds"],"nominal_size":[64,64],"doublings":1}))
                self.assertEqual(native.native_plan(compatible,p)["schema"],native.FR_PLAN)
                p=root/"layer.json"
                p.write_text(json.dumps({"input":"parent.png","output":"new-workspace","parent_zoom":64,
                    "parent_bounds":shape["full_bounds"],"structure_prompt":"not executed","detail_prompt":"not executed",
                    "turbo_root":"local","cache_dir":"local-cache"}))
                self.assertEqual(native.native_layer_dry_run(compatible,p)["status"],"geometry-only")
                argv=call.call_args.args[0]
                self.assertEqual(argv[:6],["rm-python","-B","-m","rastermoves","--cache-dir","local-cache"])
                self.assertTrue(native.native_camera_proof(compatible,root/"camera.json")["full_viewport_coverage"])
                self.assertIn("--dry-run",requests["layer_geometry_only"])
            incompatible=copy.deepcopy(compatible)
            incompatible["available"]=False
            incompatible["reason"]="geometry mismatch"
            with self.assertRaisesRegex(ValueError,"geometry mismatch"):
                native.require_native(incompatible)
        finally:
            sys.path.pop(0)

    def test_native_turbo_flag_receipt_distinguishes_absence(self):
        sys.path.insert(0,str(ROOT/"tools"))
        try:
            import fast_ai_zoom_native as native
            for present, flag, expected in (
                (True, False, True), (False, None, True), (False, False, True),
                (True, None, False), (True, True, False), (False, True, False),
                (None, False, False), (False, 0, False),
            ):
                with self.subTest(present=present,flag=flag):
                    self.assertIs(native.native_turbo_flag_receipt({"safety_checker_present":present,
                        "safety_flagged":flag}),expected)
            self.assertFalse(native.native_turbo_flag_receipt({"safety_checker_present":False}))
            self.assertFalse(native.native_turbo_flag_receipt({"safety_flagged":False}))
        finally:
            sys.path.pop(0)

    def test_native_receipt_chain_and_endpoint_inclusive_proof(self):
        # Synthetic files and native proof stub exercise the new receipt
        # contract without depending on optional native packages in ordinary CI.
        sys.path.insert(0,str(ROOT/"tools"))
        try:
            import fast_ai_zoom_native as native
            with tempfile.TemporaryDirectory() as d:
                root=Path(d)
                def put(path,value):
                    path.parent.mkdir(parents=True,exist_ok=True)
                    path.write_text(json.dumps(value))
                    return path
                def ref(path):
                    return {"path":path.relative_to(root).as_posix(),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
                def digest(value):
                    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()
                def artifact(path,n,value):
                    def chunk(kind,raw):
                        return struct.pack(">I",len(raw))+kind+raw+struct.pack(">I",zlib.crc32(kind+raw))
                    path.parent.mkdir(parents=True,exist_ok=True)
                    path.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",n,n,8,2,0,0,0))
                        +chunk(b"IDAT",zlib.compress((b"\0"+bytes([value])*(n*3))*n))+chunk(b"IEND",b""))
                    return {"file":path.name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"mode":"RGB","size":[n,n]}
                root_img=root/"root.png"
                parent=artifact(root_img,64,30)
                bounds=[0,0,1,1]
                g={"parent_zoom":1,"zoom":2,"parent_nominal_bounds":bounds,"full_bounds":bounds,
                   "nominal_bounds":[.25,.25,.5,.5],"nominal_size":[64,64],"output_size":[128,128],
                   "nominal_crop":[32,32,96,96]}
                ws=root/"layer"
                model={"synthetic_test_only":True}
                parent_identity={"file_sha256":parent["sha256"]}
                plan={"geometry":g,"parent":parent_identity,"turbo":model,"tiles":[{"index":0,"width":128,"height":128}]}
                put(ws/"plan.json",plan)
                structure={"artifact":artifact(ws/"structure.png",128,31),
                           "report":{"kind":"whole-field-sd15-canny-registered-transport"}}
                put(ws/"structure.receipt.json",structure)
                tile={"plan_sha256":digest(plan),"artifact":artifact(ws/"tiles"/"00000.png",128,32),
                      "report":{"kind":"sd-turbo-img2img-native","model":model,"executed_denoising_steps":1,
                                "timesteps":[499.0],"safety_checker_present":False,"safety_flagged":None}}
                put(ws/"tiles"/"00000.receipt.json",tile)
                final={"schema":native.RM_SCHEMA,"status":"accepted","geometry":g,"parent":parent_identity,
                       "plan_sha256":digest(plan),"structure_receipt_sha256":digest(structure),"completed_tiles":1,
                       "total_tiles":1,"tile_receipts_sha256":[digest(tile)],
                       "full":artifact(ws/"full.png",128,33),"nominal":artifact(ws/"nominal.png",64,34),
                       "detail_qa":{"band_energy_fraction":.99,"region_rms":[1]*16}}
                final_path=put(ws/"final.json",final)
                camera={"fps":60,"push_frames":1,"hold_frames":1,"pull_frames":1,"peak_zoom":2}
                camera_path=put(root/"camera.json",{"parent_zoom":1,"parent_bounds":bounds,"nominal_size":[64,64],
                   "doublings":1,"clock":{"first_frame":0,"apex_frame":1,"hold_end_frame":2,"last_frame":3,"fps":60}})
                coverage={"full_viewport_coverage":True,"geometry_only":True,"coverage_sha256":"synthetic",
                          "frames":[{}, {}, {}, {}]}
                coverage_path=put(root/"coverage.json",coverage)
                native_status={"available":True,"rastermoves":{"module_sha256":"rm"},"framerudiments":{"module_sha256":"fr"}}
                runtime_path=put(root/"runtime.json",{"rastermoves_module_sha256":"rm","framerudiments_module_sha256":"fr"})
                artist_path=put(root/"review.json",{"synthetic_test_only":True})
                proof={"schema":native.NATIVE_PROOF_SCHEMA,"camera":camera,"nominal_size":[64,64],
                       "root":{"zoom":1,"nominal_bounds":bounds,"accepted_crop":ref(root_img)},
                       "children":[{"receipt":ref(final_path)}],"runtime_receipt":ref(runtime_path),
                       "artist_reviewed":True,"artist_review_receipt":ref(artist_path),
                       "coverage":{"camera_manifest":ref(camera_path),"receipt":ref(coverage_path)}}
                proof_path=put(root/"proof.json",proof)
                with patch.object(native,"native_camera_proof",return_value=coverage) as invoke:
                    result=native.validate_native_proof(native_status,proof_path,camera)
                    self.assertTrue(result["ready_for_render_preflight"])
                    self.assertFalse(result["model_admission_checked"])
                    self.assertEqual(result["frame_count"],4)
                    invoke.assert_called_once_with(native_status,camera_path.resolve())
                    bad=copy.deepcopy(coverage);bad["frames"].pop()
                    with patch.object(native,"native_camera_proof",return_value=bad):
                        with self.assertRaisesRegex(ValueError,"stale or incomplete"):
                            native.validate_native_proof(native_status,proof_path,camera)
                    final_path.write_text(final_path.read_text()+" ")
                    with self.assertRaisesRegex(ValueError,"artifact hash differs"):
                        native.validate_native_proof(native_status,proof_path,camera)
        finally:
            sys.path.pop(0)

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
