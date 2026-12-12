---
name: generate-body-fragment-sprites
description: Generate or repair a modular 2D character sprite set from original or approved reference art. Use for cutout body parts, transparent limb sheets, matching costume or expression variants, joint registration and a rig-ready handoff. For motion on an existing rig use animate-sprite-rig.
---

# Generate body fragment sprites

Read `Workflows/body-fragment-sprites.md` from the project root. Work in a fresh, private release folder. Check existing art and approvals first. Keep the source drawing intact. A request for prompts or a plan stops at that deliverable.

For a single approved A-pose, preserve visible pixels and isolate the anatomical sides separately. Keep the protected eyes, gaze and expression together on the head. Use crop-local pivots from the joint minus crop origin. Reconstruct covered joint backing only where movement exposes a gap. For props or scenery use independent transparent pieces and preserve their world positions.

1. Lock the viewing direction, perspective, lighting, costume, proportions and delivered size with one neutral whole-character reference. For a profile walk, verify the eye, ear, shoulder, pelvis and toes all agree on the view. Decide which limbs need separate near and far drawings. Preserve deliberate asymmetry.
2. Map actions to parts before drawing. A hand going to the mouth needs a grip point, a mouth target and enough neck clearance. Map shared drawings, replacement drawings and drawing order explicitly. Use the workflow prompt with the approved reference and the supported image generation tool. Request a transparent background for sheets. Inspect every output. Regenerate only the offending slot with the same reference when practical.
3. Preserve each sheet. Use reviewed cell rectangles and the installed FrameRudiments atlas tools. Keep covered joint ends, hair tips and detached intentional details. Register each image by its anatomical pivot and distal landmark. Do not centre by silhouette. Use RasterMoves on undersized individual assets before final registration for UHD.
4. Create the workflow manifest and assembly map. Run `python <skill>/scripts/check_parts.py <manifest> --root <art-directory>` with Pillow. Inspect missing slot counts. Legacy manifests without slot IDs only get per-file checks. Compare slot membership to the planned inventory. A valid checksum cannot establish a convincing knee.
5. Deliver original sheets, individually registered RGBA PNGs, manifest, assembly map, rest pose, extreme-bend proof and any exceptions. Use the native renderer for assembly proofs. Pin changes after every correction. Flag a missing pose or an unapproved reference clearly. Hand the verified package to `$animate-sprite-rig` when motion is requested.

For repairs, distinguish a misplaced joint from a short painted overlap. Move the anchor for the former. Repair the hidden cap for the latter. Do not change the character's limb lengths to conceal either defect. Keep all private source art out of reusable skills.
