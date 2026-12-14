"""One profile construction for the shepherd; a family of sheep viewed along two paths."""

import math, random
from math import pi, sin, cos
from geometry import spline, shepherd_chains


def limb(t, chain, widths, fill):
    offsets = []
    for i, (x, y) in enumerate(chain):
        a = chain[max(0, i - 1)]
        b = chain[min(len(chain) - 1, i + 1)]
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        h = max(0.1, math.hypot(dx, dy))
        w = widths[i] * 0.5
        offsets.append((-dy * w / h, dx * w / h))
    l = [(x + u, y + v) for (x, y), (u, v) in zip(chain, offsets)]
    r = [(x - u, y - v) for (x, y), (u, v) in zip(chain, offsets)]
    t.poly(l + r[::-1], fill)


def shepherd(p, x, y, h, pal):
    t = p.child(x, y, h / 100)
    j = shepherd_chains()
    for i, (a, b, c) in enumerate(j[:2]):
        limb(t, [a, b, c], [10, 6.8, 4.4], ["#4b4244", "#333e44"][i])
        t.poly(
            [
                (c[0] - 3, c[1] - 10),
                (c[0] + 3, c[1] - 10),
                (c[0] + 2, c[1] - 1),
                (c[0] + 7, c[1] + 1),
                (c[0] + 7, 0),
                (c[0] - 4, 0),
            ],
            "#453c39",
        )
        t.line([(c[0] - 1, c[1] - 9), (c[0] + 2, c[1] - 9)], "#b48a62", 1.7)
    limb(t, j[2], [9, 6, 4.3], "#8a493e")
    t.poly([(-6, -70), (5, -74), (8, -54), (9, -36), (-1, -32), (-12, -37), (-8, -55)], "#80614d")
    t.poly([(-7, -44), (8, -46), (9, -38), (0, -35), (-10, -37)], "#c3956c")
    # Wind presses the cloak at the shoulder; weight gathers at the darker rear hem.
    t.blob(
        [
            (-5, -84),
            (0, -86),
            (5, -81),
            (6, -71),
            (2, -58),
            (1, -44),
            (4, -36),
            (-4, -31),
            (-12, -32),
            (-19, -37),
            (-14, -47),
            (-11, -61),
            (-10, -73),
        ],
        pal["mantle"],
        0.33,
    )
    t.blob(
        [(-4, -82), (0, -83), (-3, -72), (-5, -55), (-12, -38), (-17, -36), (-12, -51), (-9, -70)],
        "#ca6847",
        0.28,
    )
    t.poly([(-8, -52), (-6, -65), (-4, -64), (-6, -52), (-7, -43), (-11, -37)], "#b95c42")
    t.poly([(-2, -70), (3, -75), (1, -59), (-1, -45), (1, -36), (-4, -33), (-4, -44)], "#8a413a")
    t.stroke([(-17, -37), (-11, -35), (-5, -35), (1, -37)], "#dfa36d", 1.8)
    t.poly([(-4, -88), (3, -89), (3, -84), (6, -82), (1, -80), (-5, -82)], "#bc8664")
    t.blob(
        [
            (-4, -94),
            (1, -97),
            (5, -94),
            (5.7, -90),
            (8.9, -88),
            (6.4, -87),
            (6.2, -84.6),
            (3.6, -82.9),
            (-1, -84),
            (-4, -87),
        ],
        "#d2a07b",
        0.28,
    )
    t.poly([(0, -88), (2, -88), (3, -86.7), (6, -87), (6, -84), (3.9, -82), (1, -82), (-1, -85)], "#735d50")
    t.poly([(-4, -94), (0, -95), (3, -92), (1, -91), (-0.1, -87), (-2, -88), (-3, -85), (-5, -87)], "#3f4141")
    t.blob(
        [
            (-11, -92),
            (-8, -94),
            (-4, -94.4),
            (-3, -99),
            (2, -100),
            (5, -97),
            (6, -94.8),
            (11, -94),
            (11, -92.5),
            (4, -92),
            (-5, -90.5),
        ],
        "#403f44",
        0.25,
    )
    t.line([(-4, -95), (4, -96)], "#b08c68", 1.8)
    t.poly([(-7, -81), (-2, -84), (4, -83), (5, -79), (0, -77)], "#d7895d")
    t.stroke([(-4, -79), (-1, -67), (-1, -56), (-6, -51)], "#dab381", 2.4)
    t.blob([(-10, -54), (-5, -55), (-1, -52), (-2, -44), (-8, -42), (-13, -46)], "#634e40", 0.23)
    t.poly([(-12, -52), (-4, -54), (-2, -50), (-7, -47), (-12, -49)], "#b1895d")
    # Staff travels through the palm, which wraps visibly around the near edge.
    t.stroke(
        [(15, -0.4), (17.2, -30), (20, -64), (22.2, -85), (24, -94), (27, -96), (30, -94), (29.8, -90)],
        "#634937",
        2.9,
    )
    t.line([(16, -4), (19.3, -52)], "#d0ab7d", 0.9)
    a, b, c = j[3]
    limb(t, [a, b, c], [10.2, 7.9, 4.0], "#b3553f")
    t.poly(
        [
            (b[0] - 3, b[1] - 1),
            (b[0] + 1, b[1] + 2),
            (c[0] - 1, c[1] - 2),
            (c[0] - 1, c[1] + 2),
            (b[0] + 1, b[1] + 4),
            (b[0] - 4, b[1] + 2),
        ],
        "#713f36",
    )
    t.line([(c[0] - 4, c[1] + 1), (c[0] - 2, c[1] + 2.9)], "#d09c6c", 2.2)
    t.blob([(17, -65), (20, -66.5), (22.5, -65.3), (22, -62.2), (19.2, -60.8), (17.6, -62)], "#e2ad81", 0.18)


def hoof_leg(t, u, v, step, back, far, seed):
    # Tarsus reverses at the rear leg; cannon narrows into the split dark hoof.
    r = random.Random(seed)
    lift = -abs(step) * 0.21 if abs(step) > 8 else 0
    if back:
        knee = (u + 5 + step * 0.26, -24 + v)
        ankle = (u - 3 + step * 0.63, -13 + v)
    else:
        knee = (u + step * 0.38, -25 + v)
        ankle = (u + 0.72 * step, -12 + v)
    foot = (u + step, v + lift)
    color = ("#75685e" if far else "#625650") if seed % 3 else ("#636165" if far else "#4d4a4b")
    limb(t, [(u, -40 + v), knee, ankle, foot], [9, 6.3, 4.5, 3.5], color)
    t.poly(
        [
            (foot[0] - 2.1, foot[1] - 2),
            (foot[0] + 1.6, foot[1] - 2),
            (foot[0] + 4.5, foot[1] + 1.5),
            (foot[0] - 2.9, foot[1] + 1.7),
        ],
        "#423e40",
    )


def wool_palette(i, pal):
    if i in (8, 13):
        return ["#c49b73", "#d5b389", "#b68d6b", "#9b7963", "#e2bf91"]
    if i == 6:
        return ["#b6aea0", "#cec4af", "#a09891", "#867f7c", "#d9cfb5"]
    return [
        [pal["ivory"], "#f3e6c7", "#d7c9a6", "#b7a88c", "#e0d1ad"],
        ["#e3cfaa", "#ecdbb4", "#cfbb99", "#ac9b84", "#dcc8a3"],
        ["#d6c6a7", "#e9d6b1", "#c4b393", "#aa9b87", "#d8c7a5"],
    ][i % 3]


def sheep(p, x, y, s, a, i, pal):
    r = random.Random(529 + i * 23)
    u = abs(cos(a))
    f = abs(sin(a))
    front = a > 0.89
    lamb = i in (0, 13)
    graze = i in (16,)
    # A quartering body keeps its rump width as its long axis foreshortens.
    width = (0.41 + 0.59 * u) * (0.88 if lamb else 1)
    sy = 0.94 if lamb else 1.0
    t = p.child(x, y, s / 100 * width, s / 100 * sy, shear=s / 100 * sin(a) * 0.105)
    base, light, mid, shade, mark = wool_palette(i, pal)
    for j, off in enumerate([(-30, -5), (27, -6), (-32, 0), (31, 0.5)]):
        step = r.uniform(-13, 12) * (1 - f * 0.50)
        hoof_leg(t, off[0], off[1], step, j % 2 == 0, j < 2, i * 23 + j)
    # Upper contour ranges over the shoulder and the loin. Hung locks articulate the lower edge.
    topline = [
        (-49, -40),
        (-48, -54),
        (-43, -61),
        (-35, -66),
        (-26, -66),
        (-18, -69),
        (-8, -68),
        (1, -70),
        (13, -68),
        (26, -69),
        (37, -64),
        (43, -56),
        (45, -44),
        (42, -35),
    ]
    low = []
    for j in range(8):
        xx = 38 - j * 10.9
        yy = -27 + 3.8 * sin(pi * j / 7) + r.uniform(-1.9, 1.9)
        low.extend([(xx + 1.8, yy - 3), (xx, yy + 0.8), (xx - 4, yy + 0.8), (xx - 7, yy - 2)])
    t.blob(topline + low + [(-49, -36)], base, 0.37)
    # One band turns under the belly and hangs in unbalanced tapered locks.
    belt = [
        (-46, -49),
        (-41, -42),
        (-35, -48),
        (-37, -39),
        (-27, -41),
        (-24, -37),
        (-17, -43),
        (-17, -36),
        (-5, -38),
        (-8, -33),
        (7, -37),
        (14, -42),
        (15, -36),
        (25, -43),
        (28, -40),
        (41, -50),
        (44, -44),
        (42, -35),
    ]
    t.poly(belt + spline(low + [(-46, -34)], False, 0.33), mid)
    t.blob(
        [
            (-43, -56),
            (-38, -62),
            (-25, -64),
            (-19, -67),
            (-8, -66),
            (6, -67),
            (17, -65),
            (25, -66),
            (29, -62),
            (16, -60),
            (5, -61),
            (-7, -57),
            (-12, -59),
            (-27, -55),
            (-32, -57),
            (-42, -52),
        ],
        light,
        0.28,
    )
    for j in range(7 if not lamb else 4):
        cx = -37 + j * 10 + r.uniform(-2, 2)
        cy = r.uniform(-53, -42)
        t.blob(
            [
                (cx - 4, cy + 4),
                (cx - 1, cy + 0.7),
                (cx + 3, cy - 0.8),
                (cx + 6, cy - 4),
                (cx + 5.5, cy),
                (cx + 2, cy + 2.5),
            ],
            mark,
            0.21,
        )
    if not front:
        t.blob([(-42, -58), (-46, -49), (-50, -42), (-53, -39), (-57, -40), (-55, -50), (-50, -59)], mid, 0.3)
        t.poly([(-54, -47), (-51, -55), (-47, -57), (-49, -50)], light)
    if graze:
        # Once clear of the gate she stops. The nape drops in a continuous curve
        # from the shoulder, exposing the underside of her long bent neck.
        t.blob(
            [
                (25, -63),
                (34, -66),
                (45, -61),
                (49, -50),
                (55, -39),
                (59, -34),
                (56, -25),
                (48, -25),
                (41, -32),
                (37, -40),
                (32, -43),
                (25, -44),
            ],
            base,
            0.36,
        )
        t.blob(
            [(37, -48), (44, -48), (48, -40), (55, -33), (52, -27), (44, -32), (40, -39), (36, -40)], mid, 0.33
        )
        t.blob(
            [
                (49, -35),
                (55, -38),
                (62, -34),
                (64, -26),
                (66, -17),
                (72, -9),
                (70, -5),
                (63, -5),
                (57, -13),
                (53, -17),
                (48, -25),
            ],
            "#69534e",
            0.33,
        )
        t.poly(
            [(58, -31), (61, -28), (61, -22), (68, -13), (70, -9), (64, -11), (59, -17), (56, -21)], "#957762"
        )
        t.blob([(64, -11), (69, -11), (73, -8), (72, -5), (68, -3), (63, -6)], "#4b4040", 0.23)
        t.blob([(54, -31), (49, -32), (42, -31), (39, -28), (45, -25), (53, -26), (57, -29)], "#5c4c49", 0.25)
        t.line([(43, -29), (49, -28)], "#b99876", 1.8)
        t.blob([(50, -34), (52, -40), (58, -39), (62, -36), (64, -31), (59, -32), (55, -30)], light, 0.25)
        t.oval(60.5, -24.5, 1.45, 1.2, "#3c3739")
        return
    head_x = 43 * u + 0.5 if front else 43
    # The face can rotate independently of the body axis, including the ewe bending to graze.
    k = s / 100 * (1.04 if lamb else 1)
    hx = x + head_x * k * (1 if front else width)
    hy = y + head_x * sin(a) * 0.12 * k
    head = p.child(hx, hy, k, k)
    if front:
        hx = x + 38 * cos(a) * k
        head = p.child(hx, hy, k, k)
        head.blob([(-14, -65), (-20, -69), (-23, -67), (-18, -61), (-9, -59), (-6, -62)], "#69534e", 0.26)
        head.blob([(7, -65), (19, -70), (22, -67), (17, -62), (9, -60)], "#67534f", 0.26)
        head.blob(
            [(-10, -66), (0, -72), (10, -66), (9, -56), (5, -47), (1, -45), (-5, -47), (-9, -55)],
            "#554949",
            0.35,
        )
        head.poly([(2, -64), (8, -64), (8, -56), (4, -48), (2, -49)], "#8b7160")
        head.oval(2, -47, 3.6, 2, "#514346")
        head.blob(
            [
                (-11, -67),
                (-9, -71),
                (-5, -73),
                (0, -72.5),
                (5, -73),
                (10, -69),
                (10, -65),
                (4, -66),
                (0, -62),
                (-3, -64),
                (-7, -62),
            ],
            light,
            0.33,
        )
        head.line([(-6, -59), (-4, -59.5)], "#2e3639", 2.1)
    else:
        dy = -3 if i in (10, 12) else 0
        head = head.child(0, dy)
        head.blob(
            [
                (-14, -55 - dy * 0.50),
                (-7, -67),
                (1, -76),
                (10, -75),
                (15, -67),
                (15, -61),
                (21, -52),
                (23, -48),
                (18, -45),
                (10, -47),
                (4, -52),
                (-1, -57),
                (-8, -43 - dy * 0.25),
            ],
            "#64534d",
            0.32,
        )
        head.poly([(6, -69), (12, -68), (13, -60), (21, -51), (18, -50), (10, -56), (6, -57)], "#937965")
        head.blob([(16, -52), (22, -51), (23, -47), (19, -45), (15, -46)], "#453e40", 0.28)
        head.blob(
            [(-2, -68), (-8, -70), (-15, -69), (-17, -66), (-9, -61), (-3, -62), (1, -66)], "#56494a", 0.28
        )
        head.line([(-12, -66), (-6, -65)], "#b08d75", 2.05)
        head.blob(
            [
                (-6, -70),
                (-6, -74),
                (0, -78),
                (4, -77),
                (8, -78),
                (14, -74),
                (14, -70),
                (8, -70),
                (4, -67),
                (0, -69),
            ],
            light,
            0.27,
        )
        head.oval(9.5, -63.2, 1.8, 1.4, "#342f34")
        if i in (7, 15):
            head.stroke(
                [
                    (4, -71),
                    (-3, -73),
                    (-9, -69),
                    (-11, -60),
                    (-7, -55),
                    (-1, -54),
                    (2, -58),
                    (0, -61),
                    (-3, -59),
                ],
                "#b7986d",
                4.7,
            )
            head.line([(-8, -66), (-11, -65)], "#7b6a5b", 1.5)
