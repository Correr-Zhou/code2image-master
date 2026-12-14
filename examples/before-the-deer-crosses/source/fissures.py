"""Hairline fissures in a few portions of the wall, with incomplete side branches."""

from math import hypot
import random
from PIL import Image, ImageDraw


def cracks(width, height, seed):
    rng = random.Random(seed + 1651)
    mask = Image.new("L", (width, height))
    pen = ImageDraw.Draw(mask)
    k = width / 960

    def stroke(points, value, weight, branches):
        points = [(x * width, y * height) for x, y in points]
        line = []
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            dx, dy = x1 - x0, y1 - y0
            n = max(2, round(hypot(dx, dy) / (3 * k)))
            for j in range(n):
                t = j / n
                jitter = rng.uniform(-0.63, 0.63) * k
                line.append(
                    (x0 + t * dx + jitter, y0 + t * dy + rng.uniform(-0.37, 0.37) * k)
                )
        line.append(points[-1])
        pen.line(line, fill=value, width=max(1, round(k * weight)))
        if branches:
            for p in line[9::19]:
                sign = rng.choice((-1, 1))
                x, y = p
                pts = [(x, y)]
                for n in range(rng.randint(4, 10)):
                    x += rng.uniform(0.30, 1.8) * k * sign
                    y += rng.uniform(1.5, 2.8) * k
                    pts.append((x, y))
                pen.line(pts, fill=round(value * 0.68), width=max(1, round(k * 0.27)))

    groups = [
        (
            [
                (0.020, 0),
                (0.041, 0.058),
                (0.036, 0.101),
                (0.051, 0.155),
                (0.048, 0.197),
                (0.061, 0.239),
                (0.076, 0.265),
            ],
            77,
            0.54,
            True,
        ),
        (
            [
                (0.966, 0),
                (0.957, 0.029),
                (0.958, 0.077),
                (0.940, 0.098),
                (0.929, 0.153),
                (0.919, 0.172),
            ],
            112,
            0.58,
            True,
        ),
        (
            [
                (0.935, 0.139),
                (0.952, 0.147),
                (0.970, 0.171),
                (0.983, 0.174),
                (1, 0.191),
            ],
            75,
            0.45,
            False,
        ),
        (
            [
                (0.027, 0.711),
                (0.044, 0.735),
                (0.053, 0.775),
                (0.077, 0.815),
                (0.083, 0.848),
                (0.103, 0.891),
                (0.101, 0.927),
                (0.115, 0.971),
                (0.119, 1),
            ],
            77,
            0.57,
            True,
        ),
        (
            [(0.065, 0.796), (0.093, 0.788), (0.116, 0.803), (0.139, 0.8)],
            65,
            0.40,
            False,
        ),
        (
            [(0.661, 0.975), (0.676, 0.957), (0.680, 0.928), (0.691, 0.909)],
            62,
            0.38,
            False,
        ),
        (
            [(0.776, 0.159), (0.774, 0.181), (0.782, 0.199), (0.783, 0.228)],
            61,
            0.39,
            False,
        ),
    ]
    for spec in groups:
        stroke(*spec)
    return mask
