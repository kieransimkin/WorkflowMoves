# DanceRudiments: capability and package reference

For new work use [v0.4.11](https://github.com/kieransimkin/DanceRudiments/releases/tag/v0.4.11). See [all release versions](index.md) and verify the installed runtime. Older audits below retain their original source references.

Audited 23 October 2026: **v0.4.7**, exact source [`7964bc4e912d2aba2d0971f247c2a38c371927d6`](https://github.com/kieransimkin/DanceRudiments/tree/7964bc4e912d2aba2d0971f247c2a38c371927d6). This is a dated source/documentation audit, not installed-runtime or end-to-end acceptance. [Check current releases before use](../workflows/release-preflight.md).

## Current README feature routes

- [Before every new workflow](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#before-every-new-workflow)
- [Find your route](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#find-your-route)
- [▶ Try the pattern visualizer](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#-try-the-pattern-visualizer)
- [3D dance examples](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#3d-dance-examples)
- [Which package should I use?](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#which-package-should-i-use)
- [Included rudiments](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#included-rudiments)
- [Default collections](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#default-collections)
- [Dancefloor 06](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#dancefloor-06)
- [BPM-synchronised N-dimensional recordings and comparison harness](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#bpm-synchronised-n-dimensional-recordings-and-comparison-harness)
- [Rigify character motion](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#rigify-character-motion)
- [Optional model-specific motion packages](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#optional-model-specific-motion-packages)
- [Curve and event authoring](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#curve-and-event-authoring)
- [Language bindings](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#language-bindings)
- [C++ binding](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#c-binding)
- [Python binding](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#python-binding)
- [C# / .NET binding](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#c--net-binding)
- [TypeScript/WASM binding](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#typescriptwasm-binding)
- [Limits, attribution and troubleshooting](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#limits-attribution-and-troubleshooting)
- [Harness](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#harness)
- [DanceFlow ecosystem](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#danceflow-ecosystem)
- [Motion safety](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#motion-safety)
- [Troubleshooting history](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#troubleshooting-history)
- [Switch the shared visualizer between trajectories and bars](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#switch-the-shared-visualizer-between-trajectories-and-bars)
- [Continuous integration and releases](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#continuous-integration-and-releases)
- [Coordinated releases and latest-release dependencies](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#coordinated-releases-and-latest-release-dependencies)
- [Agents and contributors](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md#agents-and-contributors)

## Source documentation and examples

- [`README.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md)
- [`docs/ECOSYSTEM.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/ECOSYSTEM.md)
- [`docs/authoring.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/authoring.md)
- [`docs/bindings.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/bindings.md)
- [`docs/blender-motion-import.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/blender-motion-import.md)
- [`docs/branding/README.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/branding/README.md)
- [`docs/ci-reproducibility.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/ci-reproducibility.md)
- [`docs/csharp.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/csharp.md)
- [`docs/dancefloor.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/dancefloor.md)
- [`docs/default-library.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/default-library.md)
- [`docs/kandi-boom-integration.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/kandi-boom-integration.md)
- [`docs/kandi-boom-source-audit.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/kandi-boom-source-audit.md)
- [`docs/mesh-demos.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/mesh-demos.md)
- [`docs/midi-harness.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/midi-harness.md)
- [`docs/motion-packages.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/motion-packages.md)
- [`docs/motion-sources.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/motion-sources.md)
- [`docs/recordings.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/recordings.md)
- [`docs/release-demo.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/release-demo.md)
- [`docs/released-viewers.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/released-viewers.md)
- [`docs/rig-motion.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/rig-motion.md)
- [`docs/rigify-catalogue.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/rigify-catalogue.md)
- [`docs/troubleshooting.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/docs/troubleshooting.md)
- [`examples/bindings/README.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/examples/bindings/README.md)
- [`examples/rig-motion/README.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/examples/rig-motion/README.md)

## Package evidence

- [`README.md`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/README.md) — SHA-256 `73e37f09c8c9e2e368bf85cce83bd5bf9c957c00909c9201b97683c436f1010d`.
- [`pyproject.toml`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/pyproject.toml) — SHA-256 `ff1d8fc2e34a5b5f45eabf3650c0ec9828a1ec2f4456255bdb9bbb3e414a4872`.
- [`package.json`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/package.json) — SHA-256 `2ba5a86e4bb1bdc4fdd7d11b5f30d57db309f7b8df2eaf5829a69ffa7e071e57`.
- [`LICENSE`](https://github.com/kieransimkin/DanceRudiments/blob/7964bc4e912d2aba2d0971f247c2a38c371927d6/LICENSE) — SHA-256 `bc73e5152b5fe1716c5c8b5cb2b83d51b2e5300827bfa580eeb7a07a498aeafc`.

Package files were read at the pinned source. Published distributions, installed identity, working host examples, rights and reviewed output require their own verification.

## Historical detailed reference

The following older index is retained for detailed routes. Its earlier version is historical; the audited source links above identify current documented availability.

# DanceRudiments: complete capability reference

Inspected stable source: [v0.3.0](https://github.com/kieransimkin/DanceRudiments/releases/tag/v0.3.0), commit `b89d1b80fcd8a8d8e02394ec718b6f4debd97b94`. This is a dated baseline; [check current releases before every new workflow](../workflows/release-preflight.md).

## Choose and use a route

| Goal | Supported route and evidence |
|---|---|
| Select a native pattern | Inspect descriptors and the complete default/club/dancefloor catalogue; preserve integer 64-pip samples and each procedural period. |
| Author a missing movement | Use curve, LFO, sampled and seeded-random sources plus rational-beat event/gesture authoring and bounded custom libraries; do not copy a motion engine. |
| Play captured dimensions | Use native N-dimensional recording playback and actual comparison harness; captured data stops at its bounds, while procedural patterns may wrap. |
| Integrate a binding | Use released C++, Python, WASM/TypeScript or C# packages; verify the actual native module and matching package before relying on a viewer or authoring API. |

## Released reference coverage

Each entry links to the exact released explanation, options, example or limitation. These are documented capabilities, not a claim that every option was run on this computer. Review the relevant source before configuring it.

- [Agents and contributors](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#agents-and-contributors) — `README.md`.
- [▶ Try the pattern visualizer](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#-try-the-pattern-visualizer) — `README.md`.
- [Default collections](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#default-collections) — `README.md`.
- [Dancefloor 06](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#dancefloor-06) — `README.md`.
- [BPM-synchronised N-dimensional recordings and comparison harness](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#bpm-synchronised-n-dimensional-recordings-and-comparison-harness) — `README.md`.
- [Curve and event authoring](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#curve-and-event-authoring) — `README.md`.
- [DanceFlow ecosystem](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#danceflow-ecosystem) — `README.md`.
- [Which package should I use?](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#which-package-should-i-use) — `README.md`.
- [Included rudiments](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#included-rudiments) — `README.md`.
- [Language bindings](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#language-bindings) — `README.md`.
- [C++ binding](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#c-binding) — `README.md`.
- [Python binding](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#python-binding) — `README.md`.
- [C# / .NET binding](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#c--net-binding) — `README.md`.
- [TypeScript/WASM binding](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#typescriptwasm-binding) — `README.md`.
- [Limits, attribution and troubleshooting](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#limits-attribution-and-troubleshooting) — `README.md`.
- [Harness](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#harness) — `README.md`.
- [Continuous integration and releases](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#continuous-integration-and-releases) — `README.md`.
- [Motion safety](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#motion-safety) — `README.md`.
- [Troubleshooting history](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#troubleshooting-history) — `README.md`.
- [Switch the shared visualizer between trajectories and bars](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#switch-the-shared-visualizer-between-trajectories-and-bars) — `README.md`.
- [Coordinated releases and latest-release dependencies](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/README.md#coordinated-releases-and-latest-release-dependencies) — `README.md`.
- [Curve and event authoring](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#curve-and-event-authoring) — `docs/authoring.md`.
- [Quick start from a source checkout](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#quick-start-from-a-source-checkout) — `docs/authoring.md`.
- [Python playback: the extension does the movement sampling](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#python-playback-the-extension-does-the-movement-sampling) — `docs/authoring.md`.
- [C++ playback: no Python installation, parser, or runtime dependency](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#c-playback-no-python-installation-parser-or-runtime-dependency) — `docs/authoring.md`.
- [Native API reference](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#native-api-reference) — `docs/authoring.md`.
- [TypeScript / JavaScript playback](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#typescript--javascript-playback) — `docs/authoring.md`.
- [Musical timing contract](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#musical-timing-contract) — `docs/authoring.md`.
- [Score format (schema 1)](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#score-format-schema-1) — `docs/authoring.md`.
- [Scalar curves and axis composition](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#scalar-curves-and-axis-composition) — `docs/authoring.md`.
- [Events and gestures](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#events-and-gestures) — `docs/authoring.md`.
- [Bounds, seams and safety diagnostics](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#bounds-seams-and-safety-diagnostics) — `docs/authoring.md`.
- [Interchange and provenance](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#interchange-and-provenance) — `docs/authoring.md`.
- [Tests and CI](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/authoring.md#tests-and-ci) — `docs/authoring.md`.
- [Language bindings and screenshots](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#language-bindings-and-screenshots) — `docs/bindings.md`.
- [Visualizer overview](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#visualizer-overview) — `docs/bindings.md`.
- [MIDI instrument grid](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#midi-instrument-grid) — `docs/bindings.md`.
- [Mobile layout](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#mobile-layout) — `docs/bindings.md`.
- [Reproduce screenshots](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#reproduce-screenshots) — `docs/bindings.md`.
- [Registry images versus offline copies](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#registry-images-versus-offline-copies) — `docs/bindings.md`.
- [Author metadata contract](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#author-metadata-contract) — `docs/bindings.md`.
- [Implementation references](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/bindings.md#implementation-references) — `docs/bindings.md`.
- [Cross-platform regeneration checks](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#cross-platform-regeneration-checks) — `docs/ci-reproducibility.md`.
- [Failure corrected](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#failure-corrected) — `docs/ci-reproducibility.md`.
- [Exact artifacts, portable recipes](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#exact-artifacts-portable-recipes) — `docs/ci-reproducibility.md`.
- [Local use](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#local-use) — `docs/ci-reproducibility.md`.
- [Scope](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#scope) — `docs/ci-reproducibility.md`.
- [Primary references](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/ci-reproducibility.md#primary-references) — `docs/ci-reproducibility.md`.
- [C# / .NET binding, native packaging and releases](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#c--net-binding-native-packaging-and-releases) — `docs/csharp.md`.
- [Design and API](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#design-and-api) — `docs/csharp.md`.
- [Use a released package](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#use-a-released-package) — `docs/csharp.md`.
- [Native platforms](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#native-platforms) — `docs/csharp.md`.
- [Build the checkout](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#build-the-checkout) — `docs/csharp.md`.
- [CI and packaging](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#ci-and-packaging) — `docs/csharp.md`.
- [One-time NuGet.org setup](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#one-time-nugetorg-setup) — `docs/csharp.md`.
- [Releases and package destinations](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#releases-and-package-destinations) — `docs/csharp.md`.
- [Implementation references](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/csharp.md#implementation-references) — `docs/csharp.md`.
- [Dancefloor 06 — more rhythms, more ways to move](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#dancefloor-06--more-rhythms-more-ways-to-move) — `docs/dancefloor.md`.
- [Use the ordinary API](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#use-the-ordinary-api) — `docs/dancefloor.md`.
- [What is being modelled](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#what-is-being-modelled) — `docs/dancefloor.md`.
- [Sixteen interpretations](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#sixteen-interpretations) — `docs/dancefloor.md`.
- [Precise timing and deterministic loops](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#precise-timing-and-deterministic-loops) — `docs/dancefloor.md`.
- [Reproduce and inspect](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#reproduce-and-inspect) — `docs/dancefloor.md`.
- [Audition and release demos](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/dancefloor.md#audition-and-release-demos) — `docs/dancefloor.md`.
- [Default movement library](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#default-movement-library) — `docs/default-library.md`.
- [Reproducible selection](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#reproducible-selection) — `docs/default-library.md`.
- [Compatibility](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#compatibility) — `docs/default-library.md`.
- [Timing and bounds](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#timing-and-bounds) — `docs/default-library.md`.
- [Licensing](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#licensing) — `docs/default-library.md`.
- [Release demo](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#release-demo) — `docs/default-library.md`.
- [Motion Atlas / Expansion 03](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#motion-atlas--expansion-03) — `docs/default-library.md`.
- [Continuum 04](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#continuum-04) — `docs/default-library.md`.
- [Club rhythms with sound](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#club-rhythms-with-sound) — `docs/default-library.md`.
- [Dancefloor 06](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/default-library.md#dancefloor-06) — `docs/default-library.md`.
- [Full-catalogue visualizer and MIDI beat player](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#full-catalogue-visualizer-and-midi-beat-player) — `docs/midi-harness.md`.
- [Listen and compare](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#listen-and-compare) — `docs/midi-harness.md`.
- [Coverage](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#coverage) — `docs/midi-harness.md`.
- [MIDI support](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#midi-support) — `docs/midi-harness.md`.
- [Clock design](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#clock-design) — `docs/midi-harness.md`.
- [Build and test](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#build-and-test) — `docs/midi-harness.md`.
- [Optional live GitHub Pages site](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#optional-live-github-pages-site) — `docs/midi-harness.md`.
- [Protocol and hosting references](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/midi-harness.md#protocol-and-hosting-references) — `docs/midi-harness.md`.
- [N-dimensional BPM-synchronised recordings and the shared visualizer](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#n-dimensional-bpm-synchronised-recordings-and-the-shared-visualizer) — `docs/recordings.md`.
- [Contract](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#contract) — `docs/recordings.md`.
- [Python and C++ playback](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#python-and-c-playback) — `docs/recordings.md`.
- [Generate the actual DanceRudiments comparison harness](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#generate-the-actual-dancerudiments-comparison-harness) — `docs/recordings.md`.
- [Rebuilding the tiny generic native sampler](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#rebuilding-the-tiny-generic-native-sampler) — `docs/recordings.md`.
- [Explicit legacy XYZ conversion](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#explicit-legacy-xyz-conversion) — `docs/recordings.md`.
- [Validation](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#validation) — `docs/recordings.md`.
- [Trajectory or all-dimension bars](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/recordings.md#trajectory-or-all-dimension-bars) — `docs/recordings.md`.
- [Versioned release demos](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#versioned-release-demos) — `docs/release-demo.md`.
- [Activate](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#activate) — `docs/release-demo.md`.
- [Local build](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#local-build) — `docs/release-demo.md`.
- [Default collections and stale-build protection](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#default-collections-and-stale-build-protection) — `docs/release-demo.md`.
- [Larger catalogues](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#larger-catalogues) — `docs/release-demo.md`.
- [Dancefloor 06 additions](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#dancefloor-06-additions) — `docs/release-demo.md`.
- [Large-catalogue snapshot storage (schema 2)](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/release-demo.md#large-catalogue-snapshot-storage-schema-2) — `docs/release-demo.md`.
- [Coordinated released-viewer workflow](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#coordinated-released-viewer-workflow) — `docs/released-viewers.md`.
- [Checkout layout and command](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#checkout-layout-and-command) — `docs/released-viewers.md`.
- [Release order and version selection](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#release-order-and-version-selection) — `docs/released-viewers.md`.
- [Latest stable releases, with an auditable build snapshot](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#latest-stable-releases-with-an-auditable-build-snapshot) — `docs/released-viewers.md`.
- [What must be committed together in StemLab](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#what-must-be-committed-together-in-stemlab) — `docs/released-viewers.md`.
- [Publication and Pages verification](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#publication-and-pages-verification) — `docs/released-viewers.md`.
- [Interrupted runs and failures](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#interrupted-runs-and-failures) — `docs/released-viewers.md`.
- [Source of truth](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#source-of-truth) — `docs/released-viewers.md`.
- [This repository's role](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#this-repositorys-role) — `docs/released-viewers.md`.
- [Windows checksum regression](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/released-viewers.md#windows-checksum-regression) — `docs/released-viewers.md`.
- [Build and release troubleshooting](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#build-and-release-troubleshooting) — `docs/troubleshooting.md`.
- [Potential problems](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#potential-problems) — `docs/troubleshooting.md`.
- [GitHub release assets are ambiguous or incomplete](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#github-release-assets-are-ambiguous-or-incomplete) — `docs/troubleshooting.md`.
- [An older Windows `tar.exe` cannot inspect the release ZIP](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#an-older-windows-tarexe-cannot-inspect-the-release-zip) — `docs/troubleshooting.md`.
- [Installed-package smoke test assumes the wrong motion coordinate](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#installed-package-smoke-test-assumes-the-wrong-motion-coordinate) — `docs/troubleshooting.md`.
- [GitHub release attachment job has no Git checkout](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#github-release-attachment-job-has-no-git-checkout) — `docs/troubleshooting.md`.
- [MSVC core and Python import libraries have the same filename](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#msvc-core-and-python-import-libraries-have-the-same-filename) — `docs/troubleshooting.md`.
- [cibuildwheel attempts unsupported 32-bit Windows wheels](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#cibuildwheel-attempts-unsupported-32-bit-windows-wheels) — `docs/troubleshooting.md`.
- [npm cache access is denied on Windows](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#npm-cache-access-is-denied-on-windows) — `docs/troubleshooting.md`.
- [CMake stalls while detecting the C++ compiler ABI on this host](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#cmake-stalls-while-detecting-the-c-compiler-abi-on-this-host) — `docs/troubleshooting.md`.
- [Node test isolation is denied](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#node-test-isolation-is-denied) — `docs/troubleshooting.md`.
- [An isolated Python build selects unavailable NMake on Windows](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#an-isolated-python-build-selects-unavailable-nmake-on-windows) — `docs/troubleshooting.md`.
- [A MinGW-built Python wheel cannot locate its C++ runtime DLLs](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#a-mingw-built-python-wheel-cannot-locate-its-c-runtime-dlls) — `docs/troubleshooting.md`.
- [Conan detects an unavailable future Visual Studio generator](https://github.com/kieransimkin/DanceRudiments/blob/v0.3.0/docs/troubleshooting.md#conan-detects-an-unavailable-future-visual-studio-generator) — `docs/troubleshooting.md`.

## Examples and media

Use the runnable examples and actual screenshots/videos linked from the released references. Keep their documented version/context and distinguish synthetic fixtures, model hypotheses and real captured output. Do not represent a guide link as proof that a model, GPU, physical phone or production host was tested. New decorative generated imagery adds no feature evidence to this reference index.

## Default-branch availability

The official default branch was also inspected at [`e6bbd17d54272f6a017dbdda201a1a67ecc20c82`](https://github.com/kieransimkin/DanceRudiments/tree/e6bbd17d54272f6a017dbdda201a1a67ecc20c82). It differs from the audited stable tag. [Read that exact README](https://github.com/kieransimkin/DanceRudiments/blob/e6bbd17d54272f6a017dbdda201a1a67ecc20c82/README.md) for later source/documentation work; this does not establish a newer release, registry version or installed runtime.

Registry audit on 23 October 2026: GitHub/npm 0.4.7 and PyPI latest 0.4.5 differ. Do not propose `pip install dancerudiments==0.4.7` without a later verified PyPI readback.
