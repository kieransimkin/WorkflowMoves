# RasterMoves: capability and package reference

For new work use [v0.8.0](https://github.com/kieransimkin/RasterMoves/releases/tag/v0.8.0). The [runtime guide](../../danceflow-runtime-versions.md#rastermoves-080-with-framerudiments) covers the native command and the Python wheel used by FrameRudiments. See [all release versions](index.md) and verify the installed runtime. Older audits below retain their original source references.

Audited 23 October 2026: **v0.3.4**, exact source [`db26fbf1211f04da5f2d4f6e0eb78387597f6149`](https://github.com/kieransimkin/RasterMoves/tree/db26fbf1211f04da5f2d4f6e0eb78387597f6149). This is a dated source/documentation audit, not installed-runtime or end-to-end acceptance. [Check current releases before use](../workflows/release-preflight.md).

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

## Current README feature routes

- [Agents and contributors](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#agents-and-contributors)
- [Part of DanceFlow](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#part-of-danceflow)
- [Install](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#install)
- [Compare every model](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#compare-every-model)
- [Optional generative detail refinement](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#optional-generative-detail-refinement)
- [Timing and resource traces](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#timing-and-resource-traces)
- [First upscale](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#first-upscale)
- [Model plugins and the OpenModelDB catalogue](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#model-plugins-and-the-openmodeldb-catalogue)
- [Downloads, verification and offline use](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#downloads-verification-and-offline-use)
- [Memory, tiling and image handling](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#memory-tiling-and-image-handling)
- [Python API](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#python-api)
- [Agent skill: use and improve RasterMoves](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#agent-skill-use-and-improve-rastermoves)
- [Validation and development](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#validation-and-development)
- [Licence and references](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#licence-and-references)
- [Automated releases and containers](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md#automated-releases-and-containers)

## Source documentation and examples

- [`README.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md)
- [`docs/ALL_MODELS.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/ALL_MODELS.md)
- [`docs/MIGRATION.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/MIGRATION.md)
- [`docs/PLUGINS.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/PLUGINS.md)
- [`docs/PROFILING.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/PROFILING.md)
- [`docs/REFINEMENT.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/REFINEMENT.md)
- [`docs/RELEASING.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/RELEASING.md)
- [`docs/SECURITY.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/SECURITY.md)
- [`docs/SOURCES.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/SOURCES.md)
- [`docs/TESTING.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/TESTING.md)
- [`docs/branding/README.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/docs/branding/README.md)

## Package evidence

- [`README.md`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/README.md) — SHA-256 `a663c1d1f746fd851683a57edb047bdeb9b38ffd5b29ae216d329594d7b3c337`.
- [`pyproject.toml`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/pyproject.toml) — SHA-256 `c6ed15a66ff7421652aefba9d6fd9305c1714ea8b48827cfd66af324c4f248a3`.
- [`MANIFEST.in`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/MANIFEST.in) — SHA-256 `57795a32a8f5464e2dd37e9f4b4f3162ea5c90bd939d0e13b0f5651943d4155b`.
- [`LICENSE`](https://github.com/kieransimkin/RasterMoves/blob/db26fbf1211f04da5f2d4f6e0eb78387597f6149/LICENSE) — SHA-256 `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986`.

Package files were read at the pinned source. Published distributions, installed identity, working host examples, rights and reviewed output require their own verification.

## Historical detailed reference

The following older index is retained for detailed routes. Its earlier version is historical; the audited source links above identify current documented availability.

# RasterMoves: complete capability reference

Inspected stable source: [v0.3.4](https://github.com/kieransimkin/RasterMoves/releases/tag/v0.3.4), commit `db26fbf1211f04da5f2d4f6e0eb78387597f6149`. This is a dated baseline; [check current releases before every new workflow](../workflows/release-preflight.md).

## Choose and use a route

| Goal | Supported route and evidence |
|---|---|
| Choose processing | Inspect plugin/model catalogue, dry-run discovery, comparison/resume, CLI/GUI and Python routes. Keep originals and an unrefined baseline. |
| Control execution | Use target sizing, alpha/crop preservation, tiles/overlap, memory, precision/device options and bounded batch comparison. Install only authorised useful models into project-local models/. |
| Review refinement | Diffusion refinement and protection masks synthesise detail; verify lettering, edges, alpha and identity. Retain hashes, provenance, seeds and timing/resource traces. |

## Released reference coverage

Each entry links to the exact released explanation, options, example or limitation. These are documented capabilities, not a claim that every option was run on this computer. Review the relevant source before configuring it.

- [Agents and contributors](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#agents-and-contributors) — `README.md`.
- [Part of DanceFlow](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#part-of-danceflow) — `README.md`.
- [Install](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#install) — `README.md`.
- [Compare every model](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#compare-every-model) — `README.md`.
- [Optional generative detail refinement](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#optional-generative-detail-refinement) — `README.md`.
- [Timing and resource traces](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#timing-and-resource-traces) — `README.md`.
- [First upscale](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#first-upscale) — `README.md`.
- [Model plugins and the OpenModelDB catalogue](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#model-plugins-and-the-openmodeldb-catalogue) — `README.md`.
- [Downloads, verification and offline use](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#downloads-verification-and-offline-use) — `README.md`.
- [Memory, tiling and image handling](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#memory-tiling-and-image-handling) — `README.md`.
- [Python API](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#python-api) — `README.md`.
- [Agent skill: use and improve RasterMoves](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#agent-skill-use-and-improve-rastermoves) — `README.md`.
- [Validation and development](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#validation-and-development) — `README.md`.
- [Licence and references](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#licence-and-references) — `README.md`.
- [Automated releases and containers](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/README.md#automated-releases-and-containers) — `README.md`.
- [All-model image comparisons](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#all-model-image-comparisons) — `docs/ALL_MODELS.md`.
- [Run one image through all registered models](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#run-one-image-through-all-registered-models) — `docs/ALL_MODELS.md`.
- [Plan downloads before running](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#plan-downloads-before-running) — `docs/ALL_MODELS.md`.
- [Files and progress](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#files-and-progress) — `docs/ALL_MODELS.md`.
- [Output settings](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#output-settings) — `docs/ALL_MODELS.md`.
- [Recovering models that need different runtime settings](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#recovering-models-that-need-different-runtime-settings) — `docs/ALL_MODELS.md`.
- [Resume and overwriting](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#resume-and-overwriting) — `docs/ALL_MODELS.md`.
- [Resource profiling](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#resource-profiling) — `docs/ALL_MODELS.md`.
- [Explicit post-upscale refinement (0.3.0)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/ALL_MODELS.md#explicit-post-upscale-refinement-030) — `docs/ALL_MODELS.md`.
- [Migrating from UpscaleLab to RasterMoves](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/MIGRATION.md#migrating-from-upscalelab-to-rastermoves) — `docs/MIGRATION.md`.
- [Names to change](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/MIGRATION.md#names-to-change) — `docs/MIGRATION.md`.
- [Install the renamed package](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/MIGRATION.md#install-the-renamed-package) — `docs/MIGRATION.md`.
- [Reuse weights without downloading them again](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/MIGRATION.md#reuse-weights-without-downloading-them-again) — `docs/MIGRATION.md`.
- [Update external Python plugins](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/MIGRATION.md#update-external-python-plugins) — `docs/MIGRATION.md`.
- [Plugin development](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#plugin-development) — `docs/PLUGINS.md`.
- [Two levels of modularity](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#two-levels-of-modularity) — `docs/PLUGINS.md`.
- [Add a model using JSON](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#add-a-model-using-json) — `docs/PLUGINS.md`.
- [ONNX-specific contracts](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#onnx-specific-contracts) — `docs/PLUGINS.md`.
- [Python model plugins](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#python-model-plugins) — `docs/PLUGINS.md`.
- [Backend extensions](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#backend-extensions) — `docs/PLUGINS.md`.
- [Extending Spandrel architectures](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#extending-spandrel-architectures) — `docs/PLUGINS.md`.
- [Same-size refinement plugins (0.3.0)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PLUGINS.md#same-size-refinement-plugins-030) — `docs/PLUGINS.md`.
- [Timing and CPU/memory resource traces](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#timing-and-cpumemory-resource-traces) — `docs/PROFILING.md`.
- [Enable recording](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#enable-recording) — `docs/PROFILING.md`.
- [What is recorded](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#what-is-recorded) — `docs/PROFILING.md`.
- [View or analyse the trace](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#view-or-analyse-the-trace) — `docs/PROFILING.md`.
- [Comparisons and resume](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#comparisons-and-resume) — `docs/PROFILING.md`.
- [Scope, accuracy, overhead and failure behaviour](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#scope-accuracy-overhead-and-failure-behaviour) — `docs/PROFILING.md`.
- [Python API / plugin instrumentation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#python-api--plugin-instrumentation) — `docs/PROFILING.md`.
- [References](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#references) — `docs/PROFILING.md`.
- [Native refinement spans and CUDA counters (0.3.0)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/PROFILING.md#native-refinement-spans-and-cuda-counters-030) — `docs/PROFILING.md`.
- [Generative refinement — RasterMoves 0.3.0](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#generative-refinement--rastermoves-030) — `docs/REFINEMENT.md`.
- [What this release implements](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#what-this-release-implements) — `docs/REFINEMENT.md`.
- [Install](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#install) — `docs/REFINEMENT.md`.
- [Commands](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#commands) — `docs/REFINEMENT.md`.
- [Controls and defaults](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#controls-and-defaults) — `docs/REFINEMENT.md`.
- [Tiling and memory](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#tiling-and-memory) — `docs/REFINEMENT.md`.
- [Output contract, masks and alpha](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#output-contract-masks-and-alpha) — `docs/REFINEMENT.md`.
- [Pinned downloads, offline use and model terms](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#pinned-downloads-offline-use-and-model-terms) — `docs/REFINEMENT.md`.
- [Provenance, resume and failure handling](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#provenance-resume-and-failure-handling) — `docs/REFINEMENT.md`.
- [Resource measurements](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#resource-measurements) — `docs/REFINEMENT.md`.
- [Python API and extension layer](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#python-api-and-extension-layer) — `docs/REFINEMENT.md`.
- [Verification](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/REFINEMENT.md#verification) — `docs/REFINEMENT.md`.
- [Publishing RasterMoves](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#publishing-rastermoves) — `docs/RELEASING.md`.
- [Destinations and triggers](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#destinations-and-triggers) — `docs/RELEASING.md`.
- [One-time PyPI configuration](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#one-time-pypi-configuration) — `docs/RELEASING.md`.
- [GHCR and optional Docker Hub](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#ghcr-and-optional-docker-hub) — `docs/RELEASING.md`.
- [First release of this patch](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#first-release-of-this-patch) — `docs/RELEASING.md`.
- [What is tested and what is published](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#what-is-tested-and-what-is-published) — `docs/RELEASING.md`.
- [Recovery and verification](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#recovery-and-verification) — `docs/RELEASING.md`.
- [Primary documentation used](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/RELEASING.md#primary-documentation-used) — `docs/RELEASING.md`.
- [Security and operational boundaries](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SECURITY.md#security-and-operational-boundaries) — `docs/SECURITY.md`.
- [Measures implemented](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SECURITY.md#measures-implemented) — `docs/SECURITY.md`.
- [Not a sandbox](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SECURITY.md#not-a-sandbox) — `docs/SECURITY.md`.
- [Local paths and output](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SECURITY.md#local-paths-and-output) — `docs/SECURITY.md`.
- [Diffusion component loading (0.3.0)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SECURITY.md#diffusion-component-loading-030) — `docs/SECURITY.md`.
- [Primary references](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#primary-references) — `docs/SOURCES.md`.
- [Catalogue schema and model metadata](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#catalogue-schema-and-model-metadata) — `docs/SOURCES.md`.
- [Inference and safe loading](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#inference-and-safe-loading) — `docs/SOURCES.md`.
- [Model transport](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#model-transport) — `docs/SOURCES.md`.
- [Implementation/licence distinction](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#implementationlicence-distinction) — `docs/SOURCES.md`.
- [Resource tracing (0.2.1)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#resource-tracing-021) — `docs/SOURCES.md`.
- [Generative refinement implementation references (checked 2026-10-02)](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/SOURCES.md#generative-refinement-implementation-references-checked-2026-10-02) — `docs/SOURCES.md`.
- [RasterMoves 0.2.1 resource-tracing validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#rastermoves-021-resource-tracing-validation) — `docs/TESTING.md`.
- [Observed local results](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#observed-local-results) — `docs/TESTING.md`.
- [Limits of this validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#limits-of-this-validation) — `docs/TESTING.md`.
- [Historical 0.2.0 validation notes](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#historical-020-validation-notes) — `docs/TESTING.md`.
- [RasterMoves 0.2.0 validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#rastermoves-020-validation) — `docs/TESTING.md`.
- [Local results](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#local-results) — `docs/TESTING.md`.
- [Not executed here](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#not-executed-here) — `docs/TESTING.md`.
- [Historical 0.1.1 validation notes](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#historical-011-validation-notes) — `docs/TESTING.md`.
- [RasterMoves validation record — 0.1.1](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#rastermoves-validation-record--011) — `docs/TESTING.md`.
- [Regression suite](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#regression-suite) — `docs/TESTING.md`.
- [What the inherited suite exercises](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#what-the-inherited-suite-exercises) — `docs/TESTING.md`.
- [Wheel installation checks](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#wheel-installation-checks) — `docs/TESTING.md`.
- [Not executed in this rename validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#not-executed-in-this-rename-validation) — `docs/TESTING.md`.
- [Reproduce](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#reproduce) — `docs/TESTING.md`.
- [Observed environment](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#observed-environment) — `docs/TESTING.md`.
- [RasterMoves 0.3.0 generative-refinement patch — validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#rastermoves-030-generative-refinement-patch--validation) — `docs/TESTING.md`.
- [Source provenance](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#source-provenance) — `docs/TESTING.md`.
- [Executed checks](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#executed-checks) — `docs/TESTING.md`.
- [Not executed / explicitly unverified](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#not-executed--explicitly-unverified) — `docs/TESTING.md`.
- [RasterMoves 0.3.0 optional-runtime follow-up - validation](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#rastermoves-030-optional-runtime-follow-up---validation) — `docs/TESTING.md`.
- [Documentation media](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#documentation-media) — `docs/TESTING.md`.
- [Scope](https://github.com/kieransimkin/RasterMoves/blob/v0.3.4/docs/TESTING.md#scope) — `docs/TESTING.md`.

## Development differences

The inspected main checkout has different documentation at the following paths. Verify its own matching release before adopting changes beyond the baseline above:

- `README.md`

## Examples and media

Use the runnable examples and actual screenshots/videos linked from the released references. Keep their documented version/context and distinguish synthetic fixtures, model hypotheses and real captured output. Do not represent a guide link as proof that a model, GPU, physical phone or production host was tested. New decorative generated imagery adds no feature evidence to this reference index.

## Default-branch availability

The official default branch was also inspected at [`02895dee6bb8b9da4afaab887a3886cc1d43793b`](https://github.com/kieransimkin/RasterMoves/tree/02895dee6bb8b9da4afaab887a3886cc1d43793b). It differs from the audited stable tag. [Read that exact README](https://github.com/kieransimkin/RasterMoves/blob/02895dee6bb8b9da4afaab887a3886cc1d43793b/README.md) for later source/documentation work; this does not establish a newer release, registry version or installed runtime.
