"""Render the editable linework through its native SVG and locked resvg runtime."""

import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    args = parser.parse_args()
    drawing = Path(__file__).resolve().with_name("draw.mjs")
    subprocess.run(["node", drawing, "--output", args.output.resolve()], check=True)


if __name__ == "__main__":
    main()
