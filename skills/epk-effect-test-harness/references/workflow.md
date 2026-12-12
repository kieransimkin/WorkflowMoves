# Workflow: add a harness for an EPK effect

## Outcome

Create one release-scoped harness that uses the production effect path, supports live parameter tuning, automates repeatable checks, records attributable performance data, and produces evidence sufficient for a separate WordPress pre-live decision.

## 1. Establish the test target

Before scaffolding:

1. Inspect the canonical signed-out WordPress page and inventory visible content, links, embeds, players, downloads, calendar/contact routes, shared navigation, accessibility and motion.
2. Inspect the release folder, visual-style guidance, authoritative cover/assets, canonical master and any existing effect code or QA.
3. Identify the exact effect root, production CSS/JavaScript, adapter name, page ID, neutral state, input paths, cues, rhythmic loops and owned animation scopes.
4. Record the production files' hashes. A harness may use neutral infrastructure from other pages but must not transplant their creative effect layer.
5. Establish BPM from canonical-master evidence before declaring rhythmic durations. Record master hash, method, candidate tempos, selected BPM and confidence. Unknown BPM may be represented as unknown, but BPM-dependent release gates remain blocked.

## 2. Scaffold once

Run `new_effect_harness.py` with an explicit release-local QA output root. The script creates `<output-root>/<effect-slug>` and refuses an existing target.

The scaffold includes:

- a manifest plus manifest/result JSON Schemas;
- a parent live lab;
- a same-origin candidate iframe;
- a low-overhead probe;
- the neutral parent/iframe bridge;
- an effect-under-test adapter boundary; and
- a local-only server.

Run the validator in `scaffold` mode immediately. This mode checks structure, UTF-8, manifest types, parameter bounds and dangerous harness behaviour while allowing clearly labelled integration placeholders.

## 3. Integrate the production effect

Replace the candidate placeholder with the exact readable candidate markup. Load the production CSS and JavaScript paths supplied in the manifest; do not paste a simplified copy into the harness.

Implement only the binding methods in `effect-under-test-adapter.js`:

- `applyParameters(values, changedId)` calls the production adapter or writes manifest-authorised properties to the actual consumers;
- `setMotion(sample)` routes normalized input through the production mapper/adapter;
- `fireCue(cue)` invokes the production cue path without executing cue-file text;
- `reset()` invokes production teardown/neutral-state logic;
- `snapshot()` returns bounded applied values and state for assertions; and
- `registerCueHandlers(probe)` wraps every release-specific cue handler with a stable ID.

If the production code cannot expose these boundaries without duplicating logic, refactor the production core first. Keep test hooks inert when the harness is absent.

## 4. Declare the live-control surface

The manifest must contain at least one control in each group:

- **Master:** global intensity/depth/motion scale, smoothing, dead zone or another effect-wide parameter.
- **Timing:** tick count, phase, release duration or another musical timing parameter. BPM is a master release datum and may be exposed read-only or editable for comparison; exported production presets must retain the verified BPM.
- **Effect:** a release-specific visual parameter such as layer depth, particle count, light travel or bounded rotation.

Use meaningful ranges based on safe production bounds. Each control declares default, minimum, maximum, step, unit and application route. Changing a parameter must update the candidate live, show the effective value, append a timestamped parameter-change record and preserve the current motion/cue state.

Provide:

- reset to verified defaults;
- named baseline/candidate presets;
- JSON import/export;
- optional URL state for non-sensitive values;
- an A/B toggle that changes only declared parameters; and
- a “copy as candidate” export containing values, BPM/master provenance, asset hashes and capture summary.

Never make the live lab write back to source files or WordPress.

## 5. Wire inputs and cues

The lab must provide:

- X/Y sliders and a draggable 2D pad;
- keyboard control;
- pointer tracking when relevant;
- native orientation input with secure-context/user-gesture permission rules;
- deterministic gentle, full-sweep, spin and maze paths using the production mapping;
- rotation, hide/show, motion-off, permission-denied and invalid-input scenarios; and
- cue selection, individual cue firing, ordered cue playback, burst firing and seek/backward/loop scenarios.

Synthetic orientation events prove API/mapping behaviour but not native trust, sensor delivery or comfort. Retain physical iPhone Safari and Android Chrome tests.

## 6. Add automated tests

Read `test-gates.md` and implement the applicable plugin/core, adapter and page checks. At minimum add:

- manifest/schema and strict-UTF-8 checks;
- production-asset hash and candidate-marker checks;
- parameter bounds/default/reset/import/export tests;
- latest-sample/one-pending-rAF tests;
- orientation/rAF/cue-handler instrumentation tests;
- timing/BPM/cue/seek/rate tests;
- CSS/custom-property consumer audit;
- lifecycle, duplicate-init and fault-injection tests;
- reduced-motion, keyboard/touch and forced-colour tests;
- 1440/900/390 DOM/overflow/parity tests; and
- 60 Hz/120 Hz physical performance captures.

Tests must exercise both defaults and safe extremes of every parameter. Use pairwise combinations for independent controls and targeted boundary combinations where parameters multiply work, size, blur, particles, layer area or timing density.

## 7. Measure while tuning

Run a plugin-off/control capture and a candidate capture under matching conditions. Start capture before changing parameters. The timeline must include parameter-change markers, input samples, rAF callbacks/commits, frame intervals, cue work, long tasks and errors.

For an Android physical run, prefer a narrowly scoped loopback test server plus `adb reverse` for only its chosen port. Serve the captured canonical page with exact hash-keyed candidate assets and a probe loaded before production scripts; serve the matched control with those effect assets absent. Post bounded results only to the local receiver. Do not forward Chrome's DevTools socket or inspect unrelated tabs. Before starting, verify the nominated display mode, thermal state, screen unlocked/awake, Chrome visibly foregrounded and `document.visibilityState === "visible"`. If the screen may time out, record the existing `stay_on_while_plugged_in` value, temporarily use `adb shell svc power stayon usb`, and restore the original value immediately after the run. Reject any run captured behind the lock screen, notification shade or another app. Remove the task-owned ADB reverse afterward. If the nominated 120 Hz device is unavailable, record P-042 as `BLOCKED`; a 60 Hz pass must never be relabelled or extrapolated as 120 Hz evidence.

For each master/timing/effect parameter:

1. capture default;
2. move to minimum and maximum;
3. cross the most sensitive boundary slowly;
4. exercise a deterministic motion path;
5. fire the most expensive cue or cue burst; and
6. return to default and verify state restoration.

Do not select a prettier parameter set that fails a budget. Record the chosen preset as a candidate, not as a production fact, until the full EPK gate passes.

## 8. Audit CSS and bottlenecks

Run `css-property-audit.e2e.mjs` statically first, then against the exact browser candidate. Follow each custom property to its consumer. Continuous layout/paint properties block the effect. Potentially costly filter/mask/blend/clip/layer combinations require bounded rendered areas and passing traces.

Review hot-path DOM reads/writes, broad inherited variable invalidation, selector queries, attribute churn, animation enumeration, duplicate callbacks, retained nodes, particle/media sizes, third-party work and WordPress formatting artefacts. For the five-minute soak, record listeners, timers, pending rAFs, observers, effect roots and retained heap before and after; collect garbage at both heap checkpoints so allocation churn is not misreported as retention.

## 9. Validate responsive and accessible states

At fixed 1440, 900 and 390 px viewports, test neutral, active, parameter extremes, each cue family and reduced motion. Require deliberate layouts, stable controls, no positive horizontal overflow, one canonical section/control instance, readable text, keyboard focus, touch parity, forced-colour perception and 200% zoom/reflow.

Strictly compare intended Unicode in readable source, transport candidate, DOM, accessible names and pseudo-element content.

## 10. Produce the evidence bundle

Retain:

- manifest and schema-validation result;
- exact candidate/production asset hashes;
- default and selected parameter presets plus change timeline;
- raw/summarised performance metrics and traces;
- CSS/property consumer and bottleneck reports;
- test results with environment/device/refresh rate;
- fixed-viewport screenshots and DOM/overflow records;
- physical-device sensor recordings where applicable;
- parity, Unicode and accessibility results; and
- rollback reference and unresolved findings.

Link the bundle from the release's one same-date Markdown report. Separate verified, inferred, unavailable, unknown and blocked evidence.

For a coordinated WordPress plugin, run read-only Unit and Browser phases before Release. Release must inspect a physical-evidence manifest and stop before package creation if a nominated refresh-rate gate is absent. Run the page-specific Prelive phase separately so canonical parity, exact render evidence, capacity, payload and action-time approval remain visible rather than being collapsed into the plugin result.

## 11. Decide, then hand off to publication workflow

Run `validate_effect_harness.py --mode prelive`. Any required `FAIL`, `BLOCKED` or `NOT RUN` blocks readiness.

The harness never publishes. If the effect is ready, stage the exact WordPress payload and use the WordPress EPK publication workflow to obtain action-time approval, save once, and repeat signed-out verification at 1440, 900 and 390 px. Reconcile local artifacts only to the verified live result.

## Potential problems

### Parameter extremes can create a misleadingly easy test

- **Symptom:** extreme values appear smooth only because they disable motion, reduce particle count to zero or avoid the expensive cue state.
- **Cause:** controls were tested independently without retaining representative active work.
- **Corrective action:** define workload-preserving boundary cases and pairwise combinations, then exercise the expensive cue and deterministic path at each relevant extreme.
- **Verification:** the evidence names the active workload, rendered layer/particle counts and cue state for every performance result.
- **Limit:** pairwise testing does not prove every possible high-dimensional combination; add targeted cases for known interactions.

### Local iframe success can hide WordPress transport changes

- **Symptom:** the harness passes but public CSS is absent or layout differs.
- **Cause:** WordPress inserted formatting nodes, damaged multiline inline CSS, changed asset versions or persisted a different payload.
- **Corrective action:** keep readable and exact transport forms, hash both, and repeat DOM/stylesheet/sentinel checks against the signed-out persisted response.
- **Verification:** the saved payload and public sentinels match the approved candidate, with one marker and parsed stylesheet.
- **Limit:** local harness success is a pre-live gate only.
