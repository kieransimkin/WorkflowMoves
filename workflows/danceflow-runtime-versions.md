# DanceFlow launchers for new jobs

Use the official release and check what the selected interpreter imports. The table updates FrameRudiments on 17 December 2026 and retains the earlier checks for the other tools. Keep existing jobs on the interpreter, dependencies and source clock in their saved plans.

| Entry point | Release | What to verify |
| --- | --- | --- |
| FrameRudiments.ps1 | [1.10.0](https://github.com/kieransimkin/FrameRudiments/releases/tag/v1.10.0) | Verify the imported package, catalogue and [depth workflow](framerudiments-depth-workflow.md). |
| StemLab.ps1 and the analysis wizard | [1.18.1](https://github.com/kieransimkin/stemlab/releases/tag/v1.18.1) | Check `danceflow-stemlab` with Python package metadata and run `wizard --help`. Preserve qualified optional workers, project model paths and manual timing decisions. |
| RasterMoves.ps1 and the FrameRudiments raster-detail Python wheel | [0.8.0](https://github.com/kieransimkin/RasterMoves/releases/tag/v0.8.0) | Check the native CLI version and the Python distribution imported inside FrameRudiments. |
| PixelCue.ps1 and PrismMoves.ps1 | [PixelCue 0.10.0](https://github.com/kieransimkin/PixelCue/releases/tag/v0.10.0), PrismMoves 0.3.0 and ThumbMoves 0.1.3 | Read package metadata in the shared environment. PixelCue opens the desktop application even with `--help`. Keep model directories separate. |
| DanceFlow.ps1 | Toolkit 0.1.22 and standalone DanceRudiments 0.4.11 | Check `-Releases` and the configured component interpreters in a fresh process. FrameRudiments has a separate compatible DanceRudiments dependency. |
| MediaSlide | [1.1.28](https://www.npmjs.com/package/react-mediaslide/v/1.1.28) | Compare npm integrity with the release tarball before rebuilding the consuming app. |
| CipherParcel (DanceVault) | [1.0.7](https://wordpress.org/plugins/cipherparcel/) | Check the WordPress directory version and compare the extracted files with the GitHub ZIP. Qualify the destination host separately. |

## Check the new renderer

For new renders use the project launcher with FrameRudiments 1.10.0. Confirm `--version`, then check the package in the actual Python process used by each direct API or GPU worker. Keep frozen jobs and in-progress renders on their recorded environments.

```python
from importlib.metadata import version
import framerudiments

print(framerudiments.__file__)
if version("framerudiments") != "1.10.0":
    raise RuntimeError("Expected FrameRudiments 1.10.0")
```

Inspect `effect-controls` and [try a beat-timed transition](framerudiments-rendering-features.md#time-an-editable-transition-to-the-song) before committing the shot. Qualify the selected optional backend separately.

For a sprite turn, inspect [signed facing scale and grip placement](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/rigged-sprites.md). Compare both feet across the pivot. For backlit rain choose [the droplets method](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/water-and-rain.md#backlit-droplets) and check the same frame after a seek.

[Watch the silent 60 fps rain example](https://raw.githubusercontent.com/kieransimkin/FrameRudiments/v1.10.0/docs/media/droplets.mp4). Light catches falling droplets and their rebounds against a dark background.

[Channel grading](https://github.com/kieransimkin/FrameRudiments/blob/v1.10.0/docs/channel-grade-performance.md) uses lookup tables for brightness, contrast, gamma and posterisation over transparency. Check alpha and RGB on the same source frame. Gradients and hue changes use the existing scalar path. Measure the whole scene before estimating render time.

## RasterMoves 0.8.0 with FrameRudiments

Install the official RasterMoves 0.8.0 Python wheel into the project tools
path `Tools/rastermoves/0.8.0/python` using the selected FrameRudiments
interpreter. The FrameRudiments launcher puts that wheel first on
`PYTHONPATH` for new jobs. A direct Python worker must explicitly put the same
directory first and report the imported module path and distribution version.
Keep saved job runtimes on their recorded versions.

The Windows CUDA installer places `RasterMovesCLI.exe` under
`Tools/rastermoves/0.8.0/CUDA` for the bundled starter. Run
`rastermoves image-to-video-models` with the Python package, or use
`RasterMovesCLI.exe image-to-video-models` with the installed console.
They report the same catalogue. To try Stable Video Diffusion from the native
CLI, use an NVIDIA GPU and the verified project-local cache.

~~~powershell
.\Tools\RasterMoves.ps1 image-to-video -m svd --image still.png --offline -o clip.mp4
~~~

Use the RasterMoves CLI to create a clip, then import that clip into
FrameRudiments as a video asset. Raster detail and depth zoom call RasterMoves'
Python image APIs in the renderer. Verify image-to-video separately from the
renderer and preserve the generated clip's source cadence.

## Install and check

Stage official packages under the versioned paths in the starter scripts. The installer updates instructions and launchers only. It does not download Python packages or models. Run `python install.py --root PROJECT --routes current-runtime-routes.json --check` first. A customised starter needs a manual merge. Preserve its worker and cache bindings. After applying reviewed changes, repeat the check and verify the running tools before starting work.
