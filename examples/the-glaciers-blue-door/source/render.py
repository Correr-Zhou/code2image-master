"""Render the original native landscape with its editable parameters."""

import argparse
import json
from pathlib import Path
from PIL import Image
import numpy as np
import paint
from scene import build, unit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default="render.png")
    parser.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    parser.add_argument(
        "--width", type=int, help="override width for a proportional preview"
    )
    args = parser.parse_args()
    data = json.loads(args.parameters.read_text())
    w, h = data["canvas"]
    if args.width:
        w, h = args.width, round(args.width * h / w)
    p = data["camera"]
    camera = (p["eye"], p["target"], p["horizontal_field_of_view"])
    paint.LIGHT = unit(np.array(data["sun_direction"], dtype=float))
    paint.PALETTE["face"] = (data["ice_shadow"], data["ice_light"])
    paint.PALETTE["vault"] = (data["deep_vault"], paint.PALETTE["vault"][1])
    scene = build(data["scene_seed"])
    ss = data["supersampling"]
    image = paint.render(
        scene, camera, round(w * ss), round(h * ss), data["stream_shade"]
    )
    image.resize((w, h), Image.Resampling.LANCZOS).save(
        args.output, format="PNG", compress_level=8
    )


if __name__ == "__main__":
    main()
