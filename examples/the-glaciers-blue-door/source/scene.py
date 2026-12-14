"""Faceted glacial terminus. Coordinates are metres, x east, y up-valley, z vertical."""

from dataclasses import dataclass
import math
import numpy as np


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


@dataclass
class Face:
    vertices: np.ndarray
    kind: str
    variation: float
    normal: np.ndarray


class Landscape:
    def __init__(self, seed=321):
        self.faces = []
        self.rng = np.random.default_rng(seed)

    def tri(self, a, b, c, kind, facing=(0, 0, 1), var=None):
        vertices = np.array([a, b, c], dtype=float)
        normal = unit(np.cross(vertices[1] - vertices[0], vertices[2] - vertices[0]))
        if np.dot(normal, facing) < 0:
            normal = -normal
        self.faces.append(
            Face(
                vertices, kind, self.rng.uniform(-1, 1) if var is None else var, normal
            )
        )

    def strip(self, a, b, kind, facing, phase=0):
        for i in range(len(a) - 1):
            if (i + phase) % 3 == 0:
                self.tri(a[i], a[i + 1], b[i], kind, facing)
                self.tri(a[i + 1], b[i + 1], b[i], kind, facing)
            else:
                self.tri(a[i], a[i + 1], b[i + 1], kind, facing)
                self.tri(a[i], b[i + 1], b[i], kind, facing)


# Art-directed cross sections. The long slant either side of a short notch forms a torn crown.
XS = [
    -51,
    -35,
    -27,
    -21,
    -16,
    -12,
    -9.4,
    -6.1,
    -3.9,
    -2.8,
    -1.4,
    1.2,
    4.4,
    6.1,
    8.8,
    10.5,
    12.4,
    15.3,
    20,
    27,
    34,
    47,
]
CROWN = [
    12,
    17,
    14.8,
    18,
    16.8,
    19.7,
    17.5,
    16.9,
    14.2,
    15.1,
    14.6,
    16.9,
    14.8,
    14.4,
    13.7,
    11.8,
    13,
    12.1,
    10.7,
    9,
    10.5,
    6,
]
MOUTH = [
    -1,
    -1,
    -1,
    -1,
    -1,
    -1,
    -1,
    -1,
    -1,
    2.7,
    6.4,
    8.3,
    9.45,
    8.9,
    6.6,
    5.5,
    1.3,
    -1,
    -1,
    -1,
    -1,
    -1,
]
NOSE = [
    -1,
    -3,
    -2.8,
    -5.4,
    -3.7,
    -6.2,
    -4.7,
    -6,
    -4.4,
    -4.2,
    -3.9,
    -3.2,
    -2.6,
    -1.5,
    -0.7,
    -0.4,
    -0.8,
    0.5,
    2.9,
    3,
    7,
    10,
]


def glacier(s):
    """Carve the front wall as adjacent masses parted by tapering crevasses."""
    xs = np.array(XS, dtype=float)
    crest = np.array(CROWN, dtype=float)
    base = np.array(MOUTH, dtype=float)
    nose = np.array(NOSE, dtype=float)
    rng = np.random.default_rng(45)
    # The roof slopes towards the right pier; the left pier has been undercut.
    base[9:17] = [3.3, 6.5, 8.05, 9.35, 9.00, 7.45, 5.75, 1.35]
    crest += np.array(
        [
            0,
            0,
            1,
            -0.6,
            0.5,
            0.7,
            -0.7,
            0.8,
            -1.2,
            0.3,
            -0.8,
            0.15,
            -0.3,
            1.05,
            -0.6,
            0.2,
            1.1,
            -0.45,
            0.1,
            0.8,
            0,
            0,
        ]
    )
    sill = np.column_stack([xs, nose, base])
    edge = np.column_stack(
        [
            xs + 0.24 * np.sin(xs),
            nose - 0.31,
            base + np.maximum(0.32, (crest - base) * 0.085),
        ]
    )
    # Columns rake as a group, with a directional break above the passage.
    drift = 1.55 * np.sin(xs * 0.21 - 1.1) + 0.42 * np.cos(xs * 0.6)
    belt = np.column_stack(
        [
            xs + drift * 0.48 + rng.uniform(-0.55, 0.55, len(xs)),
            nose + rng.uniform(-0.65, 0.95, len(xs)),
            base + (crest - base) * rng.uniform(0.36, 0.65, len(xs)),
        ]
    )
    brow = np.column_stack(
        [
            xs + drift + rng.uniform(-0.56, 0.42, len(xs)),
            nose + rng.uniform(0.9, 3.9, len(xs)),
            crest,
        ]
    )
    crown = brow + np.column_stack(
        [
            rng.uniform(-0.7, 0.55, len(xs)),
            rng.uniform(0.65, 2.0, len(xs)),
            rng.uniform(0.4, 1.25, len(xs)),
        ]
    )
    shoulder = np.column_stack(
        [xs + drift * 0.4 + 1, nose + 6, crest + rng.uniform(-1.9, 1.05, len(xs))]
    )
    back = np.column_stack(
        [xs * 0.94 + 1, nose + 13, crest * 0.8 + rng.uniform(-1.25, 1.05, len(xs))]
    )
    crease = {
        3: (0.95, 3.8),
        5: (0.9, 2.5),
        7: (0.78, 3.7),
        10: (0.46, 2.95),
        12: (0.22, 1.45),
        14: (0.43, 2.75),
        16: (0.72, 3.65),
        19: (0.53, 2.85),
    }
    grids = [sill, edge, belt, brow, crown, shoulder, back]
    # Left and right lip of each vertical split, joining at its root.
    weights = [0, 0, 0.2, 0.92, 1, 1, 0.5]

    def lip(i, k, sign):
        p = grids[k][i].copy()
        if i in crease:
            width, depth = crease[i]
            p[0] += sign * width * 0.58 * weights[k]
            p[1] += (0.26 if sign == 1 else -0.32) * depth * weights[k]
            p[2] -= (0.8 if sign == 1 else 0.05) * weights[k]
        return p

    for i in range(len(xs) - 1):
        columns = [[lip(i, k, +1), lip(i + 1, k, -1)] for k in range(len(grids))]
        materials = ["toe", "face", "face", "lip", "crown", "crown"]
        for k, kind in enumerate(materials):
            s.strip(
                columns[k],
                columns[k + 1],
                kind,
                (0, -1, 0.1) if k <= 3 else (0, 0, 1),
                i + k,
            )
    for i, (width, depth) in crease.items():
        # The central floor is behind both knife edges and is occluded locally.
        for k in range(1, len(grids) - 1):
            floor = []
            for j in [k, k + 1]:
                p = grids[j][i].copy()
                if j < 4:
                    p[1] += depth * weights[j]
                else:
                    p[2] -= depth * weights[j]
                floor.append(p)
            for sign in [-1, 1]:
                s.strip(
                    [lip(i, k, sign), lip(i, k + 1, sign)],
                    floor,
                    "crevice",
                    (-sign, -0.45, 0.12),
                    i + k,
                )
    # Cut banks of tunnel, pinched independently in plan and in elevation.
    prev = sill
    for j, (dy, sc, dx, dz) in enumerate(
        [
            (1.1, 0.948, -0.1, -0.08),
            (2.6, 0.90, -0.4, -0.52),
            (4.6, 0.85, -0.85, -0.8),
            (7.25, 0.78, -0.2, -0.34),
            (11.8, 0.73, 0.25, -1.15),
        ]
    ):
        end = np.column_stack(
            [
                (xs - 4) * sc + 4 + dx,
                nose + dy,
                np.where(
                    base > 0, base * 0.96 + dz + 0.18 * np.sin(xs * 0.83 + j), -1.1
                ),
            ]
        )
        for i in range(len(xs) - 1):
            if max(base[i], base[i + 1]) < 0:
                continue
            s.strip(
                prev[i : i + 2],
                end[i : i + 2],
                "vault",
                (np.sign(4 - xs[i]), -0.05, -0.65),
                i + j,
            )
        prev = end
    s.strip(prev, back, "face", (0, 1, 0))


def channel(y):
    cy = [-52, -30, -22, -19, -16, -13, -10, -7, -4, 0, 4, 8, 16, 26, 40, 74, 140]
    left = [
        -10,
        -6,
        -5,
        -3.6,
        1.0,
        5.1,
        5.5,
        2.4,
        -0.1,
        -1.8,
        -1.5,
        -0.5,
        0.4,
        -4,
        -1,
        -3,
        -2,
    ]
    right = [
        13,
        9,
        7.4,
        8.0,
        10.7,
        13.2,
        14,
        13.3,
        12.1,
        11.9,
        10.9,
        9.7,
        7,
        4.1,
        8,
        8,
        9,
    ]
    cx = (np.array(left) + right) * 0.5
    w = (np.array(right) - left) * 0.5
    return np.interp(y, cy, cx), np.interp(y, cy, w)


def banks(s):
    rng = np.random.default_rng(24)
    for side in [-1, 1]:
        rows = []
        for y in [
            -54,
            -43,
            -34,
            -29,
            -25,
            -20,
            -16,
            -12,
            -9,
            -6,
            -2,
            2,
            7,
            13,
            18,
            24,
            31,
            38,
            47,
            60,
            75,
            98,
            140,
        ]:
            cx, w = channel(y)
            x = cx + side * (w + rng.uniform(-0.65, 0.65))
            row = [
                (x, y, -0.035),
                (x + side * 0.5, y + 0.04, 0.13),
                (x + side * 2.7, y + rng.uniform(-0.5, 0.5), rng.uniform(0.3, 0.65)),
                (x + side * 8, y + rng.uniform(-1, 1), rng.uniform(0.6, 1.15)),
                (x + side * 45, y, rng.uniform(1.4, 3.7)),
                (x + side * 130, y, 2),
            ]
            rows.append(row)
        # In a depositional bend the wet-silt shelf pinches out, reappearing
        # as a low scalloped shoal. Use the same edge to seat the shore gravel.
        fine = []
        edge_rng = np.random.default_rng(448 if side < 0 else 849)
        for a, b in zip(rows, rows[1:]):
            a = np.asarray(a)
            b = np.asarray(b)
            divisions = 5 if -29 < a[0, 1] < 13 else 1
            for step in range(divisions):
                t = step / divisions
                row = a * (1 - t) + b * t
                y = row[0, 1]
                scallop = (
                    (0.17 * np.sin(2.6 * y + side) + 0.10 * np.sin(4.9 * y))
                    if divisions > 1
                    else 0.0
                )
                row[0, 0] += scallop
                row[0, 2] = -0.19
                tongue = (np.sin(y * 1.59 + side) + 0.55 * np.sin(y * 2.55)) * 0.5
                row[1, 0] = row[0, 0] + side * (0.25 + 0.82 * (tongue + 0.8))
                row[1, 2] = 0.045 + 0.14 * tongue
                row[2, 0] += side * edge_rng.uniform(-0.12, 0.12)
                fine.append(row)
        fine.append(np.asarray(rows[-1]))
        for j in range(len(fine) - 1):
            for k in range(len(fine[j]) - 1):
                s.strip(
                    fine[j][k : k + 2],
                    fine[j + 1][k : k + 2],
                    "wetbank" if k == 0 else "bank",
                    (0, 0, 1),
                    j + k,
                )


def plate(s, x, y, length, width, height, angle, seed):
    rng = np.random.default_rng(seed)
    n = rng.integers(5, 8)
    angles = np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(-0.2, 0.2, n)
    ca, sa = math.cos(angle), math.sin(angle)
    top = []
    toe = []
    for a in angles:
        u = length * 0.5 * math.cos(a) * rng.uniform(0.84, 1.1)
        v = width * 0.5 * math.sin(a) * rng.uniform(0.85, 1.1)
        px = x + u * ca - v * sa
        py = y + u * sa + v * ca
        top.append(
            (px, py, height * (1 + u / length * 0.32 + rng.uniform(-0.08, 0.08)))
        )
        toe.append((px + 0.035, py - 0.015, -0.12))
    for i in range(1, n - 1):
        s.tri(top[0], top[i], top[i + 1], "plate", (0, 0, 1), 0.1)
    for i in range(n):
        s.strip(
            [top[i - 1], top[i]],
            [toe[i - 1], toe[i]],
            "plateedge",
            (top[i][0] - x, top[i][1] - y, 0),
        )


def build(seed=321):
    scene = Landscape(seed)
    from terrain import mountain_range, debris

    mountain_range(scene)
    banks(scene)
    glacier(scene)
    debris(scene)
    for j, args in enumerate(
        [
            (2.4, -16.1, 2.6, 1.4, 0.13, -0.41),
            (4.2, -14.8, 1.1, 0.65, 0.12, 0.16),
            (5.85, -12.4, 1.7, 0.78, 0.12, -0.23),
            (11.5, -10.8, 1.9, 0.9, 0.14, -0.29),
            (8.2, -5.4, 1.0, 0.56, 0.08, 0.13),
            (-0.7, -5.7, 1.8, 0.8, 0.14, -0.26),
            (1.3, 3.4, 1.1, 0.65, 0.1, -0.1),
        ]
    ):
        plate(scene, *args, 30 + j)
    return scene
