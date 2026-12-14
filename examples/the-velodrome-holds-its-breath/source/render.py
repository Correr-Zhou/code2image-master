"""Render the original scene and its single halftone plate."""

import argparse
import json
from pathlib import Path
from PIL.PngImagePlugin import PngInfo
from printplate import painting


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters", type=Path, default=root / "parameters.json")
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    args = parser.parse_args()
    p = json.loads(args.parameters.read_text())
    image, _ = painting(p, p["camera"], 2560, formal=True)
    info = PngInfo()
    info.add_text("Title", p["title"])
    info.add_text("Medium", "Monochrome amplitude-modulated halftone")
    image.save(args.output, pnginfo=info, compress_level=9)


if __name__ == "__main__":
    main()
