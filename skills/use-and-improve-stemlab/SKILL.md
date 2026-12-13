---
name: use-and-improve-stemlab
description: "Select, verify or improve StemLab analysis for a particular audio, timing, stem or movement task."
---

# Use and evaluate StemLab

Identify the exact source, requested decision, current release and actual workers. Reuse valid outputs and compare independent eligible evidence before requesting more analysis.

Run the smallest relevant operation with pinned configuration. Distinguish a runtime problem, a data issue, an unsupported feature and an artistic choice. Keep candidates separate from accepted outputs.

Reproduce a genuine gap with a distributable fixture before changing the owning tool. Add focused regression coverage. Record when existing functionality suffices and avoid unnecessary model downloads.

## Working references

Read the relevant installed guides under the project root. In the source package use the lowercase `workflows` directory.

- `Workflows/stemlab-project-runtime.md`
- `Workflows/stemlab-lyric-timing-audition.md`
- `Workflows/stemlab-loop-audition-packaging.md`

## Compare line visibility and word timing

Use StemLab 1.18.1. Compare the unshifted display with a 100 ms lead and a gap-limited alternative. Run `python Tools/stemlab_line_review.py baseline.json --output limited.json` on the unshifted lyric-display report. Keep acoustic edges unchanged. Audition overlaps, missing releases, pickups and differences above 250 ms. Before highlighting words, run `stemlab lyric-word-check word-timings.json --output word-quality-review.json --frame-rate 60` and review missing or suspect words. Keep artist decisions separate from proposals. For Tero Subtitler export a separate line-only file with Tools/tero_lrc.py and check every [mm:ss.cc] cue against the master.
