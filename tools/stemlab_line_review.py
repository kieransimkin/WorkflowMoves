"""Add a gap-limited line-display lead to a native StemLab baseline report."""

import argparse
import hashlib
import json
import math
from pathlib import Path

from stemlab.lyric_display import score_edges


def protect_previous_release(baseline, lead_in):
    if baseline.get("schema") != "stemlab.lyric-display-proposals.v1":
        raise ValueError("Expected a native StemLab lyric-display report")
    if not math.isfinite(lead_in) or not 0 <= lead_in <= 10:
        raise ValueError("Lead-in must be between 0 and 10 seconds")
    policy = baseline["policy"]
    if any(policy.get(key) for key in ("lead_in_seconds", "pickup_fraction", "hold_until_next_within")):
        raise ValueError("Use an unshifted baseline with pickup adjustment disabled")
    lines = []
    for index, row in enumerate(baseline["lines"]):
        onset = row["first_word_start"]
        if row["display_start"] != onset:
            raise ValueError(f"Line {index + 1} is already shifted")
        start = onset
        previous = baseline["lines"][index - 1] if index else None
        boundary = 0.0
        if previous:
            tail = previous["last_word_end"]
            clear = previous["display_clear"]
            boundary = max(tail, clear) if tail is not None and clear is not None else None
        if onset is not None and boundary is not None:
            start = min(onset, max(onset - lead_in, boundary))
        method = row["display_start_method"]
        if start != onset:
            method = "display_lead_in_limited_by_previous_estimated_release"
        lines.append({**row, "display_start": start, "display_start_method": method})
    result = {**baseline, "lines": lines, "policy": {
        **policy, "lead_in_seconds": lead_in, "preserve_previous_estimated_release": True,
    }}
    if benchmark := baseline.get("display_benchmark"):
        reference = [row["display_start"] for row in benchmark["reference_lines"]]
        result["display_benchmark"] = {
            **benchmark,
            "proposed_start": score_edges(reference, [row["display_start"] for row in lines]),
        }
    result["gap_limited_review"] = {
        "advanced_line_count": sum(a["display_start"] != b["display_start"]
                                   for a, b in zip(baseline["lines"], lines)),
        "preserves_existing_display_clears": True,
        "scope": "Display preview only. Missing edges and pre-existing overlaps require review.",
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, help="Native StemLab unshifted lyric-display JSON")
    parser.add_argument("--lead-in-seconds", type=float, default=0.1)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = args.baseline.read_bytes()
    try:
        report = protect_previous_release(json.loads(raw.decode("utf-8-sig")), args.lead_in_seconds)
        report["gap_limited_review"]["baseline_sha256"] = hashlib.sha256(raw).hexdigest()
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
    except (ValueError, KeyError, OSError) as error:
        parser.error(str(error))
    print(f"Gap-limited lyric display: {args.output} ({len(report['lines'])} lines)")


if __name__ == "__main__":
    main()
