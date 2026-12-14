"""Original geometry and pencil rendering for 借来的手. Positive y points down."""

import json, math
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

from math import sin, cos, pi

D = Path(__file__).resolve().parent
V = lambda *a: np.array(a, float)


def unit(v):
    return v / max(np.linalg.norm(v), 1.0e-7)


def smooth(points, closed=False, resolution=6):
    p = np.array(points, float)
    if len(p) < 3:
        return p
    q = (
        np.vstack((p[-1] if closed else p[0], p, p[0], p[1]))
        if closed
        else np.vstack((p[0], p, p[-1]))
    )
    a, b, c, d = q[:-3], q[1:-2], q[2:-1], q[3:]
    t = np.linspace(0, 1, resolution, endpoint=False)[None, :, None]
    s = b[:, None, :] + 0.5 * t * (
        (c - a)[:, None, :]
        + t
        * (
            (2 * a - 5 * b + 4 * c - d)[:, None, :]
            + t * (3 * b - a - 3 * c + d)[:, None, :]
        )
    )
    return np.vstack((s.reshape(-1, p.shape[1]), p[0] if closed else p[-1]))


def ik(root, target, pole, L):
    r, t, p = map(lambda a: np.array(a, float), (root, target, pole))
    u = unit(t - r)
    dist = np.linalg.norm(t - r)
    a, b = L
    if dist > a + b + 0.01:
        raise ValueError(("unreachable", dist, a + b, r, t))
    s = (a * a - b * b + dist * dist) / (2 * dist)
    h = math.sqrt(max(0, a * a - s * s))
    return np.array([r, r + u * s + unit(p - r - u * np.dot(p - r, u)) * h, t])


class View:
    def __init__(self, yaw=0, pitch=6, zoom=1, ox=0, oy=0):
        a, b = np.radians([yaw, pitch])
        self.c, self.s = cos(a), sin(a)
        self.cb, self.sb = cos(b), sin(b)
        self.zoom, self.ox, self.oy = zoom, ox, oy

    def __call__(self, p):
        p = np.array(p, float)
        x = p[..., 0] - 600
        y = p[..., 1] - 450
        z = p[..., 2]
        u = x * self.c + z * self.s
        depth = -x * self.s + z * self.c
        return np.stack(
            (
                600 + self.ox + self.zoom * u,
                450 + self.oy + self.zoom * (y * self.cb + depth * self.sb),
            ),
            axis=-1,
        )


def ribbon(points, widths):
    p = smooth(points, resolution=10)
    n = np.gradient(p, axis=0)
    n = n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12)
    n = n[:, ::-1] * [-1, 1]
    w = np.interp(
        np.linspace(0, len(widths) - 1, len(p)), np.arange(len(widths)), widths
    )
    return np.vstack((p + n * w[:, None], (p - n * w[:, None])[::-1]))


class Drawing:
    def __init__(self, view, size, scale=1, seed=43, formal=False, variant=""):
        self.view, self.scale, self.formal, self.variant = view, scale, formal, variant
        self.rng = np.random.default_rng(seed)
        self.w, self.h = size
        self.img = np.full((self.h, self.w), 232, np.uint8)

    def pts(self, p):
        return np.round(np.array(p) * self.scale * 16).astype(np.int32)

    def stroke(self, p, col, width=1, curve=True, closed=False):
        q = smooth(p, closed) if curve else np.asarray(p)
        if len(q) < 2:
            return
        cv2.polylines(
            self.img,
            [self.pts(q)],
            closed,
            int(np.clip(col, 0, 255)),
            max(1, round(width * self.scale)),
            cv2.LINE_AA,
            4,
        )

    def shape(
        self, p, c, line=None, width=1, curve=True, mat="plain", angle=-48, depth=16
    ):
        q = smooth(p, True) if curve else np.array(p, float)
        cv2.fillPoly(self.img, [self.pts(q)], int(c), cv2.LINE_AA, 4)
        if self.formal:
            self.deposit(q, c, mat, angle, depth)
        if line is not None:
            self.stroke(q, line, width, False, True)

    def deposit(self, q, c, mat, angle, depth):
        pass

    def plane(self, p, z):
        return self.view([(x, y, z) for x, y in p])

    def poly(self, p, z, *args, **kw):
        self.shape(self.plane(p, z), *args, **kw)

    def ln(self, p, z, c, w=1, curve=True):
        self.stroke(self.plane(p, z), c, w, curve)

    def tube(self, pts, width, c, line=None, mat="bone", angle=-48, depth=18):
        q = ribbon(self.view(pts), width)
        self.shape(q, c, line, 0.8, False, mat, angle, depth)

    def save(self, path):
        Image.fromarray(self.img).save(path)


# The floor projection and the broad shadow share a single source position.
LIGHT = V(280, -200, 580)


def floorhit(p):
    p = np.array(p)
    return LIGHT + (p - LIGHT) * ((847 - LIGHT[1]) / (p[1] - LIGHT[1]))


def plate(g, x, y, z, w, h, d, col):
    p = [(x, y, z), (x + w, y, z), (x + w, y, z + d), (x, y, z + d)]
    g.shape(g.view(p), col, 110, 0.9, False, "wood")
    for i, offset in [(1, 32), (2, 54)]:
        a, b = map(np.array, (p[i], p[(i + 1) % 4]))
        g.shape(
            g.view([a, b, b + [0, h, 0], a + [0, h, 0]]),
            col - offset,
            99,
            1,
            False,
            "wood",
        )


def skull(g):
    # Baleen skull in lateral 3/4: slender tapered rostrum, broad occiput,
    # orbital process, separated left and right dentary arcs.
    z = -40
    rear = [
        (32, 288),
        (76, 276),
        (180, 236),
        (287, 193),
        (345, 165),
        (379, 151),
        (430, 159),
        (456, 185),
        (459, 211),
        (440, 227),
        (408, 234),
        (374, 222),
        (342, 223),
        (305, 231),
        (190, 252),
        (86, 285),
    ]
    g.poly(rear, z - 47, 185, 115, 0.9, mat="bone", angle=-24, depth=35)
    g.poly(
        [
            (36, 303),
            (112, 303),
            (197, 285),
            (295, 252),
            (384, 215),
            (417, 222),
            (433, 247),
            (417, 251),
            (396, 247),
            (351, 254),
            (252, 281),
            (138, 308),
            (61, 313),
        ],
        z - 61,
        165,
        115,
        0.8,
        mat="bone",
    )
    g.poly(
        [
            (21, 292),
            (50, 274),
            (146, 233),
            (251, 181),
            (300, 153),
            (335, 135),
            (356, 118),
            (377, 119),
            (403, 110),
            (434, 118),
            (460, 145),
            (469, 171),
            (461, 198),
            (444, 211),
            (424, 205),
            (410, 193),
            (392, 195),
            (375, 216),
            (359, 217),
            (352, 201),
            (334, 199),
            (294, 208),
            (198, 239),
            (101, 271),
        ],
        z + 40,
        211,
        111,
        1.2,
        mat="bone",
        angle=-27,
        depth=33,
    )
    g.poly(
        [
            (300, 184),
            (326, 151),
            (355, 133),
            (383, 125),
            (387, 141),
            (368, 167),
            (355, 189),
            (348, 206),
            (329, 198),
        ],
        z + 43,
        185,
        None,
        mat="bone",
        angle=-65,
    )
    g.poly(
        [
            (372, 182),
            (384, 158),
            (397, 152),
            (405, 161),
            (403, 176),
            (389, 188),
            (378, 200),
            (369, 205),
        ],
        z + 48,
        115,
        None,
        mat="bone",
        depth=23,
    )
    g.poly(
        [
            (32, 300),
            (52, 301),
            (116, 304),
            (201, 293),
            (281, 272),
            (352, 246),
            (376, 229),
            (395, 209),
            (408, 212),
            (409, 229),
            (427, 239),
            (431, 253),
            (411, 263),
            (389, 258),
            (365, 256),
            (309, 271),
            (221, 297),
            (121, 318),
            (68, 319),
            (38, 313),
        ],
        z + 66,
        201,
        114,
        1.2,
        mat="bone",
        angle=-20,
        depth=34,
    )


def spine(t):
    return V(442 + 845 * t, 145 - 83 * math.sin(t * 2.7) + 16 * t, -92 - 80 * t)


def pose(g, who):
    A = who == "giver"
    if A:
        hip = V(511, 510, 25)
        root = V(552, 417, 32)
        feet = [(481, 671, -6), (549, 671, 38)]
        hips = [hip + [-10, 4, -16], hip + [10, 5, 10]]
        legs = [ik(r, t, V(t[0] + 55, 590, t[2]), (85, 85)) for r, t in zip(hips, feet)]
        starts = [root + [19, 0, -29], root + [-10, 6, 11]]
        ends = [(661, 468, -4), (600, 448, 54)]
        arms = [
            ik(r, t, V(r[0] - 2, 502, r[2]), (65, 61)) for r, t in zip(starts, ends)
        ]
    else:
        hip = V(756, 675, 37)
        root = V(742, 557, 36)
        feet = [(791, 835, 14), (717, 835, 58)]
        hips = [hip + [1, 11, -17], hip + [-10, 5, 15]]
        legs = [ik(r, t, V(t[0] - 46, 753, t[2]), (84, 84)) for r, t in zip(hips, feet)]
        starts = [root + [-18, -5, -26], root + [7, 6, 17]]
        ends = [(631, 515, -5), (691, 498, 57)]
        arms = [
            ik(r, t, V(r[0] + 5, 613, r[2]), (60, 58)) for r, t in zip(starts, ends)
        ]
    return hip, root, legs, arms
