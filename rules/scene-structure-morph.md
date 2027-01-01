<!-- Managed identity: ## Route scene-to-scene structure morphs through prepared bridges -->
## Route scene-to-scene structure morphs through edge-fitted meshes

For physical scene structure transformation, discover
`Workflows/framerudiments-scene-structure-morph.md` and use a single native
`edge_mesh_morph` control mesh on the original two images. Start with native
`mesh_match_mode: network`, matching all detected edges bidirectionally. Use
`edge_mesh_strong_morph` when broad structure needs more movement; it transports
major structures before fine edge matching in common mesh space. Allow handles to bunch on the
same structure in detail-poor regions,
prove no folds across the entire motion, and use reviewed region mattes with
the separate native contour-occlusion mode, instead of a timed opacity reveal. Do not generate
intermediate images by default. The earlier prepared AI bridge and
`structure_handoff` effects remain separate, explicit creative techniques.
