"""Read-only discovery and invocation of the two native overscan APIs.

No inference, install, downloads or host admission. A version string alone
does not prove that an installed package exposes the new, compatible API.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

FR_MODULE = "framerudiments.raster_overscan_zoom"
RM_MODULE = "rastermoves"
FR_PLAN = "framerudiments.registered-overscan-plan/1"
FR_COVERAGE = "framerudiments.registered-overscan-coverage/1"
RM_SCHEMA = "rastermoves.registered-overscan/v1"
MARKER = "WORKFLOWMOVES_NATIVE_OVERSCAN:"
MAX_JSON = 16*1024*1024
CAMERA_PROFILE = "raised-cosine-2beat-smooth-pan-v2"
GENERATION_PROFILE = "raised-cosine-2beat-native-detail-swept-pan-v2"
LEGACY_GENERATION_PROFILE = "raised-cosine-2beat-native-detail-v1"

FR_PROBE = r"""
import hashlib, json, inspect
from pathlib import Path
import framerudiments
import framerudiments.raster_overscan_zoom as m
from framerudiments.raster_pan_atlas import Rect, AtlasCompositor
from math import sqrt
import cv2
import framerudiments.integrated_full_field as integrated
assert inspect.signature(AtlasCompositor.fast_zoom).parameters["compositor"].default == "integrated"
assert callable(integrated.open_reviewed_integrated_pyramid) and callable(integrated.prepare_integrated_display_workspace)
assert callable(AtlasCompositor.fast_zoom) and callable(AtlasCompositor.overscan_zoom)
assert all(callable(getattr(m, n)) for n in ("plan_overscan_branch", "accepted_nominal_crop",
    "camera_viewport", "sample_exposure", "prepare_camera_exposure", "prove_coverage"))
p = m.plan_overscan_branch(64, Rect(.4921875,.4921875,.5078125,.5078125), (64,64), 1)
assert p.manifest()["schema"] == "framerudiments.registered-overscan-plan/1"
assert m.COVERAGE_SCHEMA == "framerudiments.registered-overscan-coverage/1"
assert m.SHUTTER_DEGREES == 216 and tuple(m.INTERVAL_WEIGHTS) == (.26,.48,.26)
assert p.weights(m.camera_viewport((.5,.5),64),64) == ((0,1.),)
path = Path(m.__file__).resolve()
print("WORKFLOWMOVES_NATIVE_OVERSCAN:"+json.dumps({"version":framerudiments.__version__,
    "module":m.__name__, "module_path":str(path), "module_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
    "geometry":p.depths[1].manifest(),"integrated_default":True,
    "integrated_module_sha256":hashlib.sha256(Path(integrated.__file__).read_bytes()).hexdigest()}))
"""
RM_PROBE = r"""
import hashlib,json
from pathlib import Path
import rastermoves
from rastermoves.refinement import OverscanGeometry, OverscanOptions, run_overscan_layer
import rastermoves.refinement.overscan as m
assert callable(run_overscan_layer)
assert m.SCHEMA == "rastermoves.registered-overscan/v1"
p = OverscanGeometry(64,(.4921875,.4921875,.015625,.015625),(64,64))
OverscanOptions("synthetic discovery only","synthetic discovery only").validate(p)
path=Path(m.__file__).resolve()
print("WORKFLOWMOVES_NATIVE_OVERSCAN:"+json.dumps({"version":rastermoves.__version__,
    "module":m.__name__, "module_path":str(path), "module_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
    "geometry":p.to_dict()}))
"""


def native_turbo_flag_receipt(report):
    """Native flag status is not an independent screening receipt."""
    if "safety_flagged" not in report:
        return False
    present, flag = report.get("safety_checker_present"), report["safety_flagged"]
    # Legacy absent-checker reports recorded False to mean no returned flag.
    # Preserve that meaning without describing it as a checker pass.
    return ((present is True and flag is False)
            or (present is False and (flag is None or flag is False)))


def _run(argv, *, timeout=30):
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise ValueError(f"Native command not available ({type(error).__name__}): {argv[0]}") from None
    if result.returncode:
        raise ValueError(f"Native command failed ({result.returncode}): {argv[3] if len(argv)>3 else argv[0]}")
    if len(result.stdout.encode()) > MAX_JSON:
        raise ValueError("Native command output exceeds 16 MiB.")
    return result.stdout


def _probe(python, script, commands):
    try:
        out = _run([python, "-B", "-c", script])
        rows = [line[len(MARKER):] for line in out.splitlines() if line.startswith(MARKER)]
        if len(rows) != 1:
            raise ValueError("Native feature probe did not return an exact report.")
        report = json.loads(rows[0])
        if not all(report.get(k) for k in ("version","module","module_path","module_sha256","geometry")):
            raise ValueError("Native feature probe did not identify the actual module.")
        for argv, options in commands:
            help_text = _run([python, "-B", "-m", *argv, "--help"])
            if not all(x in help_text for x in options):
                raise ValueError("Native command help is missing required options.")
        return {"available": True, **report, "python": python}
    except (ValueError, TypeError, KeyError) as err:
        return {"available": False, "python": python, "reason": str(err),
                "required": "compatible native overscan source or released runtime; not installed by WorkflowMoves"}


def discover(rastermoves_python=None, framerudiments_python=None):
    rp = rastermoves_python or sys.executable
    fp = framerudiments_python or sys.executable
    rm = _probe(rp, RM_PROBE, [([RM_MODULE,"overscan-layer"],
            ("--parent-zoom","--parent-bounds","--turbo-root","--dry-run","--resume","--max-new-tiles",
             "--structure-prompt","--detail-prompt","--detail-tile","--detail-overlap"))])
    fr = _probe(fp, FR_PROBE, [([FR_MODULE,"plan"],("--parent-bounds","--nominal-size","--doublings")),
                              ([FR_MODULE,"prove"],("camera_manifest",))])
    compatible = False
    if rm["available"] and fr["available"] and fr.get("integrated_default") is True and fr.get("integrated_module_sha256"):
        compatible = all(rm["geometry"].get(k) == fr["geometry"].get(k) for k in
                         ("zoom","full_bounds","nominal_bounds","output_size","nominal_crop"))
    return {"available": compatible, "rastermoves": rm, "framerudiments": fr,
            "geometry_compatible": compatible, "model_admission_checked": False,
            "reason": None if compatible else
            "Actual compatible native overscan and integrated-default API/CLI unavailable; stop before generation or render. Preserve frozen jobs. No automatic install or legacy fallback."}


def require_native(native):
    if not native["available"]:
        raise ValueError(native["reason"])


def commands(native):
    """Argument-vector templates, not executable shell strings or permissions."""
    rp,fp=native["rastermoves"]["python"],native["framerudiments"]["python"]
    layer=[rp,"-B","-m",RM_MODULE,"overscan-layer","<accepted-parent.png>","-o","<new-checkpoint-dir>",
           "--parent-zoom","<parent-zoom>","--parent-bounds","<x>","<y>","<width>","<height>",
           "--structure-prompt","<shot-structure-prompt>","--detail-prompt","<shot-detail-prompt>",
           "--turbo-root","<exact-local-SD-Turbo-snapshot>","--device","cuda",
           "--detail-tile","800","--detail-overlap","192","--turbo-offload","model"]
    return {
        "argv_templates_not_authority": True,
        "available": native["available"],
        "plan": [fp,"-B","-m",FR_MODULE,"plan","--parent-zoom","<integer-zoom>","--parent-bounds",
                 "<x>","<y>","<width>","<height>","--nominal-size","<width>","<height>","--doublings","<count>"],
        "layer_geometry_only": layer+["--dry-run"],
        "generate_layer_after_actual_resource_and_model_admission": layer,
        "resume_only_exact_verified_workspace": layer+["--resume"],
        "prove_camera": [fp,"-B","-m",FR_MODULE,"prove","<actual-fractional-camera.json>"],
        "python_api": {
            "generation": "rastermoves.refinement.run_overscan_layer",
            "geometry": "framerudiments.raster_overscan_zoom.plan_overscan_branch",
            "compositor": "framerudiments.raster_pan_atlas.AtlasCompositor.fast_zoom",
            "verified_integrated_chain": "framerudiments.integrated_full_field.open_reviewed_integrated_pyramid",
            "explicit_strict_override": "AtlasCompositor.fast_zoom(..., compositor=\"strict\")",
            "prepare": "OverscanCompositor.prepare_camera",
            "render": "OverscanCompositor.render_prepared",
        },
    }


def read_json(path):
    with Path(path).open("rb") as stream:
        raw=stream.read(MAX_JSON+1)
    if len(raw)>MAX_JSON:
        raise ValueError("Overscan manifest exceeds 16 MiB.")
    def unique(rows):
        result={}
        for key,value in rows:
            if key in result:
                raise ValueError("Duplicate native manifest key.")
            result[key]=value
        return result
    def nonfinite(_):
        raise ValueError("Nonfinite native manifest number.")
    return json.loads(raw,object_pairs_hook=unique,parse_constant=nonfinite)


def _json_command(argv, schema=None, *, timeout=60):
    value=json.loads(_run(argv,timeout=timeout))
    if not isinstance(value,dict) or schema and value.get("schema")!=schema:
        raise ValueError("Unexpected native JSON contract.")
    return value


def native_plan(native, request_path):
    require_native(native)
    r=read_json(request_path)
    if set(r)!={"parent_zoom","parent_bounds","nominal_size","doublings"}:
        raise ValueError("Native plan request has unexpected fields.")
    return _json_command([native["framerudiments"]["python"],"-B","-m",FR_MODULE,"plan",
                         "--parent-zoom",str(r["parent_zoom"]),"--parent-bounds",*map(str,r["parent_bounds"]),
                         "--nominal-size",*map(str,r["nominal_size"]),"--doublings",str(r["doublings"])],FR_PLAN)


def native_layer_dry_run(native, request_path):
    require_native(native)
    r=read_json(request_path)
    keys={"input","output","parent_zoom","parent_bounds","structure_prompt","detail_prompt","turbo_root"}
    optional={"device","seed","detail_tile","detail_overlap","structure_edge","flow_edge","turbo_offload","cache_dir"}
    if not keys<=set(r) or set(r)-keys-optional:
        raise ValueError("Native layer dry-run request has unexpected fields.")
    argv=[native["rastermoves"]["python"],"-B","-m",RM_MODULE]
    if "cache_dir" in r:
        argv+=["--cache-dir",str(r["cache_dir"])]
    argv+=["overscan-layer",str(r["input"]),"-o",str(r["output"]),"--parent-zoom",str(r["parent_zoom"]),
           "--parent-bounds",*map(str,r["parent_bounds"]),"--structure-prompt",str(r["structure_prompt"]),
           "--detail-prompt",str(r["detail_prompt"]),"--turbo-root",str(r["turbo_root"])]
    for key in sorted(optional-{"cache_dir"}):
        if key in r:
            argv += ["--"+key.replace("_","-"),str(r[key])]
    value=_json_command(argv+["--dry-run"])
    if value.get("status")!="geometry-only" or not isinstance(value.get("geometry"),dict):
        raise ValueError("RasterMoves dry-run was not geometry-only.")
    return value


def native_camera_proof(native, path):
    require_native(native)
    result=_json_command([native["framerudiments"]["python"],"-B","-m",FR_MODULE,"prove",str(path)],
                         FR_COVERAGE)
    if result.get("geometry_only") is not True or result.get("full_viewport_coverage") is not True:
        raise ValueError("Native camera proof did not establish geometry coverage.")
    return result

NATIVE_PROOF_SCHEMA = "workflowmoves.fast-ai-zoom-native-proof.v1"


def validate_native_proof(native, proof_path, camera):
    """Bind actual native RasterMoves artifacts and rerun native camera proof.

    This is evidence/geometry validation; neither real model admission nor
    independent perceptual judgement is conferred by an accepted manifest.
    """
    from fast_ai_zoom_preflight import checked_digest, require, rect, fraction, positive_integer
    import hashlib

    require_native(native)
    file=Path(proof_path).resolve()
    root=file.parent
    proof=read_json(file)
    require(proof.get("schema")==NATIVE_PROOF_SCHEMA and proof.get("camera")==camera,
            "native proof scope or authored camera differs")
    def checked_path(base, descriptor, label, dims=None):
        checked_digest(base,descriptor,label,dims)
        return (base/descriptor["path"]).resolve()
    def digest(obj):
        return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
    def artifact(base, data, label, dims=None):
        path=checked_path(base,{"path":data["file"],"sha256":data["sha256"]},label,dims)
        require(data.get("mode")=="RGB" and (dims is None or data.get("size")==dims),
                "native RGB artifact metadata differs")
        return path
    def workspace_json(base, name):
        p=base/name
        require(not p.is_symlink() and p.resolve().is_relative_to(base) and p.is_file(),
                "missing or unsafe native workspace receipt")
        return read_json(p)
    runtime=read_json(checked_path(root,proof["runtime_receipt"],"actual selected runtime receipt"))
    for name in ("rastermoves","framerudiments"):
        require(runtime.get(name+"_module_sha256")==native[name]["module_sha256"],
                "native runtime identity differs from actual installed feature probe")
    require(proof.get("artist_reviewed") is True,"actual independent artist review required")
    checked_path(root,proof["artist_review_receipt"],"actual artist review")
    r=proof["root"]
    size=proof["nominal_size"]
    require(type(size) is list and len(size)==2 and all(positive_integer(n) and n%2==0 for n in size),
            "invalid nominal pixel dimensions")
    z=r["zoom"]
    root_bounds=rect(r["nominal_bounds"])
    previous_bounds=root_bounds
    checked_path(root,r["accepted_crop"],"root accepted crop",size)
    previous_hash=r["accepted_crop"]["sha256"]
    children=proof["children"]
    require(type(children) is list and len(children)>0,"no accepted native layers")
    used_crops={previous_hash}
    used_full=set()
    for i, child in enumerate(children,1):
        final_file=checked_path(root,child["receipt"],"immutable accepted RasterMoves final receipt")
        ws=final_file.parent
        final=read_json(final_file)
        require(final.get("schema")==RM_SCHEMA and final.get("status")=="accepted",
                "native RasterMoves layer has not been accepted")
        x,y,w,h=previous_bounds
        nominal=[x+w/4,y+h/4,w/2,h/2]
        geo={"parent_zoom":z,"zoom":z*2,"parent_nominal_bounds":previous_bounds,
             "full_bounds":previous_bounds,"nominal_bounds":nominal,"nominal_size":size,
             "output_size":[2*size[0],2*size[1]],
             "nominal_crop":[size[0]//2,size[1]//2,3*size[0]//2,3*size[1]//2]}
        require(final.get("geometry")==geo and final["parent"]["file_sha256"]==previous_hash,
                "native actual overscan geometry or crop lineage differs")
        plan=workspace_json(ws,"plan.json")
        require(digest(plan)==final["plan_sha256"] and plan["geometry"]==geo
                and plan["parent"]==final["parent"],"native frozen plan differs")
        structure=workspace_json(ws,"structure.receipt.json")
        require(digest(structure)==final["structure_receipt_sha256"]
                and structure["report"]["kind"]=="whole-field-sd15-canny-registered-transport",
                "native whole-field structure receipt differs")
        artifact(ws,structure["artifact"],"native structure output",geo["output_size"])
        require(positive_integer(final.get("total_tiles")) and final.get("completed_tiles")==final["total_tiles"]
                and final["total_tiles"]==len(plan["tiles"])==len(final["tile_receipts_sha256"]),
                "native tiles incomplete")
        for tile,pin in zip(plan["tiles"],final["tile_receipts_sha256"]):
            require((ws/"tiles").resolve().is_relative_to(ws),"unsafe native tile directory")
            receipt=workspace_json(ws/"tiles",f"{tile['index']:05d}.receipt.json")
            report=receipt["report"]
            require(digest(receipt)==pin and receipt["plan_sha256"]==final["plan_sha256"]
                    and report["kind"]=="sd-turbo-img2img-native" and report["model"]==plan["turbo"]
                    and report["executed_denoising_steps"]==1 and report["timesteps"]==[499.0]
                    and native_turbo_flag_receipt(report), "native SD Turbo tile receipt mismatch")
            artifact(ws/"tiles",receipt["artifact"],"native tile output",[tile["width"],tile["height"]])
        qa=final["detail_qa"]
        require(fraction(qa.get("band_energy_fraction")) and qa["band_energy_fraction"]>=.90
                and len(qa["region_rms"])==16 and sum(x>=.5 for x in qa["region_rms"])>=12,
                "native detail QA gate differs")
        artifact(ws,final["full"],"accepted full native layer",geo["output_size"])
        artifact(ws,final["nominal"],"accepted native nominal crop",size)
        previous_hash=final["nominal"]["sha256"]
        require(previous_hash not in used_crops and final["full"]["sha256"] not in used_full,
                "native accepted depth repeated")
        used_crops.add(previous_hash)
        used_full.add(final["full"]["sha256"])
        z,previous_bounds=geo["zoom"],nominal
    require(z>=camera["peak_zoom"],"accepted native layers do not reach authored peak")
    coverage=proof["coverage"]
    camera_file=checked_path(root,coverage["camera_manifest"],"actual fractional native camera manifest")
    camera_data=read_json(camera_file)
    require(camera_data["parent_zoom"]==r["zoom"] and camera_data["parent_bounds"]==root_bounds
            and camera_data["nominal_size"]==size and camera_data["doublings"]==len(children),
            "native camera geometry differs from actual accepted depth chain")
    clock=camera_data["clock"]
    first=clock["first_frame"]
    apex=first+camera["push_frames"]
    hold_end=apex+camera["hold_frames"]
    last=hold_end+(camera["pull_frames"] or 0)
    require(type(first) is int and clock["fps"]==camera["fps"] and clock["apex_frame"]==apex
            and clock.get("hold_end_frame",apex)==hold_end and clock["last_frame"]==last,
            "native endpoint-inclusive clock differs from authored camera")
    result=native_camera_proof(native,camera_file)
    recorded=read_json(checked_path(root,coverage["receipt"],"actual native coverage proof"))
    require(result==recorded and len(result["frames"])==last-first+1,
            "actual native coverage proof is stale or incomplete")
    return {"schema":NATIVE_PROOF_SCHEMA,"ready_for_render_preflight":True,
            "actual_native_artifact_hashes_checked":True,"full_viewport_coverage_checked":True,
            "native_camera_proof_sha256":result["coverage_sha256"],
            "frame_count":last-first+1,"generated_levels":len(children),
            "native_receipts_and_artist_review_supplied":True,"model_admission_checked":False,
            "render_completed":False}



def native_target_plan(native, request_path):
    """Actual native read-only target proposal; no generation or source edits."""
    require_native(native)
    r = read_json(request_path)
    required = {"input","input_sha256","nominal_size"}
    if not required <= set(r) or set(r)-required-{"authored_crop","target_locked"}:
        raise ValueError("Native target request has unexpected fields.")
    if type(r.get("target_locked",False)) is not bool:
        raise ValueError("target_locked must be boolean")
    script = """
import hashlib,json,sys
from pathlib import Path
from PIL import Image
from framerudiments.detail_following_zoom import choose_detail_target
r=json.loads(sys.argv[1])
p=Path(r['input'])
with p.open('rb') as f:
    actual=hashlib.file_digest(f,'sha256').hexdigest()
    if actual != r['input_sha256']:
        raise ValueError('Exact accepted field hash mismatch')
    f.seek(0)
    with Image.open(f) as im:
        d=choose_detail_target(im,tuple(r['nominal_size']),authored_crop=r.get('authored_crop'),
                               target_locked=r.get('target_locked',False))
print(json.dumps({'schema':'workflowmoves.fast-target-proposal/1','source_file_sha256':actual,
                  'decision':d.manifest(),'anchor':d.anchor,'actual_review_required':True,
                  'generation_authorized':False}))
"""
    return _json_command([native["framerudiments"]["python"],"-B","-c",script,json.dumps(r)],
                         "workflowmoves.fast-target-proposal/1")


def native_beat_clock(python, fps, bpm):
    """Read actual named analytic native beat clock, never hand-round it."""
    script = """
import json,sys
from framerudiments.raster_overscan_zoom import fast_zoom_clock
from framerudiments.musical_timing import MusicalTiming
from framerudiments.timeline import BeatClock
fps,bpm=map(float,sys.argv[1:])
clock=fast_zoom_clock(fps=fps,timing=MusicalTiming(BeatClock(bpm=bpm),fps))
if clock.get('recipe_profile')!='raised-cosine-2beat-smooth-pan-v2':
    raise ValueError('Required named fast recipe unavailable')
print(json.dumps(clock))
"""
    value=_json_command([python or sys.executable,"-B","-c",script,str(fps),str(bpm)])
    if value.get("recipe_profile")!=CAMERA_PROFILE or value["hold_end_frame"]!=value["apex_frame"]:
        raise ValueError("Named eased two-beat clock unavailable")
    return value


def native_fast_profile(native):
    require_native(native)
    script = """
import json
from rastermoves.refinement.fast_native_recipe import fast_native_depth_recipe, PROFILE, SweptNativeFieldGeometry
from rastermoves.refinement.disk_backed_field import ASSEMBLY_PROFILE
print(json.dumps({'profile':PROFILE, 'swept_geometry': callable(SweptNativeFieldGeometry),
                  'assembly_profile':ASSEMBLY_PROFILE,
                  'first_seven_depths':[fast_native_depth_recipe(i) for i in range(1,8)]}))
"""
    result=_json_command([native["rastermoves"]["python"],"-B","-c",script])
    if result.get("profile")!=GENERATION_PROFILE or result.get("swept_geometry") is not True:
        raise ValueError("Actual native fast generation recipe unavailable")
    expected="global-order-float32-quantized-stripes-v1"
    if result.get("assembly_profile")!=expected:
        raise ValueError("Actual RasterMoves bounded source assembly unavailable; no fallback")
    assembly_script = """
import json
from framerudiments.native_field_assembly import ASSEMBLY_PROFILE, assemble_native_zoom_stage
from rastermoves.refinement.disk_backed_field import ASSEMBLY_PROFILE as rm_profile
from framerudiments.smooth_fast_pan import PROFILE, SmoothFastPanCamera, swept_pan_requirements
from framerudiments.detail_following_zoom import expanded_swept_plan
print(json.dumps({'profile':ASSEMBLY_PROFILE,'provider':rm_profile,'callable':callable(assemble_native_zoom_stage),
                  'camera_profile': PROFILE,'swept_api':all(map(callable,(SmoothFastPanCamera,swept_pan_requirements,expanded_swept_plan)))}))
"""
    assembly=_json_command([native["framerudiments"]["python"],"-B","-c",assembly_script])
    if assembly!={"profile":expected,"provider":expected,"callable":True,"camera_profile":CAMERA_PROFILE,"swept_api":True}:
        raise ValueError("Actual FrameRudiments bounded assembly entrypoint/provider unavailable")
    result["frame_owned_assembly"]=assembly
    return result


def native_fast_generation_plan(native,request_path):
    require_native(native)
    r=read_json(request_path)
    required={"parent_input","parent_zoom","parent_bounds","nominal_size","depth","structure_prompt","detail_prompt",
              "parent_sha256","model_identity","structure_seed","detail_seed","max_disk_bytes","max_working_bytes"}
    if not required<=set(r) or set(r)-required-{"anchor","guide","overrides","override_reason","profile","sweep_receipt","parent_source_bounds","parent_source_size"}:
        raise ValueError("Unexpected named native generation plan fields")
    if (r.get("overrides") or r.get("profile") == LEGACY_GENERATION_PROFILE) and (not isinstance(r.get("override_reason"),str) or not r["override_reason"].strip()):
        raise ValueError("Intentional generation default overrides require a recorded project reason")
    script = """
from pathlib import Path
import hashlib,json,sys
from PIL import Image
from rastermoves.refinement.overscan import OverscanGeometry,AdaptiveOverscanGeometry
from rastermoves.refinement.fast_native_recipe import plan_native_fast_field, SweptNativeFieldGeometry
r=json.loads(sys.argv[1])
p=Path(r.pop('parent_input'))
with p.open('rb') as f:
    if hashlib.file_digest(f,'sha256').hexdigest()!=r['parent_sha256']:
        raise ValueError('Accepted native parent hash differs')
    f.seek(0)
    with Image.open(f) as im:
        if im.mode!='RGB' or list(im.size)!=r.get('parent_source_size',r['nominal_size']):
            raise ValueError('Accepted actual native parent RGB size differs')
z,b,s=r.pop('parent_zoom'),tuple(r.pop('parent_bounds')),tuple(r.pop('nominal_size'))
anchor=r.pop('anchor',None)
geo=OverscanGeometry(z,b,s) if anchor is None else AdaptiveOverscanGeometry(z,b,s,z*2,tuple(anchor))
receipt_path=r.pop('sweep_receipt',None)
parent_source_bounds=r.pop('parent_source_bounds',None); parent_source_size=r.pop('parent_source_size',None)
if receipt_path:
    with Path(receipt_path).open('rb') as f:
        data=f.read(16*1024*1024+1)
    if len(data)>16*1024*1024: raise ValueError('Oversized sweep receipt')
    receipt=json.loads(data)
    field=receipt['fields'][r['depth']]
    extensions=tuple(field['extension_pixels_ltrb'])
    if any(extensions) or parent_source_bounds is not None:
        if parent_source_bounds is None or parent_source_size is None:
            raise ValueError('Exact registered source full bounds/size required for swept field')
        geo=SweptNativeFieldGeometry(geo,extensions,tuple(parent_source_bounds),tuple(parent_source_size),
                                     tuple(field['required_full_bounds']))
    r['sweep_receipt']=receipt
elif parent_source_bounds is not None or parent_source_size is not None:
    raise ValueError('Actual expanded parent source requires sweep receipt')
reason=r.pop('override_reason',None)
plan=plan_native_fast_field(geo,**r)
if reason:plan['project_override_reason']=reason
print(json.dumps(plan))
"""
    return _json_command([native["rastermoves"]["python"],"-B","-c",script,json.dumps(r)],
                         "rastermoves.fast-native-full-field/1")


def native_bounded_display_budget(native,request_path):
    require_native(native)
    r=read_json(request_path)
    required={"fields","max_display_bytes","max_working_bytes"}
    if not required<=set(r) or set(r)-required-{"stripe","sweep_receipt_sha256"}:
        raise ValueError("Unexpected bounded display request fields")
    script = """
import json,sys
from framerudiments.raster_overscan_zoom import OverscanDepth,_from_xywh
from framerudiments.detail_following_zoom import PannedOverscanPlan,SweptPannedOverscanPlan
from framerudiments.bounded_integrated import bounded_display_budget
r=json.loads(sys.argv[1]);fields=r['fields']
ds=tuple(OverscanDepth(x['ordinal'],x['zoom'],_from_xywh(x['nominal_bounds']),
    _from_xywh(x['full_bounds']),tuple(x['output_size']),tuple(x['nominal_crop'])) for x in fields)
p=SweptPannedOverscanPlan(ds,(),r['sweep_receipt_sha256']) if 'sweep_receipt_sha256' in r else PannedOverscanPlan(ds,())
budget=bounded_display_budget(p,stripe=r.get('stripe',32))
if budget['required_disk_bytes']>r['max_display_bytes'] or budget['required_working_bytes']>r['max_working_bytes']:
    raise ValueError('Explicit bounded display budget insufficient')
print(json.dumps({'schema':'workflowmoves.bounded-display-budget/1','geometry_only':True,
   'budget':budget,'actual_native_and_visual_proof_required':True}))
"""
    return _json_command([native["framerudiments"]["python"],"-B","-c",script,json.dumps(r)],
                         "workflowmoves.bounded-display-budget/1")

def native_smooth_pan_preflight(native, request_path):
    """Plan exact swept camera coverage before native generation, not acceptance."""
    require_native(native)
    r=read_json(request_path)
    if not {"fields","clock","aspect"}<=set(r) or set(r)-{"fields","clock","aspect","peak_zoom","segments","reuse_existing","handoff_zoom"}:
        raise ValueError("Unexpected smooth pan request fields")
    if "reuse_existing" in r and type(r["reuse_existing"]) is not bool:
        raise ValueError("Explicit reuse_existing must be boolean")
    script = """
import json,sys
from framerudiments.raster_overscan_zoom import OverscanDepth,_from_xywh
from framerudiments.detail_following_zoom import PannedOverscanPlan,expanded_swept_plan
from framerudiments.integrated_full_field import IntegratedFieldPlan
from framerudiments.smooth_fast_pan import (PROFILE,SmoothFastPanCamera,swept_pan_requirements,select_reused_smooth_pan)
r=json.loads(sys.argv[1])
if r['clock'].get('recipe_profile')!=PROFILE: raise ValueError('Exact new camera recipe required')
ds=tuple(OverscanDepth(x['ordinal'],x['zoom'],_from_xywh(x['nominal_bounds']),_from_xywh(x['full_bounds']),
                        tuple(x['output_size']),tuple(x['nominal_crop'])) for x in r['fields'])
p=PannedOverscanPlan(ds,());ip=IntegratedFieldPlan(p,r.get('handoff_zoom',1.25))
opts=dict(aspect=r['aspect'],peak_zoom=r.get('peak_zoom'),segments=r.get('segments'))
if r.get('reuse_existing',False):
    camera,result=select_reused_smooth_pan(ip,r['clock'],**opts)
else:
    camera=SmoothFastPanCamera(p,r['clock'],**opts)
    result={'selected':swept_pan_requirements(ip,camera),'requires_visual_review':True}
receipt=result['selected']
if receipt['existing_geometry_covers']:
    result['planned_fields']=p.manifest()
elif not any(receipt['fields'][0]['extension_pixels_ltrb']):
    result['planned_fields']=expanded_swept_plan(ip,receipt).manifest()
else:
    result['requires_real_wider_root']=True
result.update(schema='workflowmoves.smooth-fast-pan-preflight/1',geometry_only=True,render_ready=False)
print(json.dumps(result))
"""
    return _json_command([native["framerudiments"]["python"],"-B","-c",script,json.dumps(r)],
                         "workflowmoves.smooth-fast-pan-preflight/1")
