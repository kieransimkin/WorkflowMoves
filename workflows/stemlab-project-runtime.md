# Verify a StemLab runtime

Use [StemLab 1.18.1](https://github.com/kieransimkin/stemlab/releases/tag/v1.18.1) for new analysis. Check the native dependency in the selected environment separately from standalone DanceRudiments 0.4.11. Older versioned examples describe the original measurements. See [current runtime checks](danceflow-runtime-versions.md).

## Establish the baseline

Identify the project launcher, selected interpreter, imported module, version, model directory and optional worker environments. Preserve frozen jobs.

## Procedure

Run a bounded capability check through the same entry point used in production. For a direct API use the launcher's supplied environment and verify each required worker with a real small input.

## Verify and record

Retain version and output pins, missing workers and fallback decisions. Compare independent eligible models with source-matched saved evidence. Do not treat package installation as inference.
