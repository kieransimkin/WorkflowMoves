# Prepare source video for 4K60 composition

Use this when existing animated footage needs spatial upscaling, motion
interpolation or both before a new lyric video, Short or visualiser. Preserve
the originals and the canonical music clock. FrameRudiments owns motion
interpolation and final composition; RasterMoves owns neural reconstruction.

![Generated contract diagram: original footage, native interpolation, lossless handoff, neural upscale and separate native overlays](media/video-4k60-pipeline.svg)

*Generated engineering schematic, not footage or a quality comparison.*

[Actual synthetic 15-to-60 fps motion comparison](https://github.com/kieransimkin/FrameRudiments/blob/169f288cafeab59585e124b7226d5fe18505c117/docs/media/video-interpolation.mp4)
and [actual RasterMoves video-upscaling demonstration](https://github.com/kieransimkin/RasterMoves/blob/v0.4.1/docs/media/video-upscale.mp4)
show the individual native routes. They do not establish quality for another
song, character or model.

## Verify the available interfaces

Check official releases, the actual imported package and the exact commands:

```sh
framerudiments --version
framerudiments interpolate-video --help
framerudiments encode-video --help
rastermoves --version
rastermoves video --help
```

RasterMoves **0.4.1** adds the streaming video route with the optional `video`
extra (PyAV 16). At verification on 11 December 2026, the FrameRudiments
commands were qualified in PR82's isolated `169f288` build, with a 1.0.3 release
being prepared. A candidate, a shared launcher and an official release can be
different identities. Verify the current state rather than assuming this dated
note makes a command available. Keep frozen jobs on their original runtimes.

## Pin the source and compare processing order

1. Hash the original clip. Record dimensions, pixel/SAR and colour properties,
   decoded frame count, rational presentation timestamps, cadence, duration,
   audio tracks and any baked lettering. Keep source-frame bounds and zero
   explicit when making a short test. A lossless codec alone does not prove
   that its container retained the original timestamp precision.
2. Establish the actual delivery canvas and safe regions. For UHD this is
   3840 by 2160 at 60/1 fps. Keep aspect ratio; use an explicit crop or contain
   treatment instead of stretching a slightly different source shape.
3. Use one representative bounded passage before batching: fast limbs, hands,
   hair, wings, occlusion, fine particles or lettering as applicable. Compare
   interpolation then upscaling with upscaling then interpolation where the
   quality or cost decision is unresolved. Record actual elapsed time, input
   and intermediate sizes, warm-up and contention. Overlapping or differently
   warmed runs are not a controlled speed ranking.
4. Prefer the order supported by those observations. Source-resolution
   interpolation can keep prepared PNGs much smaller, while upscaling first
   may change the available detail and motion estimates. Do not infer one
   universally best order. Pin the selected order, model, licence, weight
   checksum, backend, precision and tiling. Where GPU memory permits, compare
   supported whole-image and tiled inference before freezing a large batch;
   do not change or duplicate a live job to chase a new ETA.

For 24-to-60 conversion the ratio is 5/2. Evaluate the exact 60/1 output grid
without changing playback speed or music/lyric offsets. The native preparation
uses `ceil(duration * fps)` frames, including the final source picture's display
interval. Retain any final coverage difference of less than one output frame;
do not turn it into cumulative drift between clips.

## Compose the native file contracts

```sh
framerudiments interpolate-video original.mp4 --sha256 ORIGINAL_SHA256 --fps 60 --output prepared60
framerudiments encode-video prepared60/footage/frames.json --output prepared60.mp4 --crf 0
rastermoves --cache-dir ./models video prepared60.mp4 -o upscaled2160p60.mp4 -m LICENSED_CACHED_MODEL --height 2160 --offline --strict-checksums
```

Replace the hash, model and paths with verified values. The first command returns
a SHA-pinned RGB PNG manifest at `prepared60/footage/frames.json`. It can feed
the project's Club Lens footage reference directly, with its returned path/hash
and explicit relative clip offset. The second command verifies the frame pins,
encodes a silent MP4 and independently verifies full decode, count and rational
timestamps. Its RGB-to-YUV420 conversion means `--crf 0` is not a promise of
pixel-identical RGB transport.

When preserving RGB through the handoff matters, use a source-matched,
hash-verified lossless FFV1/NUT intermediate instead. Validate the manifest's
frame hashes, order and count; pack at its exact rational frame rate and verify
the resulting PTS before passing that video to RasterMoves. This is a media
adapter around the native frame output, not another interpolation or upscale
engine. The CLI video API can read this handoff; do not assume the desktop
file chooser advertises every supported demuxer.

RasterMoves streams frames through one model session and preserves their input
timestamps. Its output is progressive SDR 8-bit H.264; it copies source audio
tracks when present. Alpha, HDR, subtitles and chapters are outside this mode.
Normalize unsupported rotation/interlace first. Keep final music on the
separately pinned canonical master: a silent interpolation derivative is not
authority to replace or retime that soundtrack.

RasterMoves size selectors preserve aspect and accept one target dimension.
For a 1280 by 716 source, targeting height 2160 yields a slightly wider image;
record the small centre crop to 3840 rather than claiming an undistorted stretch.
Check actual dimensions and SAR after encoding.

Render editable lyrics, the word indicator, camera transforms and other native
effects directly at the final 60 fps **after** footage interpolation. Avoid
interpolating finished typography or crossing unrelated cuts/loop boundaries.
Native DanceRudiments control interpolation, motion blur and video-frame motion
interpolation are separate operations; inspect the one that addresses the
observed source limitation.

## Budget the whole batch and verify the result

- Inspect the actual native limits. The qualified prepared-footage route allows
  12,000 frames, 8,388,608 pixels per frame and 2 GiB of unique PNG payload per
  manifest. UHD fits the pixel limit; 4096-pixel-wide 16:9 overscan exceeds it.
  Still-plate overscan uses a separate asset contract. A full UHD60 clip can exceed
  the byte budget even when every frame is small enough. Prepare only used
  windows, or retain the compressed high-rate video and extract bounded windows
  for composition. Do not silently enlarge the guard or discover it only after
  an expensive full extraction.
- Measure elapsed cost and peak retained/intermediate storage before dispatch.
  Use the established [render ownership and storage contract](framerudiments-production-handoffs.md)
  for a full-length render or a batch predicted above 15 minutes. Verify real
  scheduler/service ancestry, frozen paths/hashes, complete physical capacity
  plus 2 percent, status/log paths and safe clip-level resume. A background job
  waits and rechecks low space every 300 seconds without advancing its frame
  clock. Keep short bounded work inside the active session.
- Verify every final derivative independently: exact dimensions/SAR, decoded
  count, monotonically correct rational PTS, duration/end coverage, full decode
  and hashes. Retain the original-to-derived frame/time map and model evidence.
  Changing pixels or 60 fps metadata alone does not prove interpolated motion.
- Inspect consecutive frames and normal-speed playback at native and small
  viewing sizes. Compare heads, limbs, wings, disocclusion, baked lettering,
  colour, flicker and cuts. Distinguish source artefacts from new ghosts or
  warped detail. Technical QA is separate from attended artistic/listening
  approval and any later publication.

## Potential problems

If a command is absent, record the exact installed/candidate/released identity;
use the owner's qualified isolated build or wait for its release rather than
copying an engine. If storage runs out, preserve originals and completed outputs,
stop or backpressure only the owned process, verify its exit/ancestry and inspect
partial files before resuming into a fresh attempt. Recheck actual free space,
preflight atomic access and reserve the measured whole peak before restarting.
Keep models and model-specific caches under the owning project's `models/`.

Record the required Blogworthiness assessment in the existing task handoff,
with actual comparison evidence, duplicate coverage and the next delivery action.
