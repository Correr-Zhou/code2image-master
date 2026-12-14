"""Render the maintenance tram to the output PNG specified on the command line."""

import argparse
from pixels import Canvas, PARAM, Image
from ground import base
from setting import scribes, depot, wires, snowbanks, stands, spruce_groves
from vehicle import vehicle


def draw():
    c = Canvas(PARAM["camera"])
    base(c)
    scribes(c)
    spruce_groves(c)
    depot(c)
    wires(c)
    snowbanks(c)
    stands(c)
    vehicle(c)
    return c.result()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output")
    args = ap.parse_args()
    im = draw()
    factor = PARAM["scale"]
    im.resize((im.width * factor, im.height * factor), Image.Resampling.NEAREST).save(
        args.output
    )
