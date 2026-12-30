# Analyse forthcoming releases without approved manual lyric timing

Use this for an authorised batch of upcoming recordings that still need lyric
timing evidence. Establish the release list from current release dates and
the project's own catalogue. An old `future` flag is not a date check. Keep
different artists' catalogues and private evidence in their owning projects.

![Shared source clock, isolated workers and retained comparisons](media/stemlab-model-comparison.svg)

*Generated contract illustration. Package availability, model coverage,
acoustic accuracy and artist approval are separate states.*

## Protect approved timing and identify the inputs

Read the current timing registry and the artist's approved final-timing store.
Exclude recordings with approved manually corrected timing from this batch;
hash the protected files and verify them again at completion. Recheck approval
before each new job. A later request for additional word evidence can define
a different scope. Preserve partial artist decisions at their actual scope,
including an approved line entrance or corrected performed ending.

For every included recording, retain the exact master SHA-256, sample rate and
frame count, the canonical words and provenance, existing review candidates,
and new output paths. Use current source identities rather than similarly
named old edits. Reuse only saved analysis on that programme clock. Equal
duration alone does not prove stem identity: retain its hash-matched source,
separation clock contract or measured mapping. Keep crop offsets explicit.

When recovering lyrics from an authorised service, retain the actual lyric
field and its owned song identity. Exclude interactive controls such as an
expanded field's More/Less button from the lyric-only derivative; retain the
raw container and document the exclusion. Save any tag-free derivative separately.
For an edited master, verify the relevant source passages and keep partial
matches distinct from whole-programme identity. Written lyrics, free ASR and
performed wording answer different questions; retain omitted or disputed
words for review rather than silently rewriting the source.

## Run useful independent evidence through StemLab

Verify the released runtime and the actual imported package. Use the shared
project launcher and trusted worker inventory. Read the host's
`Workflows/stemlab-project-runtime.md` where installed and the
[model comparison guide](stemlab-optional-model-comparison.md). Freeze each job's
recorded runtime; a configuration upgrade does not update a running worker.

Reuse valid saved recognition and vocal stems before new inference. New
recognition uses the full source clock, repetition-safe decoding and a fresh
process per input. A speech mask can omit singing. Keep that limitation on
saved masked evidence and use an unmasked comparison where it can resolve a
gap. Avoid repeated separation merely to exercise installed dependencies.

Compare appropriate, runnable independent families: Whisper recognition,
bounded wav2vec2 CTC, Qwen and Parakeet CTC. Use known-text crops with their
actual canonical occurrences when a backend's input limit or a poor region
requires them. Parakeet accepts at most 360 seconds; its token-occupancy spans
are not complete sung-word durations. SOFA-SynthGT is an explicitly eligible
non-commercial research choice, not a production-release default. Singing
activity and pitch traces from FireRed and SwiftF0 support inspection but
cannot supply missing words. Keep unavailable checkpoints and unsuitable
language or input states explicit; installation alone is not qualification.

StemLab 1.15.1 retains Qwen predictions before upstream timestamp repair.
Preserve every repair flag through reconciliation and ensemble composition.
Older unaudited reports remain comparisons; they cannot establish whether
an edge was interpolated and must not count as clean corroboration. Follow
the [Qwen provenance contract](https://github.com/kieransimkin/stemlab/blob/v1.15.1/docs/evidence-models.md#qwen-timestamp-repair-provenance).

Use the task's real resource limits. Preserve an active render's GPU and
frozen files. Select CPU, bounded threads and sequential heavyweight workers
when needed. Record elapsed startup-plus-inference time, source view and
failure logs. Check disk activity before declaring a quiet process stalled.
Preflight a newly created temporary directory and a temporary file in the
actual model-cache location from the worker's execution context. A plain
parent-directory write is insufficient. Resolve a denied cache/temp write
through the project's authorised recovery route before expensive inference.
Keep native children owned through exit if a progress write fails. Windows
readers can briefly deny an atomic rename; use bounded retries, preserve
the previous record and inspect retained native outputs before resuming.
Metadata failure must not abandon a weighted worker or trigger duplicate inference.
Keep weights and model-specific caches under the owning project's ignored
`models/`; this guide grants no new download, credit, upload or spending scope.

## Compare, rescue and gate complete exports

Retain each family's words, onsets, releases, missing/invalid intervals and
flags. Repeated crops or stems of one model remain one family. Compare paired
word populations, onset and release disagreement, coverage and tail values.
Disagreement is not error against annotated truth, and uncontrolled wall
times are not a model speed ranking.

If an aligner rejects text containing an unsupported token, inspect the exact
local tokenizer and identify the affected canonical occurrence. Keep the
failure and the original wording. When useful, retry supported line or word
blocks around it with observed audio boundaries, exact source-frame and
canonical-occurrence mappings, and explicit search context. An omitted token
stays untimed in that model's complete canonical inventory. Do not silently
spell out a number or discard a word to make the backend pass. One rejected
token need not remove the rest of a recording from comparison; recovered
blocks remain the same model family.

Use native `lyric-ensemble` to select source-bound observed edges. Replay
suspect crop edges with more real context and retain the alternatives. Never
interpolate missing words or lines, spread them uniformly, snap them to beats
or average conflicting onsets. A single sequential path cannot resolve
simultaneous lead and backing voices; keep part-specific evidence and holds.

Run `lyric-word-check` at the intended presentation rate, normally 60 fps.
Check every canonical occurrence, positive in-master intervals, order,
overlaps and visible frames. A high whole-song match score cannot waive a
failed word or section. Hold a complete highlight export when it is incomplete.
Export a complete review LRC only when every required first-word line anchor
and the native line/order gates pass. Keep held rows and their reasons usable.

Keep acoustic word edges separate from line visibility. Compare the first-word
baseline with any explicitly chosen pickup, hold or early-reading policy.
Preserve artist-specified display starts separately; do not move every word to
manufacture an earlier line. Existing reviewed candidates remain available,
and a newer analysis date alone does not make a draft better.

![Native word-audition interface on synthetic material](https://raw.githubusercontent.com/kieransimkin/stemlab/v1.15.0/docs/screenshots/lyric-audition-active-word.png)

*Actual interface demonstration, not listening approval of a batch.*
[User-controlled synthetic audition video](https://github.com/kieransimkin/stemlab/blob/v1.15.0/docs/lyric-audition.md#verification-and-recording).
Do not upload private forthcoming masters or lyrics for documentation; a
video of model loading adds no timing evidence.

## Make results available without promoting them

Save release-local raw results, a word-by-word comparison table, listening
priorities, native quality reports, line-display proposals and any eligible
review LRC. Retain source/lyric hashes and a batch index with completed,
failed, unavailable, restricted and held states. A completed analysis can
still have a held export.

For complete editable candidates, prefer the native combined line and word
LRC contract. Round-trip it through the native parser and verify canonical
text, every source-frame boundary and any artist visibility override. Keep
the original line-only and word JSON evidence. StemEdit's separate word
import requires observed starts and ends inside existing timed lyric lines;
diagnostic JSON with untimed occurrences remains review evidence until the
holds are resolved. A parser check does not establish listening approval.

![Actual native combined line and word LRC import/export controls](https://raw.githubusercontent.com/kieransimkin/stemlab/v1.15.0/docs/screenshots/stemedit-combined-lrc.png)

*Existing interface on a synthetic fixture, separate from release listening QA.*

In My Songs, use a separate candidate-analysis index at
`Releases/lyric-timing-analysis-registry.json`. Bind every entry to the actual
master and lyric snapshot, result paths and review state. Keep it separate
from the canonical timing registry. Future jobs should reuse a source-matched
candidate while preserving the approved manual timing authority. Do not
replace canonical LRCs or selected EPK timing attachments merely because a
batch completed. Adoption requires the relevant artist decision and readback.

Before handoff, verify protected timing hashes, output links and native
completion/error records. Report the real completed and held counts and the
next listening decisions. Apply the mandatory blogworthiness assessment in
the existing report after the main deliverable is verified: record PASS/FAIL,
reason and evidence; PASS also needs an angle, duplicate check and concrete
next action. A passing story does not authorise disclosure of private songs.

## Separate acoustic onsets from reading leads

Before offering a first-word lyric display candidate, compare the unshifted acoustic baseline with a 100 ms reading-lead preview and a gap-limited lead where supported. Keep the acoustic timing document unchanged, flag late outliers relative to any authoritative reference, and audition dense transitions and phrase entrances before recommending a display-only offset. Reading convenience does not qualify acoustic alignment.
