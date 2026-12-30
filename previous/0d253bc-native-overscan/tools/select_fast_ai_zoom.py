"""Read-only discovery/preflight for rapid FrameRudiments AI zooms."""
from __future__ import annotations
import argparse
import json
import math

from fast_ai_zoom_preflight import REFERENCE, validate_proof

def select(*, fps: float, push_frames: int, pull_frames: int | None,
           hold_frames: int, wide_zoom: float, peak_zoom: float,
           intent: str = "auto", frozen: bool = False, proof: str | None = None,
           fallback_reason: str | None = None) -> dict:
    if not math.isfinite(fps) or fps <= 0:
        raise ValueError("fps must be finite and positive")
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
    reasons = []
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
    if profile == "fast_ai_zoom":
        if fallback_reason and proof:
            raise ValueError("explicit fallback must be reviewed separately from overscan proof")
        if fallback_reason is not None and not fallback_reason.strip():
            raise ValueError("explicit artist fallback requires a reason")
        result["generation"] = REFERENCE if not fallback_reason else {
            "recipe": "explicit_artist_legacy_registered_override",
            "reason": fallback_reason, "requires_separate_actual_proof": True,
        }
        result["render_preflight"] = (
            validate_proof(proof, result["camera"]) if proof else {
                "ready_for_render_preflight": False,
                "reason": "explicit artist override requires separate actual proof" if fallback_reason
                          else "actual overscan generation/viewport proof required",
                "render_completed": False,
            }
        )
        result["display"] = {
            "blend": "integrated_registered", "shutter_degrees": 216,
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
    elif proof or fallback_reason:
        raise ValueError("overscan proof or fallback applies only to a new fast AI zoom")
    return result

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fps", type=float, required=True)
    parser.add_argument("--push-frames", type=int, required=True)
    parser.add_argument("--pull-frames", type=int)
    parser.add_argument("--hold-frames", type=int, default=0)
    parser.add_argument("--wide-zoom", type=float, default=1)
    parser.add_argument("--peak-zoom", type=float, required=True)
    parser.add_argument("--intent", choices=("auto", "fast"), default="auto")
    parser.add_argument("--frozen", action="store_true")
    parser.add_argument("--proof", help="Actual project-local v1 overscan proof manifest")
    parser.add_argument("--fallback-reason", help="Explicit artist override only; does not approve rendering")
    try:
        result = select(**vars(parser.parse_args()))
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
