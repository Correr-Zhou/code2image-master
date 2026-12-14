#!/usr/bin/env python3
"""Generate the editable SVG. Rasterize it using the included pinned resvg adapter."""
import argparse, json, subprocess, os
from pathlib import Path
import pen
import river, railway, subjects


def main():
    parser = argparse.ArgumentParser()
    root = Path(__file__).resolve().parent
    parser.add_argument("--parameters", type=Path, default=root / "parameters.json")
    parser.add_argument("--out", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, help="PNG path (writes its editable SVG alongside it)")
    parser.add_argument("--svg-only", action="store_true")
    args = parser.parse_args()
    par = json.loads(args.parameters.read_text(encoding="utf-8"))
    pen.paper, pen.ink, pen.clay = par["paper"], par["ink"], par["mud"]
    pen.seed = int(par["seed"])
    pen.density = float(par["hatch_density"])
    pen.water_density = float(par["water_mark_density"])
    if not 0.35 <= pen.density <= 2 or not 0 <= pen.water_density <= 2:
        raise ValueError("hatch_density 0.35–2; water_mark_density 0–2")
    width = int(par["output_width"])
    if not 480 <= width <= 9600:
        raise ValueError("output_width 480–9600")
    pen.rng.seed(pen.seed + 601)
    camera = pen.Camera(**par.get("camera", {}))
    sc = pen.Scene(camera)
    g = sc.g
    g.group("engraved-plate")
    river.sky(sc)
    river.distance(sc)
    river.water(sc)
    railway.masonry(sc)
    railway.overhead(sc)
    railway.carriage(sc)
    railway.underframe(sc)
    railway.front_girder(sc)
    river.bank(sc)
    subjects.birds(sc)
    g.end()
    png = args.output or args.out / "final.png"
    png.parent.mkdir(exist_ok=True, parents=True)
    svg = png.with_suffix(".svg")
    g.save(svg, width)
    if not args.svg_only:
        subprocess.run(
            [
                os.environ.get("NODE", "node"),
                str(root / "raster.cjs"),
                str(svg),
                str(png),
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
