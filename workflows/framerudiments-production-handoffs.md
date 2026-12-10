# Carry local video-production lessons into the shared workflow

Use this with [rendering](framerudiments-rendering.md),
[effect selection](framerudiments-rendering-features.md) and
[animated storyboards](animated-storyboards.md). These portable contracts retain
useful local authoring lessons without shipping campaign masters, unpublished
art, machine paths, private reports or production scripts. Verify the current
release and the exact runtime; the reviewed baseline is FrameRudiments 1.0.0.

![Actual native compositor comparison with independent layer-cache redraw counts](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.38/docs/media/layer-cache-native.png)

[Play the native 60 fps layer-cache demonstration](https://kieransimkin.github.io/FrameRudiments/layer-cache/).
This labelled synthetic example shows a changed layer being redrawn while other
layers are reused. Its decoded reference comparison is software evidence, not a
guarantee of latency or creative acceptance for a different project.

## Keep one cumulative brief from audition to final

Before auditioning, pin the authorised master and sample interval, canonical
lyrics/cues, dimensions, frame rate, codec/pixel format, typography, palette and
required effects. Give each creative amendment a stable ID, layer, authority,
state and review artifact. Each new candidate inherits every still-required or
approved choice. Compare the brief with the prepared project before encoding;
a narrow colour change must not silently remove an accepted particle, flame,
lyric action or section change. Keep implementation labels in reports rather
than putting them on the artistic picture.

Use a bounded audition matrix against the same source interval. Establish the
composition; compare native effects/presets; compare appropriate material routes;
then combine distinct motion roles and actual saved audio evidence where useful.
These are stages to adapt, not mandatory effect counts. Record selected and
rejected candidates and their exact controls. Keep separate parameter roles for
background detail, camera/subject movement and readable text. Follow the complete
effect opportunity ledger so new 1.0 families receive consideration too.

Pin cleared font bytes/licence and inspect both long and short canonical lines
at delivery and phone size before locking type. Check fill, pigment, stroke,
bevel/shadow, counter clarity, line bounds and the generated lyric carrier.
Preserve per-word marker onset, hop/landing, scale and particles independently
of line-background styling. Give replaceable lyric objects a complete entrance,
readable hold and exit; clear their owned bounds before an overlapping successor
obscures them. Preserve literal artist-name word gaps rather than hand-spacing
every character.

For asset-led movement, retain an approved hashed base and coherent alpha. Split
parts when they need independent action; bind pivots, emitters and attachment
points so a flame, spray or particle origin follows its transformed parent.
Check reference identity, silhouette and edge quality before adding motion.
Do not bake native effects or editable lyrics into a generated plate.

## Audition interactions and feedback, not isolated settings

Record section-to-preset/effect maps and their transition windows. Keep any
history-dependent engine advancing through inactive sections when the later
look needs that history; visibility changes do not imply reset. Declare which
artwork, glyph, sprite or procedural source enters each feedback stage, at which
source cue, for how long, and whether it also remains in the clean final overlay.
A bar-start injection and a departing-lyric gap injection are different events.

Before restarting an expensive sequential render for an intensity change,
compare representative dark, medium and bright presets from their true scene
origins. Capture matched frames before return, at onset, during rise, at peak,
during fade, at the last direct feed, after cutoff and in residual history.
Measure clipping as a guard, then inspect the actual encoded pixels and playback.
Equal numeric mix does not imply equal perceived intensity across presets;
mean luminance cannot replace visual or flash review.

Compare quality settings with source interval, duration, dimensions, frame rate
and effect stack held constant. Vary one family at a time: spatial samples,
temporal samples/shutter, streak length or final antialiasing. Pad before rotated
directional blur and crop after restoring output orientation; reject diagonal
wedges and transparent corners. Distinguish a native high-resolution composition
from an upscaled preview, and a stronger codec preset from denser composition.

## Reuse layers without confusing caches with deliverables

Use the native independent layer cache for supported layers. Editor snapshots
and native refinements can share admitted entries; repeated CLI auditions can
share a dedicated private directory:

```sh
framerudiments preflight release/project.json --output release/preflight-look2 --layer-cache release/.layer-cache --ffmpeg /path/ffmpeg
framerudiments render release/project.json --output release/render-look2 --layer-cache release/.layer-cache --ffmpeg /path/ffmpeg
```

Keep it outside every output and ignore it in the owning project. Native keys
include configuration, consumed pins, source sample, quality and implementation.
Unchanged raw layers may be reused while transforms, masks, routing and graph
effects recompose in the documented order. Legacy canvas text can depend on its
backdrop; custom hooks and sequential fluid state can bypass reuse. Retain
validation/final-frame gates and exact encode QA. Compare `--no-layer-cache` when
needed; a hit need not improve latency on contended storage.
[Layer-cache contract](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/layer-frame-cache.md).

## Choose materials, notes and captured performance deliberately

| Local production need | Shared native contract and evidence |
| --- | --- |
| Photographic fire, drawn flames, fluid, volume or a baked simulation | Choose among pinned footage, atlas sprites, deterministic 2D buoyant fluid, OpenGL volume, Blender Mantaflow and legacy stylised fire. Keep backend, source/licence, seed, parameters and cleanup distinct; use native burn/freeze and ice where appropriate. A successful render is not a combustion measurement. [Natural materials](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/natural-materials.md). |
| Website-like fog/snow or native water/rain | Use supported material layers with an explicit reference viewport/DPR, seed/count, opacity/blend and source-clocked drive windows. Preserve an edited source's documented weather offset without adding it twice to a master excerpt. Verify shared wind, depth, refraction and lighting in the actual encode. [Weather](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/weather.md), [water/rain](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/water-and-rain.md). |
| High-resolution particles or a clean spectrum | Use native `raster_scale` for particle stamp size, rather than merely enlarging the viewport or upscaling an encode. Pin calibrated FFT/peak data; keep labels and spectrum grid independent (`style.grid: false` where supported). Native band peaks are not exact pitch or true-peak measurements. |
| Instrument, arrangement and score views | Pin `framerudiments.note-timeline.v1` to the exact audio source/window. State the MIDI alignment offset, including zero. Sustain end differs from key release. Bind reviewed pitch/lane, part, string/fret or score/glyph maps to the note-file hash and rebind after edits. A highway is not inferred fingering or scored gameplay. New 1.0 views use the same evidence discipline. [Note suite](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/note-suite.md). |
| Finite OSC or MIDI control performance | Pin the native take, source/clock/graph identity, numeric target bounds and expiry. Capture explicitly opens and closes its owned socket/device; ordinary file replay opens neither. Keep a qualified capture companion separate from the normal renderer and preserve the native take-count/precedence contract. [OSC](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/osc-controls-m15.md), [MIDI](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/midi-controls-m15.md), [Performance Score](https://github.com/kieransimkin/FrameRudiments/blob/v1.0.0/docs/performance-score.md). |

MIDI note import/replay and native device capture are different capabilities.
The reviewed native RtMidi route uses its qualified official binary on supported
Python 3.11/3.12 capture hosts; do not source-build it into the normal 3.13 renderer.
Metadata, virtual-port proof and physical-controller acceptance stay distinct.
An OSC capture is a bounded explicit loopback route, not authority to expose a
LAN service. Inspect current tagged capture/API contracts before opening input.

## Own, pause and resume a long production run

Use an OS-owned scheduler/service for a full-length film or a representative
estimate above 15 minutes; ordinary bounded auditions stay inside the active
session. Keep the shared native renderer and a release-owned parameter adapter.
Verify actual scheduler ancestry, worker creation identity and frozen inputs.
Expose validation, monitoring and explicit inspected resume; a hidden window,
new process or detached label alone is not independent ownership.

Reserve the measured complete peak plus 2%, including retained scene output and
assembly copies, with normal encoder/checkpoint headroom. Use the native cache/
reservation route once; do not double-reserve the same payload through competing
wrappers. Keep reservations and their calibration in frozen job inputs. A failed
allocation is a preflight hold before composition, and retained interrupted bytes
remain separate from a new attempt's capacity calculation.

For storage waits use native 0.4.57+ behaviour (included in 1.0): pause, preserve
source clock, quality, seeds and finalized chunks, recheck capacity every
300 seconds and resume when admitted. `paused`/`waiting for disk space` and
heartbeats prove a wait, not completion. Do not turn an unrelated encoder error
into a disk-wait retry. A compatibility guard for an older frozen job must qualify
and release only its owned suspension; do not hotpatch or migrate a live render.

Keep the working cache separate from the final destination when appropriate.
Hash-verify staged inputs and the complete final-side promotion before delivery.
Run `cache-status --expect-empty` at handoff; inspect retained ownership instead
of deleting another attempt. Relocate only an authorised stopped job through
the native source-bound contract and verified contiguous chunk receipts.

Keep default sequential cue-aware chunks above 30 seconds. This threshold does
not make a job a background render. On resume verify the immutable contiguous
prefix, replay history without re-encoding it and encode the missing suffix.
Check complete decode/timestamps per chunk and decoded pixels on both sides of
every join; mux the canonical audio once. Never split feedback into arbitrary
parallel frame ranges. A pre-rendered lossless backplate or reduced internal
effect surface needs an explicit reviewed contract, not a silent quality change.

Give validation-only and preflight-only modes machine-readable completion
receipts with input/project hashes, counts, time and captured exit. Images and
intermediate files alone do not prove the mode completed. Use PID/nonce locks
and actual process checks before starting another competing production render.
Keep attempt-specific outputs, preserve partials and error chains, and retain an
append-only recovery record. New error signatures permit diagnosis; automatic
recovery needs an independently verified bounded remedy and retry limit.

## Verify and hand off the exact output

Inspect structured native health and matching successful manifest/hash before
presenting a technically reviewable candidate. Keep technical QA, sampled visual
checks, continuous watching, attended listening and artist approval distinct.
Use [encoded verification](rendered-video-verification.md) rather than guessing
success from a directory, an MP4 or all-frames-encoded progress. Show the exact
eligible candidate promptly while remaining review continues.

For a large lyric/cue ledger, batch FFmpeg frame-selection expressions within
the parser's limits rather than joining hundreds of `eq(n,frame)` terms. Verify
the capture count and source-frame labels for every batch; preserve a failed QA
attempt before retrying. Keep whole-file decode, every-frame cadence, soundtrack
mapping, duration and final hash as separate required evidence.

For portable derivative timing, retain source/output coordinates and signed
quantisation error. On a fixed grid, one DanceMoves tick is `3.75 / BPM` seconds
and one beat is `60 / BPM`; native DanceRudiments has 64 pips per beat. Use the
accepted variable-tempo map when present. Record the half-frame tie rule and
stable ordering of simultaneous events; never move accepted audio/cues to hide
frame rounding. A seamless loop needs actual endpoint playback/listening and
matching motion phase, not just equal duration or a rounded frame count.

Use the [portable platform-layout guide](platform-media-layout.md) to plan
quiet text space, distinct named covers and current native crops/overlays before
generation, then inspect the exact moving encode and saved destination.

## Short-form repairs retained from local practice

- **A photographic still barely moves on a phone.** Choose an observable bounded
  camera/subject action and oppositional parallax where appropriate. Local tests
  used modest scale travel, tens of pixels and sub-degree roll; these are starting
  hypotheses, not universal settings. Keep fractional sampling, crop coverage,
  fixed reading space and loop phase, then inspect decoded quarter/half-cycle
  and endpoint frames plus normal-speed phone playback.
- **Photographic artwork and diagram overlays clash.** Preserve lighting,
  perspective and material language across the environment and composited parts.
  Generate or source coherent plates/parts as the selected treatment needs;
  deliberate collage remains valid. Label generated imagery accurately and
  version a rejected candidate's replacement.
- **An older FFmpeg option or drive-colon filter path fails.** Prefer the native
  renderer. For a necessary reviewed adapter, inspect the actual FFmpeg version
  and help, retain the graph, pass supported arguments without shell interpolation,
  and use unambiguous filter paths. Exit zero still needs encoded verification.
- **Punctuation corrupts in a legacy ASS route.** Preserve canonical UTF-8 words,
  inspect font/encoding/transport and check affected characters in decoded frames.
  Do not silently replace canonical text with corrupted output or strip punctuation
  to hide a renderer fault; any display derivative needs its own explicit review.
- **A project launcher is blocked by host execution policy.** Use the supported
  invocation for the exact reviewed script with applicable authority. Preserve
  machine-wide policy and verify artifacts independently of launcher output.

FrameRudiments development also retains its focused-test/temporary-directory
discipline: preflight the exact interpreter, sandbox and authorised output parent;
run the smallest relevant tests through the current maintained runner and verify
cleanup. Keep temporary roots project-owned where required by the owning project.
Full package/host matrices belong to mandatory exact-source CI. Do not infer that
the native Windows runner's default profile path meets a different project's
storage policy without checking it.

Public examples linked above replace private campaign screenshots. No private
song, machine runtime or running-job state is included in this shared guide.
