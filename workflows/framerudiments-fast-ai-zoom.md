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

**Generation and registration are now required, not a display-only cure.**
For a new fast job, use this actual tested baseline and record shot-specific
model hashes, strength, prompt, seed, size and guide choices; never replace a
frozen job or silently alter the existing general plateau settings.

- Double the **linear world footprint** of each nominal child, not merely its
  pixel resolution. A nominal 1536² child has a generated 3072² overscan field.
  In the approved 64×→128× reference, the full child covers the previous
  64× parent viewport `[.4921875,.4921875,.015625,.015625]`, normalized
  `[x,y,width,height]`. The 128× nominal field is the central half of that
  world extent; its pixel crop is `[768,768,2304,2304]` in the 3072² output.
  The next child derives from that **accepted, unblended central crop only**,
  never a blended display, future-detail feedback, or a clipped patch.
- Condition the entire parent field using compatible **SD1.5 base +
  SD1.5 Canny ControlNet** with the native checker. Actual tested global
  768² field, base snapshot `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`,
  Canny snapshot `115a470d547982438f70198e353a921996e2e819`, seed2047,
  img2img .15, configured20 steps, observed timesteps [101,51,1] and three
  real ControlNet calls, Canny30/90, scale1.2, guidance4.5, safety [false].
  Record full exact per-run model/weight manifests; revision names alone
  do not prove actual loading. Different shot strengths require actual QA.
- Use RasterMoves 0.8.0 learned CPU 4x-SPANkendata ONNX fp32, model SHA-256
  `7478c40953a5902efd785ef1fe8e07a8bb7e7ee9b1977273550813ceefae6348`,
  tile192/overlap24/pad12 in the reference. Upscale the global structural
  field 768→3072, transport the registered geometry to the learned native
  1536→3072 baseline, keep the full field. Confirm correspondence before
  adding new detail.
- Apply **separate** SD Turbo, revision
  `b261bac6fd2cf515557d5d0707481eafa0485ec2`, CUDA FP16 actual model offload,
  Torch2.7.1+cu128, Diffusers0.39.0, reference prompt embedding .8, seed2035,
  .5 denoise/2 requested steps/actual timestep [499], 800px tiles with
  nominal overlap192 (edge-aligned minimum232 at3072), all25 completed.
  Filter residual detail to .25–.40 cycles/output-pixel (source Nyquist .25)
  and transport it into the registered baseline. Never attach the SD1.5
  ControlNet to SD Turbo; these are compatible but separate stages.
- Maintain full-viewport, scale-driven overlap and the same exact registered
  path on push and pull. Evaluate actual world coverage for every fractional
  camera sample **before** any nonzero child alpha. No clipped tile, recursive
  future feedback, unaligned dissolve, or patient alpha hiding an invalid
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

## Typed pre-render proof

The selector still never runs inference or modifies a project. A new fast
selection emits `generation` as the default recommendation, and
`render_preflight.ready_for_render_preflight: false` until actual evidence
is supplied via `--proof PATH.json`. The proof is a normalized per-shot
receipt (schema `workflowmoves.fast-ai-zoom-overscan-proof.v1`), **not a claim
that the historical raw renderer manifest already used this schema**.

- Copy the exact selector `camera` object; declare `nominal_px` (even square
  size), `same_registered_push_pull_path: true`, `recursive_feedback: false`,
  `unaligned_dissolve: false`, `scale_driven_full_viewport_blend: true`.
  Include `runtime_receipt` and `camera_path_receipt` for the actual verified
  renderer/runtime and authored continuous path.
- Every artifact reference is `{"path":"relative/to/proof.json","sha256":"FULL_64_HEX"}`.
  The selector read-checks bytes, rejects traversal or changed hashes, and
  checks PNG dimensions on the actual images. Store actual receipts and accepted
  crops in project-local bounded storage; no model download implied.
- `root`: `zoom`, `nominal_bounds`, `accepted_crop` PNG reference.
  `children`: consecutive `ordinal` starting1, doubled `zoom`,
  `full_bounds` identical to previous accepted nominal world rectangle,
  centered half `nominal_bounds`, exact `nominal_crop` pixel rectangle,
  `output_px` equal to twice nominal side on both axes, `output` and
  `accepted_crop` PNG refs, `parent_accepted_crop_sha256`, `central_crop_verified: true` and a
  hashed `crop_receipt`. Prior crop/output byte identities may not repeat. A child must
  reach the authored peak. Retain the actual crop extraction and comparison
  in the generation/registration receipts; the selector verifies declared
  lineage/dimensions, not a new independent pixel decode or crop computation.
- Each child has `structure` (base/controlnet families and full SHA-256
  identities, `whole_parent_field`, native checker ran/flagged,
  `global_px`, configured steps, strength, seed, Canny thresholds, conditioning
  scale, guidance, actual callback count and timestep list, `receipt` ref);
  `learned_baseline` (family SPAN, provider CPU, precision fp32,
  `model_sha256`, output side `output_px`, tile/overlap/padding, registered
  transport and receipt);
  `detail` (family sd-turbo, full model hash, provider CUDA/fp16, separate
  pass, no ControlNet, model offload, seed, denoise, prompt embedding strength,
  requested steps and observed timestep list,
  tile size and nominal/actual overlap, all/completed tile counts,
  detail band [.25,.40], receipt); and `qa` (actual accepted artist review,
  edge recall, forward/reverse correspondence and detail-band fraction,
  all/passed regions, actual QA receipt). Concrete field names are defined
  by the installed `Tools/fast_ai_zoom_preflight.py` validator. Reference
  numbers guide but do not fabricate a future receipt.
- `coverage`: exact `frame_count = push_frames + hold_frames + pull_frames`
  (omit pull as zero), actual hashed `receipt` and `frames` list in frame
  index order. Every frame has `frame`, `sharp`, `samples`. An exposure
  sample has `interval` 0/1/2, `offset_frames` within ±.3,
  positive `weight`, real `viewport` world rectangle and `alpha` map
  layer ordinal strings → nonnegative weights summing to 1. Require at
  least two distinct offsets per interval and total weights .26/.48/.26.
  Sharp apex (last push frame) and each authored hold frame must have one
  centred sample, interval null, weight1; every other frame uses exposure.
  No positive alpha unless the whole viewport lies within actual generated
  world coverage. Missing geometry, samples, artifact bytes or native proof
  fails closed. Plan coverage from the actual continuous path, not rounded
  frame images; verify decoded production frames again afterwards.

A deliberate creative fallback must explicitly record the artist's reason
with `--fallback-reason "..." `; that output remains not-ready and requires
separate actual preflight/evidence. Never automatically downgrade when
overscan, model compatibility or resources are unavailable. Keep authored
frozen jobs unchanged. No isolated preflight result certifies the final
encode or substitutes for reviewing source-bound native receipts.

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
