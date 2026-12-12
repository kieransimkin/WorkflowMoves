# Plugin, effect and EPK test gates

## Status and evidence

Use `PASS`, `FAIL`, `BLOCKED` and `NOT RUN`. Each result records test ID, artifact hash, page/effect, environment, browser/device, viewport, refresh rate, time, metrics and evidence path. A required check passes only with observable evidence.

## Core/plugin tests

### Package and safety

- PHP/JavaScript/CSS syntax and strict UTF-8; no null, `U+FFFD`, confirmed mojibake or broken escapes.
- Deterministic ZIP inventory/hashes; correct plugin identity/version; no masters, credentials or test captures.
- WordPress capability, nonce, autosave/revision, sanitisation, attachment and upload-size/rate/schema contracts.
- Upgrade and rollback on staging; no parallel plugin instance or legacy/new double-loading.

### Timing and cues

- With 16 ticks per beat, tick formula `3750 / BPM` ms and all rounding boundaries; a different declared resolution must provide its corresponding tested formula.
- Explicit versus fallback BPM labelling and canonical-master provenance.
- CSS/JS duration parity; no fixed visual duration bypass.
- LRC/CUE parsing, monotonicity, duplicate times, malformed input and cue text treated only as data.
- Forward crossing once, pause, seek, backward seek, loop and playback-rate behaviour.
- Correct audio ownership by canonical duration.
- Named/wildcard/custom-event agreement, unsubscribe and handler-error isolation.
- Owned-animation reset only; third-party/player animations untouched.

### Input scheduler

- Secure/mobile/device availability and user-gesture permission.
- Finite samples, screen-axis rotation, the declared production rolling-window duration, minimum span, elapsed-time invariance across input rates and bounded output.
- A burst of at least 240 events before one frame schedules one pending rAF and commits the newest sample.
- No DOM/layout read or write in the raw sensor listener.
- At most one visual commit per rAF and none without new/unsettled work.
- Hide/show, rotate, reduced-motion, motion-off and teardown cancel work and restore neutral state.
- Duplicate initialisation creates no duplicate listener, control, timer, loop or effect root.

## Live-parameter tests

For every declared parameter:

- type, default, min, max, step and unit validate;
- live change reaches the production adapter and snapshot;
- invalid, non-finite and out-of-range values fail closed;
- reset exactly restores defaults;
- baseline/candidate A/B changes only declared values;
- export/import round-trips without precision or unit loss;
- parameter changes are timestamped in the performance capture; and
- default, minimum, maximum and relevant pairwise combinations pass bounds, layout, accessibility and performance.

Timing controls additionally verify tick conversion, cue/phase continuity and BPM sync. Master controls verify that global scaling cannot exceed hard adapter bounds. Controls that increase layer area, blur, particles, frequency or cue density are performance-sensitive and require boundary captures.

## Performance tests

Use plugin-off/control and plugin-on/candidate captures under the same device, refresh rate, viewport, thermal state and deterministic path.

Required metrics:

- effective FPS; frame interval p50/p95/p99/max;
- frames over 1.5× and 2× refresh interval and longest missed-frame sequence;
- orientation handler count/total/mean/p50/p95/p99/max;
- rAF callback and visual-commit count/total/mean/p50/p95/p99/max;
- input sample age at commit;
- cue detection/reset/dispatch and each named EPK cue-handler durations;
- long tasks, errors, buffer overflow and measurement overhead; and
- input received/rejected/coalesced/committed counts.

Minimum budgets on nominated reference devices:

- orientation handler p95 ≤0.5 ms and p99 ≤1 ms;
- rAF effect work p95 ≤25% of the detected frame interval;
- input-to-next-commit p95 ≤two refresh intervals;
- each cue handler p95 ≤25% and aggregate synchronous cue work p95 ≤50% of one frame interval;
- no effect-attributable long task ≥50 ms;
- candidate additional dropped-frame rate versus control ≤1 percentage point; and
- no capture/instrumentation buffer overflow or unattributed required handler.

Run synthetic 20/60/120/240 Hz inputs for 30 seconds, physical 60 Hz and 120 Hz device captures, and a five-minute soak with parameter changes, cue bursts, rotate and hide/show cycles. The soak records listeners, timeouts/intervals, pending rAFs, active observers, effect roots and retained records before/after. For heap-retention comparisons, collect garbage immediately before both samples and retain the uncollected allocation trace separately when useful.

## CSS property and bottleneck tests

Inspect stylesheet rules, inline styles, transitions, animations, WAAPI keyframes and JavaScript/custom-property writes. Resolve custom variables to every consumer.

For a shared runtime containing several mutually exclusive page factories, require one tested page/factory registry and an adjacent property inventory per manifest. Block unresolved active writes, but retain inactive-factory writes as non-applicable provenance rather than attributing every shared factory to every page.

### Block continuous high-frequency use

- Layout: dimensions, min/max sizes, offsets, margins, padding, border width, font metrics, grid/flex tracks and gap.
- Paint: background position/size/image/gradients, shadows, border colour/radius, fill/stroke, mask position/size and object position.

### Highlight and trace

- filter/backdrop-filter/large blur;
- clip-path, complex mask, blend modes;
- fixed/sticky translucent or full-document layers;
- oversized transform/opacity layers;
- permanent/excessive `will-change`;
- large SVG/canvas/video/image decode surfaces and particles; and
- many simultaneous promoted layers or overdraw.

Transform and opacity are allowed only after the trace confirms no recurring layout/full-area paint and bounded layers.

Also inspect forced layout reads after writes, root/ancestor inherited variable invalidation, hot selector queries, DOM/class/attribute churn, `getAnimations()` scans, duplicate observers/listeners/rAF/timers, unbounded storage, detached nodes, synchronous parsing/network work in cue handlers, paused polling, third-party work and retry loops.

The report names element/selector, source, property, trigger, duration/iterations, custom-property consumers, rendered bounds/viewport coverage, trace activity and resolution.

## Effect adapter tests

- Adapter activates only on its declared page/root and transforms idempotently.
- Every output is finite, clamped and neutral-resettable under fuzzed/extreme input.
- Stable controls retain size, hit area, text readability and focus.
- Phase handoffs match position and velocity where choreography requires continuity.
- Rhythmic loops and offsets match the canonical BPM/tick map.
- Cue handlers are all registered/timed and cannot break the core dispatcher.
- Pointer, touch, keyboard and sensor-denied paths remain usable.
- Reduced motion stops non-essential loops/live tilt without hiding content.
- Forced colours and intended Unicode/pseudo-content remain perceivable/correct.

## Per-EPK pre-live tests

For the exact candidate and plugin hashes:

- canonical live inventory and merge-first feature parity;
- release provenance, originality record and BPM/master evidence;
- exact readable/transport payload hashes and rollback revision;
- host capacity/temp-write preflight before any approved mutation;
- fixed 1440 desktop, deliberate 900 tablet and 390 mobile layout;
- one canonical section/control instance, sequential rectangles and zero positive horizontal overflow;
- every link, player, chapter, download, calendar, contact and navigation route;
- native iPhone Safari and Android Chrome tilt when applicable;
- live-parameter defaults and selected preset re-tested with real assets/markup;
- full performance/CSS/bottleneck audit at all three viewports;
- keyboard, touch, 200% zoom, reduced motion and forced colours;
- strict UTF-8/code-point round trip in text, attributes, accessible names and pseudo-content;
- no uncaught console, required-network or duplicate-asset failure; and
- clean fixed-viewport screenshots. Tall animated full-page stitches are supplementary only.

Immediately before publication obtain approval for the exact page, payload, plugin, metadata and legacy-plugin state. Save once, reload persisted source, and repeat the signed-out tests. A save acknowledgement is not rendering evidence.

## Automatic blockers

- missing canonical feature or broken route;
- no deliberate tablet layout or viewport overflow;
- unverified BPM for repeating motion;
- missing physical-device tilt evidence;
- missing/unattributed timing data or exceeded performance budget;
- continuous layout/paint animation or unresolved expensive layer risk;
- accessibility, reduced-motion or Unicode failure;
- duplicate effect stack or instrumentation altering behaviour;
- unsafe server capacity or uncertain WordPress transport;
- persisted result differing from the approved hashes; or
- missing action-time approval.

## Potential problems

### Averages can hide cue or frame spikes

- **Symptom:** average FPS and callback duration pass while a cue visibly freezes the page.
- **Cause:** rare long callbacks are diluted by many cheap frames.
- **Corrective action:** retain raw samples and p95/p99/max, align cue/parameter markers with frame intervals, and test bursts as well as individual cues.
- **Verification:** every visible hitch is attributable in the shared timeline and the percentile/max gates pass.
- **Limit:** software timestamps cannot measure display scan-out or user-perceived comfort by themselves.
