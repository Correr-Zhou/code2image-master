"""Terminal wall, grandstand bay numbers and railings, constructed on the bowl."""

import math
import numpy as np
from geometry import TAU, ringpoint, unit
from cycles import height


def at(a, r, z):
    return np.array([r * math.sin(a), r * math.cos(a), z])


def rod(m, p1, p2, rad, col):
    axis = unit(p2 - p1)
    vx = unit(np.cross(axis, [0, 0, 1] if abs(axis[2]) < 0.97 else [1, 0, 0]))
    vy = np.cross(axis, vx)
    q = np.linspace(0, TAU, 9)
    n = np.outer(np.cos(q), vx) + np.outer(np.sin(q), vy)
    m.grid([p1 + rad * n, p2 + rad * n], col * (0.59 + 0.41 * np.maximum(0, n @ m.light)))


# Angular signwriter's numerals on the wood kickboard of each banked sector.
FIG = {
    "0": [
        [
            (-0.3, 0),
            (-0.45, 0.14),
            (-0.45, 0.86),
            (-0.32, 1),
            (0.32, 1),
            (0.45, 0.86),
            (0.45, 0.14),
            (0.32, 0),
            (-0.3, 0),
        ]
    ],
    "1": [[(-0.35, 0.78), (0.04, 1), (0.04, 0)], [(-0.35, 0), (0.43, 0)]],
    "2": [
        [
            (-0.43, 0.80),
            (-0.28, 1),
            (0.26, 1),
            (0.42, 0.84),
            (0.42, 0.65),
            (-0.43, 0.12),
            (-0.43, 0),
            (0.44, 0),
        ]
    ],
    "3": [
        [
            (-0.40, 0.91),
            (-0.24, 1),
            (0.27, 1),
            (0.42, 0.84),
            (0.42, 0.67),
            (0.18, 0.51),
            (-0.13, 0.51),
        ],
        [(0.16, 0.51), (0.43, 0.38), (0.43, 0.16), (0.26, 0), (-0.25, 0), (-0.43, 0.12)],
    ],
    "4": [[(-0.34, 0.32), (0.2, 1), (0.2, 0)], [(-0.34, 0.32), (0.44, 0.32)]],
    "5": [
        [(-0.40, 1), (0.40, 1)],
        [
            (-0.4, 1),
            (-0.4, 0.52),
            (0.23, 0.52),
            (0.42, 0.37),
            (0.42, 0.16),
            (0.23, 0),
            (-0.28, 0),
            (-0.42, 0.13),
        ],
    ],
}


def fixtures(m):
    wr = 23.4
    c = height(wr)
    for a in np.arange(-1.58, 1.25, 0.39):
        # Terrace stair aisles rise between seat blocks; twin returns and sparse uprights.
        for step in range(10):
            r = wr + 1.72 + step * 0.82
            z = c + 0.76 + step * 0.59 + 0.55
            aa = np.linspace(a - 0.022, a + 0.022, 5)
            pts = np.stack([ringpoint(aa, r, z + 0.003), ringpoint(aa, r + 0.065, z + 0.005)])
            m.grid(pts, 125)
        for off in [-0.021, 0.021]:
            p = [at(a + off, wr + 2.02 + j * 0.82, c + 2.08 + j * 0.59) for j in range(10)]
            rod(m, p[0], p[-1], 0.022, 145)
            for j in [0, 3, 6, 9]:
                rod(m, p[j], p[j] - [0, 0, 0.77], 0.0175, 107)
    for i, a in enumerate(np.arange(-2.07, 1.30, 0.39)):
        number = "0" + str(i % 5 + 1)
        for j, char in enumerate(number):
            for line in FIG[char]:
                points = [
                    at(a + (j * 0.22 + x * 0.185) / wr, wr + 0.029, c + 0.182 + y * 0.285)
                    for x, y in line
                ]
                for v, w in zip(points, points[1:]):
                    rod(m, v, w, 0.0135, 55)
        # Flush caps and panel joints, on either side of the stencilled number.
        for off in [-0.16, 0.14]:
            for z in [c + 0.16, c + 0.58]:
                rod(m, at(a + off, wr + 0.036, z), at(a + off + 0.0011, wr + 0.036, z), 0.010, 74)
