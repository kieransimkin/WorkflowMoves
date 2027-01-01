# Fast AI zoom: continuous camera exposure and depth reveal

**Canonical starting point for every newly authored AI fast zoom:** discover
and resolve the paired named recipes first:
[FrameRudiments `raised-cosine-2beat-smooth-pan-v2`](https://github.com/kieransimkin/FrameRudiments/blob/main/docs/eased-fast-zoom-replay.md)
and [RasterMoves `raised-cosine-2beat-native-detail-swept-pan-v2`](https://github.com/kieransimkin/RasterMoves/blob/main/docs/fast-native-full-field-recipe.md).
Clone or resolve their complete defaults together before choosing project
inputs (prompt, justified tempo/grid, target and output dimensions). Record
any intentional deviation from the resolved defaults with its reason and
fresh bounded evidence in the project manifest. Do not substitute a historical
example or optional technique as the starting point. Preserve existing
authored/frozen projects and their explicit legacy recipes; do not migrate
those silently. If the selected runtime lacks either named recipe, hold new
native work until the actual capability is available, rather than choosing
a different default.



Use this route when somebody requests a fast, rapid, beat-synchronised,
push/pull or bouncing AI zoom, or a planned inward or outward leg is at
most two seconds. Also check large depth rates even on longer legs. It
complements the [integrated depth guide](framerudiments-depth-workflow.md)
and [rendered video verification](rendered-video-verification.md).
Follow the actual native runtime, source, temporary-directory and storage
preflights. A guide is not a running render.

## Select before generating or encoding

For a musical zoom, author push, apex hold and pull in beats or integral ticks/pips using the actual StemLab grid/phase, then resolve exact encoded boundary frames for the selector. Follow [musical timing](beat-timed-transitions-and-effects.md); retain physical shutter/exposure and focus-return intervals and continuous coverage unchanged. Do not guess tempo or override an explicit clock duration.

Run the installed read-only standard-library selector against the authored
camera timing. For example a 60 fps two-second push, 12-frame hold and
two-second return from 1Ã— to 131072Ã—:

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

## Discover and use the native features directly

Use the actual interpreter for each native project, or the selector's current
Python if both are installed there. Do not infer capability from version
strings alone: current source versions may predate a published package.

```shell
python Tools/select_fast_ai_zoom.py --fps 60 --push-frames 120 --pull-frames 120 --hold-frames 12 --peak-zoom 131072 --rastermoves-python RASTERMOVES_PYTHON --framerudiments-python FRAMERUDIMENTS_PYTHON --require-native
```

The read-only selector probes actual imported source identities, native
API presence, identical model-free doubling geometry, and actual CLI help
flags. It emits argument-vector templates with explicit placeholders, not a
shell command to paste blindly or a permission to infer/download models.
Missing or incompatible API/CLI stops an explicit `--require-native`
preflight. Planning without the flag may return recommendations with
`native_runtime.available: false` and a not-ready reason. Frozen and normal
non-fast selections do not probe or alter native configuration.

Native interfaces (use the observed exact runtime):

- `RASTERMOVES_PYTHON -m rastermoves overscan-layer PARENT -o WORKSPACE
  --parent-zoom N --parent-bounds X Y W H --structure-prompt PROMPT
  --detail-prompt PROMPT --turbo-root LOCAL_SNAPSHOT --dry-run` reads the
  previous accepted nominal RGB and validates geometry only. Remove dry-run
  only under the separately authorized physical/model/resource gates; use
  explicit `--resume` solely for the same immutable verified workspace.
  Native API: `rastermoves.refinement.OverscanGeometry`,
  `OverscanOptions`, `run_overscan_layer`.
- `FRAMERUDIMENTS_PYTHON -m framerudiments.raster_overscan_zoom plan
  --parent-zoom N --parent-bounds X Y W H --nominal-size WIDTH HEIGHT
  --doublings COUNT` emits actual normalized geometry. `prove CAMERA.json`
  checks the complete actual fractional camera schedule. Native API: `plan_overscan_branch`, `AtlasCompositor.fast_zoom`
  (the restored integrated display default), `prepare_camera`, `render_prepared`.
  This raw geometry CLI is not the final integrated-camera coverage proof;
  prepare the actual integrated compositor and verify all its fractional contributors.
- To invoke these read-only native commands through the selector itself,
  use `--native-plan-request PLAN.json` (keys `parent_zoom`,
  `parent_bounds`, `nominal_size`, `doublings`), `--native-layer-request
  LAYER.json` (keys `input`, `output`, `parent_zoom`, `parent_bounds`,
  `structure_prompt`, `detail_prompt`, `turbo_root` and optional native
  device/seed/tile/overlap/edge/offload/cache settings), and/or
  `--native-camera CAMERA.json`. The layer request always invokes
  `--dry-run` only; the output remains geometry-only and never admits a
  host, model weights or a render.

## Default new fast recipe: overscan, structure and native detail

The artist's [Fighting Entropy rapid zoom study](https://kieransimkin.co.uk/2026/12/18/framerudiments-hiding-the-square/)
used an integrated registered display stack throughout and then added a
continuous camera exposure. When the owning project's preserved sources exist,
inspect `Releases/Fighting Entropy/beat-bounce-20261218/REPORT.md`,
`shutter.py`, `smooth_cut.py`, and `level15.py` there. These are example
job scripts with project-specific inputs, not portable commands or permission
to copy private media; reuse the algorithm with the new job's actual viewport,
trajectory and source. On other projects consult the approved local equivalent
and the tagged native runtime; record the exact source/module hashes.

**Generation and registration are required, and the historic integrated display is the default.**
The previous adjacent-only overscan route omitted the proven static backward detail integration.
The existing `AtlasCompositor.integrated_zoom` remains the exact compatible nominal-stack route.
For actual overscan fields use the integrated `fast_zoom` default or
`framerudiments.integrated_full_field.open_reviewed_integrated_pyramid`
with exact accepted chain, explicit display workspace and disk budget.
Static parent edge match separates broad colour and fine texture (.22/.93 and .48/.995 taper),
then carries only the backward Gaussian (.78) filtered residual into coarser display copies.
The root and all raw native generation parents stay byte-identical. Use Coral historical opening
ratio1.25, normal overlap -.93 to +.70 octave, and the support-constrained final endpoint.
A specifically authored project handoff may differ; pass it explicitly.
A partial prefix must declare the actual branch final zoom, not pretend the current candidate is the final endpoint.
No unaligned timed opacity patch or native source feedback. The old adjacent-only
compositor remains available as explicit `compositor="strict"`, not a silent fallback.
For a new fast job, use this actual tested baseline and record shot-specific
model hashes, strength, prompt, seed, size and guide choices; never replace a
frozen job or silently alter the existing general plateau settings.

- Double the **linear world footprint** of each nominal child, not merely its
  pixel resolution. A nominal 1536Â² child has a generated 3072Â² overscan field.
  In the approved 64Ã—â†’128Ã— reference, the full child covers the previous
  64Ã— parent viewport `[.4921875,.4921875,.015625,.015625]`, normalized
  `[x,y,width,height]`. The 128Ã— nominal field is the central half of that
  world extent; its pixel crop is `[768,768,2304,2304]` in the 3072Â² output.
  The next child derives from that **accepted, unblended central crop only**,
  never a blended display, future-detail feedback, or a clipped patch.
- Condition the entire parent field using compatible **SD1.5 base +
  SD1.5 Canny ControlNet** with the native checker. Actual tested global
  768Â² field, base snapshot `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`,
  Canny snapshot `115a470d547982438f70198e353a921996e2e819`, seed2047,
  img2img .15, configured20 steps, observed timesteps [101,51,1] and three
  real ControlNet calls, Canny30/90, scale1.2, guidance4.5, safety [false].
  Record full exact per-run model/weight manifests; revision names alone
  do not prove actual loading. Different shot strengths require actual QA.
- Use RasterMoves 0.8.0 learned CPU 4x-SPANkendata ONNX fp32, model SHA-256
  `7478c40953a5902efd785ef1fe8e07a8bb7e7ee9b1977273550813ceefae6348`,
  tile192/overlap24/pad12 in the reference. Upscale the global structural
  field 768â†’3072, transport the registered geometry to the learned native
  1536â†’3072 baseline, keep the full field. Confirm correspondence before
  adding new detail.
- Apply **separate** SD Turbo, revision
  `b261bac6fd2cf515557d5d0707481eafa0485ec2`, CUDA FP16 actual model offload,
  Torch2.7.1+cu128, Diffusers0.39.0, reference prompt embedding .8, seed2035,
  .5 denoise/2 requested steps/actual timestep [499], 800px tiles with
  nominal overlap192 (edge-aligned minimum232 at3072), all25 completed.
  Filter residual detail to .25â€“.40 cycles/output-pixel (source Nyquist .25)
  and transport it into the registered baseline. Never attach the SD1.5
  ControlNet to SD Turbo; these are compatible but separate stages.
- Maintain full-viewport, scale-driven overlap and the same exact registered
  path on push and pull. Evaluate actual world coverage for every fractional
  camera sample **before** any nonzero child alpha. No clipped tile, recursive
  native-generation feedback, unaligned dissolve, or alpha hiding an invalid
  footprint. Do not use a generated image as a parent until its central
  crop and actual registration review pass. Preserve source prompts, raw
  depths, camera clock and authored settings.
- The approved first depth measured 25/25 real detail tiles, 99.81% edge
  recall, about99% bidirectional correspondence, 94.44% detail-band fraction,
  all16 regions passed and full-viewport registered coverage on an actual
  26-frame sample. Those are source-specific measured results, not automatic
  thresholds or evidence that a new shot is complete. Reference final PNG
  SHA-256 `398bf757487f7df657a0bc965ef93ebae103ae24bea6ebf819bc812159e6fd90`;
  native manifest `fed47f78f98fc6b7af0d27553438eb99986084f1e86c154caebb32593955eba1`;
  sample coverage proof `a0ce99f5cc7da28e02151685fbd4322213981301ff395ce86cba2941ec842b30`.
  Do not require those historical hashes of new assets.
- Use **216Â° shutter (0.60 frame; 10 ms at 60 fps)**. The established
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
  Render the composite at 2Ã— final width and height (e.g. 7680Ã—4320 to
  3840Ã—2160), stream a single high-quality downsample to the encoder, and
  apply lyric/caption design at the intended supersampled resolution. Do
  not upsample a finished preview or claim pixels generated above the native
  layer resolution. Use bounded RAM/disk/temp preflight and preserve source.

## Native pre-render proof (new default)

Supply `--proof ACTUAL-NATIVE-PROOF.json --require-native`. The selector
does not perform inference or generate missing images. A successful native
feature probe, receipt validation and replayed geometry proof are still
not host admission, finished render acceptance or permission to download.
The raw geometry proof must be followed by actual integrated display preparation,
complete fractional positive-weight viewport proof and the frozen calibrated clean-camera/visual QA.

Use `workflowmoves.fast-ai-zoom-native-proof.v1`, with the exact selector
`camera`, `nominal_size: [width,height]`, root `zoom` and normalized
`nominal_bounds`, and `root.accepted_crop` reference to the actual source.
Each artifact reference is `{"path":"relative/to/proof.json","sha256":"FULL_64_HEX"}`.
`children` is ordered and each has `receipt` referencing the immutable
RasterMoves `final.json` in its own exact native workspace. No reauthoring of
native receipts is necessary. The validator checks accepted geometry,
parent raw-file hash lineage, frozen native plan, structure/tile receipt
hashes, completed tiles, native detail QA gate and full/crop PNG hashes and
dimensions. Verify actual crop pixels/model evidence in the owning native
workflow; this does not replace RasterMoves' actual quality gate or artist
review. `artist_reviewed: true` requires a hashed
`artist_review_receipt` of actual review; `runtime_receipt` references
JSON with `rastermoves_module_sha256` and `framerudiments_module_sha256`
matching the observed feature probe.

`coverage.camera_manifest` points to the native
`framerudiments.registered-overscan-camera/1` actual pose manifest and
`coverage.receipt` to its actual `prove` JSON. The selector binds
parent geometry and full accepted depth count, reruns the native
`prove` command and requires the complete result to equal the recorded
receipt. The native clock is **endpoint-inclusive**: first frame, exact
apex `first+push_frames`, hold end `apex+hold_frames`, last
`hold_end+pull_frames`; a 120/12/120 cycle has 253 sampled positions
(inclusive first and last), not 252. Actual fractional scale and lateral
poses, continuous exposure weights and all positive-alpha viewport tests
are owned by native FrameRudiments, not a second divergent selector rule.

The older `workflowmoves.fast-ai-zoom-overscan-proof.v1` normalized
artifact is still read-checked for historical diagnostics, but it cannot
clear the new native render preflight; its prior frame-index convention
is not silently converted. Do not modify frozen jobs' recipe or timing.
A deliberate creative alternate explicitly records the artist's reason
with `--fallback-reason` and remains not-ready pending separate actual
evidence; never fall back automatically.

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

## Direct common-world temporal diagnosis

Use the native FrameRudiments `evaluate_clean_camera` with optional
`resampling_attribution_sha256` only after independently validating the
same renderer, calibrated ROI, patch scale, camera timing and actual source.
Compare previous/current contribution weights directly at the same current
world pixel centers; report camera-only error separately using the warped
previous frame versus the previous weights sampled directly in that world.
Keep all old absolute caps and old boundary results. A warp-only boundary
failure may be attributed only when direct structural excess passes,
camera-only excess independently exceeds the same failed component cap,
and for the maximum-patch component the peak patch position coincides.
No unrelated camera artifact, unsupported physical ROI, failed absolute
cap or structural change can be excused. Validate unchanged-source moving
camera and abrupt patch/content translation/full-switch negative controls;
preserve original holds, frozen calibration, actual coverage, native
provenance, separate visual review and complete push/pull proof. No automatic
fallback, threshold change or new default.

## Detail-following fast zoom targets

For each real accepted unblended full field, run the native target planner
via `Tools/select_fast_ai_zoom.py ... --target-request REQUEST.json`.
Request fields: `input` (actual local accepted full field), `input_sha256`
(exact file SHA-256), `nominal_size` [width,height], optional
`authored_crop` integer pixel edges and `target_locked` true.
For unlocked targets this calls FrameRudiments' actual
`choose_detail_target`, using observable low-detail/coarse-edge metrics,
not an invented semantic claim. Existing locked/authored target is preserved.
Review the actual proposed motif. If different target approved, re-run with
explicit crop; verify its raw field/crop hashes and physical registered extent.

Use `plan_detail_following`, `prepare_detail_following_camera` and the
existing integrated compositor. Square-quintic actual log-depth center pan
is continuous, reverses exactly, and retains authored beat clock and hold.
Prove actual full positive-contributor coverage at all exposure samples
before native suffix generation; unsupported geometry holds. RasterMoves'
existing `AdaptiveOverscanGeometry` at dyadic child scale uses the selected
anchor; generate next full field from exact new accepted nominal crop,
never use old incompatible descendants. Preserve raw parent, genuine 2x,
native safety behavior and unchanged calibrated temporal/visual review.

For a panned depth chain, require FrameRudiments' **registered-target taper**
display profile (`historic-parent-matched-registered-target-taper-v2`).
The static broad/fine match centers on each full field's own actual nominal
crop center, in that field's own pixel coordinates. Do not reuse a centered
or root-world-anchor taper after target relocation. Preserve the actual
backward residual crop, original broad/fine filter, camera and positive
full-viewport geometry. Both in-memory and disk-backed native paths pin
the registered field anchors in their display identity. Use a distinct
derivative workspace for changed profile; never overwrite old evidence or
reuse the old display assets. Explicit locked crop remains authoritative;
a deliberate independent legacy display anchor is a separate override.
Verify centered historical parity, actual panned crossings and artist
visual motif review, not merely camera-coordinate coverage.

## Approved eased two-beat fast replay

The new unauthored known-BPM fast recipe is `raised-cosine-2beat-smooth-pan-v2`:
two beats in, no hold, two beats out. Use native musical clock, cumulative
endpoint rounding, analytic raised-cosine acceleration/deceleration with
7/60 s ramps and steady log-depth cruise. Independent C2 time-domain pan
uses fixed explicit windows (default proposal duration 37/60 s at any FPS)
without bending the zoom clock. Pull reverses the same physical path, scaled
to the independently rounded leg. One sharp sample at each wide endpoint
and apex, existing 216-degree exposure, true 2x internal with one final
downsample, actual 2x full field overscan/registered target taper unchanged.
Persist exact geometry, profile, clock, reviewed target decisions, source
and native receipts, actual preview review and encoding proof.

Use `Tools/select_fast_ai_zoom.py --fps 60 --bpm ACTUAL_BPM --peak-zoom ZOOM
--framerudiments-python ACTUAL_PYTHON --require-native` without push/pull/hold
frames for a new default. The selector calls the native profile clock;
if unavailable, stop rather than silently use the old timing. For a verified
variable tempo grid, resolve the named native clock directly using
project MusicalTiming. Explicit authored frames are preserved, and existing
legacy fallback with unknown BPM or explicit old camera remains untouched.
The observed reference at 142 BPM yields 0/51/51/101 endpoints, 102 frames
and 920 fractional samples. Reference size and BPM are not defaults.
The creative approval applied to that exact clip; its fast temporal proxy
did not pass, so never claim all new clips are automatically qualified.
Keep actual native structure/detail ramps and motif caller-authored.

## Default smooth detail-following pan: camera first

Choose or propose target positions using actual low-resolution/accepted imagery,
then freeze independent time-domain quintic pan segments before generating
the final full-resolution fields. The default 37-frame window at 60 fps is a
physical duration, not a beat override; fit each window to the authored leg.
Retain authored locked target/pose and existing explicit historic
`raised-cosine-2beat-v1` / `raised-cosine-2beat-native-detail-v1` profiles
unchanged. Never trigger a stop/pan merely because a new depth is crossed.

Submit `--native-smooth-pan-request REQUEST.json` to the selector with exact
`fields` (native ordinal, zoom, nominal_bounds, full_bounds, output_size,
nominal_crop), `clock` (including new profile), `aspect` and optional
`peak_zoom`, `segments` ([start,end,dx,dy,power] in inward-leg frame/world
units), `handoff_zoom`. The native FR preflight includes all positive
fractional shutter samples/contributors and a dense 100-samples/frame sweep.
Use the returned selected sweep receipt and parent-aligned, outward-rounded
field requests; preserve exact nominal crops. If a wider root is needed,
request a real source rather than padding pixels. Generate both native
structure and detail over expanded real pixels; use the registered previous
full source and exact integer parent crop, not resized preview imagery.
Pass the selected receipt JSON path as `sweep_receipt` with exact
`parent_source_bounds` and `parent_source_size` in an expanded
`--native-fast-generation-request`. Use `sweep_receipt_sha256` in the
bounded display request. Geometry-only receipts never qualify or accept imagery.

If intentionally reusing existing expensive fields, set
`reuse_existing: true` and review the exact candidate. The first alternative
uses verified wide time-quintic-squared pan with pre=1.5/post=1 octaves and
16-frame mass at 60 fps (approved 20.02-frame example), followed only if
necessary by bounded C2 depth-Hermite with .6 endpoint interval, pre/post=.15
and mass 6 frames at 60 fps. Both require full positive contributor and dense
coverage and independent visual approval; otherwise use explicit expansion.
No silent legacy or clipped-field fallback. Re-prove the exact final
expanded geometry and all native actual source hashes before rendering.
Use the same 216° physical shutter, 2× oversampling, registered static taper,
model ramps, actual native resolution and single downsample.

## Full native generation defaults

The fast selector now exposes the named real tiled generation stage;
`--native-fast-generation-request REQUEST.json` invokes the native
RasterMoves `plan_native_fast_field` from verified actual parent source,
caller prompts/model identity/seeds, registered geometry and explicit
resource budgets. Requirement: available named native recipe; old Canny
`--native-layer-request` or a carried-in legacy proof is an explicit
historical route. Do not pass a legacy proof off as new native field proof.

Requested structure .05/.15/.25/.375/.50/.625/.75 plateau; exact native
mapping for first two uses .2 strength, 5 configured steps t199, static
new native residual .25/.75. Separate detail embedding
.50/.55/.60/.65/.70/.75 plateau, actual .5/2 steps/t499, guidance zero.
Both full-resolution stages use actual native 864 tiles, overlap minimum192,
distributed complementary coverage and explicit disk-backed budget;
global low-resolution guide is only an optional same-world semantic
condition. Existing learned parent CPU SPAN with contextual tile and
registered actual child crop, band .25–.40, gain1.35 unless explicitly
authorized otherwise. Independent review, unchanged native behavior,
and actual positive residual/receipt are compulsory.

Use native `create_native_fast_backend`, `learned_parent_tile`,
`structure_condition_tile`, `run_native_tile_batch`, and
`assemble_native_stage`; actual bounded dispatch only after live admission.
Detail needs actual reviewed full structure. Disk-backed whole-field
static residual and separable FFT avoid monolithic full-RAM arrays; preserve
the monolithic 64MP gate. Verify exact assembled native output, actual
geometry/temporal/visual admission and encoded source before declaring
acceptance. Use genuine actual receipt notifications.
At 4K output, actual nominal 7680×4320 and full field15360×8640 give
23×13=299 native tiles per pass, not an upscale-only preview or a
production quality claim. Caller prompts, target coordinates and actual
tempo remain authored; per-depth artistic exceptions are not defaults.

## Bounded integrated display at actual UHD/native field resolution

For the named new fast recipe, discover
`framerudiments.bounded_integrated.prepare_bounded_integrated_display`
before allocating a large actual native field stack. Use
`Tools/select_fast_ai_zoom.py ... --native-display-request REQUEST.json`
to call the actual native bounded budget planner for the exact registered
depths, stripe size and explicit disk/working-array limits. Request fields:
`fields` (actual ordered depth manifests with ordinal, zoom, nominal_bounds,
full_bounds, output_size, nominal_crop), `max_display_bytes`,
`max_working_bytes`, optional `stripe`. Geometry-only, not source acceptance.
Do not use the older disk workspace that loads whole-field float arrays
for UHD. Hold missing capabilities or resource budget; no silent fallback.

Supply actual accepted native field paths and SHA-256 vector separately,
real exclusive/live resource guard, explicit disk/working budgets. The
bounded compiler preserves global Lanczos support and exact historic
global reduced-area/cubic filter, field's own nominal crop taper, exact
backward Gaussian/cubic residual and immutable root. Raw uint8 display
files and stage receipts are distinct derivatives; changed source,
unmatched intent or stale profile must stop. The provider uses actual
native exposure/pose proof, all positive viewport coverage and striped
sampling, not fitted transition or whole float image. The approved named
profile uses **linear weighted RGB fractional exposure**; legacy explicit
profile retains squared-RGB integration. Recipe identity is in the proof.
For 4K use genuine true8K internal RGB8 and one final Lanczos downsample
via `render_output`; no resized preview, no new native calls during render.
Actual full-source native receipts, geometry, manual motif/transition
review and final encoded proof remain mandatory. A successful synthetic
strip/cache/budget proof is never actual production acceptance.

## Default bounded native field assembly

For actual structure and detail field assembly, call FrameRudiments `framerudiments.native_field_assembly.assemble_native_zoom_stage` with an actual per-stripe physical guard and the exact RasterMoves native stage receipt vector. Require the installed compatible `global-order-float32-quantized-stripes-v1` provider; no monolithic fallback or silent installation. RasterMoves owns the exact complementary overlap, globally ordered float32 sum and RGB8 quantization in at most 512-row stripes. A proven matched baseline/condition/native triplet uses the same pre-overlap static residual and retains all physical, native, hard geometry and temporal/visual checks.

At full 15360x8640 overscan the three float32 accumulators shrink from 4,777,574,400 bytes to at most 283,115,520 bytes. Full-size byte-equivalence and measured memory on one runtime support the method, not a universal memory threshold. Measure the actual current stage/runtime, preserve original model checks, exact source and failed receipts, and never resume an unmatched native intent or claim a successful source from a partial stripe. FrameRudiments remains the stage owner and publisher, not a duplicate RasterMoves implementation.
