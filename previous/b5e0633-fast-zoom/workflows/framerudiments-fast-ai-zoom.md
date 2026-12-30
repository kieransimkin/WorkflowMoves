# Fast AI zoom: continuous camera exposure and depth reveal

Use this route when somebody requests a fast, rapid, beat-synchronised,
push/pull or bouncing AI zoom, or a planned inward or outward leg is at
most two seconds. Also check large depth rates even on longer legs. It
complements the [integrated depth guide](framerudiments-depth-workflow.md)
and [rendered video verification](rendered-video-verification.md).
Follow the actual native runtime, source, temporary-directory and storage
preflights. A guide is not a running render.

## Select before generating or encoding

Run the installed read-only standard-library selector against the authored
camera timing. For example a 60 fps two-second push, 12-frame hold and
two-second return from 1× to 131072×:

```shell
python Tools/select_fast_ai_zoom.py --fps 60 --push-frames 120 --pull-frames 120 --hold-frames 12 --wide-zoom 1 --peak-zoom 131072
```

Use `--intent fast` for an explicit fast request, even if the planned leg
is longer; `--intent auto` is the default. Use `--frozen` to report
`preserve_frozen` without choosing replacement settings. An explicit standard
or other authored creative override requires a recorded reason and a bounded
review; never silently use the selector to overwrite it. Thresholds of two
seconds per leg or seven octaves per second are conservative discovery rules,
not universal scientific thresholds. The selector emits timing facts, the
recommended recipe and depth-review flags; it does not render or change inputs.

## Reuse the approved fast recipe

The artist's [Fighting Entropy rapid zoom study](https://kieransimkin.co.uk/2026/12/18/framerudiments-hiding-the-square/)
used an integrated registered display stack throughout and then added a
continuous camera exposure. When the owning project's preserved sources exist,
inspect `Releases/Fighting Entropy/beat-bounce-20261218/REPORT.md`,
`shutter.py`, `smooth_cut.py`, and `level15.py` there. These are example
job scripts with project-specific inputs, not portable commands or permission
to copy private media; reuse the algorithm with the new job's actual viewport,
trajectory and source. On other projects consult the approved local equivalent
and the tagged native runtime; record the exact source/module hashes.

- Preserve shared wide pixels, branch identity, registered 2× layers and
  the same continuous log-scale reveal on push and pull. Generate each child
  from the **unblended** parent. This treatment is display-only: don't change
  structure/detail strength, prompt, seed, lineage or frozen cache keys.
- Use **216° shutter (0.60 frame; 10 ms at 60 fps)**. The established
  implementation samples three weighted exposure sub-intervals centred on
  the authored continuous camera (0.26, 0.48, 0.26). Integrate multiple closely
  spaced camera views within each interval using real fractional sampling
  or the tested camera-transform integration, then combine in linear-light
  approximation. Do not average distant rendered frames, substitute focus
  blur, or feather a square child abruptly over the frame. Sample both
  camera scale and lateral pose at the shutter times; choose valid margins.
- Restore a sharp centred sample progressively within nine frames of the
  deepest turn using the original smooth fifth-order ease. At the exact
  apex and any authored deepest hold use the exact native sharp view; reverse
  the recovery symmetrically. The approved recipe also used a subtle 16%
  wide-turn restore over six frames. At changed frame rates preserve the
  corresponding durations and record the rounding. Do not add a hold or
  change end time, peak depth or easing without the artist's direction.
- A one-beat (45-frame leg at 60 fps) study was improved by reducing the
  generated stack from 18 to 15 **doublings** (16 images including root)
  before display integration, preserving the beat clock. If the equivalent
  leg is that short and the depth exceeds 15, propose this tested variant
  for a bounded comparison; do not silently truncate authored depth or
  regenerate layers. Use the same selected stack for the return.
- For UHD output requested with added native detail, generate genuine
  SD Turbo detail with the owning project's verified RasterMoves recipe
  and retain registered geometry; interpolation alone is insufficient.
  Render the composite at 2× final width and height (e.g. 7680×4320 to
  3840×2160), stream a single high-quality downsample to the encoder, and
  apply lyric/caption design at the intended supersampled resolution. Do
  not upsample a finished preview or claim pixels generated above the native
  layer resolution. Use bounded RAM/disk/temp preflight and preserve source.

## Verify the rapid move

Review the exact encoded 60 fps crossing and return with local detail, not
just mean full-frame brightness. Compare consecutive images at a *fixed*
world viewport by changing only `detail_zoom` in the registered sampling
path. Inspect the maximum local patches and all doubling crossings, as well
as the peak and first frame after reversal. Compare matched old/new motion
and inspect actual encoded frames against the correct clock. Verify the apex
is an exact sharp sample, reversal has no snap or artificial pause and wide
handoffs preserve matching pixels. Confirm progression is continuous, not
stepped, and that the authored timing, captions, audio and frame count survive.
Do a short representative exposure/depth test before committing a long render.
The reference case does not prove every new crop, prompt or timing is smooth.

## Potential problems

- Integrated blend without exposure can still show local brightening/popping
  at high camera speed: discover this route and sample the real camera path.
- Exposure alone does not cure badly registered or incompatible generated
  layers. Compare fixed-viewport changes, repair actual correspondence and
  use full-view scale-driven blending for moving-camera planning when needed.
- Motion reaches zero near an apex: restore focus gradually rather than
  allowing a single strong detail change. Inspect both sides of the turn.
- Inadequate native detail, too-short motion, clipped source margins and
  excessive depth can each invalidate the fast result, even if a checker
  selected the right route. Retain distinct test receipts and creative choices.
- Neither selection nor installation authorises a model download, external
  publication, deleting caches, changing a frozen job or claiming a render
  passed. Use the actual renderer with its own preflight and QA.
