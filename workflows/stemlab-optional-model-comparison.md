# Compare StemLab's optional model evidence

Provision the optional dependencies in compatible project-local workers, then
use as many relevant, runnable independent models as the authorised analysis
can usefully compare. Start with saved outputs on the same source clock and
run missing evidence on representative passages before extending to a whole
song. Record each model's coverage and disagreement; retain the strongest
supported result for the passage and the alternatives that explain the choice.

![Illustrated dependency isolation and evidence comparison](media/stemlab-model-comparison.svg)

*Generated contract illustration. Worker availability is separate from model
accuracy and artistic approval.*

## Provision and verify the workers

Check the current official StemLab release, imported distribution and command
help. Inspect `doctor`, `models`, `midi-models` and `evidence-models`; consult
the matching [evidence](https://github.com/kieransimkin/stemlab/blob/v1.15.0/docs/evidence-models.md)
and [MIDI](https://github.com/kieransimkin/stemlab/blob/v1.15.0/docs/midi.md)
contracts. The `all` extra omits specialist alignment, MIDI, evidence and
research extras. Audit every declared extra rather than treating `all` as a
complete installation.

Keep incompatible packages in separate workers. For example, Qwen-ASR 0.0.6
requires Transformers 4.57.6 while sentence-transformers 6.1 requires
Transformers 5 or later. Reuse verified compatible dependencies read-only;
never downgrade a live analysis or rendering environment. Preserve the exact
interpreter, dependency versions, package origins and checkpoint revisions and
hashes. Model weights, package/model caches and model-specific workers belong
under the owning StemLab project's ignored `models/`.

Preflight create/write/read/atomic rename/cleanup with the exact interpreter
and intended output parent before installation or inference. A package
listing, module discovery, import, checkpoint load and successful inference
are separate readiness states. Check the selected dependency closure and
exercise the actual StemLab adapter on a bounded authorised input. Preserve
failure logs and unsupported/platform/licence states. A registry entry for an
external command does not mean the upstream application is provisioned.

StemLab 1.15.0 also reads selected evidence-worker defaults from the trusted
host's `STEMLAB_PROJECT_BACKENDS` inventory. CLI, Python and MCP evidence jobs
can therefore share the same qualified worker/checkpoint bindings. Set that
absolute private inventory path before starting the host; explicit CLI/API
mappings win. It enables no additional model, download or device choice.
Remote MCP requests still cannot supply executable or model paths. Keep
running services' startup state distinct from a saved future configuration.

Keep the machine-specific inventory in `Tools/StemLab-optional-backends.json`
or the job's configured private inventory. Record model ID, worker Python,
checkpoint path, terms, status, verification receipt and unavailable reason.
This inventory is local configuration; it is not part of a public package.
Use supported `--backend-python MODEL=PATH` and `--model-path MODEL=PATH`
arguments rather than relying on the interactive shell's `PYTHONPATH`.

## Select a broad, appropriate comparison

| Question | Independent evidence to compare | Source and acceptance |
| --- | --- | --- |
| Word onsets, releases and missing lyrics | Faster Whisper recognition, stable-ts, wav2vec2 CTC, Qwen and Parakeet CTC; SOFA-SynthGT for eligible non-commercial research; HeartTranscriptor where provisioned | Exact canonical occurrences on master-aligned lead/full vocals and master context; score onsets and releases separately; retain CTC emission-duration flags and SOFA native phonemes; repeat doubtful crop edges; preserve unmatched words |
| Vocal entrances, gaps and sustained releases | FireRed AED, vocal waveform/energy and SwiftF0 beside word estimates | Activity/pitch supports inspection, with source/frame mapping; neither supplies missing words nor establishes silence alone |
| Beats, tempo changes and rhythmic cuts | Beat This, BeatNet, Beat Transformer and eligible Vamp evidence on master and labelled percussion | Compare half/double tempo, phase and fixed-grid residuals; one vote per detector family per cluster |
| Pitched notes and instrument parts | Basic Pitch on pitched stems; Transkun and high-resolution piano transcription on piano; MR-MT3 and YourMT3 on the mix | Reuse saved separation; compare onset/release, pitch and instrument identity on suitable sources; estimated MIDI parts are distinct from audio stems |
| Sections, harmony and loop context | All-In-One, SongFormer where provisioned, lv-chordia and existing harmonic evidence | Keep alternate section boundaries and chord labels; review the actual loop context and unchanged master seam |
| Lyric/music meaning | Existing lyric semantic models; explicitly eligible MuQ or MOSS-Music routes | Descriptive evidence remains separate from precise timing and canonical lyric wording; honour selected checkpoint terms |

For a substantial new analysis, retain a capability row for every relevant
family: reused, newly run, failed, unavailable, restricted or inapplicable,
with its reason. Use all eligible independent alternatives that can inform
the decision within the job's actual resource and timing limits. Installation
does not authorise an expensive catalogue sweep, a restricted checkpoint's
production use or a new paid service. Preserve active GPU ownership; select
CPU workers or defer a materially expensive comparison with a named next step.

## Run through StemLab's existing contracts

Use a saved analysis to preserve source routing and avoid repeated separation:

```text
stemlab evidence ANALYSIS --output NEW-EVIDENCE --model qwen_forced_aligner --model firered_aed --model swift_f0 --canonical-text lyrics.txt --device cpu --backend-python qwen_forced_aligner=QWEN_PYTHON --backend-python firered_aed=FIRERED_PYTHON --backend-python swift_f0=PITCH_PYTHON --model-path qwen_forced_aligner=LOCAL_QWEN_CHECKPOINT --model-path firered_aed=LOCAL_AED_CHECKPOINT
stemlab midi ANALYSIS --output NEW-MIDI --model basic_pitch --model transkun --model piano_transcription --model mr_mt3 --model yourmt3 --device cpu --backend-python basic_pitch=BASIC_PITCH_PYTHON --backend-python transkun=TRANSKUN_PYTHON --backend-python piano_transcription=PIANO_PYTHON --backend-python mr_mt3=MT3_PYTHON --backend-python yourmt3=MT3_PYTHON
```

These are comparison templates. Resolve the inventory, input suitability,
checkpoint readiness and terms for each requested model first. Missing piano
stems and unavailable checkpoints remain explicit skips or holds. Outputs go
to new directories, with per-model raw artifacts and logs. Preserve canonical
masters, approved lyrics, timings and previous results. The default offline
guard remains in force; explicitly provision useful authorised checkpoints
before running a selected model.

## Compare Parakeet and SOFA on bounded known text

Use `parakeet_ctc` for English excerpts up to 360 seconds and `sofa_synthgt`
for English excerpts up to 30 seconds. Both require the exact supplied lyrics
for the excerpt. Preserve the original recording hash and exact source-frame
crop origin; add that origin once when moving excerpt evidence to the master.
SOFA needs a reviewed local source/checkpoint bundle and a compatible isolated
worker. Its SynthGT checkpoint is CC-BY-NC-SA-4.0 and remains an explicit
research selection, outside normal production defaults. Unknown words need
reviewed pronunciation overrides; never silently skip or respell them.

With the trusted host inventory configured, the existing commands resolve the
selected workers. Otherwise supply native `--backend-python` and `--model-path`
arguments explicitly:

```text
stemlab evidence vocal-excerpt.wav --output aligner-comparison --model qwen_forced_aligner --model parakeet_ctc --canonical-text excerpt-lyrics.txt --device cpu
stemlab evidence vocal-excerpt.wav --output sofa-research-comparison --model sofa_synthgt --canonical-text excerpt-lyrics.txt --device cpu
```

The second command is for an explicitly eligible research comparison. Keep each
raw `alignment.json` and SOFA's `phonemes.json`, pronunciation choices and phone
to canonical-word occurrence mapping. Parakeet's minimal CTC token activations
can be brief spikes inside longer words; retain
`ctc_token_occupancy_not_phonetic_duration`. These spans do not independently
establish acoustic releases or complete word-highlighting durations.

![Actual four-model word candidates on one synthetic speech recording](https://raw.githubusercontent.com/kieransimkin/stemlab/v1.15.0/examples/known-text-aligners/comparison.png)

*Actual native CPU outputs: Parakeet, SOFA, retained Qwen and wav2vec2 CTC on
the same seven-word synthetic recording. Pairwise disagreement is not accuracy;
startup plus inference timings are not a controlled speed ranking.*
[Exact synthetic audio and numerical comparison](https://github.com/kieransimkin/stemlab/tree/v1.15.0/examples/known-text-aligners).
The static result chart explains the experiment; use the existing word-audition
demonstration below for listening review. A terminal-loading video adds no
useful timing evidence. Read the [native setup and limits](https://github.com/kieransimkin/stemlab/blob/v1.15.0/docs/known-text-aligners.md).

## Evaluate before choosing or combining

For an authorised catalogue batch, use the
[forthcoming-release timing procedure](stemlab-future-release-timing.md).
Exclude approved manually corrected timing and keep a separate source-bound
candidate index. Preserve earlier artist decisions and reviewed candidates;
new model output or a newer analysis date alone does not approve replacement.

Compare the same recording, occurrence and sample bounds. Retain source hash,
rate/frame count, input view, model family/checkpoint, crop/context and
crop-to-master mapping. Alternate crops and stems from one checkpoint remain
one model family. Report runtime, coverage, failures, disagreement and the
metric's units and population. Use held-out artist references when available;
keep them read-only and separate from acoustic ground-truth claims.

For lyrics, compare missing/instant/backward words, onset and release error,
crop stability and visible-frame completeness separately. Use
`lyric-ensemble`, `lyric-word-check` and `lyric-display` as applicable, then
audition difficult transitions on the master clock. Map raw optional evidence
to canonical words and native frames before assembling an ensemble request.
Do not average every timestamp or select a model solely by its whole-song
match score. A forced match can attach supplied words to the wrong repetition
or follow a crop edge. More independent evidence helps expose these failures;
it does not guarantee a better combined track.

StemLab 1.15.1 also retains Qwen's raw predictions before upstream timestamp
repair. Changed edges can include interpolation and carry review flags;
canonical reconciliation preserves those flags. Keep them in ensemble
observations so repaired estimates cannot count as clean corroboration. An
unavailable audit is explicit. Older reports without the audit remain useful
comparisons but cannot establish whether returned edges were repaired.
[Audit fields, synthetic example and limits](https://github.com/kieransimkin/stemlab/blob/v1.15.1/docs/evidence-models.md#qwen-timestamp-repair-provenance).

The [published crop experiment](https://kieransimkin.co.uk/2026/11/13/when-the-word-moves-with-the-crop/)
shows why repeated crop checks and separate word/line policies matter. Retain
the real paired metrics for any new comparison rather than transferring that
experiment's ranking to another song.

![Actual StemEdit word audition interface](https://raw.githubusercontent.com/kieransimkin/stemlab/v1.14.4/docs/screenshots/lyric-audition-active-word.png)

*StemLab's actual word audition interface. The screenshot demonstrates the
review surface, not the quality of newly installed model outputs.*
[Play the existing StemEdit demonstration](https://raw.githubusercontent.com/kieransimkin/stemlab/v1.14.4/docs/screenshots/lyric-audition-demo.webm)
with user-controlled playback. Dependency installation itself has no useful
motion to demonstrate, so no new installation video is required.

## Handoff

Retain the inventory and verification receipts, all model outputs, comparison
table, chosen evidence, unresolved disagreements and listening/artist-review
state in the job's existing dated report. Record `Blogworthiness: PASS` or
`Blogworthiness: FAIL` with reason and evidence; a passing story also needs its
angle, current-post/draft duplicate check and concrete next action. Shared
guidance being installed does not prove another running chat adopted it.

## Potential problems

- **`all` is present but specialist models are missing:** audit declared extras
  and each selected worker; registry listing in the parent interpreter does
  not inspect every isolated worker.
- **A single dependency resolver rejects the combined install:** preserve the
  exact conflict and isolate the affected model family. Verify its actual
  imports and closure before reporting readiness.
- **A requirement/constraint path is truncated at a space:** invoke the
  resolver from the owned profile directory with relative input, constraint
  and output filenames. Preserve logs and check saved files before retrying.
- **A speech model returns plausible sung-word timings:** compare repeated
  occurrences, crop stability and audible onset/release evidence; speech
  benchmarks do not establish singing accuracy.
- **A research model cannot run on this host or has restricted terms:** retain
  the exact platform/checkpoint/permission hold and use the other eligible
  alternatives. Never silently substitute an unrelated same-named package.
