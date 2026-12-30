# Portable skills and workflows

Check the [18 tool releases](../workflows/danceflow/capabilities/index.md). To preview every workflow, both skill locations and the lyric review helpers in a clean project, run `python install.py --root PROJECT --routes complete-library-routes.json --check` from the package root. Remove `--check` to install, then repeat the preview. Review local customisations separately. The [complete manifest](../complete-library-routes.json) leaves starter selection to the runtime installer.

Use the [sprite workflow](../workflows/body-fragment-sprites.md) to turn reference art into registered parts and check poses with the native FrameRudiments layer.

![Actual synthetic character from the native joint and variant demonstration](../workflows/media/rigged-sprites.png)

[Play the silent 60 fps example](../workflows/media/rigged-sprites.mp4). The torso and thighs switch variants during the walk. The head and shoes keep their anchors.

## Choose the scope

Use `sprite-rig-routes.json` for the two rig skills, their validators, interface metadata, safe-region guide and demonstration. Use `portable-library-routes.json` for the complete collection below. These independent copy routes work in an empty project. Existing targeted updates in other manifests retain their original prerequisites. Use a new staging directory to compare with a customised project.

```sh
python install.py --root staging --routes portable-library-routes.json --check
python install.py --root staging --routes portable-library-routes.json
python install.py --root staging --routes portable-library-routes.json --check
```

Check that all rows are current on the last pass. The installer refuses conflicting content. Keep custom instructions and review changes individually. It installs maintained sources in `skill-source`, discovery copies in `.agents/skills` and guides in `Workflows`. It never installs models, runtimes, credentials, scheduled jobs or account permissions. The art check requires Pillow. The pose probe also requires a rig-enabled FrameRudiments build.

## Scope and authority

These are portable procedures. Supply the project's identities, original media, review decisions, service clients and configuration locally. Named campaign routines are represented by the recurring review, discussion and journal skills. The author voice workflow reads the owner's own approved examples. No standing grant travels with this library. Require applicable authority for external submissions, account changes, disclosure, publication and costs. Preserve the original evidence and distinguish preparation from independent verification.

## Skills

- [author-beat-timed-effects](../skills/author-beat-timed-effects/SKILL.md)

- [notify-generated-output](../skills/notify-generated-output/SKILL.md)

- [animate-sprite-rig](../skills/animate-sprite-rig/SKILL.md)
- [apply-author-voice](../skills/apply-author-voice/SKILL.md)
- [automation-scheduling](../skills/automation-scheduling/SKILL.md)
- [daily-music-marketing-run](../skills/daily-music-marketing-run/SKILL.md)
- [dance-animations-and-effects](../skills/dance-animations-and-effects/SKILL.md)
- [discussion-engagement-review](../skills/discussion-engagement-review/SKILL.md)
- [epk-discussion-journal](../skills/epk-discussion-journal/SKILL.md)
- [epk-effect-test-harness](../skills/epk-effect-test-harness/SKILL.md)
- [evidence-gated-music-campaign](../skills/evidence-gated-music-campaign/SKILL.md)
- [evolink-media-generation](../skills/evolink-media-generation/SKILL.md)
- [find-loopable-song-sections](../skills/find-loopable-song-sections/SKILL.md)
- [generate-body-fragment-sprites](../skills/generate-body-fragment-sprites/SKILL.md)
- [outreach-venue-memory-audit](../skills/outreach-venue-memory-audit/SKILL.md)
- [project-blog-writer](../skills/project-blog-writer/SKILL.md)
- [recurring-release-review](../skills/recurring-release-review/SKILL.md)
- [render-bpm-cue-videos](../skills/render-bpm-cue-videos/SKILL.md)
- [research-keyword-database](../skills/research-keyword-database/SKILL.md)
- [social-video-scheduling](../skills/social-video-scheduling/SKILL.md)
- [spotify-for-artists-daily-report](../skills/spotify-for-artists-daily-report/SKILL.md)
- [sprite-cycle-generation](../skills/sprite-cycle-generation/SKILL.md)
- [suno-stem-extraction](../skills/suno-stem-extraction/SKILL.md)
- [use-and-improve-stemlab](../skills/use-and-improve-stemlab/SKILL.md)
- [wordpress-epk-publisher](../skills/wordpress-epk-publisher/SKILL.md)

## Workflows

- [Author beat-timed transitions and effects](../workflows/beat-timed-transitions-and-effects.md)

- [Deliver generated outputs through VibeFlow](../workflows/generated-output-notifications.md)

- [Animate sprites from native movement](../workflows/offline-native-dancerudiments-sprites.md)
- [Archive public coverage](../workflows/VERIFIED-COVERAGE-EPK-ARCHIVE.md)
- [Audit distributor plain lyrics](../workflows/distrokid-plain-lyrics-coverage.md)
- [Audit live motion features](../workflows/epk-dancemoves-capability-audit.md)
- [Audit replies before contact](../workflows/outreach-email-reply-audit.md)
- [Audit upcoming releases](../workflows/spotify-for-artists-upcoming-audit.md)
- [Bind a video to the correct recording](../workflows/epk-video-metadata.md)
- [Build a project page](../workflows/wordpress-project-page-workflow.md)
- [Build an interactive music infographic](../workflows/interactive-epk-infographics.md)
- [Change a shared site effect](../workflows/shared-site-template-effects.md)
- [Check analysis scratch storage](../workflows/stemlab-restricted-temporary-directory-recovery.md)
- [Check authority for a discussion reply](../workflows/discussion-action-scope.md)
- [Choose a campaign browser session](../workflows/campaign-browser-access.md)
- [Diagnose repeated SVG gutters](../workflows/wordpress-epk-repeated-svg-gutters.md)
- [Diagnose slow local work](../workflows/codex-resource-pressure-diagnostics.md)
- [Diagnose workspace restrictions on Windows](../workflows/codex-windows-sandbox-recovery.md)
- [Distribute an extension from GitHub](../workflows/browser-extension-github-distribution.md)
- [Drive a page from recorded motion](../workflows/dancemoves-audio-recording-playback.md)
- [From character art to an animated cutout rig](../workflows/body-fragment-sprites.md)
- [Interpret native creator analytics](../workflows/tiktok-studio-native-analysis.md)
- [Maintain keyword evidence during scheduled work](../workflows/keyword-evidence-job-maintenance.md)
- [Package loop auditions](../workflows/stemlab-loop-audition-packaging.md)
- [Plan a project storage relocation](../workflows/codex-storage-on-z-recovery.md)
- [Plan and verify a Short](../workflows/SHORT-FORM-VIDEO-WORKFLOW.md)
- [Plan safe artwork and motion](../workflows/platform-media-safe-regions.md)
- [Prepare a loop for a forthcoming track](../workflows/spotify-upcoming-canvas.md)
- [Prepare a pre-release pitchbook](../workflows/pre-release-outreach-pitchbook.md)
- [Prepare a radio edit](../workflows/stemlab-radio-edit-workflow.md)
- [Prepare component identity assets](../workflows/danceflow-tool-branding.md)
- [Prioritise demand research](../workflows/keyword-demand-priorities.md)
- [Reconcile a new public mention](../workflows/automatic-publicity-publication.md)
- [Reconcile a release marketing plan](../workflows/release-marketing-plan-source-reconciliation.md)
- [Reconcile current campaign references](../workflows/campaign-current-reference-reconciliation.md)
- [Reconcile overdue work](../workflows/project-wide-overdue-action-reconciliation.md)
- [Reconcile the release catalogue and press pages](../workflows/weekly-release-and-epk-sync.md)
- [Recover a read-only platform report](../workflows/music-platform-monitoring-command-recovery.md)
- [Recover a repository operation](../workflows/github-cli-auth-and-network-recovery.md)
- [Recover an unavailable browser connection](../workflows/codex-browser-runtime-recovery.md)
- [Recover from a failed patch write](../workflows/codex-windows-patch-write-recovery.md)
- [Refresh a lyric timing manifest](../workflows/lyric-timing-manifest.md)
- [Register character sprites on a press page](../workflows/epk-canonical-sprite-assets.md)
- [Research search and discovery terms](../workflows/keywordmoves-evidence-research.md)
- [Research suitable outlets](../workflows/outreach-research-and-pitch-coverage.md)
- [Resume the same campaign day](../workflows/campaign-same-date-completion.md)
- [Review Search Console trends](../workflows/google-search-console-monitor.md)
- [Review a topical lyric excerpt](../workflows/protest-shorts-rendering-and-qa.md)
- [Review lyric timing by ear](../workflows/stemlab-lyric-timing-audition.md)
- [Review press page search metadata](../workflows/epk-keyword-metadata.md)
- [Schedule a release video](../workflows/release-video-social-scheduling.md)
- [Select an external browser safely](../workflows/codex-external-browser-routing.md)
- [Stage revised press copy](../workflows/wordpress-epk-copy-staging.md)
- [Sync canonical music metadata](../workflows/canonical-song-metadata-wordpress-sync.md)
- [Test a staged player locally](../workflows/local-epk-playback-preview-verification.md)
- [Test pointer behaviour around moving artwork](../workflows/epk-pointer-regression.md)
- [Test whether a campaign produces listening](../workflows/campaign-traffic-improvement.md)
- [Track dependencies for overdue deliverables](../workflows/campaign-completion-dependencies.md)
- [Update an EPK through the REST API](../workflows/wordpress-epk-rest-api.md)
- [Update one saved campaign item](../workflows/campaign-metadata-refresh.md)
- [Verify a StemLab runtime](../workflows/stemlab-project-runtime.md)
- [Verify an audio inventory](../workflows/audio-inventory-verification.md)
- [Verify article sources](../workflows/blog-post-source-verification.md)
- [Verify inline scripts after CMS processing](../workflows/wordpress-inline-script-safety.md)
- [Verify press audio downloads](../workflows/wordpress-epk-mp3-downloads.md)
- [Verify the route from a Short to a full song](../workflows/youtube-listening-route-completion.md)
- [Verify whole-picture video activation](../workflows/epk-video-surface-playback.md)
