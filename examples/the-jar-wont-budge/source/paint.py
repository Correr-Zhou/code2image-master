"""Build the native sculpt, light the set, and write the publication still."""

import argparse, json, tempfile
from pathlib import Path
from draw import render
import art


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("output", nargs="?", default="final.png")
    cli.add_argument("--parameters", type=Path, default=Path(__file__).with_name("parameters.json"))
    cli.add_argument("--construction", action="store_true")
    cli.add_argument("--width", type=int)
    cli.add_argument("--samples", type=int)
    arg = cli.parse_args()
    cfg = json.loads(arg.parameters.read_text())
    cam = cfg["camera"]
    w = arg.width or cfg["width"]
    h = round(w * cfg["height"] / cfg["width"])
    art.GRAY = cfg["clay_gray"]
    art.COLORS = cfg
    with tempfile.TemporaryDirectory() as td:
        render(
            art.build(not arg.construction),
            arg.output,
            [cam["eye"], cam["aim"], cam["span"]],
            w,
            h,
            arg.samples or cfg["shadow_samples"],
            not arg.construction,
            td,
            cfg["key_light"],
            cfg["fingerprint_strength"],
        )


if __name__ == "__main__":
    main()
