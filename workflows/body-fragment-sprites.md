# From character art to an animated cutout rig

Use FrameRudiments 1.5.2 for new renders. Give every boundary a transition type and storyboard each hard cut with its exact frame and creative reason. A full-width reversal cut applies only to a rendered sprite skeleton when explicitly designed. See [current runtime checks](danceflow-runtime-versions.md).

Use `$generate-body-fragment-sprites` for the drawings and registration. Start at **Animate** with `$animate-sprite-rig` when the supplied rig is ready. Keep private references and intermediate artwork in the release folder.

![Actual FrameRudiments test frame of a segmented figure](media/rigged-sprites.png)

[Play the silent 60 fps native example](media/rigged-sprites.mp4). The torso and thighs change during a walk. Watch the unchanged head and shoes. The synthetic artwork and video come from [FrameRudiments PR 106](https://github.com/kieransimkin/FrameRudiments/blob/dbd513f9123c4796541d2471f7aa0c6e6c00e1a3/docs/rigged-sprites.md).

## Choose the source

| Starting point | Make | Keep fixed |
| --- | --- | --- |
| Approved frontal A-pose | Separate anatomical left and right chains, torso, pelvis and head | Original exposed pixels, expression, eye direction and costume |
| Illustration with hidden joints | A complete neutral model for approval, then separate its parts | Character design and distinctive asymmetry |
| Side-scrolling character | Dedicated profile master, then a spaced atlas and registered near and far parts | Facing, joint lengths, contact points and camera |
| Costume or expression change | Replacement art for affected slots only | Skeleton, canvas and pivot of each slot |
| Finished layer or project | A working copy and motion tracks | Original asset pins and rest calibration |

Read the [safe-region guide](platform-media-safe-regions.md), [render workflow](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/framerudiments-rendering.md) and [feature inventory](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/framerudiments-rendering-features.md). Determine maximum projected size, including camera moves, before drawing. Check the current DanceFlow releases, actual runtime and temporary storage. Use a fresh versioned folder for each proof. Separate background scenery, props and character art. A pumpkin sitting behind an actor belongs on a scene layer. Attach a held prop only while the grip owns it.

## Plan the kit

Sketch the bone tree and back-to-front stack independently. Write down viewpoint, handedness, pose, measurements, immutable features, registrations, interactions and variants. Record body-relative left and right independently of screen direction. In profile, specify which side faces the camera.

- A front example has 15 pieces. Pelvis, torso, head and two sets of upper arm, forearm, hand, thigh, shin and foot. A boot may include the whole foot. Keep the face together if preserving a precise expression.
- A profile example has 14 pieces. Combine the hips with the torso and retain both six-piece limb chains. Eight unique drawings suffice when reuse is truthful. Use an appropriate shaded far copy only for symmetric anatomy and costumes. Draw handed gloves, text, asymmetric armour or perspective-specific feet separately.
- For a pickup, plan the shoulder, elbow, wrist, palm grip, prop anchor and mouth socket together. For a walk, mark heel, toe and sole. Annotate hidden overlap and the maximum intended bend.

## Make the drawings

Use the supported image generation and editing route with the approved reference. For an existing approved A-pose, isolate what is present without repainting the face. Preserve original coordinates and a protected face region. Retain the original and any reviewed masks. Reconstruct only missing material under overlaps, such as collar behind jaw, waistband behind torso or sleeve inside elbow. Compare protected pixels on the original grid before resampling. For a new view, review identity visually. A different view cannot pass a same-pixel test.

**Neutral model prompt** — substitute the bracketed details.

> Use the supplied [reference] to draw the same whole character in a relaxed [front / strict right-facing profile] A-pose on true transparency. Keep [specific gaze, mouth shape, proportions, markings, outfit and palette]. Match the reference line weight and light direction. Show the entire silhouette with clear gutters, hands clear of hips and feet apart. Keep fingers, hair tips and shoes intact. No scenery, floor, shadow, lettering or guide marks.

**Profile atlas prompt** — request only the required pieces. Split crowded sheets into families.

> Use the approved profile model. Draw a transparent two-row cutout sheet at one consistent scale. Top row, left to right, separate head with neck clearance, torso including hips, upper arm and forearm. Bottom row, open hand, thigh, shin and shoe. Point the toes [direction]. Keep each limb in its neutral hanging orientation. Extend rounded painted caps beyond the joint centres so rotation reveals no holes. Leave transparent space on every side of every part. No connected pieces, repeated hands, labels, artificial checkerboard or cast shadows. Match [reference-specific detail].

**Variant prompt** — supply the base drawing and model together.

> Replace only [slot] with [expression / garment / silhouette]. Match [view], the attachment points at [landmarks], hidden overlap, light and edge treatment. Preserve [locked details]. Return this part alone on transparency with generous margins.

Inspect actual alpha and count the pieces. Check the face enlarged and at game size. A front character with a slightly crossed gaze can retain the inward pupil of the visible eye in profile. Rotating a flat frontal PNG cannot reveal a new side view. Isolate new references for a changed view. Request a targeted correction for fused or incomplete parts.

## Register and deliver

1. Preserve source hashes. Record each reviewed cell as a half-open rectangle in sheet pixels. Grid lines are a starting estimate. Inspect neighbouring bleed and intentional disconnected details before using `framerudiments.atlas.isolate_one_object`. Never silently drop a detached accessory.
2. For a cutout from a whole A-pose, subtract the crop origin from the joint on the reference canvas. For example, joint (125,235) minus origin (90,200) gives local pivot (35,35). For a scaled crop use **pivot = (joint − crop origin) × scale + transparent padding**. A bone offset instead measures the child joint from its parent in the parent's unrotated coordinates.
3. For an atlas, mark both ends of each segment. Fit the effective joint distance, align the proximal anchor to the slot pivot, and keep transparent room for the longest variant. Recheck the distal landmark against the next joint. Resample premultiplied alpha when reducing. Use RasterMoves on each undersized source and preserve alpha before UHD assembly. A 4× redraw needs 4× offsets, pivots and translation distances for the same relative motion. Rotation and timing stay unchanged.
4. Export individual straight-alpha RGBA PNGs. Use a shared canvas and pivot within each replacement family. Different anatomical parts can have different canvases. Inspect against light, dark and actual backgrounds at rest, full swing, folded knee, overhead reach and wrist turn. Repair visible seams using concealed backing or purpose-drawn bent variants.
5. Save an art ledger and native rest layer. Keep a separate map of semantic slots, parent IDs, near/far convention, order, distal joints, grip and sole markers, protected regions and approval state. Record hashes of final files after corrections. This specimen shows the ledger shape. Replace both hash fields with measured SHA-256 digests.

```json
[{
  "name": "right-foot", "slot": "front/right-foot",
  "source": "model.png", "source_sha256": "<source digest>",
  "cell": [90,200,180,290], "file": "sprites/right-foot.png",
  "sha256": "<export digest>", "pivot": [35,35]
}]
```

From the project root run the following with Pillow installed. Paths resolve within the specified art directory. Use different slot IDs for different views and scales. Compare the inventory against the plan. For older registration tables retain their native shape, verify the layer with the probe and adapt a **copy** if ledger checks are needed.

```powershell
python .agents/skills/generate-body-fragment-sprites/scripts/check_parts.py art/manifest.json --root art
```

## Animate

Check the actual import with the same interpreter used to render. Stock 1.3.0 predates the merged layer. Use a verified release with the capability or a pinned source checkout containing the merge. Keep a source override confined to the task process. Do not patch the installed validator or copy a private renderer.

```powershell
python -c "from framerudiments.rigged_sprite import RiggedSpriteLayer as R; import inspect; print(inspect.getfile(R))"
```

A layer JSON object goes inside a project's `layers` array. For an array of sequential layers, insert its members individually. Keep relative asset paths valid from the project directory. Author one root, unique bone IDs, acyclic parents and a separate back-to-front parts list. The merged implementation supports 1–128 bones, 1–256 parts and up to 16 named variants per part plus `base`. Respect the decoded-pixel limit. Use [native schema and example](https://github.com/kieransimkin/FrameRudiments/blob/dbd513f9123c4796541d2471f7aa0c6e6c00e1a3/docs/rigged-sprites.md).

- Set layer `position` at the root. Animate `x` and `y` in output pixels. Angles are signed counterclockwise degrees, with screen y down. Subtract the accumulated parent angle from each desired world angle. Unwrap across ±180° to avoid an accidental long spin.
- Key `rotation` with increasing source seconds and `ease` values of `linear`, `hold` or `smoothstep`. Preserve fractional coordinates. For a source-aligned excerpt, cue time is the start sample divided by the sample rate plus local frame divided by fps. Do not rebase existing source keys twice. Label a zero-based synthetic movement proof explicitly.
- Use a stepped `variant_keys` event for a bite, blink or costume replacement. Return to `base` explicitly. Key all affected slots on the same frame. Keep head, hands and shoes unchanged unless the design calls for a replacement.
- Document each scene transition, lyric change and card exit or mark it inapplicable. Use one clock for all layers. Start with a safe rest pose and the major contacts. Add follow-through after the contact pass.

### Four motion recipes

**Profile walk.** Mark contact, compression, passing, lift and the opposite landing. Move the hips over the support foot. During stance keep the sole fixed in world space, subtracting camera motion when measuring. For an in-place treadmill walk, compensate for the moving ground. Bend the swing knee and clear the toes. Counter-swing the arms. A 48-frame cycle at 60 fps lasts 0.8 s. Render frames 0–47 and compare the mathematical pose at frame 48 to frame 0 after subtracting travel. Verify velocity across the seam. Preserve a terminal key for interpolation without exporting a duplicate endpoint.

**Profile march and turnaround.** Use FrameRudiments 1.4.0+ and check the imported layer has `facing_scale`. Set `source_facing` to `left` or `right` as drawn. Set initial `facing` to the travel direction. A mismatch mirrors the entire rig around the animated root, including attached props. Preserve part order and the original joint cycle. Keep readable lettering separate.

In this example, storyboard a full-width cut on a planted step to preserve the silhouette. For a rightward start, key world `x` from 0 to 380 over 0–1.6 seconds and back to 0 at 3.2 seconds. Use absolute source seconds. Keep the forward gait continuous. Omit `duration` and switch at frames 96 and 192 at 60 fps. For a 192-frame loop the second cut lands on frame zero of the next pass.

```json
{"facing_keys":[{"time":1.6,"facing":"left"},{"time":3.2,"facing":"right"}]}
```

Positive duration selects a width squeeze. Leave it out unless explicitly requested. Use a dedicated rendered reversal sequence for an animated turn. End the outgoing layer on the first turn frame, register the drawings to the same root and ground line, then resume the opposite profile at the sequence's exclusive end. Without those drawings keep the cut. Check the frames either side of each handoff, including the loop seam. Confirm full signed width (+1 or −1) for cuts, planted feet and attached grips.

[Watch the silent 60 fps bird march and turn twice](https://github.com/kieransimkin/FrameRudiments/blob/a04e5b3130db24d5d3e8580f3b0e3c5cad8151e7/docs/media/profile-turn.mp4) · [Editable tracks](https://github.com/kieransimkin/FrameRudiments/blob/a04e5b3130db24d5d3e8580f3b0e3c5cad8151e7/docs/rigged-sprites.md)

**Grapevine.** Step sideways, cross the trailing foot behind, step sideways and tap. Repeat in the opposite direction. Map the steps to the chosen beat observations. Use saved DanceRudiments movement where applicable. The passing leg must actually disappear behind the supporting one. When depth changes, use consecutive layers with unique IDs, identical boundary poses and reordered leg parts. End the first layer exclusively at the next layer's start. Review one frame before, at and after each switch for a jump, missing limb or double silhouette.

**Reach and collect.** Place the prop on a world layer until contact. Solve shoulder and elbow from the wrist target, keeping the elbow's bend direction continuous. Keep reach within the two segment lengths. Move the shoulder or adjust timing for unreachable targets. Align the local grip and prop anchors at contact, transfer ownership exactly once, guide the grip to the mouth, swap expression, then release or hide the prop. Keep the wrist angle independent. Change the outfit on the intended event, leaving the skeleton intact.

### Verify and package

Run the probe with the verified interpreter. Substitute the actor ID and visible source times. For a standalone layer or array add the original canvas size. The result includes joints, bounds, isolated RGBA hashes and reverse-order verification.

```powershell
python .agents/skills/animate-sprite-rig/scripts/probe_rig.py scene/project.json actor 0 0.5 1
python .agents/skills/animate-sprite-rig/scripts/probe_rig.py art/walk.json actor 0 0.4 0.8 --canvas 384 300
```

Plan and render a bounded proof through the same verified FrameRudiments runtime. For example, use `python -m framerudiments plan scene/project.json --output scene/plan.json` and `python -m framerudiments render scene/project.json --output scene/proof`. Apply the normal duration estimate and job ownership rules. For final UHD use native 3840 × 2160 at 60 fps. Preserve the audio source clock. Check actual frame count, cadence, consecutive motion and playback. Measure contact error as the distance between the transformed local marker and its intended target over all relevant frames. Record maximum error and frame against a tolerance chosen for this shot. Inspect the layered output for wobble, clipping, floating feet, sliding hands and visible join lines. A foot that is deliberately airborne has no plant target.

Keep original art, ledger, editable rest and timed layers, pinned assets, project, timing table, measurements, review video and limitations together. Test relative paths after unpacking. Separate technical verification, human approval and any publication decision. Record blogworthiness in the task handoff.
