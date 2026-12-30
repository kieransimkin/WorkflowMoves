# Render with FrameRudiments

[Current launcher versions and verification](danceflow-runtime-versions.md)

Use [FrameRudiments](https://github.com/kieransimkin/FrameRudiments) for reusable
offline Shorts and lyric-visualiser rendering. Keep analysis in StemLab,
movement/recording playback in DanceRudiments and live web/WordPress motion in
DanceMoves. Preserve a historical generator when reproducing an approved film.

Start new renders with the project launcher and FrameRudiments 1.10.0.
[Verify the interpreter](danceflow-runtime-versions.md#check-the-new-renderer)
for direct Python and GPU jobs as well. Keep frozen and active jobs unchanged.

1. Identify and hash the exact authorised programme, canonical timing, artwork
   and font. Retain privacy, source rights, BPM/phase status, source sample rate
   and start-inclusive/end-exclusive bounds. Never infer canonicity from presence.
2. Reuse saved StemLab evidence. `stemlab.loops.v1` accepted-loop IDs can supply
   exact bounds; exploratory phrase candidates remain separate artist-reviewed
   explicit sample intervals. Pin any beat report, match report or N-D recording.
   For beat-driven edits, [bind a StemLab timeline](framerudiments-rendering-features.md#time-an-editable-transition-to-the-song)
   to the exact source audio. Choose the source, match, window and projection
   explicitly and keep creative approval separate.
3. Build `framerudiments.project.v1` with release-specific appearance. Use native
   named/table/composite/matched routes or recording files; keep original source
   offsets and recording capture limits. One beat is 64 native pips or 16 ticks.
   Pin scene-hook inputs too. New reusable mechanics belong in the package.
4. Run `plan`, then `preflight`, then `render` into distinct new directories.
   Read the single caption/cue frame ledger and signed quantisation errors.
   Check `audio.fade_seconds`: short derivatives default to .12 qsin; an approved
   raw seam uses 0, and visualisers/Canvas default to 0. The master stays unchanged.
5. Inspect encoded frame zero, every distinct lyric/scene state, adjacent cue
   frames, representative motion and the ending at native and phone sizes.
   Check official destination overlays/actual upload preview separately; a text
   rectangle does not establish platform safety. Listen to the encoded programme
   and repeated seam. Keep technical, creative and listening states distinct.
6. Retain exact source/render/manifest hashes, software identity, command/log,
   caption ledger, alpha bounds, full decode and CFR evidence. Publication and
   EPK reconciliation remain later actions under their own authorised workflows.

## Prepare 4K60 input video

For lower-rate or lower-resolution footage, follow the maintained
[4K60 input-video contract](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/prepare-video-4k60.md).
Verify the actual FrameRudiments interpolation and RasterMoves video interfaces,
source hashes and exact clocks. Compare processing order on a short real passage;
retain the selected source-to 60 fps map, aspect-preserving UHD treatment and
lossless handoff where needed. Keep editable words and native effects after
footage interpolation. Budget the complete batch, prepared-PNG limits and
physical capacity before freezing a scheduler-owned job. Encoded60 fps, visual
quality, artist approval and publication remain separate evidence states.

## Review lyric timing and revisions

Use [lyric timing review](lyric-timing-review.md) when the wording is known and
the timestamps are estimated or awaiting correction. For changes to a rendered
video, use [video revision](rendered-video-revision.md) to choose the audition,
check temporal dependencies and verify any retained footage and audio. The
`review-lyric-timing` and `revise-rendered-music-video` skills provide the
corresponding entry points.

### Preflight scene and lyric transitions

Author new music-synchronised transition and effect positions and spans in beats/ticks/pips by default where justified. Resolve the actual source/excerpt/repeat clock and encoded endpoints using [the musical timing contract](beat-timed-transitions-and-effects.md); keep explicit clock-time treatments, lyrics, physical exposure and frozen jobs unchanged.

Choose motion choreography and transitions during storyboarding by default. Specify each panel's timed movement and the handoff to the next panel, including changes within a continuous shot. Link every adjacent pair by ID. Cover scene, movement, lyrics, card exit and return, camera, props and effect tails where applicable. Record intentional holds and cuts. Recheck the join whenever timing or panel order changes.

Check the panel choreography and every applicable transition type in the
[animated storyboard contract](animated-storyboards.md) before starting a
production encode. Check the native 60 fps preview through the scene handoff,
lyric swap, lyric card disappearance and lyric card reappearance when applicable.
Compare consecutive encoded frames at the source cue, including the first
readable lyric frame, card fully absent and the next settled line. Reuse the
same cue mapping and settings in the production project.

### Preflight caption clears and gaps

Include a captioned frame, a clear or fully faded frame, and the next lyric
entry when calibrating a custom caption adapter. Include an instrumental
section or fade tail if it takes a different code path. In a FrameRudiments
compositor override, return an iterable of painted bounds. Return an empty
tuple or list when the adapter paints nothing. A `None` return reaches the
compositor's bounds collector and can stop an otherwise healthy full render.

Check the actual production adapter at the planned output dimensions and
temporal sampling. Require the correct caption before and after the gap,
no residual painted bounds in the clear state, and a passing bounded encode.
A preview drawn entirely inside a lyric line leaves this case untested.

### Plan title and lyric placement before making plates

For a new illustrated scene, choose the delivery aspect ratios and resolve
where text needs to stay readable through the proposed crop and camera motion.
Reserve quiet areas in the artwork and add the typography as its own layer.
Keep lyrics outside any distortion that makes them hard to read, unless the
brief calls for a specific processed treatment. Preflight long lines, the
opening title/artist/lyric combination, and motion extremes at delivery size
and phone size. Measure painted glyphs, stroke and shadow. For short-form
delivery, check each applicable placement's current overlay and exact native
preview. Reflow the portrait composition where a landscape crop loses
required content. Size the source plate for the maximum crop and push-in, and
record source upscaling separately from native output composition.

## Choose rendering and visualisation features

For new or materially revised offline work, review the complete current native
effect inventory through `framerudiments effect-controls` as well as `renderers`,
`sprites` and `visualisers`. Use
`Workflows/framerudiments-rendering-features.md` to consider all applicable
effects: artwork impacts/handoffs, Show Effects, Beat Prism, Relight the Set,
Type Choreography, Performance Score, trusted ISF generators/filters/transitions,
audio/stem/MIDI views, sprite groups, chained particles, graph/material/3D,
temporal and full-frame feedback routes. Select complementary effects wherever
they serve the scene; record their purpose, inputs, controls, order and timing.
Readability and deliberate holds remain creative choices, not reasons to skip
the catalogue review. No full-library render, paid generation or model download
is implied.

Use `Workflows/animated-storyboards.md` for playable native storyboards at 60 fps
or higher, with source-timed lead/landmark/hold/recovery, fractional movement and
an effect opportunity ledger. Carry the selected effects into production,
revision and exact encoded verification. Pin native contracts, optional engines,
seeds/history and assets; preflight the actual route and inspect decoded motion,
lyric clarity and safe regions. Use DanceMoves for live effects and playback.
[Feature guide](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/framerudiments-rendering-features.md) ·
[Animated storyboards](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/animated-storyboards.md).

Retain the reusable production details in
`Workflows/framerudiments-production-handoffs.md`: cumulative creative briefs,
matched intensity/quality auditions, native per-layer caches, note/MIDI/OSC
evidence, storage waits and resumable OS-owned jobs, frame/cue QA and practical
Short-form repairs. Keep deployment paths and private campaign evidence local.
[Portable production lessons](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/framerudiments-production-handoffs.md).

Portable CLI examples (replace paths with pinned authorised inputs):

```sh
framerudiments plan release/project.json --output release/plan.json
framerudiments preflight release/project.json --output release/preflight --ffmpeg /path/ffmpeg
framerudiments render release/project.json --output release/render --ffmpeg /path/ffmpeg
```

## Diagnose motion and effect visibility

Use `Workflows/render-motion-diagnosis.md` or `diagnose-rendered-video-motion`
when the encoded cadence passes but a layer looks stepped, flickery or
smeared. For a missing effect or hidden foreground, use the
[visualiser routing checks](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/rendered-video-verification.md#prove-visualiser-routing-in-the-encoded-output)
to identify pre-effect, post-effect and decoded checkpoints.

## Choose foreground or operating-system render ownership

Classify the render once before production encoding. Use an operating-system
scheduler or service only when the deliverable is a full-length video or a
representative bounded preflight predicts more than 15 minutes. Keep every other
render inside the active Codex session. High-quality settings, a duration over
FrameRudiments' 30-second chunk threshold, or the availability of a scheduler do
not make a render a background job.

Estimate wall time from named evidence: representative sequential composition
seconds per frame multiplied by the complete frame count, plus observed or
conservatively bounded encoding, assembly and required QA overhead. Retain the
calibration range, arithmetic, estimate, threshold comparison and decision. If
evidence is insufficient, perform a bounded calibration inside Codex first. Do
not migrate, restart or duplicate a live render when a later ETA changes;
reconsider ownership only at a safe new-attempt boundary.

FrameRudiments 0.4.14+ writes atomic `render-progress.json` and flushes a stderr
heartbeat every 10 seconds by default, including while one expensive frame is
still composing. Inspect its state, phase, active/completed/finalized frames and
provisional ETA without controlling the worker. Use `--progress-seconds` for a
different bounded cadence. Poll only that one file, no faster than the configured
heartbeat; do not recursively scan frame, chunk or QA directories while a render is
active. Progress is liveness evidence, not completion or QA.

### Use a separate fast working cache when final storage is contended

FrameRudiments 0.4.14+ accepts `--work-cache` (or
`FRAMERUDIMENTS_WORK_CACHE`) with a required `--reserve-gib` complete peak
estimate. Prefer a fast physical device separate from the final destination when
that destination is contended. Keep this reusable workflow deployment-neutral;
the owning project's local instructions select the actual path.

The cache route hash-verifies checksum-pinned inputs before frame rendering,
writes all high-I/O render/effect/chunk/analysis/QA artifacts in cache, completes
technical QA there, then copies the tree to hidden final-side staging. Every
file's size/hash must match before the final directory appears. FrameRudiments
physically reserves the declared payload plus 2% at both locations, releasing
each payload only as replacement bytes are written and retaining both margins
through final verification.

Use `framerudiments cache-status --work-cache PATH --expect-empty` before
unrelated work and after handoff. Successful jobs remove their cache. Interrupted
jobs retain evidence/recovery state but release reservations; inspect ownership
and resume state rather than deleting them. During active work, read only
`work-cache.json` and `render/render-progress.json` at their heartbeat cadence.

After an interrupted encode, failed assembly or failed verifier, follow
[encoded video verification](rendered-video-verification.md#recover-only-the-failed-stage).
An all-frames-encoded progress report can precede assembly and QA failure.

For a qualifying background job, verify Task Scheduler/service ancestry and
retain the task identity, launch time, run directory, worker PID, frozen inputs,
state/log paths and ordinary storage/resume/QA evidence. `Start-Process`, a hidden
window or a detached label is not proof of independent ownership. Existing live
jobs keep their current owner until their documented safe boundary.

![Generated FrameRudiments sequential chunk architecture](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/main/docs/media/chunked-rendering.svg)

*Generated architecture diagram. It explains the sequential recovery path used
by qualifying background jobs; saved ancestry and progress receipts are the
evidence for a particular run.*

Use a trusted Python scene hook only for release-owned drawing. It receives the
shared frame/source/output/beat/lyric/cue context; do not add another scheduler,
native sampler or encoder. Validate its custom bounds, occlusion and collisions.
Update the README/tests and submit a canonical PR for a demonstrated shared gap.

Use the owning project's configured FrameRudiments launcher and isolated runtime;
packages, deployment paths and private media are not bundled in this workflow
archive. Follow that project's local runtime guide.


Modular rudiment layers use `type: "rudiment"` with `renderer: "particles"`,
`"bars"`, `"waveform"`, `"path"` or `"spectrum"`. The views share named, table,
matched, composite and recording motion adapters; a trusted Python registry
adds renderers without another clock or encoder. History is frame-addressed
and viewports are bounded. `framerudiments renderers` lists the built-ins;
`demo --rudiments` shows the four general views.

Spectrum views consume calibrated saved StemLab Fourier recordings, recover
RMS/dBFS from gain/normalization metadata, respect silent bands and export
dominant/local peaks and peak holds to a hashed per-frame JSONL sidecar. Peak
frequencies are band ranges, and hold uses bounded observed-frame history;
neither is an exact-pitch or audio true-peak claim. The optional `demo --spectrum`
uses StemLab 1.6+ to analyse a synthetic sweep; ordinary saved-recording rendering
does not import StemLab. See the canonical
[renderer API](https://github.com/kieransimkin/FrameRudiments/blob/main/docs/rudiment-renderers.md)
and [spectrum contract](https://github.com/kieransimkin/FrameRudiments/blob/main/docs/spectrum.md).

Optional ordered `effects` stages use Butterchurn 2.6.7 and projectM 4.2-dev
at exact source `349b7cc2db312d47cef6be24c6856ced6643a385`. Both process the
complete composed frame, including captions, lyric art, DanceRudiments-moving
sprites and beat-animated atlases, before encoding. Choose either engine or a
chain with original feedback, kaleidoscope and Julia-distortion presets.
Read the canonical [visualiser setup and contract](https://github.com/kieransimkin/FrameRudiments/blob/main/docs/visualisers.md).
Use `visualisers` to inspect pins and explicit `effects-setup` to provision a
runtime. Preserve exact output clocks and PCM from the same trim/repeat/fade
chain as the soundtrack. Retain preset/runtime/bridge hashes and cleanup
receipts. Feedback is sequential; recreate/replay to seek. GPU pixels vary by
driver, and pre-effect text bounds do not prove final legibility or safe zones.
Verify real shader/glyph/sprite feedback and encoded output; keep optional
engine setup, licences and trusted executable presets explicit.
