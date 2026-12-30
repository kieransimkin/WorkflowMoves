---
name: dance-animations-and-effects
description: "Design responsive beat-driven web effects, hover motion, parallax and recorded playback on a shared clock."
---

# Choreograph a live page

Inventory the actual page clock, renderer, event listeners, accessibility controls and static fallback. Match an available DanceMoves capability to the intended accent and choose its travel limits.

Drive continuous motion from playback time and input. Avoid stacking loops on repeated starts. Preserve scroll, focus, fixed hit regions and reduced-motion behaviour. Stop work when hidden and resynchronise on return.

Compare seeking, pausing, pointer exit, repeated starts and mobile rotation. Record sampled frame times and visible motion. Route offline video to FrameRudiments.

## Working references

Read the relevant installed guides under the project root. In the source package use the lowercase `workflows` directory.

- `Workflows/dancemoves-audio-recording-playback.md`
- `Workflows/epk-dancemoves-capability-audit.md`
- `Workflows/epk-pointer-regression.md`

## Check motion on FrameRudiments 1.5.2

Inspect the installed renderers, sprite layers, visualisers, effect controls and standalone adapters before choosing a method. Pin the adapter version, input clock, output dimensions and alpha contract. Check both sides of a signed facing change for foot sliding and grip drift. Keep fractional position and scale until sampling. Check grading over transparency, including a seek back to the same frame.

For UHD delivery, upscale individual undersized assets first. Compose editable words, the lyric card and scene layers at 3840×2160 and 60 fps. Record the scene transition, line change and card exit or return separately. Inspect successive native frames across each boundary and at phone size. Preserve frozen renders and approved timing.

For music-driven transitions/animations/effects use the reviewed source-bound clock, and prefer beats, integral 16 ticks or 64 pips per beat. Follow `Workflows/beat-timed-transitions-and-effects.md` and verify actual runtime support and resolved boundaries; keep physical/time-critical and reduced-motion controls unchanged.
