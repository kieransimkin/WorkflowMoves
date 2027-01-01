# Scene-to-scene structure morph with AI-generated bridges

Use this generic workflow for two different images whose structures should physically
transform into one another. A normal dissolve, spatial reveal, or the useful
`structure_handoff` effect does not satisfy this request by itself. Preserve that
separate effect when the user wants a content-aware reveal.

## 1. Pin both images and the musical clock

Use two authorized endpoint images at a common target aspect ratio. Preserve the
exact originals: normalize working geometry once, record dimensions and SHA-256,
and do not replace endpoints with generated approximations. Choose the duration
on the project's verified beat grid when known; follow
[beat-timed transitions and effects](beat-timed-transitions-and-effects.md).
For a silent demonstration use an explicitly stated example clock. Do not
invent a song tempo or beat phase.

## 2. Generate coherent scene structure bridges

Run the reusable provider-independent request planner:

```sh
python Tools/scene_morph_plan.py --left START.png --right END.png --count 2
```

It emits exact reference pins, normalized bridge positions and generic prompts.
Send the two actual images and each prompt to the available image generation
provider capable of using both references. The request's fractions are not
claims that a model obeyed them. The intermediate must be a solid new scene
whose contours, surfaces and relative positions genuinely transform from A to
B; reject ghosted superposition, centre wipes, unrelated replacement scenes,
or a nearly unchanged endpoint. Avoid inventing a subject-specific algorithm.

Review the actual ordered images together. If neighboring structures change
too much, recursively generate another bridge using those *neighboring* images
as references, providing their existing fractions through `--left-position`
and `--right-position`. Reassess the local correspondence and visual continuity.
Start with two intermediates; cap the native chain at eight images including
the endpoints. If that is insufficient, report it and prepare a separately
bounded multi-chain plan instead of relabelling a dissolve as a successful morph.
Do not run a generator without actual available access or new model downloads
unless authorized. No model is invoked during the final native rendering.

## 3. Use the native effect graph, not a one-off compositor

Require an installed FrameRudiments build exposing
`framerudiments.scene_morph.scene_morph_graph`. Keep approved intermediates at
the common working size and record their source, SHA-256, generation metadata
and actual fractions. Build a native chain:

```python
from fractions import Fraction
from framerudiments.scene_morph import scene_morph_graph
recipe = scene_morph_graph(
    ["start", "bridge-a", "bridge-b", "end"],
    start_beat=0, duration_beats=4,
    positions=[0, Fraction(1, 3), Fraction(2, 3), 1],
)
```

Supply the ordered pinned image nodes to the existing effect DAG. The helper
uses `scene_morph_step` with beat-clock stages: interpolate only the adjacent
approved structures, never the two far endpoints across the whole scene.
For one-off native previews, `SceneMorph(images, positions)` prepares only one
adjacent optical flow pair at a time. Preserve exact pixels at every keyframe
and the source endpoints. A low local-flow confidence is evidence to refine
that interval, not evidence of successful semantic correspondence.

## 4. Verify and deliver

Render a small 60fps silent preview on the same clock first. Observe the entire
transition at normal speed and inspect intermediate frames: actual structure
evolution, continuous movement, no ghosted full-scene fade, popping,
independent small patches or center-out reveal. Compare against an ordinary
crossfade. If the native interpolation is still insufficient, refine the
bridge with actual generated imagery. Only then render the intended size and
frame rate with the approved source-bound clock. Keep input hashes, chosen
intermediates, exact timing and native report with the project; use the generated
output notification workflow and retain final files, not excess previews.
