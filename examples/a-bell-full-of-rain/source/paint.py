"""Render A Bell Full of Rain from its native geometry and authored paint fields."""

import os

# Single-threaded BLAS keeps per-triangle evaluation consistent across replays.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import argparse, json
from pathlib import Path
from PIL.PngImagePlugin import PngInfo
from geometry import Yard, Camera
from pigment import color_scene
from oil import repaint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="final.png")
    parser.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    args = parser.parse_args()
    config = json.loads(args.parameters.read_text())
    model = Yard(detailed=True, params=config)
    width, height = config["width"], config["height"]
    guide_width = int(width * 0.75)
    guide_height = int(height * 0.75)
    reference, material, angle, load = color_scene(
        model, Camera(*config["camera"]), guide_width, guide_height
    )
    result = repaint(reference, material, angle, load, width, height, config)
    info = PngInfo()
    info.add_text("Title", config["title"])
    result.save(args.output, pnginfo=info, compress_level=6)


if __name__ == "__main__":
    main()
