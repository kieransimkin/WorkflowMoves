# Scene-to-scene structure morph with a shared edge-fitted control mesh

The default for physically transforming the structure of one image into another
is **a single continuous edge mesh morph**, using exactly two authorized source
images. Do not generate intermediate scene images or use sequential dissolves as
a substitute. Keep the separate content-aware `structure_handoff` effect for
creative reveal requests. Prepared AI bridge sequences remain a separately
named, explicitly requested creative technique, not this default.

## Pin the sources and musical clock

Normalize both working images to a common output aspect ratio and size,
preserving original source SHA-256 and exact working endpoint pixels. Use
[beat-timed transitions and effects](beat-timed-transitions-and-effects.md):
prefer the actual source-bound beat grid and explicit beat duration when BPM
is known. Do not guess tempo or phase.

## Prepare one shared edge-fitted topology

Require the installed native FrameRudiments `edge_mesh_morph` transition
and `framerudiments.edge_mesh_morph.EdgeMeshMorph` callable; version text
alone is insufficient. No model downloads or generated in-between images.

- Detect multi-scale contour structure in both images, adapt a common handle
  grid to the global and local edge distributions. Choose `mesh_match_mode: network`
  with 16 mesh cells as the default. Every detected edge point participates in the
  bidirectional pixel constraints; many-to-one mappings are allowed. The legacy
  `local` mode remains available for reproducing earlier approved renders.
- For extra-strong structural motion, select `edge_mesh_strong_morph`. It transports
  broad and medium contrast structures first, then matches the complete fine-edge
  network in the shared deformed coordinate space. This is a separate effect;
  preserve the ordinary continuous mesh, region occlusion, and earlier reveals.
- Where a grid cell has no nearby edge, search farther. Permit multiple handles
  to bunch on the same detected structural line rather than forcing an evenly
  distributed grid. Relax only the handles involved in potentially collapsed or
  flipped triangles; preserve shared topology and independently verify the
  minimum triangle area for **all** continuous progress, not just sampled frames.
- Every handle travels continuously between the two fitted positions. Both
  textures are sampled through the same interpolated mesh. Reliable same-surface
  regions can interpolate material. Do not use a timed patch reveal or let
  unrelated triangles switch material on their own. For explicit occlusion,
  obtain two reviewed region masks using native segmentation (RasterMoves
  or FrameRudiments); register their coherent boundary contours to the mesh.
  The separate region mode computes visibility from the interpolated signed
  distance to the warped contours and local surface support, not a centre
  dissolve or a time-based reveal.
- Where the automatic fit is semantically inadequate, nominate paired normalized
  contour landmarks through visual analysis, then snap them to actual nearby
  measured edges and fit the same constrained mesh. Do not hard-code subject-
  specific points into the reusable tool. Record actual fit residuals; a
  landmark input alone does not prove exact correspondence.

## Native graph and repeatable preview

Use the effect graph's native two-input transition, for example:

```json
{"id":"scene","type":"transition","inputs":["start","end"],
 "transition_style":"edge_mesh_morph","mesh_match_mode":"network","mesh_cells":16,
 "timing":{"clock":"continuous","start_beat":0,"duration_beats":4,"preset":"linear"}}
```

When the user asks for Strong Structure Morph, select the separate native style:

```json
{"id":"scene","type":"transition","inputs":["start","end"],
 "transition_style":"edge_mesh_strong_morph","mesh_cells":16,
 "timing":{"clock":"continuous","start_beat":0,"duration_beats":4,"preset":"linear"}}
```

For a direct preview, use `EdgeMeshMorph(start, end, cells=16, match_mode="strong")`.
An optional static `mesh_landmarks` list contains paired normalized points
`{"from":[x,y],"to":[x,y]}`; use reviewed points rather than arbitrary
positions unrelated to contours. For explicitly requested occlusion, route
the two reviewed equal-size grayscale mattes into the native four-input
transition:

```json
{"id":"scene","type":"transition","inputs":["start","end","start-matte","end-matte"],
 "transition_style":"edge_mesh_region_morph","mesh_cells":12,
 "timing":{"clock":"continuous","start_beat":0,"duration_beats":4,"preset":"linear"}}
```

For bounded native previews instantiate `EdgeMeshMorph(start, end, cells=16, match_mode="network")`
once, or provide both region masks with `occlusion=True`. Render each exact
frame progress; use `report()` and `vertices(progress)` to audit fit. The mesh
is independent of frame order. Static configuration and continuous progress
are not separate timing systems. Do not invent a region if the matte is
unavailable; report that occlusion is not yet established and retain the
continuous warp for comparison.

## Verify before production

Render a small 60fps silent side-by-side comparison with a plain crossfade and
a mesh overlay first. Inspect the entire sequence and intermediate frames:
moving matched contours, bunched handles and coherent masked occlusion, no folds, no
transparent cracks, exact endpoints, no stages or centre reveal. Record measured
edge-fit distances, full bidirectional pixel coverage, coarse and final handle
motion, repeated contour assignment, continuous
minimum-area proof, visibility behavior and residual ghosting. Tighten or
refine correspondences when visual structure still does not match; do not
assume an edge-proximity metric proves semantic correspondence.

Then render at the intended size/rate and approved beat clock using the native
effect graph, following generated-output notification and storage limits. No
new intermediary image assets are required. If a user explicitly requests
AI-generated scene bridges instead, the earlier optional `scene_morph_plan.py`
and native `scene_morph_graph` support that distinct technique, not this one.
