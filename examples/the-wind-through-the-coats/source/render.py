"""Render the editable drawing and its companion SVG using the pinned Node package."""
import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    output = parser.parse_args().output.resolve()
    if output.suffix != ".png":
        parser.error("--output must name a PNG file with the .png extension")
    drawing = Path(__file__).resolve().with_name("draw.cjs")
    subprocess.run(["node", str(drawing), str(output.with_suffix(""))], check=True)


if __name__ == "__main__":
    main()
