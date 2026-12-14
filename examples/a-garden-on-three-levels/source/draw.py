#!/usr/bin/env python3
"""Render the garden from the editable spatial drawing and its parameters."""
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import argparse, json
from pathlib import Path
from geometry import render
from scene import build


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--output", type=Path, default=Path("garden.png"))
    cli.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    cli.add_argument("--width", type=int)
    cli.add_argument("--construction", action="store_true")
    a = cli.parse_args()
    p = json.loads(a.parameters.read_text())
    render(
        build(p, not a.construction), a.output, a.width or p["width"], p["camera"], p
    )


if __name__ == "__main__":
    main()
