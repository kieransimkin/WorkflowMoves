# Build a native multi-model lyric timing candidate

Use a qualified StemLab 1.16.0 or later runtime. Check the actual imported
version and the current official release; a source checkout or package list
alone does not qualify a model. Preserve frozen jobs and approved timing files.

![Actual native intervals from three acoustic views and a selected draft](media/stemlab-lyric-fusion.svg)

*Measured output on the public seven-word synthetic speech fixture. The two
wav2vec2 checkpoints share one family. This is a comparison of estimates,
with no annotated accuracy reference. The static chart explains selection;
listening review remains a separate native audition step.*

## Establish the recording, words and part

Retain the canonical master hash, sample rate, frame count and authorised exact
lyrics before analysis. Keep blank physical lyric lines and repeated occurrences.
Reuse saved outputs only on that verified recording clock. Equal duration does
not prove source identity. Independent vocal parts need separate candidates;
unlabelled files do not establish which voice they contain.

Hash artist-approved timing and the canonical timing registry before work, then
verify those bytes at completion. New analyses and exports remain separate
unapproved review candidates. Never replace an artist-selected attachment or
adopt a new LRC merely because its structural checks pass.

## Add useful independent acoustic views

Run `stemlab lyric-models` to inspect the pinned local CTC catalogue. It includes
wav2vec2 base, large LV-60k and HuBERT large, with full checkpoint hashes, MIT
licences and upstream URLs. Provision only useful authorised models beneath the
owning project's ignored `models/` directory. The command does not download them.
The two wav2vec2 checkpoints are alternative views of one family, not two votes.

Use `stemlab lyric-ctc master.wav --lyrics lyrics.txt --windows windows.json
--model hubert_large_960h --checkpoint LOCAL_PINNED_FILE -o NEW.json` for bounded
known-text evidence. Supply one observed search window per nonblank canonical
line, in occurrence order, at most 18 seconds each. Context defaults to 0.8
seconds per side. A deliberately changed context is another view of the same
family; compare disputed edges rather than counting it as independent evidence.

Speech-trained grapheme activation does not establish sustained sung-word release
or correct timing. Use appropriate independent Qwen, Whisper, Parakeet or explicit
SOFA research evidence where available, preserving their licence, input-length,
runtime and source-mapping contracts. No catalogue sweep or paid service follows
from this workflow.

## Combine saved native analyses

```powershell
stemlab lyric-fuse --master master.wav --lyrics lyrics.txt --part lead `
  --analysis whisper=analysis/whisper-reconciled.json `
  --analysis analysis/evidence/report.json `
  --analysis analysis/base-ctc.json --analysis analysis/hubert-ctc.json `
  --analysis analysis/large-ctc.json -o fused-new.json
stemlab lyric-word-check fused-new.json --frame-rate 60 -o word-quality-new.json
stemlab lyric-display fused-new.json -o display-new.json
```

For My Songs, invoke these commands through the current `Tools/StemLab.ps1`
launcher. It must actually import the qualified release. Existing worker
processes and frozen analyses retain their recorded runtime identities.

The importer accepts native `stemlab.lyric-ctc.v1`, optional-model evidence reports,
explicit `whisper=` canonical reconciliation, and reviewed boundary requests.
It verifies exact master/canonical identity, checkpoint pins and referenced
alignment/speech hashes. Subset CTC reports require explicit ordered
`physical_lyric_line` mappings; repeated text cannot identify another occurrence.
Unmapped crops and stems are held. Use reviewed master-frame boundary requests
for them instead of guessing an offset or stretching a clock.

Native fusion reuses StemLab's observed-edge selector: valid nonoverlapping word
coverage first, then evidence support and compatible complete intervals. Every
chosen onset and release comes from an original observation. There is no averaging,
interpolation or beat snapping. Alternatives, review flags and missing words
remain in the draft. Byte-identical artifacts are skipped, repeated views remain
one family, and a fused result cannot be reimported as another independent model.
Ranking weights and agreement are not calibrated accuracy.

Repaired or unaudited Qwen timestamps are retained as excluded evidence and never
selected as acoustic boundaries. Preserve the raw prediction/repair audit; a
positive repaired timestamp does not become an observed edge through fusion.

## Assess, retain and review

Compare the saved baseline with the additional-model candidate on the same source.
Record timed/missing words, independent onset/release support, disagreements,
structural word quality, line-export eligibility and selected edge origins.
Fewer flags and more agreement do not prove a reduction in acoustic error.
Measure accuracy only against listening-verified word annotations.

`word_quality.highlight_export_eligible` and `line_export.eligible` are separate.
A complete word track can fail an implausibly long line-span gate. Keep that hold
and its alternatives visible. Use the native strict LRC exporter only when its
gates pass; never fill a missing first-word anchor or reset a hold to make an export.

Save the candidate, exact source/model identities, comparisons, exported drafts
or precise holds and next listening action in the owning release's evidence and
unapproved-analysis registry. Artist acceptance and canonical timing adoption stay
false until explicitly approved. Retain existing partial artist decisions.

The [native command and format contract](https://github.com/kieransimkin/stemlab/blob/v1.16.0/docs/lyric-fusion.md)
and [replayable synthetic example](https://github.com/kieransimkin/stemlab/tree/v1.16.0/examples/lyric-fusion)
document the exact models, source hashes, limits and export behaviour. Record the
mandatory blogworthiness assessment with the actual result and source evidence.
