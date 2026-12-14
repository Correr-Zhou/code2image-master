"""Rock ledges, tower masonry, cast-iron gallery and lantern room."""

import numpy as np
from geometry import poly, line
from sea import ribbon


def headland(im, cam, base, W, rng):
    crown = np.array(
        [
            [-9, 0.1, 27],
            [-7, 0.7, 27],
            [-5, 1.15, 26],
            [-3, 1.25, 25.7],
            [-2, 1.48, 25.3],
            [0, 1.48, 25],
            [1.18, 1.79, 25.1],
            [2.0, 2.19, 25.3],
            [3.45, 2.31, 25.9],
            [4.2, 2.25, 26],
            [5.25, 2.64, 26.2],
            [6.63, 2.68, 27],
            [7.1, 3, 28],
            [10.85, 3, 28],
            [11.3, 2.8, 27],
            [12.6, 2.75, 26.8],
            [14.4, 2.3, 27],
            [14.95, 1.83, 26.9],
            [16.4, 1.7, 27],
            [18.0, 1.8, 27.8],
            [20.7, 1.01, 27],
            [25, 0.6, 26],
            [31, 0.31, 27],
            [38, -0.1, 27],
        ]
    )
    face = crown.copy()
    face[:, 1] -= 2.2
    face[:, 2] -= 1.15
    q = cam.project(crown)
    p = cam.project(face)
    poly(im, np.r_[q, p[::-1]], 8, W)
    for i in range(len(q) - 1):
        a, b = crown[i : i + 2]
        v = 44 + min(max((a[1] + 0.6) / 3.8, 0), 1) * 56 + rng.uniform(-24, 37)
        dims = 12
        t = np.linspace(0, 1, dims)
        p1 = a + (b - a) * t[:, None]
        z = np.sin(np.pi * t)
        p2 = p1.copy()
        p2[:, 1] -= 0.19 + 0.65 * z * rng.uniform(0.25, 1.4)
        p2[:, 2] -= 0.45 + 0.39 * z
        poly(im, np.r_[cam.project(p1), cam.project(p2)[::-1]], v, W)
        for k in range(10):
            st = rng.random()
            en = min(1, st + rng.uniform(0.04, 0.58))
            off = rng.uniform(0.17, 0.96)
            q0 = (a + st * (b - a)) + [0, -off, -off * 0.46]
            q1 = (a + en * (b - a)) + [0, -off * 0.87, -off * 0.54]
            line(im, cam.project([q0, q1]), rng.integers(24, 113), W)
    # The tower's cut-stone plinth shares the level crown beneath it.
    x, y = base
    poly(
        im,
        [
            base + [-0.026, -0.001],
            base + [0.024, -0.001],
            base + [0.028, 0.003],
            base + [-0.027, 0.003],
        ],
        64,
        W,
    )
    line(im, [base + [-0.026, -0.001], base + [0.022, -0.001]], 169, W)


def lighthouse(im, lamp, base, W, rng):
    cx, cy = lamp
    h = base[1] - cy

    def to(points):
        return np.asarray(points) * [h * 1.14, h] + [cx, cy]

    def fill(pts, val):
        poly(im, to(pts), val, W)

    def stroke(pts, val, width=1):
        line(im, to(pts), val, W, width)

    def radius(t):
        return 0.053 + 0.041 * (t**1.5)

    # Visible cylinder built as adjacent meridian planes, so the stripe retains volume.
    levels = np.unique(np.r_[np.linspace(0.12, 0.972, 54), 0.444, 0.552])
    ang = np.linspace(-np.pi / 2, np.pi / 2, 45)
    for j in range(len(levels) - 1):
        v0, v1 = levels[j : j + 2]
        for k in range(len(ang) - 1):
            t0, t1 = ang[k : k + 2]
            tm = (t0 + t1) / 2
            xy = [
                (np.sin(t0) * radius(v0), v0),
                (np.sin(t1) * radius(v0), v0),
                (np.sin(t1) * radius(v1), v1),
                (np.sin(t0) * radius(v1), v1),
            ]
            response = max(0, -0.86 * np.sin(tm) + 0.28 * np.cos(tm))
            stripe = 0.444 <= v0 < 0.552
            val = 28 + 83 * response if stripe else 53 + 176 * response
            fill(xy, val)
    # Tapering breaks of stone courses attach to the cylindrical facade.
    for j, y in enumerate(np.arange(0.195, 0.969, 0.042)):
        for k in range(2):
            a = rng.uniform(-0.90, -0.18)
            b = min(0.92, a + rng.uniform(0.22, 1.05))
            r = radius(y)
            if 0.424 < y < 0.58:
                continue
            stroke(
                [(a * r, y), (b * r, y + 0.002 * np.cos(y * 8))], rng.integers(56, 151)
            )
    for j, y in enumerate([0.345, 0.673, 0.841]):
        x = -0.017 + 0.008 * j
        fill(
            [
                (x - 0.006, y),
                (x + 0.005, y - 0.002),
                (x + 0.005, y + 0.028),
                (x - 0.006, y + 0.027),
            ],
            15,
        )
        stroke([(x - 0.008, y + 0.030), (x + 0.009, y + 0.030)], 184)
    fill(
        [
            (-0.103, 0.970),
            (0.101, 0.970),
            (0.110, 0.989),
            (0.110, 1.005),
            (-0.111, 1.005),
        ],
        66,
    )
    stroke([(-0.106, 0.972), (0.09, 0.972)], 184)
    # Gallery brackets flare from the neck under the iron balcony.
    fill(
        [
            (-0.055, 0.143),
            (-0.061, 0.111),
            (-0.091, 0.089),
            (-0.091, 0.080),
            (0.09, 0.08),
            (0.090, 0.092),
            (0.061, 0.110),
            (0.053, 0.143),
        ],
        69,
    )
    stroke([(-0.092, 0.081), (0.09, 0.081)], 213)
    for x in np.linspace(-0.087, 0.087, 9):
        stroke([(x, 0.080), (x, 0.041)], 130 if x < 0 else 87)
    stroke([(-0.092, 0.039), (0.092, 0.039)], 159)
    # Glazed lantern, concentric Fresnel lens ribs and dark muntins.
    fill([(-0.055, -0.047), (0.054, -0.047), (0.054, 0.055), (-0.055, 0.055)], 248)
    for y in [-0.03, -0.017, 0.014, 0.028, 0.044]:
        stroke([(-0.052, y), (0.05, y)], 191)
    for x in [-0.05, -0.022, 0.025, 0.052]:
        stroke([(x, -0.048), (x, 0.052)], 43)
    fill(
        [
            (-0.009, -0.017),
            (0.010, -0.017),
            (0.014, 0.008),
            (0.007, 0.025),
            (-0.012, 0.020),
        ],
        255,
    )
    fill(
        [
            (-0.068, -0.046),
            (-0.060, -0.065),
            (-0.026, -0.085),
            (-0.006, -0.096),
            (0.004, -0.099),
            (0.039, -0.080),
            (0.070, -0.055),
            (0.072, -0.045),
        ],
        23,
    )
    stroke([(-0.068, -0.05), (-0.060, -0.064), (-0.020, -0.087), (-0.004, -0.094)], 163)
    stroke([(-0.005, -0.094), (-0.004, -0.133)], 137)
    fill([(-0.007, -0.128), (-0.003, -0.143), (0.001, -0.13), (-0.002, -0.121)], 156)
