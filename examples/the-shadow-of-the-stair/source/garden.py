"""A trained flowering climber on the landing wall, its weathered support and fallen bracts."""

import math, random
import numpy as np
from geometry import v, mix, unit
from paint import smooth, tint, color, ellipse


class Garden:
    def __init__(self, yard):
        self.y = yard
        self.d = yard.d
        self.r = random.Random(yard.param["seed"] + 51)
        self.c = yard.c
        self.P = yard.P

    def climber(self):
        d, r = self.d, self.r
        # Direction and junctions of old wood are authored before any of its leaf clusters.
        paths = [
            (
                [
                    (-35, 288),
                    (2, 242),
                    (19, 203),
                    (46, 170),
                    (55, 130),
                    (94, 103),
                    (119, 67),
                    (154, 55),
                    (183, 19),
                    (194, -8),
                ],
                9.5,
            ),
            ([(12, 223), (9, 181), (-1, 149), (4, 106), (-16, 61)], 5.6),
            (
                [
                    (48, 157),
                    (81, 151),
                    (116, 124),
                    (142, 96),
                    (171, 80),
                    (212, 82),
                    (240, 63),
                    (276, 51),
                    (307, 29),
                    (351, 27),
                    (390, 4),
                ],
                4.6,
            ),
            ([(90, 107), (88, 78), (61, 56), (45, 22), (48, -12)], 3.0),
            (
                [(139, 99), (160, 103), (186, 119), (202, 143), (228, 150), (249, 174)],
                2.25,
            ),
            ([(180, 79), (208, 47), (245, 28), (270, 7), (291, -12)], 3.0),
            ([(276, 51), (297, 61), (316, 76), (343, 70), (365, 79)], 1.9),
            ([(73, 146), (84, 164), (76, 196), (92, 214), (89, 230)], 2.5),
            ([(15, 201), (44, 208), (58, 233), (70, 244)], 2.25),
            ([(-10, 63), (34, 43), (68, 36), (86, 15), (83, -12)], 3.2),
        ]
        # Broad dilute leaf-masses knit the fine-stemmed foliage into groups.
        lobes = [
            (-7, 76, 53, 36),
            (43, 49, 60, 33),
            (108, 68, 44, 29),
            (131, 25, 55, 31),
            (175, 14, 51, 33),
            (170, 87, 35, 18),
            (218, 69, 53, 29),
            (277, 41, 39, 26),
            (318, 36, 40, 24),
            (12, 159, 36, 34),
            (83, 173, 23, 31),
        ]
        for x, y, rx, ry in lobes:
            for j in range(5):
                cx = x + r.gauss(0, rx * 0.21)
                cy = y + r.gauss(0, ry * 0.32)
                p = [
                    v(
                        cx + rx * (0.50 + r.random() * 0.5) * math.cos(t),
                        cy + ry * (0.50 + r.random() * 0.62) * math.sin(t),
                    )
                    for t in np.arange(17) * math.tau / 17
                ]
                d.brush(
                    p,
                    r.choice(["8c9879", "a1a480", "879981", "b1b28b"]),
                    r.uniform(0.16, 0.28),
                    2.4,
                    0.95,
                )
        for chain, width in paths:
            pp = smooth(chain, False, 8)
            d.ink(pp, "605f4d", width, 0.90, 0.70, 0.84)
            if width > 3:
                d.ink(pp + v(-0.9, -0.6), "99846c", width * 0.36, 0.94, 0.66)
        # Compound shoots, paired oval leaves, pointed terminal leaves, intermittent veins.
        for i, (chain, width) in enumerate(paths):
            pp = smooth(chain, False, 6)
            for n in range(round(len(pp) * 0.52)):
                k = r.randrange(1, len(pp) - 1)
                start = pp[k]
                axis = unit(pp[k + 1] - pp[k - 1])
                normal = v(-axis[1], axis[0]) * r.choice([-1, 1])
                tip = start + axis * r.uniform(9, 24) + normal * r.uniform(9, 34)
                control = mix(start, tip, 0.55) + v(0, -6)
                d.ink(
                    smooth([start, control, tip], False),
                    r.choice(["6b745a", "747961", "857a61"]),
                    r.uniform(0.65, 1.35),
                    0.83,
                    0.25,
                )
                nv = unit(tip - start)
                perp = v(-nv[1], nv[0])
                for m in range(r.randint(3, 8)):
                    a = mix(start, tip, r.uniform(0.22, 1))
                    direct = unit(
                        nv * 0.52
                        + perp * ((-1) ** m) * r.uniform(0.46, 1.1)
                        + v(0.01, 0.26)
                    )
                    length = r.uniform(5, 14)
                    b = a + direct * length
                    nn = v(-direct[1], direct[0])
                    wid = length * r.uniform(0.19, 0.31)
                    pts = [
                        a,
                        mix(a, b, 0.30) + nn * wid * 0.77,
                        mix(a, b, 0.64) + nn * wid,
                        b,
                        mix(a, b, 0.70) - nn * wid * 0.66,
                        mix(a, b, 0.35) - nn * wid,
                    ]
                    co = r.choice(
                        [
                            "6d7f64",
                            "83946f",
                            "86977c",
                            "718771",
                            "586f61",
                            "a5a775",
                            "89915f",
                            "506d60",
                            "9ca987",
                        ]
                    )
                    d.wash(
                        smooth(pts, sub=3), co, r.uniform(0.67, 0.95), 0.45, 1.7, 0.80
                    )
                    if r.random() < 0.37:
                        d.ink(
                            [a, mix(a, b, 0.72) + nn * 0.47],
                            r.choice(["546854", "b9b991", "617760"]),
                            0.62,
                            0.71,
                            0.15,
                        )
        clusters = [
            (25, 88, 23, 24),
            (53, 54, 23, 12),
            (105, 94, 18, 18),
            (152, 38, 23, 15),
            (216, 85, 27, 16),
            (232, 126, 13, 18),
            (294, 51, 23, 16),
            (334, 76, 16, 12),
            (78, 186, 15, 23),
            (23, 181, 20, 13),
            (177, 19, 12, 8),
            (377, 20, 11, 9),
        ]
        for cx, cy, rx, ry in clusters:
            for j in range(r.randint(8, 16)):
                x = cx + r.gauss(0, rx * 0.51)
                y = cy + r.gauss(0, ry * 0.52)
                self.flower(v(x, y), r.uniform(3.3, 7.8), True, r)

    def flower(self, centre, size, open_, r):
        d = self.d
        # Bougainvillea bracts taper to their stems, with a sharp papery folded midrib.
        count = 3 if open_ else r.choice([1, 1, 2])
        ang = r.random() * math.tau
        for j in range(count):
            t = ang + math.tau * j / count + r.uniform(-0.2, 0.2)
            vec = v(math.cos(t), math.sin(t) * (1 if open_ else 0.55)) * size
            nn = v(-vec[1], vec[0])
            foot = centre + vec * 0.04
            tip = centre + vec
            pts = [
                foot,
                centre + vec * 0.34 + nn * 0.38,
                centre + vec * 0.76 + nn * 0.31,
                tip,
                centre + vec * 0.79 - nn * 0.22,
                centre + vec * 0.37 - nn * 0.29,
            ]
            co = tint(
                self.y.pal["blossom"],
                r.choice(["dba099", "edb3a4", "a74c68", "a35470", "e39088", "e19c99"]),
                r.uniform(0.24, 0.9),
            )
            d.wash(smooth(pts, sub=3), co, r.uniform(0.79, 0.98), 0.20, 1.3, 0.48)
            if size > 4:
                d.ink(
                    [foot, centre + vec * 0.46 + nn * 0.02, tip - vec * 0.13],
                    tint(co, "744e56", 0.45),
                    0.62,
                    0.82,
                    0.17,
                )
        if open_:
            d.dab(centre, 0.8 + size * 0.07, 0.7 + size * 0.045, "ecce96", 0, 0.9)

    def blossoms(self):
        r = random.Random(self.y.param["seed"] + 99)
        p = self.y.c
        d = self.d
        tip = p.base + v(-1.22, 0.19, 0)
        dr = p.drain

        def fallen(q, s, op=False):
            point = self.P(q)
            self.d.dab(point + v(1.0, 1.4), s * 0.8, s * 0.28, "58686a", 0.06, 0.49)
            self.flower(point, s, op, r)

        # Wide sweep tightens into a small crescent on the near rim.
        for i in range(round(113 * self.y.param["petal_density"])):
            t = r.random() * 0.80
            pt = mix(tip, dr, t) + v(
                r.gauss(0, 0.063),
                r.gauss(0, 0.035 + 0.078 * math.sin(t * math.pi))
                + 0.12 * math.sin(t * math.pi),
                0.007,
            )
            fallen(pt, r.uniform(2.3, 5.0), r.random() < 0.14)
        for i in range(round(65 * self.y.param["petal_density"])):
            if i < 32:
                q = v(r.gauss(-1.40, 0.15), r.uniform(1.3, 4.98), 0.008)
            elif i < 48:
                q = v(r.uniform(-0.34, 0.77), r.uniform(2.6, 3.86), 0.008)
            else:
                q = v(r.uniform(-3.6, 1.8), r.uniform(4.89, 6.8), 0.008)
            fallen(q, r.uniform(1.7, 4.6), r.random() < 0.14)
        for j in range(8):
            t = r.uniform(0.10, 0.81)
            pt = self.P(mix(tip, dr, t) + v(r.gauss(0, 0.11), r.gauss(0, 0.09), 0.005))
            w = r.uniform(3.7, 7.5)
            d.brush(
                [
                    pt,
                    pt + v(w * 0.34, -w * 0.27),
                    pt + v(w, -w * 0.17),
                    pt + v(w * 0.48, w * 0.14),
                ],
                r.choice(["6c8168", "a49c6a", "b6aa78"]),
                0.91,
                0.20,
                0.38,
            )
