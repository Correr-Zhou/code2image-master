"""A few river stones left exposed after the rain and strokes of moving water."""

import math, random
import numpy as np
from ink import Brush


def river_stones(size, s):
    b = Brush(size, s)
    rng = random.Random(3127)
    # River edges enter the paper in short runs. Leave the fall line of the bridge open.
    for cx, cy, spread, n in [
        (331, 599, 23, 6),
        (295, 628, 18, 5),
        (420, 574, 11, 3),
        (526, 559, 12, 5),
        (512, 549, 4, 2),
    ]:
        for i in range(n):
            x = cx + rng.gauss(0, spread)
            y = cy + rng.gauss(0, 4.7)
            length = rng.uniform(8, 47)
            b.stroke(
                [
                    (x - length * 0.7, y + 1),
                    (x - length * 0.3, y),
                    (x + length * 0.31, y + 0.46),
                    (x + length * 0.59, y + 0.19),
                ],
                [0.10, 0.64, 0.48, 0.06],
                rng.randint(8, 25),
            )
            if i % 2:
                continue
            ww = rng.uniform(2, 9)
            hh = ww * rng.uniform(0.18, 0.4)
            b.polygon(
                [
                    (x - ww, y),
                    (x - ww * 0.65, y - hh * 0.47),
                    (x - ww * 0.23, y - hh),
                    (x + ww * 0.26, y - hh * 0.93),
                    (x + ww * 0.41, y - hh * 0.35),
                    (x + ww, y + 0.25),
                    (x + ww * 0.21, y + 0.62),
                ],
                rng.randrange(40, 93),
            )
            b.stroke(
                [
                    (x - ww * 0.96, y),
                    (x - ww * 0.36, y + 0.17),
                    (x + ww * 0.62, y + 0.3),
                ],
                [0.13, 0.58, 0.09],
                rng.randint(56, 103),
            )
    return b.field()
