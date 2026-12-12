# Evidence and scoring contract

## Hard gates

Reject or hold a candidate when any applies: wrong or unverified source audio; mid-word/phoneme/breath cut; incomplete quotation or unsafe narrative fragment; beat/downbeat alias unresolved; non-monotonic or wrong lyric occurrence; an audible click, flam or missing attack; end beyond master duration; required evidence silently unavailable. A StemLab `unresolved_sections` entry is a hold, not a low-scoring candidate.

## Weighted ranking

Score each available dimension from 0 to 5 and record evidence. Suggested weights are starting hypotheses, not universal truth.

| Dimension | Weight | What earns a high score |
|---|---:|---|
| Phrase and bar alignment | 20 | verified start/end on compatible downbeat or intended pickup; whole phrase/bar count |
| Narrative closure and restart | 20 | complete thought or refrain; ending naturally returns to opening |
| Lyric integrity | 15 | no cut word, consonant, breath, quotation or repeated-line mismatch |
| Seam audio continuity | 20 | compatible level, spectrum, harmony, stereo field, tail and attack |
| Section/arrangement coherence | 10 | stable or intentionally cyclical instrumentation and energy |
| Hook/engagement value | 10 | immediate identity, emotional image or payoff without missing setup |
| Evidence confidence | 5 | canonical/artist-confirmed timing plus corroborated audio evidence |

Report raw scores, weighted total, hard-gate state and uncertainty. Do not rank an unavailable metric as zero.

## Candidate manifest minimum fields

`candidate_id`, `title`, `narrative_role`, `source_audio`, `source_sha256`, `start_seconds`, `end_seconds`, `duration_seconds`, `bpm_authority`, `bpm`, `meter`, `subdivision`, `start_beat`, `end_beat`, `bar_count`, `included_lyrics`, `lyric_timing_source`, `timing_state`, `hard_gates`, `scores`, `technical_state`, `listening_state`, `crossfade_ms`, `notes`. For StemLab candidates also retain `stemlab_commit`, `loop_schema`, `loop_id`, `section_index`, `section_label`, `section_kind`, `start_sample`, `end_sample_exclusive`, `sample_rate`, `grid`, `join`, `vocal_clear`, and `stemlab_report_path`.

## Feedback record minimum fields

`observed_at`, `candidate_id`, `source_sha256`, `workflow_version`, `decision`, `authority`, `expected`, `observed`, `error_class`, `correction`, `reusable_lesson`, `supporting_paths`.
