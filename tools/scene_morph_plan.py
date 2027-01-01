#!/usr/bin/env python3
"""Build provider-neutral, source-pinned scene-morph bridge requests.

This plans generation; it neither calls a model nor pretends images exist.
Run the requested two-reference image generator, inspect each actual result,
then use FrameRudiments' scene_morph_graph with the ordered prepared images.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def pinned(path):
    path=Path(path).resolve(strict=True)
    if not path.is_file() or path.stat().st_size==0:
        raise ValueError("Nonempty image file required")
    with path.open("rb") as f:
        sha=hashlib.file_digest(f,"sha256").hexdigest()
    return {"path":str(path),"sha256":sha}


def request(left,right,count,left_position=Fraction(0),right_position=Fraction(1)):
    if not 0<=left_position<right_position<=1 or not 1<=count<=6:
        raise ValueError("Use 1..6 bridge requests in a strictly increasing interval in [0,1]")
    a,b=pinned(left),pinned(right)
    if a["sha256"]==b["sha256"]:
        raise ValueError("Identical reference images do not require a scene morph")
    bridges=[]
    for index in range(1,count+1):
        p=Fraction(index,count+1)
        absolute=left_position+(right_position-left_position)*p
        prompt=(
            f"Create one solid coherent intermediate scene at {p} of the physical transformation "
            "from reference A to reference B. First identify the main silhouettes, contours, depth layers, "
            "foreground/background forms and materials of both references. Find plausible correspondences "
            "between their shapes and positions. Physically evolve A's structures into B's structures, "
            "including curves, contours, volume and surface detail; retain the camera and framing as much "
            "as possible. Invent transitional geometry where no direct correspondence exists. At this "
            "fraction preserve the appropriate amount of each endpoint's material and structure. "
            "One single coherent scene, no second image overlaid, no crossfade, no wipe, no double "
            "exposure, no split panel, no text. Match both references and their intended output aspect ratio."
        )
        bridges.append({"position":str(absolute),"relative_position":str(p),"prompt":prompt,
                        "state":"requested-not-generated"})
    return {"schema":"workflowmoves.scene-morph-bridge-request.v1","references":{"A":a,"B":b},
            "interval":[str(left_position),str(right_position)],"bridges":bridges,
            "generation_performed":False,"ready_for_render":False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left",required=True)
    parser.add_argument("--right",required=True)
    parser.add_argument("--count",type=int,default=2)
    parser.add_argument("--left-position",type=Fraction,default=Fraction(0))
    parser.add_argument("--right-position",type=Fraction,default=Fraction(1))
    args=parser.parse_args()
    try:
        print(json.dumps(request(args.left,args.right,args.count,args.left_position,args.right_position),indent=2))
    except (ValueError,OSError) as exc:
        parser.error(str(exc))


if __name__=="__main__":
    main()
