# Preserve subpixel movement through the final raster

Use FrameRudiments 0.4.56 or later for continuous placement, translation and
scaling. Check the actual imported package and immutable release before a job.
Keep source positions, anchors and scale factors as floating-point values until
the native sampler evaluates the output pixels. Rounding allocation sizes or
clipping rectangles is necessary; rounding the authored transform is not.

![Actual native comparison of the legacy camera, subpixel camera, falling rain and a grouped shooting-star reveal](media/subpixel-meteor.png)

[Play the actual four-second 60fps demonstration](media/subpixel-meteor.mp4).
This uses synthetic graphics, a test oscillator and the same released
DanceRudiments control for both cameras. It is technical motion evidence,
not artist listening approval or a song render.

## Use the shared transform path

FrameRudiments supplies `place_rgba`, `sample_rgba_tile`, `transform_rgba` and
`affine_rgba`. They retain fractional positions, scales, rotation and anchors,
sample associated alpha, prefilter minification, and clip only the resulting
raster. Avoid a private resize/round/paste loop in a release adapter.

`VisualStyle` defaults to `transform_sampling: "subpixel"`. Declarative sprites,
sprite visualisers, particle positions/scales/trails, word followers, shooting
stars, layer shatter, layer animation and row displacement use the shared path.
Effect-graph warps and GPU material coordinates already use fractional sampling.
Keep an explicitly requested legacy/pixelated appearance deliberate; an atlas
cell or event remains discrete while its placement can still be fractional.

## Keep the input clock and its semantics

Apply the same policy to DanceRudiments named/table/matched paths, recorded
controls, keyframes, FFT/peak bindings and other supported control inputs.
Do not quantise effective positions, widths or cache keys after modulation.

For continuous named/table paths explicitly select `interpolate: true` to blend
adjacent native samples. Continuous recording controls also support that option
on their original recording clock in 0.4.56; the last recorded sample is held
without extrapolation. Leave an intentionally held event, gate, atlas or
discrete control held. Interpolation does not approve a beat grid, change source
audio, create new analysis observations or change lyric boundaries.

## Check output rather than only control values

Track a visible feature over consecutive native and decoded frames at 60fps.
Include a slow passage, a reversal, fractional scaling and any relevant join.
Check camera motion separately from rain, particles or codec noise. Inspect
pixel position/coverage or a clean region; a whole-frame hash alone does not
prove smooth motion. Compare source-clocked rendering and backward seeking.

Rain must show coherent trajectories and stable thin-streak coverage. Use the
native pixel-footprint shader, then choose fall speed, shutter and density for
the shot. A long exposure is an authored optical treatment, not duplicate
frames or slower playback. Retain actual GPU identity and test 4K when targeting
3840×2160/60. Low-resolution auditions preserve the frame clock and composition;
they do not establish final-resolution quality or throughput.

Group an image-generated lyric carrier and editable glyphs before their shared
entrance/clear effect. The native `shooting_star` transition supplies a travelling
head and tapering trail, restricted to incoming paint by default; the optional
`star_light_mask: "bounds"` adds a local head/halo around the group. A simple `dissolve` to a
transparent source fades the complete group. Choose effects for the song and
preserve readable holds and canonical timing.

For a new revision preserve the parent movie, source hashes and previous
instructions. Recompose the whole affected interval; a camera correction that
changes the full programme requires a full replacement render. Frozen running
jobs keep their pins. Installation of this guide does not prove adoption by
another active chat or upgrade its imported runtime.
