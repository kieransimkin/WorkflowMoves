# Animate the storyboard before production

## Name every transition before rendering

For new music-synchronised boundaries, author the start and span in beats, integral ticks or pips against the reviewed source/excerpt clock. Use the [musical timing contract](beat-timed-transitions-and-effects.md) to resolve actual frame boundaries; preserve lyric onsets and explicitly clock-timed or frozen treatments.

Give every boundary a transition type, including changes inside a shot. Cover the opening and closing titles, credits, scene, camera, movement, direction reversals, props, overlays, lyric text, card, gaps, effect tails and loop seam. Record the outgoing and incoming IDs, layer, source cue, first and last output frames, type, duration and end state. A continuous move or steady hold is a valid named choice. A shared treatment must resolve to a type for every occurrence.

No hard cuts unless specifically designed in the storyboard. For each hard cut mark the exact occurrence as deliberate, give its frame and creative reason, and identify the layers that change instantly. A generic cut preset, a missing type, a short gap or a zero-duration fallback never grants permission. If a handoff is unspecified or a transition cannot fit, revise the board before rendering. Preserve lyric onsets and clears by fitting fades within the permitted intervals.

The full-width cut rule for profile reversals applies only to rendered sprite skeleton characters. Design each such cut explicitly at a named contact frame to avoid a collapsed silhouette. Use dedicated turn art or another planned treatment when appropriate. Other subjects have no default reversal cut.

Review consecutive frames on both sides and play the join at delivery speed. Check the opening and closing frames too. Reject unexpected pops, instant swaps, clipped tails and unplanned cuts. Recheck after timing, edit or renderer changes.


Use this with [lyric-video storyboarding](lyric-video-storyboarding.md) for music
videos, Shorts, lyric films, visualisers and Canvas-style clips. Normal
storyboarding includes a **playable native animatic at 60 fps or higher** of the
selected opening and representative development, transition and payoff. Keep a
timed board for the entire selected programme, including deliberate holds. A
full-song animatic is useful when requested or when the whole progression needs
review; a bounded proof need not render the full song.

If a song title card appears, use the [ImageGen extraction of the exact cover lettering](lyric-video-storyboarding.md#use-the-cover-typography-for-song-title-cards) as the title layer in the animatic. Inspect the placed title during its readable hold and carry the same approved transparent asset into production.

![Actual FrameRudiments 1.0 Type Choreography frame: steady lettering surrounded by moving musical accents](media/framerudiments-1-0-type-choreography.png)

[Play the actual 60 fps native example](media/framerudiments-1-0-type-choreography.mp4).
This two-second synthetic software fixture shows steady type with animated
accents on one source clock. It contains 120 distinct decoded frames, with a
synthetic tone, and is not a song storyboard or evidence of audience response.
[Media identity and description](media/framerudiments-1-0-type-choreography.json).
For broader motion references, compare the native
[Visual Performance Suite](https://kieransimkin.github.io/FrameRudiments/visual-performance-suite/),
[Show Effects Pack](https://kieransimkin.github.io/FrameRudiments/show-effects/) and
[artwork impacts/handoffs](https://kieransimkin.github.io/FrameRudiments/impact-effects/handoffs/).

## Start from the complete effect inventory

Check the official release, actual runtime and matching tagged contracts. The
reviewed baseline is [FrameRudiments 1.5.2](https://github.com/kieransimkin/FrameRudiments/releases/tag/v1.5.2).
Use the [feature-selection guide](framerudiments-rendering-features.md) to explore
**every applicable available family**, including unfamiliar effects. Save the
native `effect-controls` catalogue identity once per runtime; query its sections
as needed. Renderer IDs alone omit graph, material, temporal and full-frame
effects. Review optional engine and standalone adapter contracts separately.
Consider Circular Reveal, Ripple Wipe and matte/geometry transitions in the
shot ledger. When using a standalone batch, map its cases to project frames
and check the result in the playable animatic.

Default to an animated treatment with complementary effects wherever they help
the scene: subject/camera motion, material or lighting response, a secondary
audio-reactive action, and a motivated reveal or transition. Develop those
choices across the song rather than freezing the first chorus treatment. Try
new families against the same source window before falling back to a familiar
pulse or preset. A held pose or quiet reading interval can be deliberate; record
its purpose. Avoid stacking effects whose contributions obscure one another or
the lyrics. There is no effect-count quota and no requirement to run a full
catalogue render, analysis sweep or paid generator.

Keep a compact **effect opportunity ledger**. Review families once, then name
the selected combination per shot or shared scene system:

| Shot / visible purpose | Candidate family and exact native configuration | Inputs and control | Layer order / interaction | Decision and next proof |
| --- | --- | --- | --- | --- |
| Opening image unfolds into the world | Artwork impact or show-effect material; identify the released mode | Pinned artwork, authored cue/accepted peak, lead and recovery | Hero silhouette protected; background reacts behind it | Selected / compare same-window alternative / conditional / unsuitable, with reason |
| Refrain gains energy without losing its words | Type Choreography, native lyric effects, Relight the Set, particles or sprites | Separate editable glyphs and generated carrier; approved timing and cleared font | Stable reading interval above disruptive feedback; bounded accents | Check longest phrase, glyph counters and effect extremes |
| A world changes at a musical turn | Beat Prism, Depth Echo, ISF/graph transition, feedback or particle programme | Source clips/maps, cue and history dependencies | Specify live/held/earlier-time regions, reset and clean overlays | Encode through the handoff and recovery; a still is insufficient |

These are composition recipes, not a required style or executable project. Use
the exact selected release's fields and parameter bounds. Record absent inputs
or unqualified backends as dependencies, and retain a supported alternative.

Use the [portable platform-layout guide](platform-media-layout.md) to plan
quiet text space, distinct named covers and current native crops/overlays before
generation, then inspect the exact moving encode and saved destination.

## Give each effect a visible action and a musical landmark

For each selected layer/effect, identify the source and output interval, native
ID/field path, baseline and range, source signal, units, backend/extras, asset
hashes and readiness. Map authored controls to retained StemLab evidence only
when that evidence exists. Separate FFT bands, peaks, MIDI notes, motion
recordings and artistic cue states; one cannot stand in for another.

Specify **lead-in → landmark → readable/visible hold → recovery/end state**.
An impact may need to start before the cue to land its strongest pose on the
hit. An authored Performance Score can layer a finite take over section states;
record precedence, beat-duration fades, musical holds and smooth release. Check
whether a sprite programme emits once, a finite recording ends, or a control
continues on the source clock. Preserve original offsets, variable-tempo beat
maps and each output occurrence after cuts/repeats. Keep 64 native pips per beat
distinct from other clock units.

Carry fractional position, translation, scale and continuous control values
through raster sampling. Choose native interpolation for continuous controls
and explicit events for discrete changes. Define seeds, reset/seek behaviour,
feedback history, time sampling, mask ownership and loop closure. A global
opacity pulse is not a replacement for a specified subject action.

## Define the transitions

### Choose the global lyric line transition

Choose a **global lyric line transition** during storyboarding. Name one treatment for every line change, including changes within a shot. Record the outgoing and incoming lettering, duration, easing, travel, card behaviour across gaps and first and last readable frames. Each lyric cue inherits this choice unless its occurrence ID names an explicit override and reason. Keep scene and movement transitions independent. Verify the resolved treatment in both the moving board and the render.

At 60 fps, for example, lift and fade the old line during its last seven frames. Raise the next line into place over ten frames starting at its own onset. Keep the card still for gaps under 0.20 seconds and fade it with the lettering across longer gaps. These values illustrate a choice. Select the motion for the song. A deliberate cut needs an explicit choice. Keep each transition inside its approved line interval. Shorten the motion if it would consume the readable hold. Never shift a lyric to accommodate an effect.

![Six stages of a line change, a gap and the return](media/global-line-demo.png)

[Play the 60 fps lettering demonstration](media/global-line-demo.mp4). This silent 252-frame synthetic test shows “First line”, “Second line” and “Return after a gap”. The line changes at frame 72, the card clears at 144 and returns at 174. The neutral test plate only demonstrates timing. Use the approved campaign artwork in production.

Recheck the inherited settings after a global change or retiming. Include the first entrance, tightest change, instrumental gap, last exit and any loop wrap. Confirm that direct seeking and continuous playback agree.

### Choreograph each panel

Choose motion choreography and transitions during storyboarding by default. Specify each panel's timed movement and the handoff to the next panel, including changes within a continuous shot. Link every adjacent pair by ID. Cover scene, movement, lyrics, card exit and return, camera, props and effect tails where applicable. Record intentional holds and cuts. Recheck the join whenever timing or panel order changes.

For each moving subject name the rig or motion source, starting position and pose, facing, counts or seconds, path and scale, lead and support contacts, body and limb actions, prop behaviour and finish. Identify the anticipation, the precise contact or peak on the source clock, recovery and final pose. State what the camera does independently. For a held panel say what stays fixed, for how long and why. For an abstract visual use its active controls, range and phase. Use measured beat positions when available. Keep lyric starts and clears on their own authorised clock.

### Connect each adjacent pair

For N panels verify N−1 distinct ordered joins. Include instrumental panels, repeated occurrences, the first entrance, final exit and a last-to-first join for a loop. A shared rule may cover many joins if each pair still names that rule. Give each track a choice, cue, duration in seconds or frames, layer order and settled state. Carry or deliberately reset momentum, support foot, gaze, prop ownership, camera motion and particle history. Say when trails stop emitting and when the last particles clear. For rendered sprite skeleton characters only, storyboard the full-width cut for an ordinary profile reversal unless a dedicated turn or other treatment is designed.

For example, over eight measured counts step right, cross behind, step right and touch, then repeat left. End with the right boot planted. Ease into profile over the next 12 frames and start the arm pull from that stance. Keep the camera locked and the card steady. Swap the line at its own cue. Let the previous prop's embers decay behind the lettering over 24 frames at 60 fps.

[Watch an actual full-width profile reversal at 60 fps](https://github.com/kieransimkin/FrameRudiments/blob/a04e5b3130db24d5d3e8580f3b0e3c5cad8151e7/docs/media/profile-turn.mp4). The synthetic bird changes direction while the walking cadence continues.

Define each scene boundary and each applicable lyric boundary in the storyboard.
Group repeated boundaries that use the same rule and record any exceptions.
Mark unused types inapplicable. An intentional cut, hold or text-free interval
can fulfil the requirement when the expected behaviour is explicit.

| Boundary | What to define |
| --- | --- |
| Scene change | Outgoing and incoming shots, effect and layer or mask, trigger, lead-in and duration, point where the new shot reads, and any carried motion or feedback. |
| Lyric change | Treatment for the outgoing and incoming glyphs, first readable frame, settle, overlap policy and whether the card holds still. Use the approved line start and clear, including same-frame handoffs. |
| Lyric card disappears | Clear rule for the words, card exit trigger and effect, short-gap hold policy, and frame where the card is fully absent during a gap or after the last line. |
| Lyric card reappears | Return effect, lead time and frame when the card is ready to read, its relation to the next approved lyric onset, and any different first entrance or post-instrumental rules. |

Pin the source cue or lyric occurrence and map it to the output frame. Specify
the selected native configuration, effect duration and final state. Keep the
card and the live glyphs as separate controls. Animate presentation around the
approved lyric timings and require any overlap to keep both the sung words and
the intended reading order clear. A proposed correction to lyric timing uses
the lyric-timing review workflow.

Include playable 60 fps proofs that cross each applicable effect type. Check a
scene handoff, a normal and a tight lyric swap, a long gap with a fully absent card,
and the return of the card and words. Watch before, during and after at playback
speed, then inspect the cue frame and adjacent frames at phone size. Where the
chosen effect carries state across a boundary, include its actual lead-in.

## Build and inspect the playable animatic

1. Use the selected treatment's actual available assets and a small native
   `framerudiments.project.v1`. Preserve references, independent generated GPT
   baselines and the [generated lyric-container contract](generated-lyric-containers.md).
   Mark substitute plates, pending rigs and synthetic control data explicitly.
   A static image supplied by a generator does not implement a native effect.
2. Keep the exact source excerpt, lyric/cue ledger, effect order and timing that
   production will consume. Use FrameRudiments `plan`, a bounded `preflight` and
   a fresh preview `render`. Inspect the selected source's CLI help for supported
   bounds. A `--max-frames` prefix does not inspect a later scene. Stateful effects
   need real sequential history or documented cold-seek reconstruction.
3. Reduce spatial resolution or expensive spatial quality for an affordable
   animatic while preserving **at least 60 fps**, fractional movement and the
   mechanism being judged. Record preview versus final settings. Measure a
   representative preflight and choose ownership before encoding: an ordinary
   bounded preview stays in-session; a full-length video or an estimate over
   15 minutes uses the established OS-owned route. Do not duplicate a live job.
4. Review the actual encoded opening, build, effect extrema, transition and
   payoff at normal speed, then consecutive frames around the chosen landmark.
   Check readability at delivery and phone size, safe regions through motion,
   native overlays, alpha/borders, clears and sound sync. A 60 fps header alone
   does not prove 60 fps changing motion; deliberate static holds are valid.
5. For loops, feedback, source-time echoes, temporal remaps and chained particles,
   test the end/restart and random seek where supported. Retain frame/dependency
   inspection and exact native health, hashes and decoded cadence. Audio identity,
   automated QA, attended listening and artist approval remain separate states.

Carry the [portable production lessons](framerudiments-production-handoffs.md)
forward too: cumulative accepted direction, coherent part attachments, matched
feedback-intensity auditions, cache ownership and complete technical handoff.

## Deliver something that production can continue

Deliver the full timed board plus the playable animatic(s), annotated key poses,
exact native project, effect opportunity ledger, cue/action ledger, analysis and
asset identities, runtime/backend receipt and review notes. Link each selected
effect to the shot and its tested interval. State what was actually previewed
and what remains conditional; do not label an unrendered effect accepted. Use
the same project/control contract for production, recording any deliberate
quality or delivery changes instead of rebuilding the scene in another engine.

Still panels remain useful for composition and generation briefs. They cannot
close motion, feedback, transition or musical-action acceptance. An explicit
still-only request or missing authorised inputs may leave the animatic pending:
name the smallest missing input and continuation. Local preview preparation does
not authorise paid external generation, model downloads, final production or
publication. Record the storyboarding retrospective and blogworthiness decision
in the existing task report.

## Potential problems

- **The board says “add effects later”.** Complete the opportunity ledger, choose
  actual released routes and preview the visible mechanism before handoff.
- **Motion exists only in a prompt or crossfade between still panels.** Encode
  the planned native actions, material changes and transitions. Label a simple
  assembly animatic separately from an effect proof.
- **An effect lands late.** Inspect lead/peak/contact/recovery and source/output
  mapping; align the intended landmark without moving the canonical soundtrack.
- **A richer scene becomes unreadable or slow.** Scope masks/history, protect
  reading space, change competing intensities and measure the actual route.
  Preserve the requested look and frame-rate target while resolving the cause.
- **An ISF name is mistaken for universal compatibility.** Pin reviewed source,
  declared controls and required textures; verify the trusted guarded path and
  actual GPU. A catalogue match is distinct from a successful preview.
