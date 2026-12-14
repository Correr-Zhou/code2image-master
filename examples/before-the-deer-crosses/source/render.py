"""Rasterize the editable vector and apply its deterministic mineral surface."""

import argparse, json, subprocess, tempfile
from pathlib import Path
from PIL import Image
from condition import condition

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("output", nargs="?", default="final.png")
    cli.add_argument("--width", type=int, default=2560)
    cli.add_argument("--svg", help="Rasterize this SVG instead of the default painting.")
    args = cli.parse_args()
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        flat = Path(tmp) / "flat.png"
        svg = here / (args.svg if args.svg is not None else "painting.svg")
        if args.svg is None and not svg.exists():
            from paint_geometry import paint

            svg = Path(tmp) / "painting.svg"
            svg.write_text(paint(detail=True))
        subprocess.run(
            [
                "node",
                str(here / "raster.cjs"),
                str(svg),
                str(flat),
                str(args.width),
            ],
            check=True,
        )
        with Image.open(flat) as source:
            finished = condition(
                source, json.loads((here / "parameters.json").read_text())
            )
        finished.save(args.output, compress_level=7)
