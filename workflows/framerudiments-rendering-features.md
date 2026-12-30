# Choose FrameRudiments rendering and visualisation features

[Current launcher versions and verification](danceflow-runtime-versions.md)

Start with the intended picture, what should drive it, and where it will play.
Use FrameRudiments for encoded Shorts, Canvas-style clips and visualisers.
Use DanceMoves for live playback, input, scrolling and page effects. Reuse the
authorised audio, timing, motion or artwork across the two when their contracts
match. Verify each destination with its own runtime and playback checks.
For live use, choose the released DanceMoves clock, motion and layer/input
primitives for the surface, then check actual cadence and interaction at
delivery widths. [DanceMoves](https://github.com/kieransimkin/DanceMoves) ·
[Live lyric visualisers](dancemoves-lyric-visualisers.md).

## Time an editable transition to the song

Prefer musical timing for all newly authored song-synchronised transitions, fades, blends, holds and effect spans, not just the optical recipe below. Follow the [musical timing contract](beat-timed-transitions-and-effects.md) and check the actual installed runtime for explicit unit support. Existing numeric timing and physical clocks are unchanged.

FrameRudiments 1.10.0 has [421 editable graph recipes](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/optical.md#editable-graph-library), including 71 transitions. Install the `effect_graph` extra. Use the catalogue to choose a recipe and inspect its required image inputs.

```python
from framerudiments.optical_presets import recipe, recipe_names
from framerudiments.effect_graph import EffectGraph

print(len(recipe_names()))
graph = recipe("heart_tunnel", start_beat=8, duration_beats=2)
print(EffectGraph(graph).source_ids)
```

Connect `plate` to the outgoing image and `next` to the incoming one. Set `clock.beat_timeline` to a file reference with the `path` and `sha256` of the StemLab v1 beat timeline for the exact source audio. Preserve its time origin and mark estimates as estimated. For a saved detector report with numeric beats, use `clock.beat_grid` instead. Choose one clock. Check the outgoing image before beat 8, the transition through beat 9 and the held incoming image from beat 10.

Use `EffectGraph(graph).control_descriptors(node_id)` to check the allowed values. Key optical parameters in output seconds. Use `effect_graph_controls` to replace or combine a keyed value with a named DanceRudiments motion or a measured peak from a pinned recording. A beat marks time. A peak supplies amplitude. Check combined ranges and inspect the destination frame after a seek. Supply an isolated RGBA image for subject effects and masks for matte transitions.

![Heart tunnel, violet shock, powder burst and spinning zoom in progress on synthetic plates](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.10.0/docs/media/optical-library.png)

[Watch the silent six-second study at 60 fps](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.10.0/docs/media/optical-library.mp4). The first four seconds show borders, meters, light and cutout gestures. The last two show the four transitions above.

## Change detail without moving the camera

Use [AI detail (no zoom)](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/ai-redetail.md) for a scene or an isolated layer. Install `raster_detail` and `motion_flow` with the selected RasterMoves backend and verify the local model checksum before rendering. Vary `ai_mix` with the music. Keep lettering on a separate branch after the effect. [Compare the source, independent frames and tracked detail](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.10.0/docs/media/ai-redetail.mp4) in the silent four-second study. Check the skyline before the cut at two seconds and the flowers afterwards.

## Discover the installed features

The 1.10.0 catalogue reports 223 renderer entries, 453 graph entries and 12 material entries. Recipes can reuse multiple nodes. Count recipes separately from graph entries and test each selected backend on the intended host.

For FFT, peak or DanceRudiments parameter bindings, FrameRudiments 0.4.55+
exports the actual catalogue with `effect-controls --output controls.json`.
Use `--section graph`, `renderers`, `materials`, `temporal` or `full_frame` for a
smaller inspection. Check the runtime actually selected before relying on the
command. The dated 0.4.55 audit covers 223 visualisers and 72 graph entries;
future runs should use their installed registry rather than freeze those counts.

For source tiles, branch-aware strength ramps and verified desktop replay, see the [FrameRudiments depth and zoom workflow](framerudiments-depth-workflow.md).

Read the [native control guide](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-controls-catalogue.md)
for existing/added numeric and validated-choice routes: ice, shatter/tear,
bounded temporal parameters, renderer appearance, and actual Butterchurn/projectM
input mix and palette grading. Reuse exact saved StemLab recordings, hashes and
dimension names with the native sampler. Keep source clocks, finite recording
bounds, causal smoothing, structural identities and temporal/pixel budgets.
Catalogue membership is separate from backend execution and performance.

![Actual native ice, shatter, rangoli and wave controls driven by saved FFT, peak and native motion](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.55/docs/media/catalogue-controls.png)

*Actual synthetic 0.4.55 demonstration, 960 × 540 at 60 fps; no new audio analysis or
artist recording. [Catalogue video](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.55/docs/media/catalogue-controls.mp4),
[temporal video](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.55/docs/media/temporal-controls.mp4)
and [tear-control video](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.55/docs/media/tear-controls.mp4)
each contain 240 distinct decoded frames. Technical cadence/pixels remain
separate from attended motion or listening review.*

For flowing fog or depth snow, the
0.4.41+ GPU `material` layers retain the original shaders, shared wind and
inertial movement. Choose the explicit viewport/DPR, seed/count, opacity,
screen blend and source-clocked drive windows. Edited audio may require its
documented original `time_offset_seconds`. Read the
[weather contract and actual browser/native comparison](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.41/docs/weather.md),
then verify the actual installed version. These materials are separate from
the emitter and native Rudiment renderer registries below.

![Actual native fog and snow](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.41/docs/media/weather.png)

[Play the actual 60 fps synthetic example](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v0.4.41/docs/media/weather.mp4).

For new renders verify FrameRudiments 1.10.0 in the exact interpreter used by
the project launcher, direct Python job, GPU worker or DanceFlow adapter. These commands enumerate the current native
registry, sprite atlases and declared optional visualiser pins without
rendering. In My Songs, invoke the project-root `FrameRudiments.ps1` in place of
`framerudiments`.

```sh
framerudiments --version
framerudiments renderers
framerudiments effect-controls --output effect-controls.json
framerudiments effect-controls --section graph
framerudiments sprites
framerudiments visualisers
```

The 13 December 2026 review used **FrameRudiments 1.5.2**, source
[`4e53363157db0d79fe42a08823fc976027424be7`](https://github.com/kieransimkin/FrameRudiments/tree/4e53363157db0d79fe42a08823fc976027424be7).
That historical audit reported 223 renderer entries, 75 graph
entries and 12 material entries, plus visual, temporal, particle, composition
and full-frame controls. These counts describe separate inventories; they are
not a total of tested visual treatments. `effect-controls` exposes parameter
paths, ranges, driver classifications and exclusions. Inspect it as well as
the renderer list, optional engine pins and matching tagged documentation.
An older MCP schema may omit newer commands: use the selected native CLI/API
rather than assuming the capability is absent.
[Control catalogue](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-controls-catalogue.md) ·
[Visualisation Atlas](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/visualisation-atlas.md) ·
[Project format](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/project-format.md).

For a new scene, try a small set of supported views against the same audio
window and framing. Change one choice at a time when comparing a renderer,
effect stage or signal. Retain the selected renderer ID, input hash, axes or
calibrated band contract, parameter values and a matching checkpoint.

### Inspect a candidate ISF shader

Run `framerudiments inspect-isf /path/to/fragment.fs` before executing an
Interactive Shader Format source. Retain the metadata-only JSON and source
SHA-256; use `--expect-sha256` to recheck reviewed source. **1.0 executes trusted,
guarded ISF audio generators, image/footage filters and timed two-input
transitions**, including supported multipass/persistent feedback. Metadata
inspection itself never executes GLSL. Pin reviewed source/textures, explicit
controls and trust, validate ranges/required overrides and qualify the actual
GPU. The pinned upstream catalogue recognises 327 files (308 structural guard,
19 exact-source compatibility profiles); recognition does not prove arbitrary
shader support or successful rendering on this host.
[Metadata](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-metadata.md) ·
[Execution and compatibility](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-audio.md) ·
[Filters](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-filters.md) ·
[Transitions](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-transitions.md).

## Explore the full 1.0 effect palette

Consider every applicable family before settling on a familiar preset. Use
complementary effects wherever the scene supports them: moving subjects,
material/lighting response, audio-reactive detail, temporal development and a
motivated transition. Record the chosen combination in the
[animated-storyboard effect opportunity ledger](animated-storyboards.md), with
exact native IDs/fields, input evidence, controls, order, onset/landmark/hold/
recovery and smallest verification. A deliberate still or reading hold needs a
creative reason; a catalogue review does not require every effect in one scene.
Use current release documentation beyond this dated overview when it changes.

| Visual role | Available families to explore | Composition and qualification checks |
| --- | --- | --- |
| Artwork reacts and hands off on a hit | [Artwork impacts](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/impact-effects.md): Twist Loop, Perspective Carpet, Folded Corners, Prism Petals, Tilted Planes, Pixel Embers, Cellular Reveal, Chromatic Bleed and the remaining released modes | Pin artwork/cues or peaks; choose start-on-hit versus strongest-pose-on-hit, lead, recovery and cue-to-cue handoff. Protect the focal subject and inspect both sides of the cut. |
| Optical, material and kinetic worlds | [Show Effects](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/show-effects.md): moire-gate, diffraction-fan, polarisation-weave, mirror-choir; foil-fold, ferrofluid-bloom, crystal-faults, woven-metal; orbit-engraver, afterimage-tiles, glass-chimes, kinetic-zippers | Bind the supported `sonic-visualiser` mode, FFT/peak inputs, normalized controls, cue states and native modulation. Optics needs the documented NumPy extra; afterimage tiles reconstruct earlier poses rather than compositor feedback. |
| Time, light and performance | [Beat Prism](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/beat-prism.md), [Relight the Set](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/relight-the-set.md), [Type Choreography](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/type-choreography.md), [Performance Score](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/performance-score.md), [Depth Echo](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/depth-echo.md) | Specify earlier/live/held masks, geometry versus inferred depth, stable reading space, finite control takes over cue states, control precedence, beat fades, MIDI/cue alignment, musical holds and smooth release. |
| Trusted shaders, artwork/footage treatments and cuts | [ISF audio](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-audio.md), [ISF filters](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-filters.md), [ISF transitions](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/isf-transitions.md); audio bank, print/ink, palette, light, geometry and multipass feedback looks | Pin shader/textures and trust; inspect accepted compatibility profile, required manual controls, audio waveform/FFT binding, original footage time, persistent targets, reset and cut endpoints. |
| Distinct music-responsive release imagery | [Release Visuals](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/release-visuals.md), [Club Lens](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/club-lens.md), [Circuit Atlas](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/circuit-atlas.md), [Infinity Shutters](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/infinity-shutters.md), [Pressure Emblem](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/pressure-emblem.md), [Living Ink](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/living-ink.md) | Choose an authored visible rule: protected footage with local light, patchbay pulses, bass tunnel/holds, stable emblem with active edges or peak-driven growth. Pin scene/cue state and avoid substituting synthetic controls for song evidence. |
| Audio, stereo, frequency and section stories | [Sonic views](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sonic-visualisers.md), [mix visualisers](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sonic-mix-visualisers.md), [Song Echo Map](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/song-echo-map.md), [Phosphor Scope](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/phosphor-scope.md), [Spectral Fingerprints](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/spectral-fingerprints.md), [Peak Phase Compass](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/peak-phase-compass.md), [Section Energy Map](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/section-energy-map.md), [Stem Conversation](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/stem-conversation.md) | Retain calibrated FFT/peaks/stereo or section/harmony evidence and independent stem identities. Distinguish inferred recurrence, measured bands, signed timing errors and artistic responses. |
| Fluids and moving footage | [Beat-synced droplets](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/beat-synced-droplets.md), [sonic fluids](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sonic-fluid-visualisers.md), [Motion Paint](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/motion-paint.md) | Choose launch/contact-on-beat, ripple/ink/current development or flow-following colour. Pin flow/source interval and distinguish subject-following paint from stationary feedback and true motion blur. |
| Musical note and instrument choreography | [MIDI/note suite](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/note-suite.md), [generated stave/tab](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/midi-generated-score.md), motif/groove/voice-leading, fretboard/lattice/3D instrument and practice views | Use reviewed MIDI/note evidence, actual note time and declared instrument mapping. Estimated notes, generated score, practice judgement and real-device input are different states. |
| Animated populations and secondary action | [Sprite animation](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sprite-animation.md), [groups](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sprite-groups.md), [behaviours](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sprite-behaviours.md), [music controls](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sprite-music.md) | Pin atlas/frame rate, pivots, grouping, flock/shoal/school rules, heading, predators, peak/beat drivers and deterministic seeds. Inspect fractional travel, edges and independent group phases. |
| Event-driven transformation chains | [Particle programmes](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/particle-programs.md): fireworks, fountains, spells, breaking waves, bubble pops, glitter lyrics, portals and vortex smoke | Specify event ancestry, cue/peak gates, births, lifetimes and handoffs. Check duplicate events after seek/repeat, clear/end states, particle extent and delivered-size raster scale. |
| Composite, sculpt, shade, deform or reveal | Graph mattes/keying, styles/shadow/glow/bevel/relief, raster/glitch/print effects, procedural/fractal fields, displacement/spatial/spectral warps, native/GL transitions, geometry/AOVs, native 3D and materials/weather | Choose exact scoped graph inputs/backend, alpha/border/occlusion ownership and clean text stage. Preserve calibrated controls, trusted sources, native geometry versus model hypotheses and the tagged range/precision contract. See the stage tables below. |
| Temporal history and full-frame looks | Native temporal remap/echo/blur/slit-scan and Butterchurn/projectM feedback/routing/preset changes | Distinguish authored earlier-time sampling, compositor history and renderer-generated poses; retain finite windows, source/continuous phase, reset/seek/replay, overlays and actual PCM. See [temporal dependencies](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/temporal-fx-m11-3.md) and [visualiser routing](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/visualiser-routing.md). |
| Multiple viewing surfaces | [Stage Map](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/stage-surfaces.md) | Design master-space composition and frame-aligned output feeds; verify destination crops, protected text and common clock. It is a delivery/composition route, not an effect quota. |

![Actual native 1.0 Type Choreography frame with steady type and animated musical accents](media/framerudiments-1-0-type-choreography.png)

[Play the 60 fps synthetic native example](media/framerudiments-1-0-type-choreography.mp4).
The accompanying [media receipt](media/framerudiments-1-0-type-choreography.json)
records the 120 distinct decoded frames and source identity. Compare broader
looks in the actual [show-effects gallery](https://kieransimkin.github.io/FrameRudiments/show-effects/),
[performance suite](https://kieransimkin.github.io/FrameRudiments/visual-performance-suite/),
[ISF bank](https://kieransimkin.github.io/FrameRudiments/isf-bank/) and
[artwork handoffs](https://kieransimkin.github.io/FrameRudiments/impact-effects/handoffs/).
These are versioned software examples, not song-specific approval or audience evidence.

## Match the image to its source signal

| Intended result | Native route and what to verify |
| --- | --- |
| Music-synchronised choreography, sprite motion and plotted trails | Choose a named, table, composite or matched DanceRudiment, or a bounded native recording. Select explicit axes, time origin, limits and history. Use native `particles`, signed bars, paths, waveform or phase views for motion channels. Label their data accordingly. [Rudiment renderers](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/rudiment-renderers.md). |
| Audio-frequency bars, circular plots, spectrograms, waterfalls and peak holds | Use saved, calibrated StemLab Fourier bands for the exact programme and interval. Choose band scale, history, palette and peak/hold style. Retain the per-frame analysis sidecar where produced. Keep uncalibrated motion, audio true peak and measured band data distinct. [Spectrum](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/spectrum.md) · [Annular views and modulation](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/annular-modulation.md). |
| Illustrated motion, native vector petals, sparks, smoke and weather | Use sprite or atlas layers with pinned hashes, `rangoli` for vector petal geometry, or cue/continuous/hybrid emitters. Choose opacity, bounds, sprite raster scale, source/cue gates and particle lifetime. Inspect full extent and clear frames. [Sprite visualisations](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/sprite-visualisations.md) · [Rangoli](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/rangoli.md) · [Emitters](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/particle-smoke.md) · [Fire and ice](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/natural-materials.md). |
| Multiple stems influencing the same scene | Pin each recording and map each source to a visible control, viewport or independently drawn layer. Use `stem_sources` and `stem_blend` with compatible native dimensions. Keep calibrated bands on their supported spectral route. [Multi-stem modulation](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/multi-stem-modulation.md). |
| 3D surfaces, lighting and music-reactive meshes | Audition wireframe, depth-buffered solid or music-reactive torus, sphere and terrain. Supply the native controls and the required calibrated spectral history for frequency geometry. Verify depth, occlusion, light, fog and any optional GPU path at the intended viewport. [Spatial renderers](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/spatial-renderers.md) · [Solid 3D](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/solid-spatial-renderers.md) · [Music-reactive 3D](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/music-reactive-3d.md). |
| Line lyrics, active words, lyric art and readable titles | Use pinned LRC/CUE, word timing and approved art with the existing caption ledger. Choose text styling, per-word effects, sprite indicators and clean overlays. Inspect exact caption onsets, clears, wraps, punctuation and phone-safe areas. [Word timing](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/variable-bpm-word-subtitles.md) · [Rich lyrics](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/rich-lyric-effects.md). |

![Native vector petal rings and caption in an actual synthetic FrameRudiments frame](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.0.0/docs/media/rangoli.png)

The synthetic rangoli example combines native motion axes, petal geometry and
pinned typography. [Play the demonstration](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/media/rangoli.mp4) ·
[Transcript](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/media/rangoli-transcript.md).

## Choose where to apply each effect

| Intended result | Native route and what to verify |
| --- | --- |
| Mask, key, crop or move one layer | Use earlier-surface alpha/luma track mattes, keyframed masks, layer animation, clips and displacement. For a graph, bind an isolated layer, background or composed frame as appropriate. Check visible and original alpha through mask, key, despill, edge cleanup and transformed geometry. [Project compositing](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/phase3-compositing.md) · [Graph mattes and keying](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m3-mattes-and-keying.md). |
| Stylise or generate a surface | Choose a scoped post effect or a graph node for alpha-derived shadow/glow/bevel/relief, overlays and blending, blur and colour treatments, pixelation, pixel sorting, dithering, scanlines, CRT or glitch. Use procedural fields and the fractal library for deterministic textures, masks, control maps and Julia, Mandelbrot and related surfaces. Inspect alpha, clipping, seams, seeds and authored parameter extremes. [Scoped passes](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/scoped-post-effects.md) · [Layer styles](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m6-5-style-contract.md) · [Raster effects](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m7-4-raster-effects.md) · [Fields](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m7-5-procedural-fields.md) · [Fractals](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/fractal-library.md). |
| Change between two sources | Choose matte, spectral, geometric or rain wash transitions. Compose chains and use the project beat or source-beat clock when the transition needs easing, reversal or repeats. Inspect both ends and the midpoint across audio repeat boundaries. [Transition chains](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m5-4-transition-chains.md) · [Beat timing](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m5-5-beat-timed-transitions.md) · [Rain wash](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/raindrop-ripples.md#wash-away-transition). |
| Deform a layer, a map or the full frame | Use `spatial_warp` for wave, turbulence, swirl, radial, mirror, kaleidoscope, polar unwrap/wrap, RGBA map displacement and raindrop rings/droplets/storm. Spectral colour-band displacement operates on image colours. Resolve the border, map channels, amplitude, centre and other controls against the tagged reference. Inspect original-alpha alignment, the polar seam and contrasting source edges. [GPU spatial warps and comparisons](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m8-9-gpu-spatial.md) · [Spectral colour-band displacement](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m4-spectral.md). |
| Give selected material a feedback history | Use ordered Butterchurn or projectM `effects` with pinned authorised presets and verified PCM mapping. Use feed windows, clean overlays and stage injections deliberately. Inspect the applicable stage input, feedback writeback, output grade/key/matte/underlay and preset timeline. Replay preceding frames for any comparison. [Routing](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/visualiser-routing.md) · [Feedback stages and processing scale](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/visualisers.md). |

The CPU rain wash mixes two sources. The GPU raindrop layer warp refracts one
source. Choose the operation by its compositing role. A clean caption can use
its own layer or the documented feedback overlay route. Inspect the encoded
result with the effect active. For exact node fields and backend support, use
the released project format and the relevant tagged graph contract.
[Graph milestones and released scope](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/unified-effects-transitions-rendering-roadmap.md).

## Choose and verify the effect-graph backend

- `cpu` is the default and supplies the reference. Use `auto` for new or
  revised projects when a supported GPU path is useful and CPU fallback is
  acceptable. `auto` can combine GPU islands with CPU nodes. Use `gpu` for a
  required GPU route or an isolated qualification. Install the optional
  `gpu` extra into the exact interpreter and confirm a working OpenGL context.
  The project-level field is `"effect_graph_backend": "auto"` alongside the
  existing `effect_graph`. Butterchurn/projectM and 3D have their own runtime
  checks. [Mixed graph support](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m8-8-gpu-islands.md).
- Run the project `plan`, then an appropriately sized sequential `preflight`
  at representative dimensions and temporal settings. Exercise the difficult
  values, seams, fades and cue changes. `--max-frames` checks only an opening
  prefix. For a later state, continue the true sequence through it when
  history matters. Retain pinned input hashes and the resulting composition
  report with the render. [Bounded preflight](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/bounded-preflight.md).
- Inspect `composition.effect_graph_backend` in the manifest. Record
  `requested`, `actual`, the active renderer where present, `last_dispatch`
  and `last_transport`. Use the dispatch counts to distinguish a GPU context
  from actual GPU work and CPU fallback. When `sampling.scope` is
  `last_subframe`, the dispatch and transport describe that last temporal
  sample. Retain both sample and encoded fps. Warm target reuse and retained
  RGBA payload describe the pool. Optional NVIDIA/ATI memory snapshots have
  their own device or pool scope and can be unavailable. [Pool, transfer and memory contract](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m8-9-gpu-resources.md).
- To accept a new GPU host or driver for the warp path, use the matching 0.4.32+ wheel and source
  archive, using the same interpreter that renders. Run the command below
  from the source root with a fresh receipt path and an expected model
  substring for that host. The small fixtures cover all ten warp types.
  The selected size applies to the stress and pooling checks. Start at 1080p
  and repeat at 4K for that delivery size where practical. Keep the OS
  adapter/model/driver inventory for physical acceptance. Mesa/EGL software
  validation and an actual AMD or Intel GPU are different test environments.
  The fixture timings exclude the rest of composition and encoding.
  [Host qualification](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m8-9-gpu-resources.md#qualify-another-opengl-renderer).

```sh
python integration/qualify_effect_graph_m8_9.py --size hd --expect-vendor nvidia --expect-renderer "RTX 4060 Ti" --output new-host-hd.json
```

![Identical benchmark pixels with target allocation versus reuse on a warm RTX 4060 Ti frame](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.0.0/docs/media/effect-graph-m8-9-resources.png)

The actual benchmark image shows two fresh targets with pooling disabled
and two reused targets with pooling enabled. The 60 fps recording shows
the counters across changing frames. [Play the target-reuse demonstration](https://kieransimkin.co.uk/2026/11/13/framerudiments-reusing-gpu-render-targets/).

## Author, audition and finish

Use the matching released authoring workspace and React Timeline Sequence for
timeline editing, keyframes and exported draft changes. A fast interactive
preview helps author isolated scenes. Use the real sequential renderer to
compare feedback history. Put release-specific drawing in the project's
trusted scene hook when the built-in layers need a custom layout. Keep the
shared frame loop, timing, effects and encoder. For a new preset experiment, use bounded
`presets-profile` or the tagged source tools for a small controlled audio
response and contact-sheet comparison. Reuse existing captures and measured
temporal evidence first. Limit new processing to the conditions needed.
[Authoring](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/authoring-workspace.md) ·
[Preset profiling](framerudiments-preset-profiling.md) ·
[Hybrid preset analysis](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/hybrid-preset-analysis.md).

Retain the 60 fps target for previews and final motion. Record the chosen
dimensions, spatial scale, subframe sampling, AA, preset scale and actual
runtime separately. When cost matters, measure a representative bounded
comparison at those settings before choosing the render owner. Use the
native chunk/resume/cache path when appropriate, with the frozen project and
sequential state replay. Inspect matching pre-effect, post-effect and decoded
checkpoints where available, then play the exact encoded motion and check
captions, safe areas, seams, cadence and soundtrack. Retain the exact file
hash, native technical health and separate human review evidence.
[Render workflow](framerudiments-rendering.md) ·
[Encoded verification](rendered-video-verification.md) ·
[Spatial and temporal sampling](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/spatiotemporal-supersampling.md).

![Generated diagram showing an opening sequential preflight and its untested remainder](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.0.0/docs/media/bounded-preflight.svg)

The illustration describes the prefix scope. It explains which later frames
still need inspection.

## Native water and painted lettering

Verified in FrameRudiments 0.4.44: ordinary material layers now provide source-time
Gerstner/FFT water, registered reference detail/refraction, transmission and
instanced depth rain. Use the [water/rain guide](https://github.com/kieransimkin/FrameRudiments/blob/v0.4.44/docs/water-and-rain.md)
and inspect the actual runtime before selecting these kinds for a new frozen job.

Texturing already uses the native alpha-masked pattern overlay. The reusable
[painted-lettering graph and appearance recipes](https://github.com/kieransimkin/FrameRudiments/blob/3c0db724d88b5a43c096e6acc04fe8c29662cc9c/docs/textured-lettering.md)
combine pigment grain, fixed seeded uneven edges and rich-text bevel/shadow.
Keep the font/words and material as separate pinned inputs; leave the material
provider outside the visible final composite. Auto execution retains the CPU
style fallback; strict GPU currently rejects the layer-style node.

![Actual native comparison of smooth relief and textured paint](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/3c0db724d88b5a43c096e6acc04fe8c29662cc9c/docs/media/textured-lettering.png)

This is an executed static comparison using an original generated pigment map.
Motion reviews should use direct MP4 files; a preview gallery is unnecessary
when the requested deliverable is the video itself. Creative approval and later
production/technical acceptance remain separate states.

## Potential problems

- **A plan reports `GPU matte effects need the optional moderngl GPU extra`.**
  Check the interpreter used by the failing launcher or DanceFlow adapter and
  import ModernGL there. A separate older runtime can fail even when the direct
  launcher works. Select the verified environment through the owning config,
  then run the same plan in a fresh process and verify the actual route in
  preflight. Keep the running job's pinned environment.
- **Strict GPU rejects `warp_precision_limit_exceeded`.** Check resolved
  settings and the active driver. A polar radius below 16 pixels or extreme
  rain can need `GL_ARB_gpu_shader5`. Where fallback is acceptable, preflight
  a new `auto` candidate and compare those states with the CPU reference.
  Record the actual fallback and measure its render cost. Keep the authored
  range when the pixels pass. Where GPU is required, retain the failure and
  qualify the intended host. [Precision settings](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/effect-graph-m8-9-gpu-spatial.md#full-range-warps).
- **An effect appears in the plan while the picture looks unchanged.** Check
  source IDs, visibility, bounds, mix, clean overlay order and actual backend
  dispatch. Compare time-matched source and decoded frames around onset and
  extrema. Use a fresh sequential prefix for a stateful scene and verify the
  intended runtime/source before changing the preset.
- **A fixture passed and the production graph behaves differently.** Repeat
  the project preflight with its actual parameters, resolution, temporal
  sampling and layers. Check which cases and frames were observed. Use exact
  final encode checks for the film.
- **The launcher reports `work_cache requires a complete peak reserve_bytes estimate`.**
  Check for a configured working-cache path, including one supplied by the
  launcher. Pass `--reserve-gib` with the estimated complete peak payload and
  check available cache and final capacity. The My Songs synthetic fixture
  passed with an explicit project-local `--work-cache` and a bounded
  reservation. Verify final promotion and an empty cache after handoff.
  [Cache and reservation workflow](framerudiments-rendering.md#use-a-separate-fast-working-cache-when-final-storage-is-contended).

## Check motion on FrameRudiments 1.10.0

Inspect the installed renderers, sprite layers, visualisers, effect controls and standalone adapters before choosing a method. Pin the adapter version, input clock, output dimensions and alpha contract. Check both sides of a signed facing change for foot sliding and grip drift. Keep fractional position and scale until sampling. Check grading over transparency, including a seek back to the same frame.

For UHD delivery, upscale individual undersized assets first. Compose editable words, the lyric card and scene layers at 3840×2160 and 60 fps. Record the scene transition, line change and card exit or return separately. Inspect successive native frames across each boundary and at phone size. Preserve frozen renders and approved timing.
