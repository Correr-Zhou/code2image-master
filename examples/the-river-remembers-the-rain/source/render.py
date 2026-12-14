"""Draw the native SVG, optionally retain it, and export its PNG through resvg."""

import argparse
from pathlib import Path
import subprocess
import tempfile
from picture import draw, SETTINGS

parser = argparse.ArgumentParser()
parser.add_argument("--output", default="render.png")
parser.add_argument("--svg", help="Keep the generated native SVG at this path.")
args = parser.parse_args()
with tempfile.TemporaryDirectory() as temp:
    svg = Path(args.svg) if args.svg else Path(temp) / "art.svg"
    svg.write_text(draw(), encoding="utf-8")
    subprocess.run(
        [
            "node",
            str(Path(__file__).with_name("render-svg.cjs")),
            str(svg),
            args.output,
            str(SETTINGS["size"][0]),
        ],
        check=True,
    )
