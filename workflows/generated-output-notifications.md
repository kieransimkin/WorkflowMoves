# Deliver generated outputs through VibeFlow

Every newly generated user-facing artifact should have a producer notification,
with an independently verifiable final receipt. This is a local delivery
contract, not permission to generate, transfer remotely, publish, spend, or
replay old work. Keep private inputs, credentials, raw logs, audit/check reports,
temporary chunks, unaccepted candidates and frozen jobs out of the asset stream.

## Choose the actual owner before execution

| Route/output | Publisher | Verification |
| --- | --- | --- |
| FrameRudiments render, image, zoom/depth, scene, preview, encode/video or export | Native FrameRudiments independent producer | Exact runtime; actual committed endpoint stage, asset/bitmap receipt and matching hash |
| RasterMoves generation, enhancement, upscale, overscan, refinement or intermediate bitmap | Native RasterMoves independent producer | Actual model/runtime and committed output; never re-emit it as WorkflowMoves |
| StemLab audio/MIDI/export, TuneMoves audio/stems, SonicMoves, DanceRudiments, PixelCue, PrismMoves, LikenessForge | Owning native API when supported, including native CUE diagnostics distinct from generated file attachments | Verify actual supported producer API; absent coverage is a gap, not proof of delivery |
| FFmpeg or other non-native local derivative, assembled media, final document/file export | WorkflowMoves generated-output adapter below | Fresh declared outputs, exact completed command, hashes and receiver ACK |
| EvoLink, Suno or other provider output / downloaded image, audio, video | Provider's supported native delivery, otherwise WorkflowMoves during fresh verified local promotion | Retain actual completed task, downloaded source hashes and decode/validation; only publish the freshly promoted accepted file, never URLs, request records, or a historical download |
| Plans, dry runs, preview of installation, validation/readback, existing/frozen jobs, QA/log files | None | Keep existing evidence/notification policy; no fabricated generation or duplicate output |

Use native producer notifications for native commands. A wrapper is not a
replacement for a missing native event and must not re-publish native outputs.
Report unsupported native paths to the owning component. Check the actual
installed runtime/API, including standalone wrappers, not only release notes.
Selected headless/isolated jobs still open their producer socket; they do not
start a tray merely to send events.

## Direct native controllers and checkpointed work

A low-level model/pixel API may bypass its owning native CLI's notifier.
Verify the actual entrypoint, not merely imports or release notes. If it does
not already emit, integrate the released `danceflow_vibeflow.moves` and `cues`
APIs into the owning controller (or a notification-only observer of settled
fresh checkpoints). Register `moves.ensure_service(producer=owner)` before
work even when `VIBEFLOW_AUTOSTART=0`. Do not create a duplicate producer
for an existing native event. Probe actual IPC dependency imports in the
selected Python environment, not just the VibeFlow package/API. Use installed
compatible dependencies; do not mutate a running model or restart the tray.

Use a stable 32-hex CUE update ID derived from immutable job/stage identity,
monotonically increasing revisions, and verified contiguous accepted counts.
Hash-check actual terminal/artifact/acceptance receipts before reporting.
Distinguish a completed stage from a completed render. Pending or rejected
candidates are not final assets. Use `cues.flush_cues` for short-lived workers;
queue drain is not receiver acknowledgement. A fresh accepted final seal may
publish its exact verified file once through the owning `moves.publish_file`.
Verify the receiver's matching CUE ID/revision or original asset SHA-256;
never claim visible popup without observation. No historical replay, duplicate
assets, fabricated progress, or generation rerun to recover a missed alert.


For FrameRudiments native zoom workers, prefer the actual selected runtime's
`framerudiments.native_stage_progress` publisher
([contract](https://github.com/kieransimkin/FrameRudiments/blob/main/docs/native-stage-progress.md)).
Probe the module in the real producer interpreter before work; a durable
worker may generate valid tiles without importing VibeFlow at all.
The FrameRudiments parent orchestrator supplies the verified ordered
terminal receipt hashes and immutable plan/attempt identity at measured
new structure and detail checkpoints. Use a separate field-assembly and
field-review stage; a 299/299 detail tile event is not a completed/accepted
layer. An accepted final asset still uses the normal owning asset
publisher. Never announce old states as live generation, regenerate
tiles just to show them, or duplicate an existing native notification.
If this capability is absent in the selected release, use the existing
verified observer below only where it genuinely applies and report the
missing producer integration. Do not silently swap runtimes.

For a verified current non-notifying checkpointed native controller, import
`AcceptedCheckpointObserver` from `Tools/WorkflowMoves/notify_generated_outputs.py`.
Run one lightweight observer from the compatible native IPC interpreter, outside
and without mutating the renderer. The owner supplies a read-only schema-aware
`verify` callback validating exact actual terminal, visual/technical acceptance,
artifact hashes, plan and immediate-parent lineage; it returns an ordered
contiguous list of `{accepted: true, ordinal: N, plan_sha256, receipt_path,
receipt_sha256}`. Optionally include `preview_path` and `preview_sha256` only for
an actual bounded accepted image. The utility rechecks receipt/preview bytes,
never performs acceptance itself, and can only report a current verified job.

Pass explicit owning `producer`, CUE `kind`, `subject`, immutable `plan` path
and `plan_sha256`, `maximum`, `verify`, observed `history_db`, one persistent
job-specific `journal`, and released `moves`/`cues` modules. Call
`run(current_job_verified=True, timeout=..., poll=...)` only after confirming
the active job and no existing notifier for its events. Use the same journal
and one owner for the job. It posts only the latest real contiguous accepted
snapshot, advances monotonically with a stable ID, checks the actual receiver
SQLite cursor and optional archived bitmap before recording receipt. It does
not replay older depth snapshots; an unmatched send intent or interrupted
owner marker holds for diagnosis, not retransmission. Any stage-complete
progress remains distinct from a completed final deliverable; only an exact
fresh accepted final file is eligible for final asset publication. Optional
accepted intermediate frames use `preview` stage, never final, to respect
retention. No assertion of popup visibility from database receipt alone.

## Non-native fresh output adapter

Use the runtime with the released `danceflow-vibeflow` asset API, not the
unrelated PyPI package. The adapter runs an authorised generator without a
shell, starts only its own WorkflowMoves producer, preserves child environment,
and does not start or restart a tray. Choose all exact final deliverable paths
before running; their parents must exist. For example, a newly generated
non-native video derivative:

```text
python Tools/WorkflowMoves/notify_generated_outputs.py run --label "Final derivative" --output video=out/new.mp4 --receipt out/notification.json -- ffmpeg -i source.mp4 -c:v libx264 out/new.mp4
```

Declare each output with another `--output KIND=PATH` (image/audio/video/file).
For remote media first complete the provider's normal allowed generation,
download and decoding/inspection; wrap the fresh final promotion command to
a previously absent user-facing output. Never wrap native FrameRudiments or
RasterMoves, a validation or replay command, an overwrite, an old job, or a
pure source copy presented as generation. The adapter requires all declared
outputs to be new regular nonempty files and the generator to exit successfully;
it hashes them before publishing with one workflow/job identity and distinct
nodes. It records completion separately from delivery. CUE progress is
indeterminate advisory metadata until the actual operation completes (where
supported), never evidence of visible popups. No arbitrary directory sweep or
queue replay. Missing IPC or subscriber leaves the actual output available and
records the delivery gap, not a false success. Do not rerun creation solely to
recover a missed popup.

## Read-only compatibility and delivery checks

```text
python Tools/WorkflowMoves/notify_generated_outputs.py probe --producer-python PATH_TO_ACTUAL_PYTHON --tray-registry OBSERVED_RUNNING_TRAY_REGISTRY
```

The probe imports the selected producer API and IPC dependencies without starting its service. `producer_ipc_dependencies_unavailable` identifies missing or non-importable transport modules, not a tray discovery failure.
Record its version, module and registry, and establish the running tray's
actual discovery path from independent process evidence. On Windows, older
VibeFlow used `%LOCALAPPDATA%/RasterMoves/ipc`; newer producers use
`%LOCALAPPDATA%/Temp/DanceFlow-IPC`. A legacy-only tray will miss migrated
producers; newer dual-discovery trays may read both. A registry mismatch is a
diagnostic, not permission to restart, copy tokens, launch duplicate receivers,
or change the registry. A version string or endpoint descriptor alone is not
delivery evidence.

`receiver_acknowledged` means the authenticated native receiver acknowledged
the final asset transfer; compare its stored original SHA-256 with the receipt.
`no_asset_subscriber`, `unavailable`, `changed_not_sent` and `unconfirmed` are
not successful delivery. Popup visibility additionally requires actual
desktop observation, tray notification mode and unpaused state. Never claim
a notification was visible just because an asset was sent. Keep disk use
bounded: VibeFlow archives exact assets locally; no duplicate fallback or
historical replay without explicit direction.
