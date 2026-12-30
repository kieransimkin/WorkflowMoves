# FrameRudiments depth and zoom workflow

Check `framerudiments --version` and the imported module location in the actual renderer or custom job environment. The [1.10.0 starter](danceflow-runtime-versions.md) predates integrated zoom. For a new multi-level AI zoom, verify the renderer supports the [integrated blend](#blend-every-depth-on-the-way-in-and-out) before generating images. Keep active and frozen jobs on their recorded versions and settings.

## Choose a renderer and plan generation

- To change detail without a camera move, use [AI detail (no zoom)](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/ai-redetail.md). This graph node restores the input size, framing and alpha. Compare fine texture through a pan, a hold and a cut. Add captions after the effect.
- For a fixed move across an existing high-resolution image, use the source pyramid and sample its native tiles. View the [60 fps source-tiles comparison and still](https://kieransimkin.co.uk/2026/12/15/framerudiments-deep-zoom-source-tiles/) to see the difference between source sampling and magnification of a rendered preview.
- When the shot needs new model-generated detail, use a registered RasterMoves stack or depth tree. Plan reusable parent images, branch points, protected scenery and camera travel together. Record model and refiner identifiers, hashes, prompts, depth seeds, atlas/world bounds and the cache location before running inference. Use the owning project's existing verified local models in offline mode for preflight. Package upgrades leave model trees and shared file links in place.
- For deterministic imagery, select a released [procedural field or fractal](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/procedural-imagery.md) or [space flythrough](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/space-flythrough.md). Inventory the current controls and check source references before assigning a renderer.

## Blend every depth on the way in and out

Use **integrated zoom by default** throughout each new multi-level AI zoom with a compatible 2× chain. Colour from the next level fades in slightly before its fine texture. The finest level reaches full weight at the peak, then follows the same smooth curve on the way out. Keep the blend active through slow sections, fast pushes, pans and reversals.

![At 6.98× the amber ornament has a plain centre on the left and visible inner petals with integrated zoom on the right](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.14.0/docs/media/integrated-zoom.png)

[Watch the silent 60 fps comparison](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.14.0/docs/media/integrated-zoom.mp4). Follow the small petals in the centre through three visits. Both views use the same synthetic images and camera. The right view integrates the levels.

In the [FrameRudiments 1.14.0 source](https://github.com/kieransimkin/FrameRudiments/blob/v1.14.0/docs/rastermoves-zoom.md#integrate-the-levels-of-a-fast-zoom), select `AtlasCompositor.integrated_zoom` explicitly. Install the `effect_graph` and `motion_flow` extras. Prepare one stack per visit, with a 1× root and 1–40 successive doublings. Use equally sized square RGB images with one fixed, normalised anchor per stack. Generate each child from its unblended parent. Keep the display copies separate from the model inputs and cache.

```python
from framerudiments.raster_pan_atlas import AtlasCompositor, viewport

def prepare_visit(images, anchor, wide_zoom):
    atlas = AtlasCompositor.integrated_zoom(images, anchor, handoff_zoom=wide_zoom)

    def draw(center, zoom, size, background):
        return atlas.draw(viewport(center, zoom), size, zoom, background)

    return draw
```

Use the camera's current world centre for `center` and keep the viewport inside the root. Choose a wide turn with `1 <= wide_zoom < 2`. At or below that zoom only the root contributes. Pan between locations while wide and switch visits at a matching camera pose with identical root pixels. When the prompt changes on each push, keep that visit's atlas through its entire return.

For an intentional area-based reveal in a locked `viewport_camera`, explicitly set `rastermoves_zoom.lod_reveal` to `"coverage"`. Retain `fixed_zoom` for a recorded atlas job that used it. Stitched tiles, moving sources and variable crop geometry need their own coverage plan. Record the selected path and check the rendered result before a long run.

## Select the rapid-motion exposure before rendering

For requests such as fast zoom, rapid push/pull, beat-bounce, or a planned leg of
two seconds or less, route to the [fast AI zoom workflow](framerudiments-fast-ai-zoom.md)
before generation and encoding. The previous integrated spatial blend alone
is not sufficient. Use the fast route's true world overscan, whole-field
compatible SD1.5 Canny ControlNet, registered learned CPU SPAN and separate
SD Turbo pass by default, with continuous 216° exposure and apex focus return.
Run the installed selector with actual per-layer generation and camera coverage
proof before rendering; never apply child alpha to a viewport not wholly
covered by its generated world footprint. The selector does not modify the
camera, pixels or models. Preserve non-fast/frozen jobs and explicit overrides.

## Resolve the two strength ramps

The default structure steps are 5%, 15%, 25%, 37.5%, 50%, 62.5% and 75%. Detail uses 50%, 55%, 60%, 65%, 70%, 75% and 75%. Both hold at 75% for later levels. The curved structure option reaches the same peak sooner along the intermediate steps and keeps the same detail schedule. Existing fixed strengths, explicit refiner detail strength and per-level overrides take precedence.

```python
from framerudiments.raster_depth_generation import plateau_profile, plateau_target

rastermoves_zoom = plateau_profile()  # Use curved=True for quadratic ease-out.
end_zoom = plateau_target(parent_zoom=64, extra_levels=4)  # 131072×
```

At a shared 64× parent the new branch starts at 128×, reaches peak structure at 8192× and has four further doublings through 131072×. Each doubling needs a distinct generated image. A model keyframe that changes a prompt or any other model setting restarts the ramp on the first new child. Shared parents and earlier depths retain their original settings. Seeking, reversing or repeating an identical setting leaves the ramp intact. For custom generation, resolve strengths with `DepthLineage.settings(depth)`, verify `lineage.key(depth)` before reusing a cache entry and retain seeds tied to physical depth. Record actual per-depth settings before generation.

For an existing job with implicit pre-1.6.4 defaults, use the pinned version or set the previous explicit schedule before generating new images. See the [tagged migration and rendering reference](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/rastermoves-zoom.md#plan-a-plateau).

## Check export and desktop delivery

Review the committed branch boundaries and both directions of a reversal at the delivered cadence. Verify the tile feather through depth crossings, exact source clock, decoded frame count and the staged MP4 before promoting it. Save the output digest and native depth evidence.

For a monitored zoom, check the bitmap subscription from the actual generation process and the asset subscription from the encoder. On a signed-in desktop, opt in to local replay if those subscriptions are unavailable. Queue only verified PNGs and the promoted MP4, then compare the archived image pixels or movie hash and retain the delivery receipt. Keep an isolated or headless render in place. See the [tagged asset IPC and desktop replay guide](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/asset-ipc.md#recover-a-missed-zoom).

## Potential problems

- If a child flashes into view, compare consecutive frames on both sides of each doubling and the reversal. Hold the viewport fixed and vary only `detail_zoom` in `atlas.draw` to separate a blend change from camera motion. Compare the two visits at the wide turn for a seam.
- A selected range can end at the peak and miss the intended plateau. Preflight both camera travel and the depth count.
- A cache from an implicit older schedule can disagree with the current depth lineage. Compare the resolved settings and keys before reuse.
- A running tray or endpoint file does not establish delivery. Direct and replay receipts describe different paths, and popup visibility requires an actual desktop observation.
