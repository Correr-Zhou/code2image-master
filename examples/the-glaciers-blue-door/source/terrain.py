"""Secondary geometry. Distances and extent are in scene metres."""

import math
import numpy as np
from scene import channel, plate


def boulder(s, x, y, z, rx, ry, height, angle, kind, rng, lean=0.0):
    n = int(rng.integers(5, 8))
    a = np.arange(n) * 2 * math.pi / n + rng.uniform(-0.23, 0.23, n)
    radii = rng.uniform(0.74, 1.19, n)
    dx = rx * np.cos(a) * radii
    dy = ry * np.sin(a) * radii
    ca, sa = math.cos(angle), math.sin(angle)
    u = dx * ca - dy * sa
    v = dx * sa + dy * ca
    base = np.column_stack(
        [x + u * 0.86, y + v * 0.86, np.zeros(n) + z - height * 0.18]
    )
    mid = np.column_stack([x + u, y + v, z + height * rng.uniform(0.18, 0.56, n)])
    top = np.column_stack(
        [
            x + u * rng.uniform(0.43, 0.75, n) + lean * rx,
            y + v * 0.68,
            z + height * rng.uniform(0.81, 1, n) + dx * lean * 0.3,
        ]
    )
    for i in range(n):
        j = (i + 1) % n
        normal = (u[i] + u[j], v[i] + v[j], 0.15)
        s.strip(base[[i, j]], mid[[i, j]], kind, normal, i)
        s.strip(mid[[i, j]], top[[i, j]], kind, normal, i + 1)
    for j in range(1, n - 1):
        s.tri(top[0], top[j], top[j + 1], kind, (0, 0, 1))


def ground_height(s):
    # Use the actual triangulated shoreline as a shared support for rubble.
    land = [f.vertices for f in s.faces if f.kind in ("bank", "wetbank")]
    land = np.array(land)

    def height(x, y):
        a = land[:, 0]
        b = land[:, 1] - a
        c = land[:, 2] - a
        dx = x - a[:, 0]
        dy = y - a[:, 1]
        det = b[:, 0] * c[:, 1] - b[:, 1] * c[:, 0]
        u = (dx * c[:, 1] - dy * c[:, 0]) / det
        v = (b[:, 0] * dy - b[:, 1] * dx) / det
        valid = (u >= 0) & (v >= 0) & (u + v <= 1)
        if not valid.any():
            return -0.22
        return np.max((a[:, 2] + b[:, 2] * u + c[:, 2] * v)[valid])

    return height


def debris(s):
    rng = np.random.default_rng(712)
    height = ground_height(s)
    # Two ice falls at the feet of unequal fracture planes.
    for x, y, spread, count in [
        (-9, -6.9, 3.7, 19),
        (-3.9, -5.1, 1.65, 9),
        (15, 0, 2.35, 13),
        (21, 1.9, 2.5, 8),
    ]:
        for i in range(count):
            xx = x + rng.normal(0, spread * 0.63)
            yy = y - rng.uniform(0.08, spread * 0.71)
            z = height(xx, yy)
            r = rng.uniform(0.2, 0.85) * (1.33 if i % 6 == 0 else 0.76)
            boulder(
                s,
                xx,
                yy,
                z + 0.02,
                r,
                r * rng.uniform(0.6, 1.25),
                r * rng.uniform(0.62, 2.1),
                rng.uniform(-2, 2),
                "talus",
                rng,
                rng.uniform(-0.4, 0.4),
            )
    # Gravel beds from successive water levels. Mix embedded cobbles and larger glacial erratics.
    for x, y, sx, sy, n, size in [
        (-4, -9.5, 3, 1, 45, 0.27),
        (2, -12.6, 2.2, 0.8, 50, 0.19),
        (4.6, -11.2, 0.85, 0.6, 28, 0.14),
        (11, -16, 1.7, 1.25, 42, 0.19),
        (13, -6.6, 1.2, 1.6, 28, 0.21),
        (-10, -6.4, 3, 1, 45, 0.21),
        (19, 1, 2, 1.3, 22, 0.2),
        (3, 16, 1.4, 1, 17, 0.11),
        (-3, 27, 3, 0.8, 25, 0.12),
    ]:
        for j in range(n):
            xx = x + rng.normal(0, sx)
            yy = y + rng.normal(0, sy)
            z = height(xx, yy)
            r = size * np.clip(rng.lognormal(-0.75, 0.52), 0.17, 1.85)
            if z < -0.02:
                continue
            kind = rng.choice(["stone", "shale", "warmstone"], p=[0.37, 0.40, 0.23])
            boulder(
                s,
                xx,
                yy,
                z - 0.008,
                r,
                r * rng.uniform(0.49, 0.93),
                r * rng.uniform(0.32, 0.81),
                rng.uniform(-1.5, 1.5),
                kind,
                rng,
            )
    # A few washed cobbles punctuate the waterline and interrupt the wet shelf.
    for side, stations in [
        (-1, [-16.7, -15.2, -12.3, -11.4, -9.7]),
        (1, [-16.7, -14.4, -13.4, -10.75]),
    ]:
        for y0 in stations:
            for j in range(int(rng.integers(4, 12))):
                yy = y0 + rng.normal(0, 0.36)
                center, half = channel(yy)
                xx = center + side * (half + rng.uniform(0.04, 0.92))
                r = rng.uniform(0.06, 0.25)
                z = height(xx, yy)
                if z < -0.07 or z > 0.3:
                    continue
                boulder(
                    s,
                    xx,
                    yy,
                    z - 0.01,
                    r,
                    r * rng.uniform(0.4, 0.9),
                    r * rng.uniform(0.42, 0.75),
                    rng.uniform(-1.7, 1.7),
                    "shale",
                    rng,
                )
    # Calved wafers concentrated in the slack water immediately off the left bar.
    for i, (x, y, l, w, h, a) in enumerate(
        [
            (2.7, -16.8, 0.81, 0.58, 0.055, 0.4),
            (3.1, -16.4, 0.55, 0.36, 0.065, -0.1),
            (4.8, -15.4, 0.5, 0.32, 0.048, 0.11),
            (6.3, -12.6, 0.68, 0.32, 0.05, 0.8),
            (6.35, -11.95, 0.46, 0.26, 0.044, -0.2),
            (6.2, -11.75, 0.33, 0.18, 0.035, 0.3),
            (10.5, -9.5, 0.68, 0.46, 0.073, -0.25),
            (10, -8, 0.4, 0.32, 0.036, -0.7),
            (1.1, -4, 0.63, 0.35, 0.08, 0.15),
            (2.4, -3.5, 0.37, 0.28, 0.04, 0.2),
            (3.6, 5, 0.6, 0.31, 0.05, -0.6),
        ]
    ):
        plate(s, x, y, l, w, h, a, 80 + i)


def mountain_range(s):
    rng = np.random.default_rng(308)
    for y, k, step in [(150, 1.30, 5.6), (91, 1.0, 4.5)]:
        # Long connected ridgelines, split by saddles and one lower col behind the portal.
        centers = (
            [-118, -75, -39, -19, 3, 37, 65, 94]
            if k > 1
            else [-118, -77, -48, -22, -4, 19, 55, 86, 126]
        )
        heights = (
            [25, 28, 21, 17, 18, 23, 39, 41]
            if k > 1
            else [18, 24, 22, 11.5, 8, 13.5, 30, 25, 22]
        )
        widths = (
            [43, 30, 22, 16, 18, 23, 27, 26]
            if k > 1
            else [34, 35, 27, 19, 17, 21, 27, 24, 36]
        )
        xx = np.arange(-200, 205, step)
        profile = np.max(
            [
                h * np.maximum(0, 1 - abs(xx - c) / r)
                for c, h, r in zip(centers, heights, widths)
            ],
            axis=0,
        )
        z = (3 + profile + rng.uniform(-1.8, 1.8, len(xx))) * k
        ridge = np.column_stack([xx, y + rng.uniform(-4, 4, len(xx)), z])
        snow = ridge + np.column_stack(
            [
                rng.uniform(-1.8, 2.2, len(xx)),
                rng.uniform(-3.9, -1.6, len(xx)),
                -z * rng.uniform(0.08, 0.43, len(xx)),
            ]
        )
        folds = np.column_stack(
            [
                xx + rng.uniform(-3, 3, len(xx)),
                y - 9 + rng.uniform(-5, 3, len(xx)),
                z * rng.uniform(0.31, 0.53, len(xx)),
            ]
        )
        low = np.column_stack([xx - 2, y - 16 + rng.uniform(-4, 4, len(xx)), z * 0.1])
        foot = np.column_stack([xx, y - 18 + rng.uniform(-2, 2, len(xx)), z * 0 - 0.5])
        kind = "far" if k > 1 else "ridge"
        s.strip(ridge, snow, kind + "snow", (0, -1, 0.7))
        s.strip(snow, folds, kind, (0, -1, 0.5))
        s.strip(folds, low, kind, (0, -1, 0.5))
        s.strip(low, foot, kind, (0, -1, 0.5))
        for i in range(2, len(xx) - 2):
            if rng.uniform() < 0.45:
                ledge = snow[i] * (0.85) + folds[i] * 0.15
                a = ledge.copy()
                a[1] -= 0.025
                b = a + (snow[i + 1] - snow[i]) * rng.uniform(0.17, 0.51)
                b[1] -= 0.04
                c = folds[i] + (low[i] - folds[i]) * rng.uniform(0, 0.48)
                c[1] -= 0.08
                c[0] += rng.uniform(-1.7, 0.3)
                s.tri(a, b, c, kind + "snow", (0, -1, 1))
