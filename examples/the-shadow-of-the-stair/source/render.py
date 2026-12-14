"""Render the native painting. No external images, font files or network services are used."""

import argparse, json, random
from pathlib import Path
import numpy as np
import cv2
from paint import Paper, color
from geometry import Court, Camera, v, mix
from courtyard import Yard
from caretaker import Worker
from garden import Garden


def watery_light(yard, worker):
    d, r = yard.d, random.Random(yard.param["seed"] + 75)
    P = yard.P
    ps = worker.ps
    c = yard.c

    def reflect(q):
        world = ps.base + q * v(-1, 1, -1)
        return P(world)

    # Mirrors of trouser legs. The water is discontinuous on the joints of the flags.
    m = np.zeros((d.h, d.w), np.uint8)
    for i in range(2):
        a, b, h = [reflect(q[i]) for q in [ps.ank, ps.knee, ps.hip]]
        pp = [
            a + v(-11, -2),
            a + v(7, -1),
            b + v(7, 0),
            h + v(12, 0),
            h - v(10, 0),
            b - v(9, 0),
        ]
        cv2.fillPoly(m, [np.int32(np.array(pp) * d.s * 16)], 150, cv2.LINE_AA, 4)
    f = P(c.base)
    yy, xx = np.mgrid[0 : d.h, 0 : d.w].astype("f") / d.s
    # Light broken by narrow rills; reflection strongest immediately under each boot.
    phase = yy + 2.1 * np.sin(xx * 0.039) + 0.9 * d.large
    band = np.clip(
        (np.sin(phase * 0.82) + 0.45 * np.cos(phase * 0.4) - 0.08) * 1.15, 0, 1
    )
    decay = np.clip(1 - (yy - f[1]) / 54, 0, 1)
    a = (cv2.GaussianBlur(m, (0, 0), d.s * 1.1) / 255 * band * decay * 0.54)[:, :, None]
    d.img[:] = np.clip(d.img * (1 - a) + color("506069") * a, 0, 255)
    # Sky in the shallow depressions; broken, almost level strips under the reflected boot.
    for cx, cy, rx, ry, strength in [
        (1.12, 2.62, 1.16, 0.32, 0.7),
        (-0.42, 2.33, 1.13, 0.18, 0.81),
        (1.8, 4.6, 1.64, 0.28, 0.68),
        (-0.86, 4.44, 0.92, 0.22, 0.58),
        (-4.1, 4.63, 0.78, 0.34, 0.68),
        (3.38, 1.18, 0.64, 0.16, 0.50),
    ]:
        for j in range(47):
            x = cx + r.uniform(-rx, rx)
            y = cy + r.gauss(0, ry * 0.42)
            w = r.uniform(0.025, 0.32) * (1.55 if j < 5 else 1)
            p = P(v(x, y, 0.009))
            end = P(v(x + w, y + 0.006, 0.009))
            if r.random() < 0.26:
                d.wash(
                    [
                        p,
                        end + v(0, 0.1),
                        end + v(-2, 1.1),
                        mix(p, end, 0.24) + v(0, 1.42),
                    ],
                    "edebd5",
                    r.uniform(0.32, 0.66) * strength,
                    0.34,
                )
            else:
                d.ink(
                    [p, mix(p, end, 0.44) + v(0, 0.4), end],
                    r.choice(["ece2c4", "cbd5c9", "f8f0d8", "d4dbd0"]),
                    r.uniform(0.65, 2.6),
                    strength * r.uniform(0.4, 1),
                    0.44,
                )
    for i in range(2):
        pt = worker.pr(ps.ank[i] + v(0.018, 0.01, -0.080))
        d.dab(pt, 12.6, 2.5, "5e6864", 0.08, 0.53)


def margin(d):
    # A thin reserve along the sheet where the brush runs dry.
    yy, xx = np.mgrid[0 : d.h, 0 : d.w].astype("f") / d.s
    near = np.minimum(np.minimum(xx, 1279.5 - xx), np.minimum(yy, 719.5 - yy))
    limit = (
        8.5
        + 2 * d.large
        + 2.35 * d.tooth
        + 0.76 * d.grain
        + 1.1 * np.sin(xx * 0.04 + yy * 0.031)
    )
    f = np.clip((limit - near) * 0.73 + 0.54, 0, 1)[:, :, None]
    stock = color("f5ecd7") + (d.tooth * 2.7 + d.grain * 1.15 + d.large)[:, :, None]
    d.img[:] = np.clip(d.img * (1 - f) + stock * f, 0, 255)


def render(out, settings):
    data = json.loads(Path(settings).read_text())
    width, height = data["canvas"]
    if width * 9 != height * 16:
        raise ValueError("The drawing uses a 16:9 sheet.")
    d = Paper(width, data["seed"])
    c = Court(data)
    p = Camera(*data["camera"])
    y = Yard(d, c, p, data)
    gr = Garden(y)
    wo = Worker(y)
    y.wall()
    gr.climber()
    y.ground()
    y.shadow()
    watery_light(y, wo)
    y.drain()
    y.stairs()
    gr.blossoms()
    wo.draw()
    margin(d)
    d.save(out, data["title"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="final.png")
    parser.add_argument(
        "--parameters", default=str(Path(__file__).with_name("parameters.json"))
    )
    args = parser.parse_args()
    render(args.output, args.parameters)
