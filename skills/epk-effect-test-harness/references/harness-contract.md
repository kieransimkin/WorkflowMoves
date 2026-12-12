# Live harness contract

## Architecture

The harness has five layers:

1. `live-lab.html` — parent controls, presets, simulator and metrics.
2. `candidate.html` — exact candidate markup and production assets in a same-origin iframe.
3. `harness-probe.js` — bounded performance observation loaded before production JavaScript.
4. `harness-bridge.js` — validated parent/iframe messages and metrics export.
5. `effect-under-test-adapter.js` — the only release-specific test file; binds neutral harness commands to production functions.

Do not put creative rendering logic in layers 1–4. Keep layer 5 thin enough to audit against the production adapter.

## Manifest

`effect-harness.manifest.json` is the authority for the test target. It must declare:

- schema version;
- effect slug/title/page ID/root selector;
- candidate and production asset paths;
- production file hashes once integrated;
- release BPM/master evidence;
- viewport and physical-device matrix;
- master, timing and effect parameters;
- cue names/types/order;
- owned and stable-control selectors;
- performance budgets;
- CSS property classifications; and
- expected evidence files.

Parameter fields:

| Field | Meaning |
|---|---|
| `id` | Stable lowercase identifier |
| `group` | `master`, `timing` or `effect` |
| `type` | `range`, `number`, `checkbox`, `select` or `readonly` |
| `default` | Verified default or explicit candidate default |
| `min`, `max`, `step` | Numeric bounds where applicable |
| `unit` | Display/application suffix such as `ms`, `deg`, `px`, `%`, `ticks` or empty |
| `apply` | `css-variable`, `adapter` or `readonly` |
| `target` | CSS variable name or production-adapter parameter key |
| `performanceSensitive` | Whether boundary/pairwise performance capture is mandatory |
| `description` | What the control changes and the safe interpretation |

Changing BPM in the lab is comparative only. The verified production preset must use the canonical release BPM and retain its evidence.

## Message protocol

Parent-to-candidate messages use `channel: "epk-effect-harness/v1"` and one of:

- `configure` — manifest subset and complete parameter values;
- `set-parameter` — ID and typed value;
- `set-motion` — normalized `x`, `y`, source and timestamp;
- `fire-cue` — cue name/type/time;
- `reset` — restore neutral state and verified defaults;
- `snapshot` — request current applied state;
- `start-capture` — clear bounded buffers and start measurement; or
- `stop-capture` — stop and return raw/summary metrics.

Candidate-to-parent messages use:

- `ready`;
- `parameter-applied`;
- `snapshot`;
- `metrics`;
- `warning`; or
- `error`.

Accept messages only from `window.parent`, the same origin, and the exact channel. Never accept code, selectors, HTML, URLs or function bodies from a message. Cue text remains data.

## Effect adapter API

The release-specific adapter exposes:

```js
window.EPKEffectUnderTest = {
  configure(manifest),
  applyParameters(values, changedId),
  setMotion({ x, y, source, timestamp }),
  fireCue({ name, type, time }),
  reset(),
  snapshot(),
  registerCueHandlers(probe)
};
```

All methods are synchronous unless explicitly documented. If work is deferred, return a description of the scheduled child work and instrument that callback separately.

`registerCueHandlers(probe)` must wrap actual page-specific callbacks with `probe.wrapCueHandler(stableId, callback)`. Do not wrap only a test surrogate.

## Live controls

The lab must:

- build controls from the manifest rather than hard-code effect names;
- show default and current effective values;
- apply input events live without saving files;
- debounce text/number entry but update range controls on input;
- preserve values while motion paths and cues run;
- expose reset, baseline/candidate A/B, import and export;
- mark every parameter change in the capture timeline;
- warn when a value is outside the production preset or uses an unverified BPM; and
- prevent invalid values from reaching the adapter.

The preview must remain usable at 1440, 900 and 390 px. The control panel may sit beside the preview on wide screens and above it on narrow screens; it must not change the iframe's measured viewport.

## Simulator

All synthetic paths produce normalized `[-1,+1]` values and use the production mapper/adapter:

- `gentle`: low-amplitude smooth dual-axis motion;
- `sweep`: full X, full Y and diagonals with neutral returns;
- `spin`: deterministic seeded multi-axis path, not uncontrolled randomness;
- `maze`: stops, reversals, corners and small corrections; and
- `noise`: small stationary jitter to verify the dead zone and settling.

Record path name, seed, duration, sample rate and exact sample list/hash. Native device tests separately record secure context, permission path, orientation angle and trusted event counts.

## Performance probe

Use `performance.now()` and bounded numeric buffers. Instrument:

- orientation handler entry/exit;
- rAF request, callback entry/exit and whether a visual commit occurred;
- sample age at commit;
- cue detection, re-index, owned-animation reset and total dispatch;
- each named effect cue handler;
- long tasks when supported;
- frame intervals and effective FPS; and
- instrumentation/UI overhead separately.

For every span report count, total, mean, p50, p95, p99 and maximum. Also report received/rejected/coalesced/committed sensor counts, frame intervals exceeding 1.5×/2× refresh, longest missed-frame sequence, errors and buffer overflow.

The metrics UI should refresh at most twice per second and outside measured callbacks. Do not log each event to the console or DOM during capture.

## Presets and export

An exported preset contains:

- schema/effect/version/page;
- UTC and Europe/London timestamps;
- complete parameter values and changed-from-default list;
- verified BPM/master evidence and production asset hashes;
- simulator/native-input metadata;
- capture summary and raw-evidence filenames; and
- `candidate`, `verified-default` or `exploratory` status.

Import validates schema, effect slug, parameter IDs/types/ranges and BPM status. Importing a preset never grants permission to change production.

Machine-readable gate results use `effect-harness-results.schema.json`. Every required test has a stable ID and `PASS`, `FAIL`, `BLOCKED` or `NOT RUN` status; the record includes environment, artifact hashes, parameters, performance summary, CSS findings, bottlenecks, evidence paths and blockers.

## Security and mutation boundary

- Bind the local server to loopback only.
- Do not place credentials, WordPress cookies, reusable upload tokens or private masters in the harness.
- Do not load a private master solely to animate; use documented BPM/duration metadata unless controlled audio testing is required.
- Do not implement POST/PUT/PATCH/DELETE routes to WordPress.
- Do not auto-upload evidence.
- Treat live WordPress URLs as read-only canonical references.

## Potential problems

### Global rAF wrapping can include unrelated page work

- **Symptom:** rAF time appears high but the trace shows player, theme or browser-adjacent callbacks rather than the effect.
- **Cause:** the generic probe times all page rAF callbacks when production callbacks do not expose stable labels.
- **Corrective action:** retain the global total, add stable production test-hook labels around effect rAF callbacks, and report both effect-attributed and page-total values.
- **Verification:** callback counts/durations reconcile to the total and named effect callbacks appear separately.
- **Limit:** never discard page-total performance; unrelated work still affects the user's frame rate.

### CSS variables can conceal a risky property

- **Symptom:** the scanner labels a high-frequency `--tilt-*` write safe while its consumer animates `background-position` or a layout property.
- **Cause:** classification stopped at the variable write.
- **Corrective action:** resolve every `var(--name)` consumer across stylesheet, inline style and pseudo-element rules and assign the worst consumer classification.
- **Verification:** the report lists each variable, every consumer property and the resulting risk.
- **Limit:** dynamically constructed styles remain blocked until observed through browser instrumentation.
