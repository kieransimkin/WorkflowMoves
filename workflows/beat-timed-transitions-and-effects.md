# Author transitions and effects on the musical clock

For new or materially revised music-synchronised work, prefer **beat timing**
for the positions and durations of authored transitions, effect envelopes,
blends, fades, holds, cue/particle releases, visualiser switches, and camera
push/pull/return boundaries. Select musical subdivisions to suit the song,
rather than arbitrarily repeating a duration in seconds. An explicitly
requested clock-time treatment is valid; respect it and preserve existing
frozen jobs and numeric values. Do not quantise lyrics, audio or measured
motion just to make an effect fit.

## Establish the clock and its authority

- Use the exact approved master or excerpt identity, source sample rate,
  source interval, output repeat mapping and beat phase. Reuse the reviewed,
  source-bound StemLab variable beat timeline (`stemlab.beat-timeline.v1`)
  when available, pinned by path and SHA-256. Prefer its actual sample-frame
  anchors to a mean BPM. See [beat alignment and EPK sync](stemlab-beat-offsets-and-epk-sync.md).
- If only a justified fixed BPM is available, use that for musical durations;
  absolute beat placement also requires a reviewed origin/phase. Check
  half/double-time candidates, confidence and the intended pulse. Unknown
  tempo/origin is a hold on beat-locked placement, not permission to guess or
  use a silent 120 BPM default. For non-musical work or an unknown clock, use
  explicit seconds/frames and record why.
- Distinguish source time, output/excerpt/repeat time and musical phase.
  Apply the source offset/phase exactly once, use source beat zero only for
  the source grid's origin, and output beat zero at the selected excerpt start.
  Preserve repeats, exact sample and lyric cue boundaries, and recording identity.

## Use explicit units and resolve at each actual boundary

DanceFlow's native musical units are **1 beat = 16 DanceMoves ticks =
64 DanceRudiments pips**, so 1 tick = 4 pips. Ticks and pips are integral.
These are not MIDI PPQ or frame counts. Use one unit and one domain for each
authored value: beats (fractional allowed), ticks, pips, or explicit seconds
or frames. Do not combine alternative units in the same field.

| Authored span | Native equivalent | Fixed 120 BPM illustration |
| --- | --- | --- |
| Half beat | 8 ticks / 32 pips | 0.25 s |
| One beat | 16 ticks / 64 pips | 0.5 s |
| One and a half beats | 24 ticks / 96 pips | 0.75 s |
| Two beats | 32 ticks / 128 pips | 1 s |

These clock durations illustrate **only** a constant 120 BPM. At variable
tempo resolve the start and end across the whole pinned interval; equal beat
spans at different events may have different seconds or frame counts. Record
the authored timing, source or output domain, actual start anchor, source
clock hash, mapped exact seconds, rounded output start/end frames, and
resulting span (difference of rounded endpoints). Do not independently round
a frame duration and concatenate it; inspect consecutive frame boundaries.

For the **actual installed** FrameRudiments runtime, inspect the current
official release, module and CLI help. Existing supported effect recipes use
native beat fields such as `recipe("heart_tunnel", start_beat=8, duration_beats=2)`;
see [editable transitions](framerudiments-rendering-features.md). The proposed
native explicit-unit timing extension against source 55fcaec adds support
for timing objects such as:

```json
{"beats":"3/2"}
{"ticks":24}
{"pips":96}
{"seconds":"3/4"}
{"frames":45}
```

These are alternative representations, not a mixed-unit value. In a supported
project field, examples are `"duration_beats":{"pips":96}`,
`"audio":{"fade_seconds":{"beats":"1/2"}}` and
`"rastermoves_lod_blend_frames":{"ticks":8,"at":{"beats":24}}`.
A variable-tempo fixed-history parameter without an event anchor requires
an explicit `at` position; event-bound fades, transitions and effects resolve
at their actual event instead. The same authored endpoint audio fade span can
resolve to differing seconds at opposite ends. A native beat-phase graph
duration remains beat-relative, rather than a constant time window.

Do not assume these extended fields exist in a released or installed build.
On a compatible runtime confirm the actual native feature through
`framerudiments timing --help`, then inspect the model-free project result:

```text
framerudiments timing project.json --position '{"ticks":16}' --duration '{"pips":64}' --domain output
framerudiments plan project.json --output plan.json
```

Use the actual runtime's supported authoring/validation contract and retain
the timing receipt. If the extended API is missing, use supported native
beat fields or explicitly resolve and record seconds/frames against the exact
clock before passing them to the existing low-level API. Do not invent flags,
change a frozen project, install a new runtime automatically or claim a
version string proves capability.

## Apply musical timing without altering technical clocks

- Storyboard every transition and its start/end beat or clock anchor, span,
  easing and final state. Fit typography/lyric fades to the actual onsets
  and clears. Inspect first, midpoint, last and consecutive boundary frames
  and play at the real cadence, including repeats and tempo changes.
- For fast AI zooms, author the push, apex hold and pull in beats when
  musically motivated. Resolve to actual encoded frames before the read-only
  fast selector and camera proof. The proposed compatible native
  `AtlasCompositor.prepare_camera(..., timing=project.timing)` accepts explicit
  unit positions for `first_frame`, `apex_frame`, `last_frame`,
  `hold_end_frame`, or `hold_duration={"beats":"1/2"}` instead of
  `hold_end_frame`. Verify actual support first. Preserve full continuous
  camera coverage and the physical 216° shutter/exposure and focus-return
  specification of the approved fast recipe; don't quantise physical samples.
- Keep physical shutter/exposure, audio sample rate, actual recorded
  MIDI/OTIO/analysis timing, hardware/resource/timeout/cache budgets,
  backend physics integration, explicit delivery-clock requirements and
  already approved/frozen numeric intervals in their original units. Musical
  allocation must never retime audio, change safety/coverage limits,
  or substitute average tempo for actual evidence.
- For DanceMoves live effects use the matching observed musical clock,
  declared 16 ticks per beat and actual destination cadence; do not confuse
  the browser's duration-rounding convention with exact FrameRudiments
  musical tick conversion. For non-music UI animation preserve accessibility
  and reduced-motion behaviour.

Use the native producers for generated-output delivery, as described in
[the notification contract](generated-output-notifications.md). This guidance
authorises no render, model download, software installation or publication.
