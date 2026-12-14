"""Native marks placed in world-space material coordinates."""

import math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
from scene import channel


class Field:
    def __init__(self, bounds, resolution, neutral=128):
        self.x0, self.y0, x1, y1 = bounds
        self.res = resolution
        self.image = Image.new(
            "L",
            (
                math.ceil((x1 - self.x0) * resolution) + 1,
                math.ceil((y1 - self.y0) * resolution) + 1,
            ),
            neutral,
        )
        self.draw = ImageDraw.Draw(self.image)

    def polygon(self, pts, tone):
        self.draw.polygon(
            [((x - self.x0) * self.res, (y - self.y0) * self.res) for x, y in pts],
            int(tone),
        )

    def finish(self):
        self.array = np.array(self.image, dtype=np.uint8)
        del self.draw, self.image
        return self

    def sample(self, x, y):
        h, w = self.array.shape
        sx = np.clip((x - self.x0) * self.res, 0, w - 1.0001)
        sy = np.clip((y - self.y0) * self.res, 0, h - 1.0001)
        ix = sx.astype(int)
        iy = sy.astype(int)
        fx = sx - ix
        fy = sy - iy
        upper = self.array[iy, ix] * (1 - fx) + self.array[iy, ix + 1] * fx
        lower = self.array[iy + 1, ix] * (1 - fx) + self.array[iy + 1, ix + 1] * fx
        return ((upper * (1 - fy) + lower * fy) - 128) / 127


@lru_cache(maxsize=1)
def ice_field():
    # Lenticular beds of old, bubble-rich ice. Their dip reverses across the flow.
    f = Field((-54, -3, 51, 27), 43)
    rng = np.random.default_rng(158)
    for xmin, xmax, z, dip in [
        (-31, -14, 7.8, -0.17),
        (-22, -5, 4.3, 0.25),
        (-16, 1, 11.2, 0.22),
        (-12, 6, 14.2, -0.26),
        (1, 14, 11.1, -0.13),
        (8, 24, 6.4, -0.17),
        (12, 37, 3.5, 0.13),
        (16, 36, 9.0, -0.21),
        (-20, -4, 1.8, 0.06),
    ]:
        for j in range(int(rng.integers(8, 16))):
            a = rng.uniform(xmin, xmax - 1.0)
            b = min(xmax + 0.7, a + rng.uniform(1, 8.3))
            h = z + dip * (a - xmin) + rng.normal(0, 0.47)
            wd = rng.uniform(0.025, 0.17)
            m = a + (b - a) * rng.uniform(0.25, 0.50)
            n = a + (b - a) * rng.uniform(0.7, 0.85)
            curve = rng.uniform(-0.25, 0.28)
            line = [
                (a, h),
                (m, h + dip * (m - a) + curve),
                (n, h + dip * (n - a) + curve * 0.4),
                (b, h + dip * (b - a)),
            ]
            f.polygon(
                line
                + [
                    (n, h + dip * (n - a) + curve * 0.4 + wd * 0.52),
                    (m, h + dip * (m - a) + curve + wd),
                ],
                rng.choice([86, 100, 144, 153, 166, 177, 187]),
            )
    # Penetrating fissures with offset lips and short branches. Their number and
    # length are deliberately unrelated to the triangulation density.
    cracks = [
        [(-17.7, 17.7), (-18.2, 14.9), (-17.55, 13.1), (-18.1, 10.4), (-17.7, 8.1)],
        [(-12.7, 17.8), (-12.2, 14.8), (-12.45, 13.38), (-11.45, 11.6), (-11.52, 10.3)],
        [(-8.9, 12.8), (-8.1, 10.45), (-8.43, 9.10), (-7.4, 6.95), (-7.64, 6.1)],
        [(-2.2, 13.9), (-1.99, 12.91), (-0.93, 12.3), (-0.44, 10.81)],
        [(4.4, 15.45), (4.9, 13.5), (6.1, 12.6), (6.33, 10.65), (6.82, 9.87)],
        [(10.92, 11.8), (10.65, 10.3), (11.42, 9.3), (11.97, 7.6), (12.72, 6.9)],
        [(18.15, 10.9), (17.65, 8.9), (18.0, 7.3), (17, 5.24), (17.28, 4.22)],
        [(26, 8.7), (25.5, 7.3), (25.8, 6.8), (25.21, 5.7)],
    ]
    for k, pts in enumerate(cracks):
        wid = 0.084 if k % 3 else 0.12
        f.polygon(
            pts
            + [
                (x + wid * (1 - j / (len(pts) - 1)), y + 0.04)
                for j, (x, y) in reversed(list(enumerate(pts)))
            ],
            63,
        )
        f.polygon(
            [(x - 0.035, y) for x, y in pts]
            + [
                (x - 0.1 * (1 - j / (len(pts) - 1)), y + 0.03)
                for j, (x, y) in reversed(list(enumerate(pts)))
            ],
            205,
        )
        x, y = pts[2]
        f.polygon(
            [(x, y), (x + 0.4, y - 0.50), (x + 0.76, y - 1.44), (x + 0.49, y - 0.47)],
            85,
        )
    return f.finish()


@lru_cache(maxsize=1)
def current_field():
    f = Field((-25, -32, 28, 52), 70)
    rng = np.random.default_rng(917)
    # The slope of the channel tangent steers the long surface striations.
    for _ in range(770):
        y = rng.uniform(-25, 39)
        cx, w = channel(y)
        u = rng.uniform(-1, 1)
        x = cx + w * u
        d = float(channel(y + 0.35)[0] - channel(y - 0.35)[0]) / 0.7
        l = rng.uniform(0.18, 1.35) * (1 + 0.43 * abs(u))
        wd = rng.uniform(0.014, 0.08)
        if rng.uniform() < 0.84:
            # Small, cross-current facets on the capillary waves.
            dx = l
            dy = l * rng.uniform(-0.26, 0.24) - 0.13 * d
        else:
            dx = d * l + 0.12
            dy = l * rng.uniform(0.8, 1.4)
        f.polygon(
            [
                (x, y),
                (x + dx * 0.3, y + dy * 0.3 + wd),
                (x + dx, y + dy),
                (x + dx * 0.46, y + dy * 0.46 - wd * 0.38),
            ],
            rng.choice([91, 96, 104, 149, 155, 176, 184]),
        )
    for x, y, length, spread, n in [
        (6.4, -11.4, 1.9, 0.54, 15),
        (4.8, -14.7, 1.8, 1.2, 14),
        (1.4, -17, 1.7, 1.2, 12),
        (8.8, -6.4, 0.9, 0.75, 14),
        (-0.4, -4.6, 0.7, 0.55, 14),
        (7.3, 1, 0.8, 1, 11),
    ]:
        for j in range(n):
            xx = x + rng.normal(0, spread * 0.55)
            yy = y + rng.normal(0, spread)
            l = rng.uniform(0.11, 0.82) * length
            f.polygon(
                [
                    (xx, yy),
                    (xx + l * 0.36, yy + 0.041),
                    (xx + l, yy + rng.uniform(-0.07, 0.09)),
                    (xx + l * 0.4, yy - 0.013),
                ],
                rng.uniform(193, 241),
            )
    return f.finish()


@lru_cache(maxsize=1)
def gravel_field():
    f = Field((-37, -35, 42, 43), 64)
    rng = np.random.default_rng(70)
    for x, y, sx, sy, n in [
        (-9, -8, 5, 1.2, 530),
        (0.3, -12.4, 2.5, 1.1, 620),
        (4, -11.4, 1.2, 1.3, 380),
        (11.7, -15, 2.6, 3.3, 950),
        (14, -5, 1.7, 2.5, 430),
        (20, -2, 4, 2.7, 312),
        (-3, 22, 5, 3, 190),
    ]:
        for _ in range(n):
            xx = x + rng.normal(0, sx)
            yy = y + rng.normal(0, sy)
            l = np.clip(rng.lognormal(-2.64, 0.62), 0.026, 0.37)
            w = l * rng.uniform(0.25, 0.84)
            f.polygon(
                [
                    (xx - l, yy),
                    (xx - l * 0.5, yy + w * 0.7),
                    (xx + l * 0.28, yy + w),
                    (xx + l, yy),
                    (xx, yy - w),
                ],
                rng.choice([65, 81, 96, 104, 111, 143, 161, 177]),
            )
    return f.finish()
