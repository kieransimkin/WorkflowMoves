# Storyboard lyric videos and Shorts

## Use the cover typography for song title cards

If the video displays a song title card, attach the approved release cover as the source image for an ImageGen edit and set `transparent_background: true`. Ask ImageGen to isolate the song title lettering while preserving the exact glyph shapes, spelling, case, spacing, line breaks, proportions, colour and visible lettering effects from the cover. Remove surrounding artwork and unrelated cover text. Save the result as a PNG with usable alpha and use it as a separate title layer in the storyboard, animatic and production composition.

Register the cover reference, ImageGen edit prompt and extracted PNG with their hashes, and link every title-card occurrence to that asset. Compare the extraction side by side with the cover and check its edges over light and dark backgrounds. Verify the placed title during its readable hold at delivery and phone size. Reject retyped lettering, lookalike fonts, altered glyphs, background residue and baked-in transparency patterns. If the approved cover lacks usable title lettering or the extraction fails review, keep the title asset pending. If the video has no song title card, mark this step inapplicable. Keep sung lyrics in their separate editable layer.

## Name every transition before rendering

Default new song-synchronised transition, hold, fade and effect timing to native musical subdivisions. Record the reviewed grid, source or output domain and authored span plus exact mapped frames using [the beat timing contract](beat-timed-transitions-and-effects.md); never guess tempo or phase.

Give every boundary a transition type, including changes inside a shot. Cover the opening and closing titles, credits, scene, camera, movement, direction reversals, props, overlays, lyric text, card, gaps, effect tails and loop seam. Record the outgoing and incoming IDs, layer, source cue, first and last output frames, type, duration and end state. A continuous move or steady hold is a valid named choice. A shared treatment must resolve to a type for every occurrence.

No hard cuts unless specifically designed in the storyboard. For each hard cut mark the exact occurrence as deliberate, give its frame and creative reason, and identify the layers that change instantly. A generic cut preset, a missing type, a short gap or a zero-duration fallback never grants permission. If a handoff is unspecified or a transition cannot fit, revise the board before rendering. Preserve lyric onsets and clears by fitting fades within the permitted intervals.

The full-width cut rule for profile reversals applies only to rendered sprite skeleton characters. Design each such cut explicitly at a named contact frame to avoid a collapsed silhouette. Use dedicated turn art or another planned treatment when appropriate. Other subjects have no default reversal cut.

Review consecutive frames on both sides and play the join at delivery speed. Check the opening and closing frames too. Reject unexpected pops, instant swaps, clipped tails and unplanned cuts. Recheck after timing, edit or renderer changes.


Choose a **global lyric line transition** during storyboarding. Name one treatment for every line change, including changes within a shot. Record the outgoing and incoming lettering, duration, easing, travel, card behaviour across gaps and first and last readable frames. Each lyric cue inherits this choice unless its occurrence ID names an explicit override and reason. Keep scene and movement transitions independent. Verify the resolved treatment in both the moving board and the render.

Choose motion choreography and transitions during storyboarding by default. Specify each panel's timed movement and the handoff to the next panel, including changes within a continuous shot. Link every adjacent pair by ID. Cover scene, movement, lyrics, card exit and return, camera, props and effect tails where applicable. Record intentional holds and cuts. Recheck the join whenever timing or panel order changes. See [the choreography and transition checklist](animated-storyboards.md#define-the-transitions).

Use the maintained [storyboarding skill](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/SKILL.md), installed as `storyboard-lyric-videos`, before choosing scenes for a lyric video or music Short. It compares lyric-led narrative, a single visual/effect hook and justified alternatives using the actual campaign, audio, visual and audience evidence.

![A lyric-led journey and a single changing window offer different visual treatments](media/storyboard-treatment-comparison.svg)

*Generated schematic planning illustration with an invented premise. It is not rendered song footage, an artist biography or audience evidence.*

For every new or revised lyric video or lyric visualiser, make a required individual image-generated lyric container and keep the sung words in a separate native editable font layer. Apply appropriate material styling including shallow bevel and drop shadow, omit a plain native panel, and inspect both layers together at delivery and small viewing sizes. A prompt, flat rectangle or composite contact sheet cannot replace the container baseline. Preserve explicit later artist direction. See [the generated-container production contract](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/generated-lyric-containers.md).

**Inputs:** the current release plan and creative approvals; canonical master, lyrics and timing; saved StemLab and visual-language analysis; approved campaign assets; destination constraints; available native audience evidence.

Check an authorised original lyric source before using ASR to recover wording. For a Suno recording, identify the owned version and retain its exact saved lyric field and song URL/ID, with section labels separate from the lyric-only derivative. Exclude interface labels. Keep written/performed differences and recording identity limits explicit; no new upload, extraction credits or change to approved lyrics/timing is implied. The skill's intake contract defines the provenance checks.

Recover accepted manual amendments from the relevant production conversations and exact projects/assets, using the skill's [creative direction and idea playbook](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/references/creative-direction-and-ideas.md). Retain direct-message evidence, actual before/after or an unknown baseline, supersession and release-specific scope. Explore meaningful visual rules—material lyrics, prop actions, semantic feedback, cumulative replies, registered lighting and motivated transformations—then specify their text, control, layer/history and variation contracts. Keep private source transcripts local and audience hypotheses distinct from production preference. Report history-access gaps instead of claiming exhaustive message coverage from listings.

Before choosing a treatment or assets, follow the skill's [current capability and analysis planning](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/references/tool-capability-planning.md). Match fresh official FrameRudiments/StemLab releases to the selected runtimes and current tagged contracts, then map chosen effects and native inputs to retained analysis and relevant workflows. Record documented, installed, host-qualified and previewed states separately. Old guide versions or milestone labels do not replace this check; no blanket reanalysis, setup or upgrade is implied.

Use the [DanceRudiments motion/cue contract](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/references/motion-cue-planning.md) to identify real native patterns, finite recordings or rig motions and bind specific actions to source cue landmarks. Deliver the motion shortlist and cue/action ledger with exact axes/rig channels, timing/phase, lead-in/hold/release, one-shot/loop/finite policy and output occurrence mapping. Sample the actual components instead of inferring their axes from a motion name; keep proposed cues separate from accepted timing files.

Follow [animated storyboards](animated-storyboards.md) to deliver a playable
native **60 fps or higher animatic** of the opening and representative build,
transition and payoff as part of normal storyboarding. Review all applicable
available effects through the full FrameRudiments 1.0/current catalogue and
choose complementary combinations, including lighting/material response,
audio-driven secondary action and motivated handoffs. Retain exact native
projects, effect opportunity and cue/action ledgers, source-time action phases,
fractional movement and actual encoded review. Still panels support composition;
they cannot accept an unpreviewed motion/effect treatment. Name exact missing
authorised inputs or explicit still-only scope if the animatic remains pending.

**Outputs:** playable animatics and native projects; effect opportunity ledger; contrasting treatments and a reasoned choice; source-bound shot/state timing; opening/development/payoff contact sheets; a sourced asset pack; complete Seedance, Nano Banana and GPT prompts with actual references/usage notes for every generated asset; individual built-in GPT baseline drafts; a scoped test plan and an immediate skill retrospective. Use the skill's [storyboard template](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/assets/storyboard-template.md), [evidence guide](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/references/evidence-and-learning.md) and [asset-preparation contract](https://github.com/kieransimkin/WorkflowMoves/blob/main/skills/storyboard-lyric-videos/references/asset-preparation.md).

**Acceptance:** every selected interval and meaningful lyric/music change is accounted for; source and output clocks stay distinct; the hook develops and pays off; lyric meaning, campaign identity, text and destination crops remain reviewable; audience claims match their evidence. Every required asset is accounted for with actual files or an exact hold, and every required generated asset has its three prompt versions, supplied references and GPT baseline. Actual mesh/rig and motion readiness remain separate from concept-image completion. Each run records what could improve the skill itself, applies a justified authorised correction or retains its exact blocker, and records why no change is needed when appropriate. Finish with the project's blogworthiness assessment and evidence.

**Limits:** a proposal, private preference review, ad study, model score or public view count does not prove audience capture. Missing analytics permit a provisional treatment with a falsifiable measurement plan. The workflow includes local sourcing and built-in GPT drafts; paid external generation, new licence commitments, model-weight downloads, final video renders and publication retain their own authority. Prepared Seedance/Nano Banana prompts do not prove execution.

Preview `python install.py --root WORKSPACE --routes lyric-video-storyboarding-routes.json --check`, inspect the focused changes, apply that same manifest, and require the repeat preview to report current files. It installs the complete skill in the project source and discoverable skill directory, plus this guide and illustration. It preserves provider-managed skills and existing campaign records.

For an existing 0.1.79 installation, `--routes lyric-source-review-routes.json` updates only this guide and the two skill entrypoints. Preview first; exact predecessor guards preserve unrecognised local edits.

Use [lyric timing review](lyric-timing-review.md) for unresolved sung boundaries and [FrameRudiments feature selection](framerudiments-rendering-features.md) when handing a treatment to production. FrameRudiments owns offline composition; StemLab owns audio and timing; DanceRudiments native movement; DanceMoves live web motion.

Before an audience-facing opening test, apply [Shorts performance learning](shorts-performance-learning.md) for platform-specific metrics, a single-variable control/treatment, source identity and comparable-age decisions. Keep a production preference distinct from an audience result.

## Prepare 4K60 input video

For lower-rate or lower-resolution footage, follow the maintained
[4K60 input-video contract](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/prepare-video-4k60.md).
Verify the actual FrameRudiments interpolation and RasterMoves video interfaces,
source hashes and exact clocks. Compare processing order on a short real passage;
retain the selected source-to 60 fps map, aspect-preserving UHD treatment and
lossless handoff where needed. Keep editable words and native effects after
footage interpolation. Budget the complete batch, prepared-PNG limits and
physical capacity before freezing a scheduler-owned job. Encoded60 fps, visual
quality, artist approval and publication remain separate evidence states.

## Potential problems

If source identities conflict, keep precise timing pending and retain the conceptual brief. If audience evidence is missing, label the creative hypothesis and plan a later native readback. Normal storyboarding includes bounded native animatics, preserving their original source clock; a contact sheet cannot verify continuous motion. See the skill's Potential problems for recovery and installation holds.
