## Preserve fractional movement

For new or revised FrameRudiments work, use the released subpixel transform path
for camera and layer position, translation and scaling, including DanceRudiments,
recordings, FFT/peak controls and keyframes. Keep fractional control values and
effective sizes through native raster sampling; integer allocation/clipping
rectangles must not quantise motion. Select native interpolation for continuous
controls, preserve deliberate discrete events, and verify consecutive rendered
frames at 60fps. Use [the subpixel workflow](https://github.com/kieransimkin/WorkflowMoves/blob/main/workflows/subpixel-motion.md) and
FrameRudiments 0.4.56+; preserve existing frozen jobs and explicit artistic holds.
