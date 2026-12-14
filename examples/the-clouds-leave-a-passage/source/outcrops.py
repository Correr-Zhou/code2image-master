"""Intermediate rock structure. Each tuple lays out a ledge and the fall beneath it."""

import math, random
import numpy as np
from PIL import Image, ImageFilter
from ink import Brush, smooth

# Left edge, cap width, depth below the crest, fall, lateral direction.
# Broad shelves, split pillars and crumbling ledges keep different intervals.
GROUPS = {
    "left spur": [
        (-41, 133, -4, 148, 20),
        (47, 68, 3, 81, -15),
        (62, 112, 47, 99, 22),
        (143, 85, 3, 112, -18),
        (209, 81, 12, 65, -24),
        (275, 61, 2, 83, -8),
        (313, 73, 28, 83, -27),
        (372, 49, -1, 67, -18),
        (419, 46, 4, 31, -12),
    ],
    "near teeth": [
        (-69, 154, 7, 140, -39),
        (22, 109, -4, 139, -38),
        (111, 93, 17, 137, -56),
        (4, 134, 126, 120, -59),
        (149, 79, -4, 106, -40),
        (206, 80, 2, 78, -31),
        (278, 76, 7, 81, -42),
        (326, 58, 3, 53, -27),
        (123, 106, 117, 83, -44),
    ],
    "trail bluff": [
        (484, 66, 7, 54, -5),
        (556, 53, 0, 88, 11),
        (648, 69, 5, 67, 12),
        (726, 73, 7, 82, 6),
        (793, 66, 4, 82, 19),
        (949, 81, 3, 77, 4),
        (1119, 120, 22, 126, -20),
        (1183, 80, -4, 111, -36),
    ],
    "returning ledge": [
        (510, 67, 1, 124, 15),
        (582, 85, 3, 121, -6),
        (678, 69, 11, 98, 5),
        (791, 104, 9, 95, 19),
        (875, 113, 42, 115, -13),
        (1021, 64, 9, 67, 12),
        (1088, 126, 4, 118, 2),
        (1179, 100, 49, 129, -21),
    ],
    "high range": [
        (514, 79, 0, 81, -19),
        (617, 94, 5, 122, -26),
        (720, 70, 2, 101, -18),
        (832, 82, 10, 84, -16),
    ],
    "upper pass": [
        (737, 66, 1, 55, -8),
        (840, 61, 1, 75, -17),
        (938, 95, 0, 108, -12),
        (1040, 94, -1, 121, 11),
        (1130, 72, 3, 80, -18),
    ],
}


def broken_edge(p, rng, amplitude):
    q = []
    for a, z in zip(p, p[1:]):
        a = np.array(a)
        z = np.array(z)
        v = z - a
        ln = np.linalg.norm(v)
        n = max(1, int(ln / 2.8))
        for j in range(n):
            f = j / n
            k = rng.uniform(-1, 1) * math.sin(math.pi * f) ** 0.45 * amplitude
            q.append(a + v * f + np.array([-v[1], v[0]]) * k / max(0.001, ln))
    return np.array(q + [p[-1]])


def sculpt(name, size, s, tx, ty, seed):
    rng = random.Random(seed + 261)
    near = name in ("left spur", "near teeth", "trail bluff", "returning ledge")
    # These fields hold adjacent oxide grey and reserved surfaces; a brush
    # can deposit a broken seam without trapping a linear outline round a block.
    dark = Brush(size, s)
    light = Brush(size, s)
    drag = Brush(size, s)
    scrape = Brush(size, s)
    groups = GROUPS.get(name, [])
    for gi, (x, width, drop, fall, bend) in enumerate(groups):
        yr = np.interp(x + width * 0.4, tx, ty) + drop

        def pt(u, v):
            return np.array([x + u * width + v * bend, yr + fall * v])

        def draw_patch(brush, uv, strength, ragged=1.3):
            points = [pt(*a) for a in uv]
            brush.polygon(broken_edge(points + [points[0]], rng, ragged), strength)

        # A ledge's outer edge changes direction and elevation, opening onto a
        # dark, near-vertical counterface and an unequal pale weathered face.
        z0 = rng.uniform(-0.16, 0.02)
        z1 = z0 + rng.uniform(0.07, 0.19)
        pivot = rng.uniform(0.32, 0.67)
        endh = rng.uniform(0.49, 1.02)
        rim = [
            (-0.06, 0.12),
            (0.08, 0.022),
            (0.23, 0.032),
            (pivot - 0.045, z0),
            (pivot, z1),
            (0.77, z1 + rng.uniform(-0.07, 0.07)),
            (0.89, z1 - 0.055),
            (1.06, z1 + 0.02),
        ]
        scarp = [
            (1.035, 0.22),
            (0.87, 0.31),
            (0.86, 0.48),
            (0.68, 0.56),
            (0.62, 0.68),
            (0.43, 0.82),
            (0.29, endh),
            (0.30, 0.66),
            (0.19, 0.49),
            (0.20, 0.34),
            (0.06, 0.28),
        ]
        draw_patch(dark, rim + scarp, rng.randrange(47, 104))
        face = [
            (-0.15, 0.11),
            (0.04, -0.13),
            (0.15, -0.24),
            (0.37, -0.22),
            (0.47, -0.31),
            (0.61, -0.19),
            (0.69, -0.245),
            (0.9, -0.11),
            (1.04, z1),
        ] + rim[::-1]
        draw_patch(light, face, rng.randrange(59, 151))
        # Counterface is partially eaten away by a light, stepped cleavage.
        cheek = [
            (0.57, z1 + 0.011),
            (0.74, z1 + 0.024),
            (0.77, 0.24),
            (0.67, 0.34),
            (0.69, 0.43),
            (0.55, 0.52),
            (0.48, 0.63),
            (0.49, 0.47),
            (0.53, 0.36),
        ]
        draw_patch(light, cheek, rng.randrange(22, 87), 0.7)
        rng.random()  # Keep the brush sequence independent of the discarded peel mark.
        # Pressure concentrates under just part of the cap. Leave frequent lost edges.
        ids = rng.choice([(0, 5), (2, 8), (3, 7), (0, 4)])
        lip = [pt(*a) for a in rim[ids[0] : ids[1]]]
        widths = np.sin(np.linspace(0.05, 3.08, len(lip))) * rng.uniform(0.82, 2.3)
        drag.stroke(lip, widths, rng.randrange(98, 188))
        # A few long riven edges descend from the actual corners. Satellites
        # branch at the step or die in the middle of the pale face.
        corner = pt(pivot, z1)
        fissure = np.array(
            [
                corner,
                pt(pivot + 0.013, z1 + 0.096),
                pt(pivot - 0.061, 0.31),
                pt(pivot - 0.047, 0.39),
                pt(pivot - 0.14, 0.47),
                pt(pivot - 0.151, 0.56),
                pt(pivot - 0.24, endh * 0.91),
            ]
        )
        drag.stroke(
            fissure, [1.0, 1.08, 2.3, 1.6, 1.34, 0.76, 0.09], rng.randrange(77, 169)
        )
        for j in range(rng.choice([2, 3, 5, 7]) if near else 3):
            dx = rng.uniform(-0.19, 0.2) * width
            yy = rng.uniform(0, 0.18) * fall
            p = fissure.copy()
            p[:, 0] += dx + np.array([rng.uniform(-3.2, 3.2) for _ in p])
            p[:, 1] += yy
            st = rng.uniform(0.75, 3.9)
            count = rng.choice([4, 5, 7])
            drag.stroke(
                p[:count],
                np.interp(
                    np.linspace(0, 1, count),
                    [0, 0.24, 0.47, 1],
                    [0.06, st * 0.6, st, 0.10],
                ),
                rng.randint(42, 141),
            )
            if j < 2:
                q = p[1:5] + [rng.uniform(0.9, 2.7), 0]
                scrape.stroke(q, [0.2, 1.5, 0.75, 0.10], rng.randint(90, 200))
        # Scattered horizontal broken ledges, not uniform hatching.
        if near and gi % 3 != 0:
            for j in range(rng.randrange(3, 10)):
                u = rng.uniform(0.04, 0.58)
                v = rng.uniform(0.18, 0.48)
                p = pt(u, v)
                l = rng.uniform(3, 15)
                drag.stroke(
                    [p, p + [l * 0.36, -1.2], p + [l * 0.56, -0.48], p + [l, -2.1]],
                    [0.23, 1.07, 0.82, 0.10],
                    rng.randint(27, 97),
                )
    return dark.field(), light.field(), drag.field(), scrape.field()


def broken_washes(size, s, r, xx, yy, tx, ty, grain, large, mid, fine):
    seed = r["seed"]
    name = r["name"]
    near = r["depth"] < 170
    left = name in ("left spur", "near teeth")

    # A two-dimensional field of broken wet washes underlies the authored crags.
    # Unlike a one-dimensional ridge section, a pool can end or turn within a face.
    def stone_noise(X, Y, d, seed):
        rng = np.random.default_rng(seed)
        grid = rng.uniform(-1, 1, (90, 120)).astype("float32")
        px = X / d + 19
        py = Y / d + 16
        ix = np.floor(px).astype("int32") % 118
        iy = np.floor(py).astype("int32") % 88
        fx = px - np.floor(px)
        fy = py - np.floor(py)
        a = grid[iy, ix]
        b = grid[iy, ix + 1]
        c = grid[iy + 1, ix]
        e = grid[iy + 1, ix + 1]
        return np.where(
            fx + fy <= 1,
            a + (b - a) * fx + (c - a) * fy,
            e + (b - e) * (1 - fy) + (c - e) * (1 - fx),
        )

    X = xx + 0.24 * yy * (1 if left else -0.67) + 10 * large + 2.3 * mid + 0.65 * fine
    Y = yy * 0.74 + 0.09 * xx + 10 * mid + 2 * fine
    major = stone_noise(X, Y, 94, seed + 192)
    med = stone_noise(X + 0.19 * yy, Y * 1.41, 36, seed + 43)
    k = stone_noise(X - 0.08 * yy, Y * 1.13, 13, seed + 52)
    relief = 0.53 * major + 0.32 * med + 0.15 * k
    rip = np.clip(0.81 - abs(major + 0.48 * med + 0.18 * k) * 1.82, 0, 1)
    pool = smooth((relief + 0.26) * 2.85)
    stratum = (
        0.28 + 0.46 * pool + 0.22 * rip + 0.15 * large + 0.074 * mid + 0.026 * fine
    )
    d, l, v, q = sculpt(name, size, s, tx, ty, seed)

    # Soak the cap gently into the receiving face. Keep one section of the lip
    # sharply carbon-dark while the rest of the same plane runs into damp ink.
    def blur(f, radius):
        im = Image.fromarray(np.uint8(np.clip(f, 0, 1) * 255)).filter(
            ImageFilter.GaussianBlur(radius * s)
        )
        return np.asarray(im) / np.float32(255)

    damp = smooth(0.46 + 0.52 * mid + 0.31 * large)
    dv = d * (0.48 + 0.25 * damp) + blur(d, 3.7) * (0.52 - 0.25 * damp)
    lv = l * 0.55 + blur(l, 2.9) * 0.45
    grain_drag = smooth(0.76 + 0.20 * fine + 0.21 * mid + 0.36 * grain)
    etched = v * (0.31 + 0.69 * grain_drag)
    stratum += dv * 1.02 - lv * 0.58 + etched * 0.59 - q * 0.26
    return np.clip(stratum, 0.045, 1.34)
