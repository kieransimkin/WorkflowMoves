---
name: author-beat-timed-effects
description: Plan beat-timed transitions, fades, blends, holds, camera moves, cues and effects for music-synchronised visuals using a reviewed source clock, exact beats/ticks/pips and actual native runtime support.
---

# Musical transition and effect timing

Read `Workflows/beat-timed-transitions-and-effects.md` before planning or revising
music-synchronised motion, effects or transitions (source package:
`workflows/beat-timed-transitions-and-effects.md`). Prefer authored beats,
integral DanceFlow ticks (16 per beat) or pips (64 per beat) when tempo is
justified. Prefer exact source-bound variable StemLab anchors; record the
source/excerpt/repeat domain and resolved encoded boundaries. Never guess
tempo or origin, silently change old numeric/frozen jobs, retime lyrics or
audio, or quantise physical shutter, exposure, resource and measured clocks.
Use observed native runtime features; unsupported extended timing fields
require the supported native beat route or explicit recorded clock conversion.
Validate every planned transition and effect boundary before a production render.
