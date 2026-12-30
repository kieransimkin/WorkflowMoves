---
name: notify-generated-output
description: Deliver every new generated image, audio, video or file through its actual native producer, or the fresh-output adapter for non-notifying workflows; check receiver evidence without replaying historical assets.
---

# Generated output delivery

Read `Workflows/generated-output-notifications.md` before selecting or executing
a generation/export route. In the source package use
`workflows/generated-output-notifications.md`. Use the installed producer's own
notification API when available. For a non-notifying generator wrap the
authorised fresh final command with
`Tools/WorkflowMoves/notify_generated_outputs.py run`, declaring every intended
deliverable and a new receipt path. Verify actual receiver archiving, not
merely a running tray or process. Preserve generated files and report missed
delivery without repeating generation. No notifications for validation,
historical replay, frozen jobs or inputs. No tray restart, external disclosure
or additional permission is implied.
