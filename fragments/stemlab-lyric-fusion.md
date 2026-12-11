## Native multi-analysis lyric timing candidates

Use a qualified StemLab 1.16.0+ runtime and `lyric-fuse` to combine saved native
Whisper, CTC and optional-model analyses on the exact master clock. Inspect
`lyric-models` for pinned local wav2vec2 base/large and HuBERT choices, and use
explicit occurrence windows with `lyric-ctc`. Related checkpoints and repeated
runs remain one family. Preserve canonical occurrences, vocal-part labels,
source hashes, review flags and unknown words; repaired or unaudited Qwen edges
stay excluded. Word-quality and line-export gates are separate, and all candidates
remain pending listening approval. Keep approved timings and frozen jobs intact.
Follow `Workflows/stemlab-lyric-fusion.md` and the
[native fusion workflow](https://github.com/kieransimkin/WorkflowMoves/blob/v0.1.81/workflows/stemlab-lyric-fusion.md).

