---
name: evolink-media-generation
description: "Prepare, submit within authority and verify an EvoLink image or video generation with controlled inputs."
---

# Prepare an EvoLink media job

Check supported model, operation, dimensions, duration, asset handling, licence, price, budget and permitted reference transfer. Use a supported credential store. Prepare the exact prompt, input digests and output count privately.

Confirm the specific paid operation is authorised. Submit once through the supported client and retain its job ID. On timeout reconcile that ID and billing before submitting again. Avoid putting signed URLs in logs.

Collect permitted results into a fresh directory. Decode the actual media, verify dimensions, duration, alpha and integrity, and compare with the brief. Record charges and rejection reasons separately from acceptance.

## Working references

Read the relevant installed guides under the project root. In the source package use the lowercase `workflows` directory.

- `Workflows/platform-media-safe-regions.md`
- `Workflows/campaign-completion-dependencies.md`


## Client

Review references/api.md. Start with the offline command python scripts/evolink_media.py --help in the skill directory. Use the approved credential provider at execution time only. Put FFmpeg on PATH for first-frame extraction. Confirm the model's current schema before preparing any request. Keep prompts, inputs and job receipts private. Never use a confirmation flag as a substitute for the user's permission.
