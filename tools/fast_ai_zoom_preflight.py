"""Read-only preflight for a real, registered overscan generation receipt.

Validates actual artifact hashes, exact geometry and coverage of every declared
positive-alpha camera sample. Native receipts and artist review must already
exist; this is not a renderer, independent image-quality judge, or approval.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import re
import struct

SCHEMA = "workflowmoves.fast-ai-zoom-overscan-proof.v1"
REFERENCE = {
    "recipe": "true_overscan_global_canny_span_separate_sd_turbo",
    "overscan_linear": 2,
    "nominal_child_px": 1536,
    "reference_output_px": 3072,
    "source": "accepted_unblended_parent_central_crop",
    "structure": {
        "base_family": "sd1.5", "base_revision": "451f4fe16113bff5a5d2269ed5ad43b0592e9a14",
        "controlnet_family": "sd1.5-canny", "controlnet_revision": "115a470d547982438f70198e353a921996e2e819",
        "global_px": 768, "reference_seed": 2047, "denoise": .15, "configured_steps": 20,
        "observed_timesteps": [101, 51, 1], "observed_controlnet_calls": 3,
        "canny_thresholds": [30, 90], "conditioning_scale": 1.2, "guidance_scale": 4.5,
        "safety_checker_required": True,
    },
    "learned_baseline": {
        "family": "SPAN", "rastermoves_version": "0.8.0", "provider": "CPU",
        "precision": "fp32", "model_sha256": "7478c40953a5902efd785ef1fe8e07a8bb7e7ee9b1977273550813ceefae6348",
        "tile_px": 192, "overlap_px": 24, "padding_px": 12, "registered_transport_required": True,
    },
    "detail": {
        "family": "sd-turbo", "revision": "b261bac6fd2cf515557d5d0707481eafa0485ec2",
        "provider": "CUDA", "precision": "fp16", "model_offload": True,
        "torch": "2.7.1+cu128", "diffusers": "0.39.0", "reference_seed": 2035,
        "prompt_embedding_strength": .8, "denoise": .5, "requested_steps": 2,
        "observed_timesteps": [499], "tile_px": 800, "nominal_overlap_px": 192,
        "reference_actual_min_overlap_px": 232, "reference_tiles": 25,
        "detail_band_cycles_per_output_pixel": [.25, .40], "controlnet_applied": False,
    },
    "blend": "full_viewport_scale_driven_same_registered_push_pull_path",
    "generation_settings_are_reference_not_universal_constraints": True,
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def number(value):
    return type(value) in (int, float) and math.isfinite(value)

def rect(value):
    require(type(value) is list and len(value) == 4 and all(number(x) for x in value)
            and value[2] > 0 and value[3] > 0, "invalid world bounds")
    return value

def close(a, b):
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)

def same_rect(a, b):
    return all(close(x, y) for x, y in zip(rect(a), rect(b)))

def covers(outer, inner):
    x, y, w, h = rect(outer)
    a, b, c, d = rect(inner)
    eps = max(w, h) * 1e-9
    return x-eps <= a and y-eps <= b and a+c <= x+w+eps and b+d <= y+h+eps

def checked_digest(base, descriptor, label, dims=None):
    require(type(descriptor) is dict and type(descriptor.get("path")) is str
            and type(descriptor.get("sha256")) is str
            and re.fullmatch("[0-9a-f]{64}", descriptor["sha256"]) is not None,
            f"missing exact artifact identity: {label}")
    path = Path(descriptor["path"])
    require(not path.is_absolute() and not ".." in path.parts, f"artifact is not project-relative: {label}")
    target = (base / path).resolve()
    require(target.is_relative_to(base) and target.is_file(), f"missing or external artifact: {label}")
    h = hashlib.sha256()
    with target.open("rb") as stream:
        head = stream.read(24)
        h.update(head)
        for block in iter(lambda: stream.read(1024*1024), b""):
            h.update(block)
    require(h.hexdigest() == descriptor["sha256"], f"artifact hash differs: {label}")
    if dims is not None:
        require(len(head) == 24 and head[:8] == b"\x89PNG\r\n\x1a\n"
                and head[8:16] == b"\x00\x00\x00\x0dIHDR"
                and list(struct.unpack(">II", head[16:24])) == dims,
                f"artifact PNG dimensions differ: {label}")
    return descriptor["sha256"]

def exact_identity(value, label):
    require(type(value) is str and re.fullmatch("[0-9a-f]{64}", value) is not None,
            f"missing exact SHA-256: {label}")

def positive_integer(value):
    return type(value) is int and value > 0

def fraction(value):
    return number(value) and 0 <= value <= 1

def native_receipts(base, child, size):
    s, l, d, q = (child.get(k, {}) for k in ("structure", "learned_baseline", "detail", "qa"))
    require(s.get("base_family") == "sd1.5" and s.get("controlnet_family") == "sd1.5-canny"
            and s.get("whole_parent_field") is True and s.get("safety_checker_ran") is True
            and s.get("safety_flagged") is False and positive_integer(s.get("controlnet_calls"))
            and type(s.get("timesteps")) is list and len(s["timesteps"]) == s["controlnet_calls"]
            and all(type(t) is int for t in s["timesteps"])
            and positive_integer(s.get("global_px")) and positive_integer(s.get("configured_steps"))
            and len(s["timesteps"]) <= s["configured_steps"] and fraction(s.get("denoise"))
            and s["denoise"] > 0 and type(s.get("seed")) is int
            and type(s.get("canny_thresholds")) is list and len(s["canny_thresholds"]) == 2
            and all(type(t) is int for t in s["canny_thresholds"])
            and 0 <= s["canny_thresholds"][0] < s["canny_thresholds"][1] <= 255
            and number(s.get("conditioning_scale")) and s["conditioning_scale"] > 0
            and number(s.get("guidance_scale")) and s["guidance_scale"] > 0,
            "missing actual compatible whole-field Canny receipt")
    for k in ("base_sha256", "controlnet_sha256"):
        exact_identity(s.get(k), k)
    checked_digest(base, s.get("receipt"), "structure/native callback")
    require(l.get("family") == "SPAN" and l.get("provider") == "CPU" and l.get("precision") == "fp32"
            and l.get("registered_transport") is True and l.get("output_px") == size
            and positive_integer(l.get("tile_px")) and positive_integer(l.get("overlap_px"))
            and l["overlap_px"] < l["tile_px"] and type(l.get("padding_px")) is int
            and 0 <= l["padding_px"] < l["tile_px"],
            "missing learned CPU SPAN baseline or registered transport")
    exact_identity(l.get("model_sha256"), "learned baseline")
    checked_digest(base, l.get("receipt"), "baseline/transport")
    require(d.get("family") == "sd-turbo" and d.get("controlnet_applied") is False
            and d.get("separate_pass") is True and d.get("provider") == "CUDA"
            and d.get("precision") == "fp16" and type(d.get("timesteps")) is list
            and len(d["timesteps"]) > 0 and all(type(t) is int for t in d["timesteps"])
            and positive_integer(d.get("requested_steps")) and len(d["timesteps"]) <= d["requested_steps"]
            and fraction(d.get("denoise")) and d["denoise"] > 0 and type(d.get("seed")) is int
            and fraction(d.get("prompt_embedding_strength")) and d.get("model_offload") is True
            and positive_integer(d.get("tile_px"))
            and positive_integer(d.get("all_tiles")) and d.get("completed_tiles") == d["all_tiles"]
            and positive_integer(d.get("actual_min_overlap_px"))
            and type(d.get("nominal_overlap_px")) is int and 0 < d["nominal_overlap_px"] < d["tile_px"]
            and d["nominal_overlap_px"] <= d["actual_min_overlap_px"] < d["tile_px"]
            and d.get("detail_band") == [.25, .40],
            "incomplete separate SD Turbo tile/overlap/frequency proof")
    exact_identity(d.get("model_sha256"), "detail model")
    checked_digest(base, d.get("receipt"), "detail native timesteps/tiles")
    require(q.get("accepted") is True and all(fraction(q.get(k)) and q[k] > 0 for k in
            ("edge_recall", "forward_correspondence", "reverse_correspondence", "detail_band_fraction"))
            and positive_integer(q.get("regions_total")) and q.get("regions_passed") == q["regions_total"],
            "missing accepted actual registration/detail/region review")
    checked_digest(base, q.get("receipt"), "actual registration/detail artist QA")

def validate_proof(proof, camera):
    path = Path(proof).resolve()
    require(path.is_file() and path.stat().st_size <= 16*1024*1024, "missing or oversized proof manifest")
    base = path.parent
    def unique(pairs):
        out = {}
        for k, v in pairs:
            require(k not in out, "duplicate proof key")
            out[k] = v
        return out
    def nonfinite(_):
        raise ValueError("nonfinite proof number")
    raw = path.read_bytes()
    r = json.loads(raw, object_pairs_hook=unique, parse_constant=nonfinite)
    require(type(r) is dict and r.get("schema") == SCHEMA and r.get("camera") == camera,
            "proof scope or authored camera differs")
    require(r.get("same_registered_push_pull_path") is True and r.get("recursive_feedback") is False
            and r.get("unaligned_dissolve") is False and r.get("scale_driven_full_viewport_blend") is True,
            "wrong compositing/lineage policy")
    checked_digest(base, r.get("camera_path_receipt"), "actual camera path")
    checked_digest(base, r.get("runtime_receipt"), "actual renderer/runtime")
    n = r.get("nominal_px")
    require(positive_integer(n) and n % 2 == 0, "nominal square must have even positive pixel size")
    root = r.get("root", {})
    z = root.get("zoom")
    require(number(z) and 1 <= z <= camera["wide_zoom"], "root does not cover authored wide zoom")
    previous = rect(root.get("nominal_bounds"))
    require(close(previous[2], 1/z) and close(previous[3], 1/z), "root world scale differs")
    previous_crop = checked_digest(base, root.get("accepted_crop"), "root accepted source", [n, n])
    levels = {0: previous}
    used_crops, used_outputs = {previous_crop}, set()
    children = r.get("children")
    require(type(children) is list and len(children) > 0, "no generated child receipts")
    for i, child in enumerate(children, 1):
        require(type(child) is dict and child.get("ordinal") == i and number(child.get("zoom"))
                and close(child["zoom"], 2*z), "nonconsecutive doubling")
        full = rect(child.get("full_bounds"))
        nominal = rect(child.get("nominal_bounds"))
        x, y, w, h = full
        require(same_rect(full, previous)
                and same_rect(nominal, [x+w/4, y+h/4, w/2, h/2])
                and child.get("nominal_crop") == [n//2, n//2, 3*n//2, 3*n//2]
                and child.get("output_px") == [2*n, 2*n]
                and child.get("parent_accepted_crop_sha256") == previous_crop,
                "overscan extent, centre crop or accepted parent lineage differs")
        output_digest = checked_digest(base, child.get("output"), "generated overscan image", [2*n, 2*n])
        require(output_digest not in used_outputs, "reused prior generated overscan image")
        used_outputs.add(output_digest)
        previous_crop = checked_digest(base, child.get("accepted_crop"), "accepted nominal crop", [n, n])
        require(previous_crop not in used_crops, "reused prior accepted crop")
        used_crops.add(previous_crop)
        require(child.get("central_crop_verified") is True, "missing actual centre crop readback")
        checked_digest(base, child.get("crop_receipt"), "actual centre crop extraction")
        native_receipts(base, child, 2*n)
        levels[i] = full
        previous = nominal
        z = child["zoom"]
    require(z >= camera["peak_zoom"], "generated depth does not reach authored peak")
    frame_count = camera["push_frames"] + camera["hold_frames"] + (camera["pull_frames"] or 0)
    coverage = r.get("coverage", {})
    require(coverage.get("frame_count") == frame_count and type(coverage.get("frames")) is list
            and len(coverage["frames"]) == frame_count, "incomplete authored clock coverage")
    checked_digest(base, coverage.get("receipt"), "actual viewport/camera coverage")
    for j, frame in enumerate(coverage["frames"]):
        require(frame.get("frame") == j and type(frame.get("samples")) is list and frame["samples"],
                "missing camera sample frame")
        samples = frame["samples"]
        sharp = frame.get("sharp") is True
        exact_turn = camera["push_frames"]-1 <= j < camera["push_frames"]+camera["hold_frames"]
        require(sharp == exact_turn, "exact sharp apex/hold frames differ")
        if sharp:
            require(camera["push_frames"]-1 <= j < camera["push_frames"]+camera["hold_frames"]
                    and len(samples) == 1 and samples[0].get("interval") is None
                    and samples[0].get("offset_frames") == 0 and samples[0].get("weight") == 1,
                    "sharp sample not at authored apex/hold")
        else:
            require(len(samples) >= 6, "continuous exposure requires multiple fractional views per interval")
            for interval, desired in enumerate((.26, .48, .26)):
                sub = [s for s in samples if s.get("interval") == interval]
                require(len(sub) >= 2 and all(number(s.get("offset_frames")) and
                        -.3 <= s["offset_frames"] <= .3 and fraction(s.get("weight")) and s["weight"] > 0 for s in sub)
                        and len({s["offset_frames"] for s in sub}) == len(sub)
                        and close(sum(s["weight"] for s in sub), desired),
                        "invalid continuous 216-degree exposure interval")
            require(all(type(s.get("interval")) is int and s["interval"] in (0,1,2) for s in samples),
                    "unknown exposure interval")
        for sample in samples:
            viewport = rect(sample.get("viewport"))
            alpha = sample.get("alpha")
            require(type(alpha) is dict and alpha and all(k.isdigit() and str(int(k)) == k and int(k) in levels
                    and fraction(v) for k, v in alpha.items()) and close(sum(alpha.values()), 1),
                    "invalid sample alpha vector")
            require(all(v == 0 or covers(levels[int(k)], viewport) for k, v in alpha.items()),
                    "positive alpha before full viewport coverage")
    return {"schema": SCHEMA, "manifest_sha256": hashlib.sha256(raw).hexdigest(),
            "artifact_hashes_checked": True, "full_viewport_coverage_checked": True,
            "generated_levels": len(children), "frame_count": frame_count,
            "ready_for_render_preflight": True, "native_receipts_and_artist_review_supplied": True,
            "render_completed": False}
