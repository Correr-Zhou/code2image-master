"""Render the original woven hanging, using the supplied native geometry and parameters."""

import argparse, json
from pathlib import Path
from PIL import Image
from PIL.PngImagePlugin import PngInfo
from cartoon import landscape
from textile import weave


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--parameters", type=Path, default=Path(__file__).with_name("parameters.json"))
    ap.add_argument("--output", type=Path, default=Path("final.png"))
    ap.add_argument("--cartoon", type=Path, help="Use an edited, rasterized 1000:540 vector cartoon.")
    args = ap.parse_args()
    config = json.loads(args.parameters.read_text())
    cartoon = Image.open(args.cartoon).convert("RGB") if args.cartoon else landscape(config)
    painting = weave(cartoon, config)
    meta = PngInfo()
    meta.add_text("Title", config["title"])
    painting.save(args.output, pnginfo=meta, compress_level=8)


if __name__ == "__main__":
    main()
