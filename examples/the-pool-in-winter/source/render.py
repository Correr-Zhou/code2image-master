"""Render The Pool in Winter from its native paint and geometry."""
import argparse
import json
from pathlib import Path

from PIL import PngImagePlugin

from floats import lane_divider
from geometry import Camera, Canvas, V, railpath, workers
from grounds import setting, tooth
from people import worker


def render(parameters):
    width = parameters["width"]
    height = parameters["height"]
    if width * 9 != height * 16:
        raise ValueError("The composition requires a 16:9 canvas.")
    canvas = Canvas(width, Camera(**parameters["camera"]))
    palette = parameters["paint"]
    canvas.im.paste(palette["sky"], (0, 0, width, height))
    caretakers = workers()
    setting(canvas, parameters, caretakers)

    for station in (6.46, 7.08):
        rail = railpath(station)
        canvas.path(rail, "#647571", 3.3)
        lit_edge = [point + V(-.012, 0, .012) for point in rail]
        canvas.path(lit_edge, "#d6d4bf", 1.1)

    lane_divider(canvas, caretakers, palette["divider"])
    for caretaker in reversed(caretakers):
        worker(canvas, caretaker, palette)
    return tooth(canvas.im, parameters["seed"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default="final.png")
    args = parser.parse_args()
    params = json.loads(Path(__file__).with_name("parameters.json").read_text())
    image = render(params)
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("Title", params["title"])
    image.save(args.output, pnginfo=metadata, compress_level=6)
