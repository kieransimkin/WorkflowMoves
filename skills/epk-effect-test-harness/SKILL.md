---
name: epk-effect-test-harness
description: "Isolate a live animation or interaction for local, repeatable press-page testing before integration."
---

# Build a press-page effect harness

Extract the smallest faithful DOM, styles and real runtime imports into an isolated preview. Include controls to select time, viewport, input and motion preference. Pin versions and fixtures.

Expose a reset path and scripted cases for entry, steady state, pause, seek, exit and recreation. Capture event targets, clock values and console failures along with visible examples.

Run the same cases on the integrated page. Record differences from the isolated harness. Never promote a mock result to proof of deployment.

## Working references

Read the relevant installed guides under the project root. In the source package use the lowercase `workflows` directory.

- `Workflows/epk-pointer-regression.md`
- `Workflows/local-epk-playback-preview-verification.md`
- `Workflows/shared-site-template-effects.md`


## Local harness

Run these commands from the installed skill folder using a fresh private output directory. The example uses a synthetic page ID. Review references/workflow.md, references/harness-contract.md and references/test-gates.md. Keep the fixture directory free of credentials, live account data and symlinks. Use only an isolated browser against local test fixtures.

    python scripts/test_workflow.py
    python scripts/new_effect_harness.py --effect-slug demo --title Demo --page-id 1001 --root-selector "[data-demo]" --output-root qa --bpm 120 --input-mode pointer --input-mode keyboard
    python scripts/validate_effect_harness.py qa/demo --mode scaffold

Connect the actual adapter before evaluating the integrated candidate. Serve only the harness using scripts/serve_effect_harness.py with the harness directory as its argument. Shut the server down after review. A scaffold pass leaves integration pending.
