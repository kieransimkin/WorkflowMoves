---
name: animate-sprite-rig
description: Animate a finished 2D cutout rig or registered sprite set in FrameRudiments. Use for skeletal walks, runs, jumps, facial and outfit swaps, pickups, foot planting, prop handoffs, contact repair and seamless 60 fps pose loops. Use generate-body-fragment-sprites for missing drawings.
---

# Animate a finished sprite rig

Read the motion and verification sections of `Workflows/body-fragment-sprites.md` and the current FrameRudiments rendering workflow. Preserve the approved art, rest pose, existing timing and rig. Inspect a supplied project before deciding whether it needs assembly.

1. Verify the actual imported runtime supports `framerudiments.rigged_sprite.RiggedSpriteLayer`. Follow the workflow capability check. Retain hashes for the project, art, rig profile, clock and runtime. Validate the incoming assembly and draw a rest pose. When only registered parts exist, assemble one rooted hierarchy from the supplied joint map. Do not regenerate the character.
2. Describe each action in source frames and seconds. Define anticipation, passing pose, contact, weight transfer, recovery and any hold. Use the approved audio clock and saved StemLab evidence for song cues. Use DanceRudiments for compatible recorded or native movement and retarget through named joints. Specify scene, lettering and card transitions where present.
3. Animate the pelvis and support contacts first. Add spine counter-rotation, then local shoulder, elbow, wrist, hip, knee and ankle tracks. Use a consistent bend side. Maintain ground contact in world space through stance. Let the ankle roll onto the toe before lift. Work in fractions and keep registration fixed across swaps. Use the workflow's contact and loop recipes.
4. Render the shortest representative native preview crossing every new contact at 60 fps. Use `python <skill>/scripts/probe_rig.py <project.json> <actor-id> <source-seconds> <another-time> ...` in the verified runtime on trusted local projects. For a standalone rest layer, walk or array of grapevine layers, supply the file in place of the project and append `--canvas WIDTH HEIGHT` using the source drawing canvas. Check each active layer separately. Use the workflow recipes for dance crossings and grip transfers. Include both sides of a switch. The probe uses the actual native layer and checks reverse seeking. It cannot check contact with another layer, audio, effects or final presentation.
5. Inspect the encoded result in sequence and at phone size. Measure foot drift, grip and release errors, and seam displacement. Repair the responsible track or attachment. Re-render and repeat. Deliver the editable project, asset and runtime pins, frame cue list, playable proof, measurements and outstanding artist decisions. Keep review exports separate from production. A request to animate gives no permission to publish.

Use the [native example](https://github.com/kieransimkin/FrameRudiments/blob/dbd513f9123c4796541d2471f7aa0c6e6c00e1a3/docs/rigged-sprites.md) for the exact layer schema. A layer's visible bounds alone cannot show that its feet are planted.
