"""Render The Shape of a Note from its native geometry."""

import argparse
import json
from pathlib import Path
from cello import Cello
from bridge import bridge
from plates import build_plates
from fittings import finishing
from engine import render


def build(parameters):
    model = Cello(parameters["rib_depth_cm"], parameters["plate_arch_cm"])
    build_plates(model, parameters)
    model.gears()
    model.by = 34.5
    bridge(model, detailed=True)
    finishing(model)
    return model


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", nargs="?", default="final.png")
    ap.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    args = ap.parse_args()
    p = json.loads(args.parameters.read_text())
    c = build(p)
    cam = p["camera"]
    settings = [
        cam[k] for k in ["yaw", "pitch", "roll", "distance_cm", "frame_fraction"]
    ]
    render(c.m, settings, args.output, p["width"], p["palette"], True, p)


if __name__ == "__main__":
    main()
