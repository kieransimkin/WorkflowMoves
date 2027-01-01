# WorkflowMoves agent guidance

## Contribute reusable skills and workflows via pull requests

Whenever this task creates or materially updates a user-owned reusable skill or workflow, contribute the public-safe generalized source and its associated files back to [WorkflowMoves](https://github.com/kieransimkin/WorkflowMoves) through a pull request against current `main`, as part of the same task. Read the [contribution workflow](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/contribute-skills-and-workflows.md), or the installed `Workflows/contribute-skills-and-workflows.md` when present. Use `skill-creator` for new or materially updated skills, check existing coverage, preserve licensing, remove private/project-specific material, test the real entry point and guarded installation, and record the actual PR link and checks in the handoff. Never silently leave a reusable change local-only or push directly to `main`. If delivery is blocked, keep an exact sanitized patch/branch and report the specific blocker and continuation; do not publish unlicensed third-party or bundled/system skills. After merge, reconcile the installed copies with verified canonical source, preserving local customizations and avoiding live job changes. This rule does not authorize other publishing, deployment, model downloads, or disclosure. Existing review and merge gates still apply.

## Full ecosystem and release preflight

For native lyric model fusion, follow `workflows/stemlab-lyric-fusion.md` and
preview its dedicated routes before installation. Require the actual qualified
StemLab 1.16.0+ runtime, exact master and canonical occurrence identity, independent
family grouping, retained repaired-edge exclusions and separate word/line gates.
The guidance does not authorise model downloads, timing adoption or worker restarts.

For blog API collections use the native declared page count, retain missing-header
holds and preserve original-versus-display media identity. Follow
`workflows/wordpress-blog-readback-and-pagination.md`; exact manifest, duplicate,
single-mutation and publication gates remain required.

Before every new workflow run, check the latest stable official release and observe the actual runtime used by the job. Follow [the shared preflight](https://github.com/kieransimkin/DanceFlow/blob/main/docs/workflows/release-preflight.md), this project's [people-and-agent guide](docs/ECOSYSTEM.md), the selected route manifest and each relevant Potential problems section.

Review the complete relevant capability inventory rather than only a familiar command. Use and compose every DanceFlow component that materially serves the authorised task: FrameRudiments for offline video composition, StemLab for audio and timing evidence, DanceRudiments for native movement, DanceMoves for live web motion, PrismMoves and PixelCue for visual evidence, and the other maintained packages through their supported file or API contracts. Preserve independent tool identities, exact source/package identity, clocks, privacy, costs and separate deployment gates.

Run the additive installer with `--check` first. Preserve surrounding project text and private evidence. A passing preview does not prove installation; a written rule does not prove adoption. Implement and verify the smallest reusable improvement when the work reveals a real shared gap, or record why existing capabilities suffice when no change is justified.

Downloaded model weights and model caches belong under `models/` in the owning DanceFlow project and remain ignored by Git. No catalogue checklist expands task scope or authorises model downloads, training or publication.

## Route rapid AI zooms before encoding

Fast, rapid, beat-bounce and one-beat push/pull requests, or an authored leg
of two seconds or less, must discover the `render-fast-ai-zoom` skill and
`workflows/framerudiments-fast-ai-zoom.md` before choosing the display recipe.
For new fast AI zooms start with the independent-time smooth C2 detail-following
camera, plan exact swept native full-field coverage before final inference,
and record all explicit reuse/expansion decisions. Preserve authored/frozen
profiles; no silent fallback.
Check the actual camera cadence, the 216° shutter/exposure integration and the
nine-frame apex focus return. For a new fast AI zoom, default to true 2×
linear world overscan, compatible whole-field SD1.5 Canny conditioning,
registered learned CPU SPAN baseline and a separate SD Turbo detail pass.
Before permitting positive child alpha, validate the actual full viewport
coverage at every continuous camera sample and accepted central-crop lineage
with the selector's proof preflight. Use the actual selected Python environments
and require compatible native RasterMoves overscan-layer and FrameRudiments
plan/prove/fast_zoom features, rather than project-specific wrappers. Version
strings alone are insufficient; no automatic install or fallback. Preserve
frozen jobs, raw model depths,
timing and prompts; any alternate artist-approved path requires separate
actual evidence, never automatic fallback.

<!-- Managed identity: ## Route scene-to-scene structure morphs through prepared bridges -->
## Route scene-to-scene structure morphs through edge-fitted meshes

For physical scene structure transformation, discover
`Workflows/framerudiments-scene-structure-morph.md` and use a single native
`edge_mesh_morph` control mesh on the original two images. Start with native
`mesh_match_mode: network`, matching all detected edges bidirectionally. Use
`edge_mesh_strong_morph` when broad structure needs more movement; it transports
major structures before fine edge matching in common mesh space. Allow handles to bunch on the
same structure in detail-poor regions,
prove no folds across the entire motion, and use reviewed region mattes with
the separate native contour-occlusion mode, instead of a timed opacity reveal. Do not generate
intermediate images by default. The earlier prepared AI bridge and
`structure_handoff` effects remain separate, explicit creative techniques.

## Author musical transitions and effects in beat units

For new music-synchronised transitions, effects, blends, fades, holds, cues and camera boundaries, follow `Workflows/beat-timed-transitions-and-effects.md`. Prefer beats, integral 16 ticks or 64 pips per beat (not MIDI PPQ) when BPM or a reliable beat map is known; prefer the exact source-bound variable StemLab grid with an explicit source/excerpt/repeat anchor. Use one explicit unit per value, resolve actual endpoints and preserve existing authored numeric/frozen jobs, explicitly requested clock durations and physical shutter, measured and resource clocks. Do not guess BPM or phase or claim unsupported native fields; check the actual installed runtime, then verify rendered boundaries.

## Deliver generated outputs without duplicate notifications

For every new user-facing output, follow `Workflows/generated-output-notifications.md`: use the owning native producer when it supports notifications; for a non-notifying generator use the installed fresh-output adapter with explicitly declared final paths. Keep producer sockets active even when headless tray autostart is suppressed. Do not re-emit native outputs, inputs, old jobs, validation/dry runs or scratch. Verify the actual producer/receiver registry compatibility and final asset receipt; popup visibility requires desktop observation. Do not restart or start another tray merely to repair delivery.

## Preflight temporary-directory access

Before any long, costly, model-backed, media-rendering, build, test, packaging or release command that creates private or atomic temporary directories, run a disposable preflight with the exact runtime, user or sandbox, and intended output parent. The probe must create a unique directory, write and read a file, atomically rename it, then remove the file and directory.

Keep temporary data and caches under the owning project on `Z:`; model weights and model-specific caches remain under that project's ignored `models/`. If the probe returns `WinError 5`, access denied, a rename failure or a cleanup failure, stop before the expensive command. Preserve the exact error and use the documented narrowly approved unrestricted recovery from the outset only when the task requires it. Use a fresh output directory and do not repeat the already-failing full job in the restricted shell.

After any unrestricted recovery, verify that the final output is readable and writable from the normal managed environment. If it is not, copy the completed bytes into a pre-created project-local directory that passed the probe, verify hashes, and retain the original failure and recovery evidence. Do not edit global ACLs, switch caches to `C:`, terminate unrelated processes or claim the underlying permission problem is fixed. Repositories that own temporary-directory creation should provide and test a reusable preflight helper rather than relying only on this instruction.
