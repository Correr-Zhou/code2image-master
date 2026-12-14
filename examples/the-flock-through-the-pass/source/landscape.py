"""The sky, cultivated hills, terrace riser, flowers and cypresses of the cartoon."""

import math, random
from math import sin, cos, pi
import numpy as np
from PIL import ImageColor
from geometry import spline


def mix(c, d, t):
    a = ImageColor.getrgb(c)
    b = ImageColor.getrgb(d)
    return tuple(round(u * (1 - t) + v * t) for u, v in zip(a, b))


def band(p, edge, col, curved=True, bottom=600):
    if curved:
        edge = spline(edge, False, 0.36)
    p.poly(edge + [(edge[-1][0], bottom), (edge[0][0], bottom)], col)


def dash(p, x, y, w, h, c):
    p.poly(
        [
            (x, y),
            (x + w * 0.24, y - h * 0.61),
            (x + w * 0.77, y - h * 0.35),
            (x + w, y),
            (x + w * 0.44, y + h * 0.48),
            (x + w * 0.10, y + h * 0.36),
        ],
        c,
    )


def sky(p, pal, r):
    top = pal["sky_top"]
    mid = pal["sky_lavender"]
    low = pal["sky_peach"]
    # Sky color changes across short series of yarn lots with overlapping picks.
    for j in range(96):
        y = j * 2.55
        color = mix(top, mid, min(1, j / 34)) if j < 34 else mix(mid, low, min(1, (j - 34) / 27))
        p.poly([(-5, y - 1), (1005, y - 1), (1005, y + 3), (-5, y + 3)], color)
    for x, y, w, col in [
        (43, 100, 105, "#b3969f"),
        (215, 80, 115, "#a38e9f"),
        (570, 88, 142, "#bca2a8"),
        (658, 80, 92, "#b49ca4"),
        (810, 100, 85, "#cca9a3"),
        (878, 95, 156, "#bca0a3"),
        (363, 112, 55, "#c9a19d"),
        (26, 137, 155, "#dcb29a"),
        (808, 128, 225, "#ebbc9d"),
    ]:
        p.blob(
            [
                (x, y),
                (x + w * 0.3, y - 2.2),
                (x + w * 0.46, y - 4),
                (x + w * 0.73, y - 3),
                (x + w, y - 4),
                (x + w * 0.79, y - 1),
                (x + w * 0.46, y + 1.0),
            ],
            col,
            0.27,
        )
        for k in range(4):
            dash(p, x + r.uniform(0, w * 0.8), y + r.uniform(3, 6), r.uniform(5, w * 0.25), 0.9, col)
    # Joined crescent curves. The hollow is the unchanged sky.
    x, y = 787, 60
    outer = [(-7, -19), (-15, -14), (-21, -4), (-20, 7), (-12, 16), (-3, 19), (8, 17), (18, 9)]
    inner = [(18, 9), (7, 11), (-4, 7), (-9, 0), (-10, -10), (-7, -19)]
    p.poly([(x + u, y + v) for u, v in spline(outer, False) + spline(inner, False)], "#f4dca9")
    for x, y, k in [
        (654, 43, 2.1),
        (738, 85, 1.6),
        (835, 31, 2.8),
        (908, 73, 2.3),
        (963, 44, 1.4),
        (385, 49, 1.7),
        (630, 21, 1.3),
        (94, 62, 1.7),
    ]:
        p.poly(
            [
                (x, y - 2.2 * k),
                (x + 0.45 * k, y - 0.45 * k),
                (x + 1.3 * k, y),
                (x + 0.45 * k, y + 0.45 * k),
                (x, y + 1.9 * k),
                (x - 0.45 * k, y + 0.45 * k),
                (x - 1.3 * k, y),
                (x - 0.45 * k, y - 0.45 * k),
            ],
            "#e2c8ae",
        )
    band(
        p,
        [
            (-20, 194),
            (60, 153),
            (97, 164),
            (174, 132),
            (226, 120),
            (268, 138),
            (346, 161),
            (426, 155),
            (503, 137),
            (549, 144),
            (609, 111),
            (646, 96),
            (676, 108),
            (709, 123),
            (774, 142),
            (825, 132),
            (860, 118),
            (892, 128),
            (947, 145),
            (1020, 126),
        ],
        "#9a8694",
    )
    for shade, points in [
        ("#ac929c", [(559, 144), (621, 109), (646, 97), (633, 112), (599, 127), (580, 142)]),
        (
            "#847c90",
            [(646, 97), (653, 104), (670, 110), (682, 119), (720, 132), (761, 143), (723, 145), (673, 126)],
        ),
        ("#827c8b", [(862, 119), (879, 125), (920, 144), (945, 148), (912, 149), (882, 139)]),
    ]:
        p.poly(points, shade)
    band(
        p,
        [
            (-20, 214),
            (89, 164),
            (146, 176),
            (208, 149),
            (241, 146),
            (298, 178),
            (393, 196),
            (460, 177),
            (526, 183),
            (594, 160),
            (636, 169),
            (699, 153),
            (743, 136),
            (779, 142),
            (812, 153),
            (870, 160),
            (917, 180),
            (1020, 163),
        ],
        "#757a8a",
    )
    band(
        p,
        [
            (-20, 228),
            (103, 211),
            (198, 219),
            (298, 196),
            (351, 204),
            (428, 224),
            (547, 203),
            (622, 192),
            (706, 197),
            (761, 177),
            (816, 168),
            (856, 174),
            (923, 188),
            (1015, 173),
        ],
        "#5b707b",
    )


def ground_edge(cam, sy):
    return [cam(x, y) for x, y in sy]


REAR = [
    (-28, -5),
    (-15, -7.5),
    (-10, -6.0),
    (-6, -5.70),
    (-1, -5.4),
    (4, -5.1),
    (7, -5.45),
    (12, -6.15),
    (24, -7.5),
]
MID = [
    (-27, 0.4),
    (-13, -0.16),
    (-9, -0.44),
    (-6, -0.9),
    (-3.5, -0.55),
    (-1, -1.10),
    (5, -1.65),
    (14, -2.15),
    (26, -3),
]
FRONT = [
    (-26, 6.65),
    (-12, 6.35),
    (-8, 5.51),
    (-5.9, 4.88),
    (-3, 4.91),
    (0, 5.52),
    (4, 6.14),
    (7.5, 6.36),
    (11, 6.12),
    (18, 5.94),
    (27, 6.5),
]


def ground(p, cam, pal, r):
    e = spline(ground_edge(cam, REAR), False, 0.46)
    m = spline(ground_edge(cam, MID), False, 0.42)
    band(p, e, "#8b8c7e", False)

    def edge_y(x, line):
        return np.interp(x, [o[0] for o in line], [o[1] for o in line])

    for j, (offset, height, col) in enumerate(
        [(6, 2.9, "#777e78"), (14, 3.6, "#a2a18b"), (25, 4.5, "#858978"), (39, 5, "#9d9a81")]
    ):
        for a, b in [
            (-30 + r.uniform(-32, 31), 271 + r.uniform(-22, 60)),
            (422 + r.uniform(-47, 50), 770 + r.uniform(-22, 22)),
            (800 + r.uniform(-20, 44), 1030),
        ]:
            pts = [(x, edge_y(x, e) + offset + sin(x * 0.013 + j) * 3) for x in np.linspace(a, b, 15)]
            p.poly(
                pts
                + [
                    (x, y + height * (sin(pi * i / (len(pts) - 1)) ** 0.4))
                    for i, (x, y) in reversed(list(enumerate(pts)))
                ],
                col,
            )
    # Olive terraces in the distance, merging into the hill.
    for start, end, count in [(24, 149, 11), (619, 699, 7), (808, 902, 10), (952, 1008, 5)]:
        for i in range(count):
            x = start + (end - start) * i / count + r.uniform(-3, 3)
            y = edge_y(x, e) + 9 + r.uniform(-1.8, 2)
            k = r.uniform(1.8, 3.7)
            p.line([(x, y + 1), (x + 0.3, y - k)], "#626f6c", 1.1)
            p.blob(
                [
                    (x - k * 1.8, y - k),
                    (x - k * 1.4, y - k * 1.8),
                    (x - k * 0.6, y - k * 1.9),
                    (x, y - k * 2.4),
                    (x + k * 0.8, y - k * 2.1),
                    (x + k * 1.3, y - k * 1.65),
                    (x + k * 1.8, y - k * 0.85),
                    (x, y - k * 0.55),
                ],
                "#6a7974",
            )
    band(p, m, pal["terrace"], False)
    # Woven hatchings account for the last warm wash of light over the terrace.
    for a, b, o, k, col in [
        (346, 1110, 4, 10, "#c3a577"),
        (552, 1045, 18, 6, "#c4a87c"),
        (-50, 290, 28, 10, "#a5906b"),
        (-30, 246, 72, 5, "#ad966c"),
        (680, 1009, 47, 3.0, "#bea273"),
    ]:
        pts = [(x, edge_y(x, m) + o + 5 * sin(x / 123 + o / 6)) for x in np.linspace(a, b, 18)]
        p.poly(
            pts
            + [
                (x, y + k * sin(pi * (i + 0.2) / len(pts)) ** 0.65)
                for i, (x, y) in reversed(list(enumerate(pts)))
            ],
            col,
        )
    front = spline(ground_edge(cam, FRONT), False, 0.42)
    lower = [(x, y + 13 + 3.8 * sin(x * 0.016) + 2.7 * sin(x * 0.004 + 0.9)) for x, y in front]
    band(p, front, "#817c70", False)
    p.poly(front + [(x, y + 2.4) for x, y in reversed(front)], "#d4b484")
    band(p, lower, pal["rock"], False)
    # Long, thin coursed stones follow their common retaining edge.
    x = -15
    while x < 1004:
        w = r.uniform(12, 41)
        yy = edge_y(x, front)
        y2 = edge_y(x + w, front)
        p.poly(
            [
                (x, yy + 2.4),
                (x + w * 0.53, (yy + y2) * 0.5 + 2.3),
                (x + w, y2 + 2),
                (x + w - 3, y2 + 7),
                (x + w * 0.29, yy + 8.7),
                (x - 2, yy + 6.2),
            ],
            r.choice(["#aaa18a", "#968f7e", "#c5ae8e", "#8f897a"]),
        )
        x += w + 1.5
    for i in range(88):
        x = r.uniform(-32, 1010)
        yy = edge_y(x, lower) + r.uniform(3, 92)
        dash(p, x, yy, r.uniform(5, 28), r.uniform(1.1, 3.5), r.choice(["#70786d", "#707768", "#536569"]))
    for start, span, n in [(28, 245, 43), (258, 118, 21), (492, 140, 13), (783, 201, 21)]:
        for i in range(n):
            x = start + r.uniform(0, span)
            y = edge_y(x, front) - r.uniform(3, 28)
            dash(
                p,
                x,
                y,
                r.uniform(1.6, 9),
                r.uniform(0.65, 1.6),
                r.choice(["#c7aa79", "#a3926e", "#a99470", "#ccac79"]),
            )
    return front, lower


def cypress(p, x, y, h, w, seed, pal):
    r = random.Random(seed * 7 + 727)
    lean = r.uniform(-0.16, 0.16)

    def axis(z):
        return x + w * (lean * z**2 + 0.045 * sin(z * 8.1 + seed) * z)

    def spread(z):
        return w * np.interp(
            z,
            [0.055, 0.105, 0.15, 0.22, 0.35, 0.49, 0.66, 0.78, 0.89, 1],
            [0.12, 0.33, 0.43, 0.50, 0.47, 0.395, 0.276, 0.195, 0.09, 0],
        )

    def coord(a, z):
        return axis(z) + a, y - h * z

    ink = ["#173a43", pal["pine"], "#203c49", "#1f454a"][seed % 4]
    p.poly(
        [
            (x - w * 0.075, y),
            (x - w * 0.056, y - h * 0.39),
            (x + w * 0.033, y - h * 0.42),
            (x + w * 0.065, y - h * 0.1),
            (x + w * 0.117, y),
        ],
        "#524b49",
    )
    p.poly(
        [(x - w * 0.019, y), (x + w * 0.023, y - h * 0.36), (x + w * 0.04, y - h * 0.10), (x + w * 0.061, y)],
        "#89765e",
    )
    left = []
    right = []
    for side, arr in [(-1, left), (1, right)]:
        for i in range(29):
            z = 0.064 + 0.925 * i / 29 + r.uniform(-0.006, 0.006)
            width = spread(z) * r.uniform(0.91, 1.06)
            arr.extend(
                [
                    coord(side * width, z),
                    coord(side * (width + w * r.uniform(0.012, 0.074)), z + r.uniform(0.018, 0.053)),
                ]
            )
    p.poly(left + [coord(0, 1.025)] + right[::-1], ink)
    # Each long ascending flame represents a cluster of close-packed tips.
    for j in range(29):
        z = 0.11 + (j // 3) * 0.078 + r.uniform(-0.027, 0.037)
        side = -1 if j % 3 < 2 else 1
        frac = 0.48 if j % 3 == 0 else 0.77 if j % 3 == 1 else 0.58
        a = side * spread(z) * frac
        depth = r.uniform(0.11, 0.24)
        width = spread(z) * r.uniform(0.18, 0.39)
        end = min(0.982, z + depth)
        tip = side * spread(end) * r.uniform(0.76, 0.99)
        pp = [
            coord(a * 0.74, z - 0.017),
            coord(a - width * 0.7, z + 0.05),
            coord(a * 0.62 - width * 0.6, z + 0.084),
            coord(tip, end),
            coord(tip * 0.74 + width * 0.56, (z + end) * 0.5),
            coord(a + width * 0.54, z + 0.042),
        ]
        col = (
            r.choice([pal["pine_mid"], "#365e5c", "#23494d", "#345855"])
            if side < 0
            else r.choice(["#25484e", "#2c5052", "#193d46"])
        )
        p.blob(pp, col, 0.23)
        if j % 4 != 2:
            for l in range(r.randint(2, 4)):
                zz = z + r.uniform(0.006, 0.072)
                aa = a + r.uniform(-0.25, 0.25) * width
                p.poly(
                    [
                        coord(aa, zz),
                        coord(aa + side * width * 0.18, zz + 0.017),
                        coord(aa + side * width * 0.38, zz + r.uniform(0.025, 0.056)),
                        coord(aa + side * width * 0.06, zz + 0.02),
                    ],
                    r.choice(["#55756b", "#58766b", "#436c63"]) if side < 0 else "#3a5b59",
                )
    for side in [-1, 1]:
        for k in range(4):
            z = r.uniform(0.16, 0.8)
            a = spread(z) * side
            p.poly(
                [
                    coord(a * 0.88, z),
                    coord(a * 1.025, z + 0.017),
                    coord(a * 0.96, z + 0.055),
                    coord(a * 0.92, z + 0.025),
                ],
                "#48665f",
            )


def shrub(p, x, y, s, seed, flowers=True, warm=False):
    """A family of ribwort, vetch and yarrow clumps with branching leaf pairs."""
    r = random.Random(seed)
    t = p.child(x, y, s)
    ink = "#394e50" if not warm else "#70775c"
    leaf = "#80927b" if not warm else "#8f906a"
    light = "#acac86" if not warm else "#b2a374"
    for j in range(r.randint(4, 8)):
        ax = r.uniform(-19, 19)
        ay = -r.uniform(12, 38)
        cx = ax * 0.38 + r.uniform(-2, 2)
        t.stroke([(r.uniform(-2, 2), 1), (cx, ay * 0.51), (ax, ay)], ink, 1.25)
        for k in range(1, 5):
            f = 0.16 * k + r.uniform(-0.02, 0.02)
            u = ax * f * f + cx * 2 * f * (1 - f)
            v = ay * f
            side = -1 if k % 2 else 1
            ex = u + side * r.uniform(3.2, 8) * (1 - f * 0.36)
            ey = v - r.uniform(4, 8)
            t.blob(
                [
                    (u, v),
                    (u + side * 1.4, v - 3.4),
                    (ex, ey),
                    (ex - side * 1.1, ey + 3.7),
                    (u + side * 2, v + 0.3),
                ],
                r.choice([leaf, light, ink]),
                0.23,
            )
        if flowers and j % 2 == 0:
            for k in range(3):
                ox = (k - 1) * 2.80
                oy = -2 + (abs(k - 1) * 1.1)
                t.line([(ax, ay + 3), (ax + ox, ay + oy)], leaf, 1)
                t.oval(
                    ax + ox,
                    ay + oy,
                    r.uniform(1.25, 1.9),
                    r.uniform(1.3, 1.8),
                    r.choice(["#dfc297", "#c79572", "#d2ac80"]),
                )


def ground_plants(p, cam, front, r):
    # Foreground vegetation clusters along the retaining wall. Different heights disclose its step.
    for j, (x, y, s) in enumerate(
        [
            (11, 532, 1.3),
            (27, 521, 0.70),
            (62, 525, 1.35),
            (81, 526, 0.77),
            (120, 508, 0.84),
            (144, 516, 0.5),
            (188, 492, 0.52),
            (230, 495, 0.78),
            (320, 538, 0.86),
            (349, 540, 1.35),
            (379, 544, 0.65),
            (446, 519, 0.76),
            (464, 530, 0.49),
            (548, 533, 0.88),
            (657, 548, 1.18),
            (736, 553, 0.90),
            (813, 551, 0.70),
            (943, 549, 0.93),
            (983, 545, 1.14),
        ]
    ):
        shrub(p, x, y, s, 680 + j)
    for j, (x, y, s) in enumerate(
        [
            (13, 334, 0.54),
            (44, 342, 0.35),
            (139, 307, 0.29),
            (222, 331, 0.28),
            (267, 280, 0.31),
            (570, 264, 0.27),
            (928, 302, 0.26),
            (973, 306, 0.4),
        ]
    ):
        shrub(p, x, y, s, 367 + j, j % 3 != 1, True)
    # Groups of wind-swept blades and seed strokes hold the field, with its central wedge left quiet.
    for cx, cy, rx, ry, n in [
        (92, 365, 91, 44, 40),
        (241, 383, 60, 24, 21),
        (427, 416, 60, 36, 19),
        (719, 467, 55, 19, 10),
        (937, 372, 65, 65, 18),
        (827, 250, 111, 15, 20),
    ]:
        for _ in range(n):
            x = cx + r.uniform(-rx, rx)
            y = cy + r.uniform(-ry, ry)
            k = r.uniform(0.5, 1.35)
            col = r.choice(["#9c916b", "#b19b6e", "#c8ab7e", "#a0916c"])
            p.poly(
                [
                    (x, y),
                    (x - 2.8 * k, y - 3.6 * k),
                    (x + 1 * k, y - 1.3 * k),
                    (x + 3 * k, y - 6 * k),
                    (x + 2.5 * k, y - 0.7 * k),
                    (x + 6 * k, y - 2.3 * k),
                    (x + 2 * k, y + 0.6 * k),
                ],
                col,
            )
