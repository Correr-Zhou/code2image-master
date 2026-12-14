"""Rebuild the editable illustration at its native landscape size."""

import json, sys
from pathlib import Path
from geometry import Camera, P, paper
from landscape import sky, distance, hillside, close_grass
from ghost import ghost_body, reaction, grasp, back_flipper
from dandelion import stalk, seed_head, loose_seed


def paint(params):
    P.update(params["palette"])
    camera = Camera("close-low", params["camera"])
    grip = (517, 262, 55)
    hub = (671, 145, 50)
    sun = params["sunDirection"]
    drawing = [sky(), *distance(camera), *hillside(camera, sun)]
    drawing.extend([back_flipper(camera), ghost_body(camera, sun), reaction(camera)])
    drawing.extend(
        [
            stalk(camera, grip, hub, params["transverseWindLoad"]),
            grasp(camera, grip),
            seed_head(camera, hub, params["seedHeadRadius"], params["seedPacking"]),
        ]
    )
    for i, (x, y, scale, angle) in enumerate(
        [
            (786, 122, 1.02, 53),
            (845, 75, 0.75, 61),
            (890, 60, 0.45, 70),
            (579, 118, 0.47, 30),
        ]
    ):
        sx, sy = camera.at(x, y, 64)
        drawing.append(loose_seed(sx, sy, scale * camera.s, angle, 101 + i))
    drawing.extend(close_grass(camera))
    return paper(drawing)


if __name__ == "__main__":
    params = json.loads(Path(__file__).with_name("parameters.json").read_text())
    Path(sys.argv[1] if len(sys.argv) > 1 else "artwork.svg").write_text(paint(params))
