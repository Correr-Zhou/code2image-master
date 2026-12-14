"""Render After Hours, an anamorphic library staircase."""

import sys
sys.dont_write_bytecode = True

import argparse
import json
from pathlib import Path
from PIL import Image
import architecture
from architecture import build, paint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    parser.add_argument("--width", type=int, help="Optional 16:9 study-preview width")
    parser.add_argument(
        "--construction",
        action="store_true",
        help="Render unembellished projected construction",
    )
    args = parser.parse_args()
    params = json.loads(args.parameters.read_text())
    assert params["width"] * 9 == params["height"] * 16
    architecture.PAL.update(params["palette"])
    width = args.width or params["width"]
    scene = build(not args.construction, 2, True, params)
    render_width = width if args.construction else (width * 5 // 4 + 15) // 16 * 16
    paint(scene, params["camera"], render_width, args.output)
    if render_width != width:
        with Image.open(args.output) as rendered:
            out = rendered.resize((width, width * 9 // 16), Image.Resampling.LANCZOS)
        out.save(args.output, compress_level=6)


if __name__ == "__main__":
    main()
