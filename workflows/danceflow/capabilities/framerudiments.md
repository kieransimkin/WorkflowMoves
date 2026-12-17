# FrameRudiments: capability and package reference

For new work use [v1.10.0](https://github.com/kieransimkin/FrameRudiments/releases/tag/v1.10.0). See [all release versions](index.md) and verify the installed runtime. Older audits below retain their original source references.

Use the [editable effects and beat transitions](../../framerudiments-rendering-features.md#time-an-editable-transition-to-the-song) and [AI detail without zooming](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/ai-redetail.md) with the [1.10.0 source](https://github.com/kieransimkin/FrameRudiments/tree/ce7965f1cf8c90ef102cd7edd333ab14cb69d836). Keep approved jobs on their recorded runtimes.

The 13 December 2026 authoring review used **1.5.2**, source
[`4e53363157db0d79fe42a08823fc976027424be7`](https://github.com/kieransimkin/FrameRudiments/tree/4e53363157db0d79fe42a08823fc976027424be7).
Use the [complete current effect-selection guide](../../framerudiments-rendering-features.md)
and [playable storyboard workflow](../../animated-storyboards.md), then inspect
the selected runtime's `effect-controls` sections and tagged native contracts.
This source/catalogue audit does not establish optional-host or song acceptance.
The dated 0.4.7 material below is a historical reference, not the current feature ceiling.

Audited 23 October 2026: **v0.4.7**, exact source [`abf7217bb8199b1d091b7d109ddea06484ae249f`](https://github.com/kieransimkin/FrameRudiments/tree/abf7217bb8199b1d091b7d109ddea06484ae249f). This is a dated source/documentation audit, not installed-runtime or end-to-end acceptance. [Check current releases before use](../workflows/release-preflight.md).

## Choose rendering and visualisation features

For new or materially revised offline work, review the complete current native
effect inventory through `framerudiments effect-controls` as well as `renderers`,
`sprites` and `visualisers`. The reviewed baseline is FrameRudiments 1.5.2;
verify the actual runtime and current official release. Use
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

## Current README feature routes

The following links retain the historical 0.4.7 snapshot; use the 1.0 guide above for current authoring.

- [Complete x264 preset range](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#complete-x264-preset-range)
- [Palette-controlled high-detail feedback](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#palette-controlled-high-detail-feedback)
- [Five fire methods and ice](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#five-fire-methods-and-ice)
- [Complete preset portraits and contact sheets (development)](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#complete-preset-portraits-and-contact-sheets-development)
- [Controlled sound-response analysis](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#controlled-sound-response-analysis)
- [Pinned visual-analysis releases](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#pinned-visual-analysis-releases)
- [Before every new workflow](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#before-every-new-workflow)
- [Install and run](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#install-and-run)
- [Capabilities](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#capabilities)
- [Project format](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#project-format)
- [Variable-tempo synchronisation and word subtitles](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#variable-tempo-synchronisation-and-word-subtitles)
- [Rich lyric typography and word-following particle sprites](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#rich-lyric-typography-and-word-following-particle-sprites)
- [Particle and smoke emitters](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#particle-and-smoke-emitters)
- [Image-backed Rudiment renderers: 52 additional options](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#image-backed-rudiment-renderers-52-additional-options)
- [Solid 3D meshes and atmospheric rendering](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#solid-3d-meshes-and-atmospheric-rendering)
- [Layer-selective Butterchurn/projectM feedback](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#layer-selective-butterchurnprojectm-feedback)
- [Per-element and full-frame post-render effects](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#per-element-and-full-frame-post-render-effects)
- [Maximum-quality rendering enabled by default](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#maximum-quality-rendering-enabled-by-default)
- [High-quality antialiasing and motion blur](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#high-quality-antialiasing-and-motion-blur)
- [Full-frame MilkDrop effects, including lyrics and animated sprites](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#full-frame-milkdrop-effects-including-lyrics-and-animated-sprites)
- [Explore and profile the preset library](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#explore-and-profile-the-preset-library)
- [Visualisation Atlas and public gallery](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#visualisation-atlas-and-public-gallery)
- [Pinned visual-analysis releases](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#pinned-visual-analysis-releases-1)
- [Efficient preset descriptions (new recommended analysis entry point)](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#efficient-preset-descriptions-new-recommended-analysis-entry-point)
- [Full visualiser preset analysis — PrismMoves and PixelCue](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#full-visualiser-preset-analysis--prismmoves-and-pixelcue)
- [Controlled sound-response analysis](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#controlled-sound-response-analysis-1)
- [Compositing and the authoring workspace](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#compositing-and-the-authoring-workspace)
- [Native rangoli drawing and clean projectM backgrounds](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#native-rangoli-drawing-and-clean-projectm-backgrounds)
- [Evidence and limits](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#evidence-and-limits)
- [Development](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#development)
- [Source, contribution and releases](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md#source-contribution-and-releases)

## Source documentation and examples

- [`README.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md)
- [`docs/ECOSYSTEM.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/ECOSYSTEM.md)
- [`docs/FrameRudiments-PATCH_WORKFLOW.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/FrameRudiments-PATCH_WORKFLOW.md)
- [`docs/annular-modulation.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/annular-modulation.md)
- [`docs/authoring-workspace.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/authoring-workspace.md)
- [`docs/beat-alignment.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/beat-alignment.md)
- [`docs/bounded-preflight.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/bounded-preflight.md)
- [`docs/controlled-audio-response.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/controlled-audio-response.md)
- [`docs/expanded-effects.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/expanded-effects.md)
- [`docs/extraction.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/extraction.md)
- [`docs/full-preset-analysis.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/full-preset-analysis.md)
- [`docs/hybrid-preset-analysis.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/hybrid-preset-analysis.md)
- [`docs/keyframed-mattes.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/keyframed-mattes.md)
- [`docs/media/demo-transcript.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/media/demo-transcript.md)
- [`docs/media/rangoli-transcript.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/media/rangoli-transcript.md)
- [`docs/multi-stem-modulation.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/multi-stem-modulation.md)
- [`docs/music-reactive-3d.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/music-reactive-3d.md)
- [`docs/natural-materials.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/natural-materials.md)
- [`docs/particle-smoke.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/particle-smoke.md)
- [`docs/phase3-compositing.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/phase3-compositing.md)
- [`docs/preset-behaviour.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/preset-behaviour.md)
- [`docs/preset-profiling.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/preset-profiling.md)
- [`docs/project-format.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/project-format.md)
- [`docs/projectm-local-runtime.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/projectm-local-runtime.md)
- [`docs/quality-effects.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/quality-effects.md)
- [`docs/rangoli.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/rangoli.md)
- [`docs/rich-lyric-effects.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/rich-lyric-effects.md)
- [`docs/rudiment-renderers.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/rudiment-renderers.md)
- [`docs/scoped-post-effects.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/scoped-post-effects.md)
- [`docs/solid-spatial-renderers.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/solid-spatial-renderers.md)
- [`docs/spatial-renderers.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/spatial-renderers.md)
- [`docs/spatiotemporal-supersampling.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/spatiotemporal-supersampling.md)
- [`docs/spectrum.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/spectrum.md)
- [`docs/sprite-visualisations.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/sprite-visualisations.md)
- [`docs/stem-sources-and-masks.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/stem-sources-and-masks.md)
- [`docs/variable-bpm-word-subtitles.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/variable-bpm-word-subtitles.md)
- [`docs/visualisation-atlas.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/visualisation-atlas.md)
- [`docs/visualisation-coverage-matrix.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/visualisation-coverage-matrix.md)
- [`docs/visualiser-routing.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/visualiser-routing.md)
- [`docs/visualisers.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/visualisers.md)
- [`docs/workflow-media.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/docs/workflow-media.md)

## Package evidence

- [`README.md`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/README.md) — SHA-256 `36c1ac7040b96577ee40fb4213d25a8de41bb198cd15eea0ab5f8c86556307f9`.
- [`pyproject.toml`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/pyproject.toml) — SHA-256 `72dba3cb24b24247d4d5ab72a5f5ae1ee8dcd7a61c687a7ffea416ee3ee70a46`.
- [`MANIFEST.in`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/MANIFEST.in) — SHA-256 `99beaa0d13b7488d05d12fe3c540ea70ed90e33aede8ed53478136a02ce8e773`.
- [`LICENSE`](https://github.com/kieransimkin/FrameRudiments/blob/abf7217bb8199b1d091b7d109ddea06484ae249f/LICENSE) — SHA-256 `2ca47a9e05d98bdaf0372db842321f5a2b34f580a1794eb7a62aa0a72b6f27ae`.

Package files were read at the pinned source. Published distributions, installed identity, working host examples, rights and reviewed output require their own verification.

## Historical detailed reference

The following older index is retained for detailed routes. Its earlier version is historical; the audited source links above identify current documented availability.

# FrameRudiments: complete capability reference

Inspected stable source: [v0.4.1](https://github.com/kieransimkin/FrameRudiments/releases/tag/v0.4.1), commit `8ddbf6ea80ea447f467019f176610a763770a87a6`. This is a dated baseline; [check current releases before every new workflow](../workflows/release-preflight.md).

## Choose and use a route

| Goal | Supported route and evidence |
|---|---|
| Plan and render | Use the full compositor workflow: exact source/excerpt/phase clocks, hashes, frame ledger, preflight, encoded render and separate visual/listening review. |
| Compose the full feature set | Choose native or saved movement, every renderer family, sprites/atlases, rich line/word lyrics, particles, 3D meshes, style modulation, stem drivers, mattes, keyframes, displacement and post effects. |
| Route feedback and clean overlays | Select per-element feeds and windows, intermediate stage injections and final overlays. Replay sequential Butterchurn/projectM history; pin runtime, preset and source identities. |
| Author and profile | Use the released shared-timeline authoring UI for export-only drafts; use temporal-first PixelCue/PrismMoves preset profiling, bounded semantic budgets and saved-report replay. Source helper scripts ship separately from the wheel. |
| Render native rangoli petals | Use the `rangoli` renderer or `demo --rangoli`: independent scale, rotation and lift axes, explicit halo/stroke bounds, transparent fills and optional glow. Compose the texture-free projectM background through existing routing so petals and lyrics remain clean overlays. |
| Measure controlled audio response | Use `Run-ControlledPresetAnalysis.ps1` or `controlled_preset_analysis.py` for tone/noise/silence probes, deterministic sample clocks and evidence-linked response comparisons. A synthetic response profile is renderer evidence, not music analysis or a listener judgement. |

Read [the full compositor workflow](../workflows/framerudiments-complete.md) for the feature/configuration/verification map, authoring and exact CLI sequence.

## Released reference coverage

Each entry links to the exact released explanation, options, example or limitation. These are documented capabilities, not a claim that every option was run on this computer. Review the relevant source before configuring it.

- [Native rangoli petals and actual synthetic video](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rangoli.md) — `docs/rangoli.md`.
- [Controlled audio-response profiling](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/controlled-audio-response.md) — `docs/controlled-audio-response.md`.

- [Pinned visual-analysis releases](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#pinned-visual-analysis-releases) — `README.md`.
- [Efficient preset descriptions (new recommended analysis entry point)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#efficient-preset-descriptions-new-recommended-analysis-entry-point) — `README.md`.
- [Full visualiser preset analysis — PrismMoves and PixelCue](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#full-visualiser-preset-analysis--prismmoves-and-pixelcue) — `README.md`.
- [Particle and smoke emitters](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#particle-and-smoke-emitters) — `README.md`.
- [Variable-tempo synchronisation and word subtitles](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#variable-tempo-synchronisation-and-word-subtitles) — `README.md`.
- [Rich lyric typography and word-following particle sprites](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#rich-lyric-typography-and-word-following-particle-sprites) — `README.md`.
- [Maximum-quality rendering enabled by default](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#maximum-quality-rendering-enabled-by-default) — `README.md`.
- [Layer-selective Butterchurn/projectM feedback](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#layer-selective-butterchurnprojectm-feedback) — `README.md`.
- [Solid 3D meshes and atmospheric rendering](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#solid-3d-meshes-and-atmospheric-rendering) — `README.md`.
- [Install and run](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#install-and-run) — `README.md`.
- [Capabilities](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#capabilities) — `README.md`.
- [Project format](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#project-format) — `README.md`.
- [Evidence and limits](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#evidence-and-limits) — `README.md`.
- [Development](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#development) — `README.md`.
- [Source, contribution and releases](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#source-contribution-and-releases) — `README.md`.
- [Full-frame MilkDrop effects, including lyrics and animated sprites](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#full-frame-milkdrop-effects-including-lyrics-and-animated-sprites) — `README.md`.
- [Explore and profile the preset library](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#explore-and-profile-the-preset-library) — `README.md`.
- [Visualisation Atlas and public gallery](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#visualisation-atlas-and-public-gallery) — `README.md`.
- [Image-backed Rudiment renderers: 52 additional options](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#image-backed-rudiment-renderers-52-additional-options) — `README.md`.
- [Per-element and full-frame post-render effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#per-element-and-full-frame-post-render-effects) — `README.md`.
- [High-quality antialiasing and motion blur](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/README.md#high-quality-antialiasing-and-motion-blur) — `README.md`.
- [Annular visualisations, gradients and native Rudiment modulation](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#annular-visualisations-gradients-and-native-rudiment-modulation) — `docs/annular-modulation.md`.
- [Circular and annular renderer catalogue](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#circular-and-annular-renderer-catalogue) — `docs/annular-modulation.md`.
- [Geometry parameters (annular renderer `style`)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#geometry-parameters-annular-renderer-style) — `docs/annular-modulation.md`.
- [Shared colour pipeline: available to **all 101** built-ins](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#shared-colour-pipeline-available-to-all-101-built-ins) — `docs/annular-modulation.md`.
- [Named and custom palettes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#named-and-custom-palettes) — `docs/annular-modulation.md`.
- [Gradients](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#gradients) — `docs/annular-modulation.md`.
- [Universal numeric visual parameters](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#universal-numeric-visual-parameters) — `docs/annular-modulation.md`.
- [Modulation from an independent DanceRudiment](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#modulation-from-an-independent-dancerudiment) — `docs/annular-modulation.md`.
- [Research and design choices](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#research-and-design-choices) — `docs/annular-modulation.md`.
- [Test and publication](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/annular-modulation.md#test-and-publication) — `docs/annular-modulation.md`.
- [FrameRudiments Phase 5 authoring workspace](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/authoring-workspace.md#framerudiments-phase-5-authoring-workspace) — `docs/authoring-workspace.md`.
- [Run locally](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/authoring-workspace.md#run-locally) — `docs/authoring-workspace.md`.
- [Editing operations](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/authoring-workspace.md#editing-operations) — `docs/authoring-workspace.md`.
- [Export and verification](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/authoring-workspace.md#export-and-verification) — `docs/authoring-workspace.md`.
- [Testing and known constraints](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/authoring-workspace.md#testing-and-known-constraints) — `docs/authoring-workspace.md`.
- [Beat alignment from saved StemLab evidence](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/beat-alignment.md#beat-alignment-from-saved-stemlab-evidence) — `docs/beat-alignment.md`.
- [Expanded spectrum, spectrogram and Rudiment rendering effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#expanded-spectrum-spectrogram-and-rudiment-rendering-effects) — `docs/expanded-effects.md`.
- [Complete new display index (60)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#complete-new-display-index-60) — `docs/expanded-effects.md`.
- [Spectrum band visualisations (24)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#spectrum-band-visualisations-24) — `docs/expanded-effects.md`.
- [Time-frequency history and creative sonograms (18)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#time-frequency-history-and-creative-sonograms-18) — `docs/expanded-effects.md`.
- [Rudiment motion/oscilloscope displays (18)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#rudiment-motionoscilloscope-displays-18) — `docs/expanded-effects.md`.
- [Controls shared by all 60 new modes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#controls-shared-by-all-60-new-modes) — `docs/expanded-effects.md`.
- [Universal post effects: modulation-compatible for all 161 views](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#universal-post-effects-modulation-compatible-for-all-161-views) — `docs/expanded-effects.md`.
- [Example: independent native Rudiment controllers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#example-independent-native-rudiment-controllers) — `docs/expanded-effects.md`.
- [Gallery, tests and deployment](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#gallery-tests-and-deployment) — `docs/expanded-effects.md`.
- [References and scope](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/expanded-effects.md#references-and-scope) — `docs/expanded-effects.md`.
- [Extraction and ownership](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/extraction.md#extraction-and-ownership) — `docs/extraction.md`.
- [FrameRudiments patch and integration workflow](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#framerudiments-patch-and-integration-workflow) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Why this exists](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#why-this-exists) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Rules for all subsequent changes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#rules-for-all-subsequent-changes) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Standard local workflow (PowerShell)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#standard-local-workflow-powershell) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Recovering the historical Phase 1–4 bundle](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#recovering-the-historical-phase-14-bundle) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [CI acceptance checklist](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#ci-acceptance-checklist) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Required validation for future patches](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/FrameRudiments-PATCH_WORKFLOW.md#required-validation-for-future-patches) — `docs/FrameRudiments-PATCH_WORKFLOW.md`.
- [Full visualiser preset analysis: one resumable command](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#full-visualiser-preset-analysis-one-resumable-command) — `docs/full-preset-analysis.md`.
- [Quick start (Windows PowerShell)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#quick-start-windows-powershell) — `docs/full-preset-analysis.md`.
- [Live progress and previews (including long CPU model runs)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#live-progress-and-previews-including-long-cpu-model-runs) — `docs/full-preset-analysis.md`.
- [Sample inputs and scope](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#sample-inputs-and-scope) — `docs/full-preset-analysis.md`.
- [Optional neural and OCR coverage](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#optional-neural-and-ocr-coverage) — `docs/full-preset-analysis.md`.
- [Where everything goes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#where-everything-goes) — `docs/full-preset-analysis.md`.
- [Resume guarantees and limitations](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#resume-guarantees-and-limitations) — `docs/full-preset-analysis.md`.
- [Testing the orchestration](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#testing-the-orchestration) — `docs/full-preset-analysis.md`.
- [Release and Git readiness](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/full-preset-analysis.md#release-and-git-readiness) — `docs/full-preset-analysis.md`.
- [Keyframed compositor mattes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/keyframed-mattes.md#keyframed-compositor-mattes) — `docs/keyframed-mattes.md`.
- [Cross-stem Rudiment visual drivers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/multi-stem-modulation.md#cross-stem-rudiment-visual-drivers) — `docs/multi-stem-modulation.md`.
- [Music-reactive 3D and procedural terrain](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#music-reactive-3d-and-procedural-terrain) — `docs/music-reactive-3d.md`.
- [Choose the rasteriser](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#choose-the-rasteriser) — `docs/music-reactive-3d.md`.
- [New terrain rows from calibrated FFT history (optional)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#new-terrain-rows-from-calibrated-fft-history-optional) — `docs/music-reactive-3d.md`.
- [Other mesh types and direct music reaction](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#other-mesh-types-and-direct-music-reaction) — `docs/music-reactive-3d.md`.
- [Performance and quality](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#performance-and-quality) — `docs/music-reactive-3d.md`.
- [Verification](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/music-reactive-3d.md#verification) — `docs/music-reactive-3d.md`.
- [Deterministic particle and smoke emitters](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#deterministic-particle-and-smoke-emitters) — `docs/particle-smoke.md`.
- [Continuous smoke](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#continuous-smoke) — `docs/particle-smoke.md`.
- [Cue-triggered smoke or sparks](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#cue-triggered-smoke-or-sparks) — `docs/particle-smoke.md`.
- [Timing and seeking](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#timing-and-seeking) — `docs/particle-smoke.md`.
- [Numeric parameters and DanceRudiment modulation](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#numeric-parameters-and-dancerudiment-modulation) — `docs/particle-smoke.md`.
- [Safety, resource use and provenance](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/particle-smoke.md#safety-resource-use-and-provenance) — `docs/particle-smoke.md`.
- [Phase 3: declarative compositor animation and intermediate stage routing](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/phase3-compositing.md#phase-3-declarative-compositor-animation-and-intermediate-stage-routing) — `docs/phase3-compositing.md`.
- [Dense captures, selective semantics, one preset description](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-behaviour.md#dense-captures-selective-semantics-one-preset-description) — `docs/preset-behaviour.md`.
- [Preset libraries and input-response profiles](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#preset-libraries-and-input-response-profiles) — `docs/preset-profiling.md`.
- [Install the complete pinned library](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#install-the-complete-pinned-library) — `docs/preset-profiling.md`.
- [Supply the two tunes, covers and lyrics](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#supply-the-two-tunes-covers-and-lyrics) — `docs/preset-profiling.md`.
- [Capture, analyse and resume](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#capture-analyse-and-resume) — `docs/preset-profiling.md`.
- [Assemble one coherent response profile](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#assemble-one-coherent-response-profile) — `docs/preset-profiling.md`.
- [Potential problems](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/preset-profiling.md#potential-problems) — `docs/preset-profiling.md`.
- [Project format v1](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#project-format-v1) — `docs/project-format.md`.
- [Scoped compositor post effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#scoped-compositor-post-effects) — `docs/project-format.md`.
- [Bitmap and sprite-backed Rudiment renderers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#bitmap-and-sprite-backed-rudiment-renderers) — `docs/project-format.md`.
- [Particle and smoke emitters](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#particle-and-smoke-emitters) — `docs/project-format.md`.
- [Variable tempo and dual LRC subtitle sources](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#variable-tempo-and-dual-lrc-subtitle-sources) — `docs/project-format.md`.
- [Rich text and word indicator](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#rich-text-and-word-indicator) — `docs/project-format.md`.
- [Optional full-frame effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#optional-full-frame-effects) — `docs/project-format.md`.
- [High-quality anti-aliasing and motion blur](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/project-format.md#high-quality-anti-aliasing-and-motion-blur) — `docs/project-format.md`.
- [A project-local projectM runtime bundle](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/projectm-local-runtime.md#a-project-local-projectm-runtime-bundle) — `docs/projectm-local-runtime.md`.
- [High-quality anti-aliasing and motion blur](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#high-quality-anti-aliasing-and-motion-blur) — `docs/quality-effects.md`.
- [High-quality source-level spatial and temporal supersampling](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#high-quality-source-level-spatial-and-temporal-supersampling) — `docs/quality-effects.md`.
- [Three different effects, not interchangeable methods](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#three-different-effects-not-interchangeable-methods) — `docs/quality-effects.md`.
- [Example: local antialiasing and native-driven streaks](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#example-local-antialiasing-and-native-driven-streaks) — `docs/quality-effects.md`.
- [Example: true history-based shutter](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#example-true-history-based-shutter) — `docs/quality-effects.md`.
- [Configuration reference](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#configuration-reference) — `docs/quality-effects.md`.
- [Example gallery and verification](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/quality-effects.md#example-gallery-and-verification) — `docs/quality-effects.md`.
- [Rich lyric typography and word-following sprite effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#rich-lyric-typography-and-word-following-sprite-effects) — `docs/rich-lyric-effects.md`.
- [Styled text blocks](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#styled-text-blocks) — `docs/rich-lyric-effects.md`.
- [Word-following sprite with a one-dimensional native bounce](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#word-following-sprite-with-a-one-dimensional-native-bounce) — `docs/rich-lyric-effects.md`.
- [Optional continuous particle effects and event-triggered overrides](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#optional-continuous-particle-effects-and-event-triggered-overrides) — `docs/rich-lyric-effects.md`.
- [Additional independent DanceRudiment modulation](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#additional-independent-dancerudiment-modulation) — `docs/rich-lyric-effects.md`.
- [Public CI gallery and QA](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rich-lyric-effects.md#public-ci-gallery-and-qa) — `docs/rich-lyric-effects.md`.
- [Modular rudiment renderers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#modular-rudiment-renderers) — `docs/rudiment-renderers.md`.
- [Configure a layer](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#configure-a-layer) — `docs/rudiment-renderers.md`.
- [Appearance controls](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#appearance-controls) — `docs/rudiment-renderers.md`.
- [Add a renderer in trusted Python](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#add-a-renderer-in-trusted-python) — `docs/rudiment-renderers.md`.
- [Emitter layers alongside visualisers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#emitter-layers-alongside-visualisers) — `docs/rudiment-renderers.md`.
- [Calibrated Fourier spectrum](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/rudiment-renderers.md#calibrated-fourier-spectrum) — `docs/rudiment-renderers.md`.
- [Per-element and finished-frame post effects](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#per-element-and-finished-frame-post-effects) — `docs/scoped-post-effects.md`.
- [Example: different effects on individual elements and final frame](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#example-different-effects-on-individual-elements-and-final-frame) — `docs/scoped-post-effects.md`.
- [Element targeting](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#element-targeting) — `docs/scoped-post-effects.md`.
- [Stage controls](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#stage-controls) — `docs/scoped-post-effects.md`.
- [Evidence, verification and gallery](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#evidence-verification-and-gallery) — `docs/scoped-post-effects.md`.
- [High-quality anti-aliasing and motion blur](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/scoped-post-effects.md#high-quality-anti-aliasing-and-motion-blur) — `docs/scoped-post-effects.md`.
- [Phase 4 solid 3D scenes and atmospheric rendering](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/solid-spatial-renderers.md#phase-4-solid-3d-scenes-and-atmospheric-rendering) — `docs/solid-spatial-renderers.md`.
- [Example](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/solid-spatial-renderers.md#example) — `docs/solid-spatial-renderers.md`.
- [Rendering boundaries](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/solid-spatial-renderers.md#rendering-boundaries) — `docs/solid-spatial-renderers.md`.
- [Phase 4: deterministic 3D projection foundations](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spatial-renderers.md#phase-4-deterministic-3d-projection-foundations) — `docs/spatial-renderers.md`.
- [Source-level spatial and temporal supersampling](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spatiotemporal-supersampling.md#source-level-spatial-and-temporal-supersampling) — `docs/spatiotemporal-supersampling.md`.
- [What is supersampled](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spatiotemporal-supersampling.md#what-is-supersampled) — `docs/spatiotemporal-supersampling.md`.
- [Processing order and QA](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spatiotemporal-supersampling.md#processing-order-and-qa) — `docs/spatiotemporal-supersampling.md`.
- [Generated gallery](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spatiotemporal-supersampling.md#generated-gallery) — `docs/spatiotemporal-supersampling.md`.
- [Fourier spectrum effects and peak analysis](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spectrum.md#fourier-spectrum-effects-and-peak-analysis) — `docs/spectrum.md`.
- [Obtain real Fourier evidence](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spectrum.md#obtain-real-fourier-evidence) — `docs/spectrum.md`.
- [Calibration and limits](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spectrum.md#calibration-and-limits) — `docs/spectrum.md`.
- [Style and reusable effect signals](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/spectrum.md#style-and-reusable-effect-signals) — `docs/spectrum.md`.
- [Sprite-rendered Rudiment visualisations](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#sprite-rendered-rudiment-visualisations) — `docs/sprite-visualisations.md`.
- [Assets — 1,088 bundled tile sprites](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#assets--1088-bundled-tile-sprites) — `docs/sprite-visualisations.md`.
- [New renderer catalogue (52)](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#new-renderer-catalogue-52) — `docs/sprite-visualisations.md`.
- [Example: calibrated LCD spectrum](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#example-calibrated-lcd-spectrum) — `docs/sprite-visualisations.md`.
- [Example: hybrid original vector and PNG-tile ring](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#example-hybrid-original-vector-and-png-tile-ring) — `docs/sprite-visualisations.md`.
- [Custom PNG sprite atlases](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#custom-png-sprite-atlases) — `docs/sprite-visualisations.md`.
- [Appearance controls](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#appearance-controls) — `docs/sprite-visualisations.md`.
- [Native-controlled sprite animation and appearances](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#native-controlled-sprite-animation-and-appearances) — `docs/sprite-visualisations.md`.
- [Sprite modulation gallery](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#sprite-modulation-gallery) — `docs/sprite-visualisations.md`.
- [Performance, reproducibility and CI](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/sprite-visualisations.md#performance-reproducibility-and-ci) — `docs/sprite-visualisations.md`.
- [StemLab stem sources and layer mattes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/stem-sources-and-masks.md#stemlab-stem-sources-and-layer-mattes) — `docs/stem-sources-and-masks.md`.
- [Reusable alpha/luminance track mattes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/stem-sources-and-masks.md#reusable-alphaluminance-track-mattes) — `docs/stem-sources-and-masks.md`.
- [StemLab variable-tempo motion and dual LRC subtitles](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/variable-bpm-word-subtitles.md#stemlab-variable-tempo-motion-and-dual-lrc-subtitles) — `docs/variable-bpm-word-subtitles.md`.
- [Source-bound variable-BPM map](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/variable-bpm-word-subtitles.md#source-bound-variable-bpm-map) — `docs/variable-bpm-word-subtitles.md`.
- [Word and line LRCs simultaneously](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/variable-bpm-word-subtitles.md#word-and-line-lrcs-simultaneously) — `docs/variable-bpm-word-subtitles.md`.
- [Exports and verification](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/variable-bpm-word-subtitles.md#exports-and-verification) — `docs/variable-bpm-word-subtitles.md`.
- [Visualisation Atlas: researched display families and implementation map](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#visualisation-atlas-researched-display-families-and-implementation-map) — `docs/visualisation-atlas.md`.
- [New: 60 circular modes, gradients and DanceRudiment modulation](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#new-60-circular-modes-gradients-and-dancerudiment-modulation) — `docs/visualisation-atlas.md`.
- [Further expansion: 60 spectrum/heatmap/oscilloscope visualisations](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#further-expansion-60-spectrumheatmaposcilloscope-visualisations) — `docs/visualisation-atlas.md`.
- [Supported views: spectrum and spectral history](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#supported-views-spectrum-and-spectral-history) — `docs/visualisation-atlas.md`.
- [Supported views: rudiment-domain time traces](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#supported-views-rudiment-domain-time-traces) — `docs/visualisation-atlas.md`.
- [Documented but deliberately not misrepresented as implemented](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#documented-but-deliberately-not-misrepresented-as-implemented) — `docs/visualisation-atlas.md`.
- [Configure a new visualisation layer](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#configure-a-new-visualisation-layer) — `docs/visualisation-atlas.md`.
- [Public CI gallery and verification](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#public-ci-gallery-and-verification) — `docs/visualisation-atlas.md`.
- [Research references](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-atlas.md#research-references) — `docs/visualisation-atlas.md`.
- [Visualisation coverage: Phase 1 baseline](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-coverage-matrix.md#visualisation-coverage-phase-1-baseline) — `docs/visualisation-coverage-matrix.md`.
- [Contracts currently covered](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-coverage-matrix.md#contracts-currently-covered) — `docs/visualisation-coverage-matrix.md`.
- [Still needed for full confidence](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisation-coverage-matrix.md#still-needed-for-full-confidence) — `docs/visualisation-coverage-matrix.md`.
- [Layer-selective Butterchurn / projectM feedback routing](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualiser-routing.md#layer-selective-butterchurn--projectm-feedback-routing) — `docs/visualiser-routing.md`.
- [Example](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualiser-routing.md#example) — `docs/visualiser-routing.md`.
- [Feed modes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualiser-routing.md#feed-modes) — `docs/visualiser-routing.md`.
- [Final overlay](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualiser-routing.md#final-overlay) — `docs/visualiser-routing.md`.
- [Evidence and testing](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualiser-routing.md#evidence-and-testing) — `docs/visualiser-routing.md`.
- [Full-frame Butterchurn and projectM visualisers](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#full-frame-butterchurn-and-projectm-visualisers) — `docs/visualisers.md`.
- [Per-element feed and clean overlay routing](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#per-element-feed-and-clean-overlay-routing) — `docs/visualisers.md`.
- [Pin and install the optional runtimes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#pin-and-install-the-optional-runtimes) — `docs/visualisers.md`.
- [Animated sprites and lyric scenes](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#animated-sprites-and-lyric-scenes) — `docs/visualisers.md`.
- [Clock, PCM, evidence and lifecycle](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#clock-pcm-evidence-and-lifecycle) — `docs/visualisers.md`.
- [Portrait mapping](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#portrait-mapping) — `docs/visualisers.md`.
- [External presets and potential problems](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#external-presets-and-potential-problems) — `docs/visualisers.md`.
- [Expanded libraries and response experiments](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/visualisers.md#expanded-libraries-and-response-experiments) — `docs/visualisers.md`.
- [FrameRudiments visual examples](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.1/docs/workflow-media.md#framerudiments-visual-examples) — `docs/workflow-media.md`.

## Development differences

The inspected main checkout has different documentation at the following paths. Verify its own matching release before adopting changes beyond the baseline above:

- `README.md`
- `docs/controlled-audio-response.md`

## Examples and media

Use the runnable examples and actual screenshots/videos linked from the released references. Keep their documented version/context and distinguish synthetic fixtures, model hypotheses and real captured output. Do not represent a guide link as proof that a model, GPU, physical phone or production host was tested. New decorative generated imagery adds no feature evidence to this reference index.
