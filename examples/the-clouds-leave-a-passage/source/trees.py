"""Wind-grown cliff pines and winter brush. A branch carries its own needle fans."""

import math, random
import numpy as np
from ink import Brush


def pine(paint, x, y, h, lean, seed, dark):
    rng = random.Random(seed)
    # Authored leaning spine with a different counterturn above the lowest bough.
    spine = np.array(
        [
            (0, 0),
            (0.026, -0.09),
            (-0.028, -0.205),
            (lean * 0.34, -0.32),
            (lean * 0.72, -0.44),
            (lean * 0.71 + 0.018, -0.58),
            (lean * 0.85 - 0.043, -0.68),
            (lean * 0.91 + 0.025, -0.82),
            (lean, -0.94),
            (lean + 0.047, -1.0),
        ]
    )
    spine[:, 0] += np.array([0] + [rng.uniform(-0.026, 0.026) for _ in range(9)])

    def P(arr):
        return np.array([x, y]) + h * np.asarray(arr)

    def stroke(pts, width, val):
        paint.stroke(P(pts), h * np.asarray(width), int(np.clip(val, 4, 252)))

    stroke(
        spine,
        [0.055, 0.043, 0.038, 0.035, 0.034, 0.03, 0.026, 0.017, 0.011, 0.003],
        dark,
    )
    # Bleached ribbons in the outer bark share the trunk's bends.
    if h > 26:
        for k in range(4):
            i = rng.choice([0, 1, 2, 3, 4])
            q = spine[i : i + 3].copy()
            q[:, 0] -= 0.008
            stroke(q, [0.001, 0.008, 0.002], dark * 0.62)
        for side in [-1, 1]:
            stroke(
                [
                    (0, -0.026),
                    (side * 0.046, -0.013),
                    (side * 0.141, 0.02),
                    (side * 0.189, 0.015),
                ],
                [0.036, 0.028, 0.013, 0.002],
                dark * 0.91,
            )

    def fan(base, L, mult):
        # Needle clusters share a bud and splay upward or sideways toward light.
        qx, qy = base
        for _ in range(max(6, int(min(23, h * 0.3 + 6)))):
            ang = rng.uniform(-2.97, -0.22)
            ll = L * rng.uniform(0.53, 1.16)
            an = ang + rng.uniform(-0.2, 0.2)
            v = np.array([math.cos(ang), math.sin(ang) * 0.77]) * ll
            w = np.array([math.cos(an), math.sin(an) * 0.72]) * ll * 0.48
            stroke(
                [(qx, qy), (qx + w[0], qy + w[1]), (qx + v[0], qy + v[1])],
                [rng.uniform(0.003, 0.009), rng.uniform(0.004, 0.009), 0.001],
                dark * rng.uniform(0.68, 1.12) * mult,
            )

    heights = [0.28, 0.42, 0.52, 0.61, 0.70, 0.79, 0.87, 0.94]
    side0 = 1 if lean > -0.17 else -1
    for i, t0 in enumerate(heights):
        t = t0 + rng.uniform(-0.046, 0.043)
        root = np.array([np.interp(t, -spine[:, 1], spine[:, 0]), -t])
        side = (-1 if i % 2 else 1) * side0
        length = (
            (0.22 + (1 - t) * 0.40)
            * rng.uniform(0.67, 1.17)
            * (1.15 if side * lean > 0 else 0.94)
        )
        run = side * length
        rise = rng.uniform(0.056, 0.123)
        pts = np.array(
            [
                root,
                root + [run * 0.18, 0.04],
                root + [run * 0.48, 0.016],
                root + [run * 0.59, -0.026],
                root + [run * 0.83, -rise * 0.74],
                root + [run, -rise],
            ]
        )
        if i < 1:
            pts[2:4, 1] += 0.027
        stroke(
            pts,
            [0.022 * (1.26 - t * 0.56), 0.024, 0.017, 0.014, 0.009, 0.001],
            dark * rng.uniform(0.90, 1.04),
        )
        for j in range(rng.randrange(4, 8)):
            f = rng.uniform(0.38, 1.0)
            pos = np.interp(f, [0.18, 0.48, 0.59, 0.83, 1], pts[1:, 1])
            q = np.array([root[0] + run * f, pos])
            off = side * rng.uniform(-0.078, 0.095)
            lift = rng.uniform(0.026, 0.102)
            twig = np.array([q, q + [off * 0.21, -lift * 0.60], q + [off, -lift]])
            stroke(twig, [0.011, 0.008, 0.002], dark * 0.90)
            fan(
                twig[-1],
                rng.uniform(0.037, 0.074) * (1.02 if i < 5 else 0.83),
                rng.uniform(0.95, 1.11),
            )
        fan(pts[-1], rng.uniform(0.048, 0.067), 1.01)
    fan(spine[-1], 0.063, 0.99)


def bare(paint, x, y, h, lean, seed, dark):
    rng = random.Random(seed)

    def grow(base, angle, L, width, depth):
        mid = base + L * 0.49 * np.array([math.cos(angle), math.sin(angle)])
        a = angle + rng.uniform(-0.34, 0.34)
        tip = mid + L * 0.55 * np.array([math.cos(a), math.sin(a)])
        paint.stroke(
            [base, mid, tip],
            [width, width * 0.73, width * 0.38],
            dark * rng.uniform(0.88, 1.05),
        )
        if depth:
            grow(
                tip,
                a + rng.uniform(-0.32, 0.18),
                L * rng.uniform(0.59, 0.83),
                width * 0.58,
                depth - 1,
            )
            side = rng.choice([-1, 1])
            grow(
                mid + (tip - mid) * rng.uniform(0.03, 0.74),
                a + side * rng.uniform(0.45, 0.88),
                L * rng.uniform(0.48, 0.75),
                width * 0.51,
                depth - 1,
            )
            if depth > 2:
                grow(
                    mid,
                    a - side * rng.uniform(0.48, 0.88),
                    L * 0.58,
                    width * 0.47,
                    depth - 1,
                )

    grow(np.array([x, y]), -math.pi / 2 + lean, h * 0.39, h * 0.04, 4 if h > 15 else 3)


# x fractions are measured along the appropriate projected crest. The first grove
# grips the cliff against the sky, the second folds back into the shoulder's shade.
GROUPS = {
    "left spur": [
        (0.193, 32, -0.29),
        (0.29, 68, 0.116),
        (0.348, 38, 0.16),
        (0.365, 19, 0.15),
        (0.571, 23, 0.22),
        (0.851, 9, -0.09),
    ],
    "near teeth": [(0.28, 32, -0.32), (0.316, 17, -0.07), (0.635, 17, 0.26)],
    "trail bluff": [
        (0.337, 12, -0.13),
        (0.364, 19, 0.14),
        (0.397, 10, -0.03),
        (0.741, 10, 0.16),
    ],
    "returning ledge": [
        (0.122, 14, -0.18),
        (0.157, 22, 0.14),
        (0.172, 10, 0.06),
        (0.43, 20, -0.22),
        (0.462, 11, 0.2),
        (0.717, 15, -0.09),
        (0.742, 10, 0.09),
    ],
    "upper pass": [
        (0.244, 9, -0.06),
        (0.273, 12, 0.07),
        (0.298, 7, 0.16),
        (0.588, 8, 0.08),
    ],
}
BARE = {
    "left spur": [
        (0.385, 29, 0.15),
        (0.607, 20, -0.24),
        (0.626, 13, 0.05),
        (0.777, 12, 0.24),
    ],
    "near teeth": [(0.483, 43, -0.23), (0.501, 22, 0.19), (0.521, 17, 0.26)],
    "returning ledge": [
        (0.07, 13, -0.21),
        (0.261, 19, 0.25),
        (0.683, 34, 0.40),
        (0.698, 22, -0.17),
        (0.93, 39, -0.27),
    ],
    "trail bluff": [(0.391, 12, -0.25), (0.69, 17, 0.07)],
}


def forest(r, size, s, tx, ty, tone, grain):
    if r["name"] not in GROUPS:
        return tone
    b = Brush(size, s)
    seed = r["seed"] * 13
    for i, (f, h, l) in enumerate(BARE.get(r["name"], [])):
        x = tx[0] + f * (tx[-1] - tx[0])
        y = np.interp(x, tx, ty) + 1.1
        bare(b, x, y, h, l, seed + i, int(80 + r["ink"] * 149))
    for i, (f, h, l) in enumerate(GROUPS[r["name"]]):
        x = tx[0] + f * (tx[-1] - tx[0])
        y = np.interp(x, tx, ty) + 2.0
        pine(b, x, y, h, l, seed + 31 * i, min(228, 82 + r["ink"] * 170))
    d = b.field() * np.clip(0.96 + 0.025 * grain, 0.7, 1)
    return np.where(d > 0.001, np.maximum(tone * 0.65, d), tone)
