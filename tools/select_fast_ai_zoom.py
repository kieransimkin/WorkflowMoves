"""Read-only discovery/preflight for rapid FrameRudiments AI zooms."""
from __future__ import annotations
import argparse
import json
import math

from fast_ai_zoom_preflight import REFERENCE, validate_proof
from fast_ai_zoom_native import (NATIVE_PROOF_SCHEMA, commands, discover, native_camera_proof,
    native_layer_dry_run, native_plan, native_target_plan, native_beat_clock, native_fast_profile, native_fast_generation_plan, native_bounded_display_budget, read_json, require_native, validate_native_proof, native_smooth_pan_preflight, CAMERA_PROFILE, GENERATION_PROFILE, LEGACY_GENERATION_PROFILE)

def select(*, fps: float, push_frames: int, pull_frames: int | None,
           hold_frames: int, wide_zoom: float, peak_zoom: float,
           intent: str = "auto", frozen: bool = False, proof: str | None = None,
           fallback_reason: str | None = None, rastermoves_python: str | None = None,
           framerudiments_python: str | None = None, require_native_runtime: bool = False,
           native_plan_request: str | None = None, native_layer_request: str | None = None,
           native_camera: str | None = None, target_request: str | None = None, bpm: float | None = None,
           native_fast_generation_request: str | None = None, generation_profile: str | None = None,
           native_display_request: str | None = None, native_smooth_pan_request: str | None = None) -> dict:
    if generation_profile == LEGACY_GENERATION_PROFILE and not fallback_reason:
        frozen = True
    if not math.isfinite(fps) or fps <= 0:
        raise ValueError("fps must be finite and positive")
    recipe_clock = None
    if bpm is not None and (not math.isfinite(bpm) or bpm <= 0):
        raise ValueError("BPM must be positive and finite")
    if push_frames is None:
        if frozen or fallback_reason or bpm is None or pull_frames is not None or hold_frames is not None:
            raise ValueError("New default needs justified BPM and no overriding frames; supply an authored frame clock otherwise")
        recipe_clock = native_beat_clock(framerudiments_python, fps, bpm)
        push_frames = recipe_clock["apex_frame"] - recipe_clock["first_frame"]
        hold_frames = recipe_clock["hold_end_frame"] - recipe_clock["apex_frame"]
        pull_frames = recipe_clock["last_frame"] - recipe_clock["hold_end_frame"]
    elif hold_frames is None:
        hold_frames = 0
    if type(push_frames) is not int or push_frames <= 0:
        raise ValueError("push frames must be a positive integer")
    if pull_frames is not None and (type(pull_frames) is not int or pull_frames <= 0):
        raise ValueError("pull frames must be a positive integer")
    if type(hold_frames) is not int or hold_frames < 0:
        raise ValueError("hold frames must be a nonnegative integer")
    if not all(map(math.isfinite, (wide_zoom, peak_zoom))) or not 1 <= wide_zoom < peak_zoom:
        raise ValueError("require finite zooms 1 <= wide < peak")
    if intent not in ("auto", "fast"):
        raise ValueError("intent must be auto or fast")
    legs = [push_frames / fps] + ([] if pull_frames is None else [pull_frames / fps])
    stops = math.log2(peak_zoom) - math.log2(wide_zoom)
    rate = stops / min(legs)
    reasons = ["named_beat_recipe_default"] if recipe_clock else []
    if intent == "fast":
        reasons.append("explicit_fast_intent")
    if min(legs) <= 2:
        reasons.append("leg_at_most_two_seconds")
    if rate >= 7:
        reasons.append("at_least_seven_octaves_per_second")
    profile = "preserve_frozen" if frozen else "fast_ai_zoom" if reasons else "integrated_standard"
    result = {
        "schema": "workflowmoves.fast-ai-zoom-selection.v1",
        "profile": profile, "reason": ["frozen"] if frozen else reasons,
        "camera": {"fps": fps, "push_frames": push_frames, "pull_frames": pull_frames,
                   "hold_frames": hold_frames, "wide_zoom": wide_zoom, "peak_zoom": peak_zoom,
                   "octaves": stops, "max_average_octaves_per_second": rate},
        "changes_camera_or_generation": False,
        "workflow": "Workflows/framerudiments-fast-ai-zoom.md",
    }
    if generation_profile == LEGACY_GENERATION_PROFILE and frozen:
        result["explicit_preserved_generation_profile"] = generation_profile
    if recipe_clock:
        result["camera_recipe"] = recipe_clock
    if profile == "fast_ai_zoom":
        if fallback_reason and proof:
            raise ValueError("explicit fallback must be reviewed separately from overscan proof")
        if fallback_reason is not None and not fallback_reason.strip():
            raise ValueError("explicit artist fallback requires a reason")
        if generation_profile not in (None,"legacy-canny",GENERATION_PROFILE,LEGACY_GENERATION_PROFILE):
            raise ValueError("Unknown generation profile")
        legacy = generation_profile=="legacy-canny" or native_layer_request is not None or proof is not None
        if generation_profile==GENERATION_PROFILE and legacy:
            raise ValueError("Legacy native layer/proof cannot qualify the named full native generation route")
        if native_fast_generation_request and legacy:
            raise ValueError("Named native tiled plan is distinct from explicit legacy route")
        result["generation"] = (REFERENCE if legacy else {
            "recipe":GENERATION_PROFILE,"overscan_linear":2,
            "supersample":2,"structure":{"family":"sd-turbo","native_full_resolution_tiles":True},
            "detail":{"family":"sd-turbo","native_full_resolution_tiles":True,"controlnet_applied":False},
            "actual_native_full_field_plan_required":True,"camera_first_swept_field_required":True,"requires_actual_review":True,
            "assembly_profile":"global-order-float32-quantized-stripes-v1","assembly_guard_required":True
        }) if not fallback_reason else {
            "recipe": "explicit_artist_legacy_registered_override",
            "reason": fallback_reason, "requires_separate_actual_proof": True,
        }
        if not legacy and not fallback_reason:
            result["recipe_starting_point"] = {
                "required_for_new_fast_zoom": True,
                "camera_profile": CAMERA_PROFILE,
                "generation_profile": GENERATION_PROFILE,
                "camera_guide": "https://github.com/kieransimkin/FrameRudiments/blob/main/docs/eased-fast-zoom-replay.md",
                "generation_guide": "https://github.com/kieransimkin/RasterMoves/blob/main/docs/fast-native-full-field-recipe.md",
                "override_policy": "Resolve complete paired defaults first; record intentional project deviations and reason; preserve explicit legacy/frozen jobs",
                "pan_policy": {"preferred":"independent-time-quintic-v1","default_window_seconds":37/60,
                               "reuse_candidates":["verified-wide-time-quintic-reuse-v1","verified-bounded-depth-hermite-reuse-v1"],
                               "dense_samples_per_frame":100,"require_real_swept_fields":True,"never_silent_legacy":True},
            }
        native_requests = (native_plan_request, native_layer_request, native_camera, target_request,native_fast_generation_request,native_display_request,native_smooth_pan_request)
        if fallback_reason and (require_native_runtime or any(native_requests)):
            raise ValueError("explicit artist override is separate from native overscan execution")
        if not fallback_reason:
            native = discover(rastermoves_python, framerudiments_python)
            result["native_runtime"] = native
            result["native_commands"] = commands(native)
            if not legacy:
                cmd=result["native_commands"]
                for key in ("layer_geometry_only","generate_layer_after_actual_resource_and_model_admission","resume_only_exact_verified_workspace"):
                    if key in cmd:cmd.setdefault("explicit_legacy_layer_commands",{})[key]=cmd.pop(key)
                if "python_api" in cmd:
                    cmd["python_api"]["generation"]="rastermoves.refinement.fast_native_recipe.run_native_tile_batch"
                    cmd["python_api"]["native_fast_plan"]="rastermoves.refinement.fast_native_recipe.plan_native_fast_field"
                    cmd["python_api"]["native_fast_assembly"]="framerudiments.native_field_assembly.assemble_native_zoom_stage"
                    cmd["python_api"]["native_fast_create_backend"]="rastermoves.refinement.fast_native_recipe.create_native_fast_backend"
            if require_native_runtime or any(native_requests):
                require_native(native)
            if not legacy and native.get("rastermoves"):
                try:
                    result["generation"]["native_profile"] = native_fast_profile(native)
                    result["generation"]["native_profile_available"] = True
                except ValueError:
                    result["generation"]["native_profile_available"] = False
                    if require_native_runtime or native_fast_generation_request:
                        raise
            if native_fast_generation_request:
                result["native_fast_generation_plan"] = native_fast_generation_plan(native,native_fast_generation_request)
            if native_display_request:
                result["native_display_budget"] = native_bounded_display_budget(native,native_display_request)
            if native_plan_request:
                result["native_plan"] = native_plan(native,native_plan_request)
            if native_layer_request:
                result["native_layer_dry_run"] = native_layer_dry_run(native,native_layer_request)
            if native_smooth_pan_request:
                result["smooth_pan_preflight"] = native_smooth_pan_preflight(native,native_smooth_pan_request)
            if native_camera:
                result["native_camera_geometry"] = native_camera_proof(native,native_camera)
            result["target_policy"] = {"mode":"detail_following_unless_locked","requires_actual_review":True}
            if target_request:
                result["target_proposal"] = native_target_plan(native,target_request)
        if proof:
            if read_json(proof).get("schema") == NATIVE_PROOF_SCHEMA:
                result["render_preflight"] = validate_native_proof(native,proof,result["camera"])
            else:
                result["render_preflight"] = validate_proof(proof,result["camera"])
                result["render_preflight"].update(ready_for_render_preflight=False,
                    reason="legacy normalized v1 artifact reviewed; new native path requires actual native receipts and endpoint-inclusive native proof")
        else:
            result["render_preflight"] = {
                "ready_for_render_preflight": False,
                "reason": "explicit artist override requires separate actual proof" if fallback_reason
                          else native["reason"] or "actual native overscan generation/viewport proof required",
                "render_completed": False,
            }
        result["display"] = {
            "blend": "integrated_registered" if fallback_reason else "native_integrated_full_field",
            "bounded_full_resolution_api": "framerudiments.bounded_integrated.prepare_bounded_integrated_display",
            "bounded_large_field_required": not fallback_reason,
            "exposure_profile": "linear-weighted-rgb" if recipe_clock else "authored-camera-profile",
            "static_parent_matched_backward_detail": True,
            "actual_integrated_camera_coverage_required": True,
            "handoff_zoom_default": 1.25, "shutter_degrees": 216,
            "exposure_seconds": .60 / fps,
            "subinterval_weights": [.26, .48, .26],
            "multiple_fractional_views_per_interval_required": True,
            "sharp_apex_radius_frames": max(1, round(9 * fps / 60)),
            "wide_restore_radius_frames": max(1, round(6 * fps / 60)),
            "wide_restore_fraction": .16,
            "exact_sharp_peak_and_hold": True,
        }
        result["review_15_doubling_variant"] = min(legs) <= .75 and stops > 15
        result["qa"] = ["fixed_viewport_detail_zoom_local_patch_comparison",
                        "encoded_crossings_and_reversal", "exact_sharp_apex",
                        "shared_wide_pixels", "preserve_authored_clock"]
    elif proof or fallback_reason or require_native_runtime or native_plan_request or native_layer_request or native_camera or target_request or native_fast_generation_request or (generation_profile and generation_profile != LEGACY_GENERATION_PROFILE) or native_display_request or native_smooth_pan_request:
        raise ValueError("overscan proof or fallback applies only to a new fast AI zoom")
    return result

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fps", type=float, required=True)
    parser.add_argument("--push-frames", type=int)
    parser.add_argument("--bpm", type=float, help="Justified constant BPM for named unauthored fast recipe")
    parser.add_argument("--pull-frames", type=int)
    parser.add_argument("--hold-frames", type=int)
    parser.add_argument("--wide-zoom", type=float, default=1)
    parser.add_argument("--peak-zoom", type=float, required=True)
    parser.add_argument("--intent", choices=("auto", "fast"), default="auto")
    parser.add_argument("--frozen", action="store_true")
    parser.add_argument("--proof", help="Actual project-local v1 overscan proof manifest")
    parser.add_argument("--fallback-reason", help="Explicit artist override only; does not approve rendering")
    parser.add_argument("--rastermoves-python", help="Actual RasterMoves Python interpreter")
    parser.add_argument("--framerudiments-python", help="Actual FrameRudiments Python interpreter")
    parser.add_argument("--require-native", dest="require_native_runtime", action="store_true",
                        help="Fail if either actual compatible native API/CLI is unavailable")
    parser.add_argument("--native-plan-request", help="Explicit parent geometry JSON; invoke native FR plan")
    parser.add_argument("--native-layer-request", help="Explicit native RM layer JSON; invoke only geometry dry-run")
    parser.add_argument("--native-camera", help="Actual fractional camera JSON; invoke native FR prove")
    parser.add_argument("--target-request", help="Actual accepted full field/hash/nominal geometry; read-only native target proposal")
    parser.add_argument("--native-fast-generation-request",help="Exact accepted parent and named full native tile generation plan")
    parser.add_argument("--generation-profile",choices=("legacy-canny",GENERATION_PROFILE,LEGACY_GENERATION_PROFILE))
    parser.add_argument("--native-smooth-pan-request",help="Camera-first request, exact swept fields before native generation")
    parser.add_argument("--native-display-request",help="Actual registered field geometry and explicit bounded display resource budget")
    try:
        result = select(**vars(parser.parse_args()))
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
