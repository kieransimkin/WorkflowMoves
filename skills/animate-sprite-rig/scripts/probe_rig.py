"""Sample one native FrameRudiments layer on the source clock. No project writes."""
import argparse
import hashlib
import json
import math
from types import SimpleNamespace
from pathlib import Path

from PIL import Image
from framerudiments.project import Project
from framerudiments.io import file_ref
from framerudiments.rigged_sprite import RiggedSpriteLayer
import framerudiments.rigged_sprite as runtime


def probe(path, actor, times, canvas):
    if canvas:
        if min(canvas) < 1 or max(canvas) > 7680 or canvas[0]*canvas[1] > 16777216:
            raise ValueError("Use a bounded proof canvas")
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        configs = data if isinstance(data, list) else [data]
        project = SimpleNamespace(width=canvas[0], height=canvas[1],
                                  ref=lambda ref: file_ref(ref, path.parent))
    else:
        project = Project.load(path)
        configs = project.data["layers"]
    layers = [layer for layer in configs
              if layer.get("type") == "rigged-sprite" and layer.get("id") == actor]
    if len(layers) != 1:
        raise ValueError("Choose one existing rigged-sprite layer ID")
    rig = RiggedSpriteLayer(project, layers[0])
    scale = getattr(rig, "facing_scale", None)
    if scale is None and {"source_facing", "facing", "facing_keys"}.intersection(layers[0]):
        raise ValueError("Profile turns require FrameRudiments 1.4.0 or later")

    def frame(t):
        if not math.isfinite(t) or not rig.start <= t < rig.end:
            raise ValueError(f"Outside active layer at {t}")
        image = Image.new("RGBA", (project.width, project.height))
        box = rig.draw(image, SimpleNamespace(source_seconds=t))
        if not box or not image.getbbox():
            raise ValueError(f"Actor invisible at {t}")
        return dict(seconds=t, facing_scale=scale(t) if scale else 1.0,
                    joints=rig.pose(t), bounds=box,
                    rgba_sha256=hashlib.sha256(image.tobytes()).hexdigest())

    if len(set(times)) < 2:
        raise ValueError("Supply at least two distinct visible times")
    samples = [frame(t) for t in times]
    for sample in reversed(samples):
        if frame(sample["seconds"]) != sample:
            raise ValueError("Seek-dependent pose or pixels")
    return dict(actor=actor, module=runtime.__file__, samples=samples,
                reverse_seek_matches=True, scope="isolated rig layer only")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("actor")
    parser.add_argument("seconds", type=float, nargs="+")
    parser.add_argument("--canvas", type=int, nargs=2, metavar=("W", "H"),
                        help="For a standalone layer object or array only")
    args = parser.parse_args()
    print(json.dumps(probe(args.project.resolve(), args.actor, args.seconds, args.canvas), indent=2))
