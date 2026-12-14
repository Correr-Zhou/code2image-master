"""Wall and paving passages, joinery, mason's courses and the actual projected stair shadow."""

import math, random
import numpy as np
import cv2
from geometry import v, mix, unit
from paint import color, tint, smooth, ellipse


class Yard:
    def __init__(self, d, c, P, params):
        self.d = d
        self.c = c
        self.P = P
        self.param = params
        self.pal = params["pigments"]
        self.r = random.Random(params["seed"] + 118)

    def poly(self, p, c, a=1, rough=0.42, variation=1, edge=0.22):
        self.d.wash([self.P(x) for x in p], c, a, rough, variation, edge)

    def line(self, p, c, w=1, a=1, wob=0.28):
        self.d.ink([self.P(x) for x in p], c, w, a, wob)

    def wmark(self, p, c, a=1, rough=0.6):
        self.poly([v(x, 0, z) for x, z in p], c, a, rough)

    def wpen(self, p, c, w=1, a=1):
        self.line([v(x, 0, z) for x, z in p], c, w, a)

    def wall(self):
        d, r = self.d, self.r
        d.wash(
            [(-3, -3), (1284, -3), (1284, 725), (-3, 725)],
            self.pal["plaster"],
            0.76,
            0,
            1.8,
            0.1,
        )
        # Broken lime coats: long rubs and a few low tide-stains.
        for xc, zc, sx, sz, co in [
            (-4.6, 2.55, 2.4, 1.5, "bf9172"),
            (2.1, 2.1, 4.7, 1.35, "f7e8c4"),
            (3.3, 0.63, 2.4, 0.46, "d4ae87"),
            (-0.3, 3.95, 3.1, 0.67, "fff0cc"),
            (5.1, 3.0, 1.7, 1.5, "e9b992"),
        ]:
            for j in range(9):
                ang = r.random() * 6.28
                pts = [
                    v(
                        xc + sx * (0.6 + r.random() * 0.49) * math.cos(t),
                        0,
                        zc + sz * (0.55 + r.random() * 0.52) * math.sin(t),
                    )
                    for t in np.arange(22) * math.tau / 22 + ang
                ]
                d.glaze(
                    smooth([self.P(y) for y in pts], sub=3),
                    co,
                    0.055 + r.random() * 0.035,
                    1.7,
                )
        knots = [
            self.P(v(x, 0, 0.24 + 0.15 * math.sin(3 * x) + r.uniform(-0.05, 0.07)))
            for x in np.arange(-10, 8, 0.26)
        ]
        d.wet("wall", knots, ["b99f87", "75908d"], [0.48, 0.38], 53)
        # Spalled lime; soil works its way up from the curb in islands.
        for x0, z0, rad in [
            (-4.85, 0.65, 0.91),
            (-0.8, 0.44, 0.7),
            (4.41, 0.43, 1.05),
            (5.48, 1.87, 0.37),
            (1.8, 0.16, 0.44),
            (-3.95, 2.63, 0.26),
        ]:
            for j in range(int(rad * 100)):
                x = x0 + r.gauss(0, rad * 0.54)
                z = z0 + r.gauss(0, rad * 0.26)
                w = r.uniform(0.008, 0.12)
                h = w * r.uniform(0.21, 0.75)
                sp = self.P(v(x, 0, z))
                p = [
                    (
                        sp[0] + w * 97 * (0.38 + r.random() * 0.77) * math.cos(t),
                        sp[1] + h * 95 * (0.55 + r.random() * 0.59) * math.sin(t),
                    )
                    for t in np.arange(9) * math.tau / 9
                ]
                d.wash(
                    p,
                    r.choice(
                        ["c7a980", "c8ad93", "e5dabb", "bba88c", "f8e4c1", "cfaf94"]
                    ),
                    r.uniform(0.19, 0.50),
                    0.35,
                    1.5,
                    0.8,
                )
        # Partly revealed brick courses and thin cracks near exposed edges.
        for cx, cz, num in [
            (-4.85, 0.85, 4),
            (5.30, 0.56, 5),
            (3.68, 0.23, 4),
            (-0.43, 0.32, 4),
        ]:
            for j in range(num):
                x = cx + (j % 3) * 0.355 + (j // 3) * 0.15
                z = cz + (j // 3) * 0.125
                w = r.uniform(0.15, 0.34)
                self.wmark(
                    [
                        (x, z),
                        (x + w, z + 0.005),
                        (x + w + 0.005, z + 0.071),
                        (x + w * 0.65, z + 0.096),
                        (x + 0.08, z + 0.102),
                        (x - 0.01, z + 0.07),
                    ],
                    r.choice(["bd9279", "c6a087", "c19b7d"]),
                    0.37,
                )
                self.wpen(
                    [
                        (x, z + 0.083),
                        (x + w * 0.45, z + 0.097),
                        (x + w * 0.8, z + 0.091),
                    ],
                    "eaddbf",
                    1.2,
                    0.78,
                )
        for x, z, ln in [
            (-3.42, 3.18, 0.62),
            (-4.23, 0.95, 0.31),
            (3.46, 0.88, 0.43),
            (4.38, 2.33, 0.25),
            (1.89, 3.64, 0.29),
        ]:
            pts = [(x, z)]
            dx = x
            for j in range(7):
                dx += r.uniform(-0.068, 0.042)
                pts.append((dx, z - ln * (j + 1) / 7))
            self.wpen(pts, "907b69", 0.87, 0.51)
            self.wpen(
                [
                    pts[3],
                    (pts[3][0] + 0.063, pts[3][1] - 0.029),
                    (pts[3][0] + 0.089, pts[3][1] - 0.08),
                ],
                "907b69",
                0.53,
                0.62,
            )
        self.door()
        # A worn skirting assembled from unequal fragments.
        x = -8
        while x < 7.5:
            w = r.uniform(0.48, 1.27)
            z = r.uniform(0.095, 0.125)
            self.wmark(
                [
                    (x, 0.0),
                    (x + w - 0.008, 0),
                    (x + w - 0.002, z),
                    (x + 0.04, z + 0.012),
                    (x, z - 0.005),
                ],
                r.choice(["b5ada0", "b3a99a", "c4b3a2", "b3ab96"]),
                0.76,
            )
            self.wpen(
                [(x - 0.01, z - 0.01), (x + 0.06, z + 0.01), (x + w * 0.73, z)],
                "857e71",
                1.03,
                0.73,
            )
            self.wpen([(x + 0.01, 0.015), (x + 0.03, z * 0.80)], "776e62", 1.15, 0.63)
            x += w

    def door(self):
        c, r = self.c, self.r
        l = c.left + 0.09
        right = c.right - 0.19
        bt = c.n * c.rise
        top = bt + 2.25
        # The high service door, paneled and recessed in stone jambs.
        self.wmark(
            [
                (l - 0.15, bt - 0.02),
                (right + 0.12, bt - 0.02),
                (right + 0.12, top + 0.14),
                (l - 0.15, top + 0.14),
            ],
            "cab89c",
        )
        self.wmark(
            [
                (l - 0.045, bt),
                (right + 0.047, bt),
                (right + 0.047, top),
                (l - 0.045, top),
            ],
            "51594e",
        )
        self.wmark(
            [
                (l + 0.035, bt + 0.02),
                (right - 0.032, bt + 0.02),
                (right - 0.032, top - 0.04),
                (l + 0.035, top - 0.04),
            ],
            "74857a",
        )
        for k in range(2):
            a = l + 0.07 + k * (right - l - 0.1) / 2
            b = a + (right - l - 0.14) / 2 - 0.025
            for z0, z1 in [(bt + 0.15, bt + 0.76), (bt + 0.91, bt + 1.90)]:
                self.wmark([(a, z0), (b, z0), (b, z1), (a, z1)], "566c62")
                self.wmark(
                    [
                        (a + 0.041, z0 + 0.045),
                        (b - 0.015, z0 + 0.045),
                        (b - 0.015, z1 - 0.032),
                        (a + 0.041, z1 - 0.032),
                    ],
                    "77887b",
                )
                self.wpen([(a, z0 + 0.005), (a, z1), (b, z1)], "3f554f", 1.5, 0.8)
                self.wpen(
                    [(a + 0.02, z0), (b, z0), (b, z1 - 0.02)], "abaf8f", 1.55, 0.84
                )
        self.wpen(
            [((l + right) / 2, bt + 0.012), ((l + right) / 2, top - 0.05)],
            "435345",
            1.8,
        )
        for j in range(49):
            x = r.uniform(l + 0.05, right - 0.04)
            z = r.uniform(bt + 0.05, bt + 2.17)
            self.wpen(
                [(x, z), (x + 0.003, z + r.uniform(0.024, 0.17))],
                r.choice(["536c62", "b6b497", "a8ad94"]),
                r.uniform(0.45, 1),
                0.54,
            )
        for k in range(7):
            z = bt + k * 0.38
            self.wpen(
                [(l - 0.145, z + 0.015), (l - 0.062, z), (l - 0.04, z + 0.011)],
                "948976",
                1,
                0.65,
            )
            self.wpen(
                [(right + 0.04, z + 0.034), (right + 0.119, z + 0.027)],
                "948976",
                0.85,
                0.56,
            )
        knob = self.P(v(right - 0.15, 0, bt + 0.83))
        self.d.dab(knob, 2.8, 5.3, "4d594d", -0.10)
        self.d.dab(knob + v(0.6, -1), 1.45, 2.1, "c5ae78")

    def ground(self):
        d, r = self.d, self.r
        L, H = self.P(v(-6, 0, 0)), self.P(v(6, 0, 0))
        s = (H[1] - L[1]) / (H[0] - L[0])
        b = L[1] - s * L[0]
        d.wash(
            [(-10, b - s * 10), (1290, b + s * 1290), (1290, 900), (-10, 900)],
            "cabfa8",
            1,
            0.28,
            1.65,
            0.7,
        )
        # Each flag has its own fitted, knocked corners. The courses follow the courtyard plane.
        y = 0.014
        j = 0
        while y < 9.3:
            deep = r.uniform(0.64, 1.05)
            x = -9 + r.uniform(-1.3, 0.1)
            while x < 9:
                w = r.uniform(0.97, 2.30)
                g = 0.012
                cs = r.uniform(0.022, 0.08)
                pp = [
                    (x + g + cs, y + g),
                    (x + w - 0.03, y + g + 0.009),
                    (x + w - g, y + 0.03),
                    (x + w - g, y + deep - cs),
                    (x + w - cs, y + deep - g),
                    (x + 0.023, y + deep - g),
                    (x + g, y + deep - 0.045),
                    (x + g, y + 0.041),
                ]
                co = r.choice(
                    [
                        "d9cbb1",
                        "ded3bc",
                        "d6c7b1",
                        "d6c7ae",
                        "cfc4b0",
                        "daceb9",
                        "d9cdb4",
                        "d6ccba",
                    ]
                )
                self.poly(
                    [v(a, b, 0) for a, b in pp],
                    co,
                    r.uniform(0.63, 0.98),
                    0.52,
                    1.5,
                    0.65,
                )
                # Partial dark and light lips, not ruled all the way round.
                if r.random() < 0.71:
                    self.line(
                        [
                            v(x + 0.06, y + deep, 0.002),
                            v(x + w * 0.36, y + deep + 0.002, 0.002),
                            v(x + w * r.uniform(0.55, 0.97), y + deep, 0.002),
                        ],
                        "7c776b",
                        r.uniform(0.65, 1.45),
                        r.uniform(0.38, 0.67),
                    )
                if r.random() < 0.75:
                    self.line(
                        [
                            v(x + 0.012, y + 0.04, 0),
                            v(x + 0.01, y + deep * r.uniform(0.22, 0.70), 0),
                        ],
                        "958575",
                        0.94,
                        0.64,
                    )
                if r.random() < 0.61:
                    self.line(
                        [v(x + 0.08, y + 0.008, 0), v(x + w * 0.62, y + 0.008, 0)],
                        "f4e6c8",
                        1.6,
                        0.83,
                    )
                for k in range(r.randint(0, 4)):
                    px = x + r.uniform(0.05, w - 0.05)
                    py = y + r.uniform(0.04, deep - 0.03)
                    self.line(
                        [
                            v(px, py, 0),
                            v(
                                px + r.uniform(0.035, 0.13),
                                py + r.uniform(-0.04, 0.03),
                                0,
                            ),
                        ],
                        "9c9282",
                        0.68,
                        0.65,
                    )
                x += w
            y += deep
            j += 1
        self.pools()

    def pools(self):
        d, r = self.d, self.r
        # Low depressions between flags, interrupting the seams. Turns mirror the shallow slope to drain.
        for cx, cy, rx, ry in [
            (2.5, 4.55, 1.94, 0.44),
            (-1.1, 4.55, 1.4, 0.26),
            (-0.05, 1.95, 1.74, 0.48),
            (4.2, 1.05, 1.4, 0.23),
            (-4.55, 2, 1.35, 0.54),
            (1, 6.7, 1.75, 0.31),
        ]:
            pp = []
            for q in np.arange(60) * math.tau / 60:
                corr = (
                    1
                    + 0.20 * math.sin(3 * q + cx)
                    + 0.13 * math.sin(7 * q + cy)
                    + r.uniform(-0.06, 0.06)
                )
                pp.append(
                    v(cx + rx * corr * math.cos(q), cy + ry * corr * math.sin(q), 0.002)
                )
            self.poly(pp, "a8bbb9", 0.49, 0.7, 1.9, 0.9)
            for k in range(22):
                x = cx + rx * r.uniform(-0.91, 0.83)
                y = cy + ry * r.uniform(-0.68, 0.78)
                a = self.P(v(x, y, 0.003))
                b = self.P(v(x + r.uniform(0.036, 0.44), y, 0.003))
                d.ink(
                    [a, b],
                    r.choice(["eeead4", "fbefd8", "b7c5bc", "bbc7c3"]),
                    r.uniform(1.2, 4.4),
                    r.uniform(0.28, 0.82),
                    0.44,
                )

    def shadow(self):
        d = self.d
        for surf, opacity in [("wall", 0.67), ("floor", 0.62)]:
            m = np.zeros((d.h, d.w), np.uint8)
            for poly in self.c.shadow(surf):
                pp = d.rough([self.P(q) for q in poly], 0.31)
                cv2.fillPoly(m, [np.int32(pp * d.s * 16)], 255, cv2.LINE_AA, 4)
            m = cv2.GaussianBlur(m, (0, 0), d.s * 0.63)
            f = (m.astype("f") / 255)[:, :, None]
            pix = d.img.astype("f")
            # Transparent neutralised indigo changes with the local colour passing through it.
            pc = color(self.pal["shadow_wall" if surf == "wall" else "shadow_paving"])
            mean = color("ead4af" if surf == "wall" else "d7ccb4")
            drift = d.large * 4.8 + d.tooth * 4 + d.grain * 0.64
            cv = pc + (pix - mean) * 0.49 + drift[:, :, None]
            a = (
                np.clip(opacity + 0.15 + 0.046 * d.large + 0.033 * d.tooth, 0.64, 0.92)[
                    :, :, None
                ]
                * f
            )
            d.img[:] = np.clip(pix * (1 - a) + cv * a, 0, 255)
            if surf == "wall":
                under = d.img.copy()
                ridge = [
                    self.P(
                        v(
                            x,
                            0,
                            0.49
                            + 0.14 * math.sin(x * 1.73)
                            + 0.093 * math.sin(x * 5.9),
                        )
                    )
                    for x in np.arange(-8, 8, 0.17)
                ]
                d.wet("wall", ridge, ["777384", "92a79d"], [0.52, 0.53], 52, 0.94)
                # Keep the settling pigment within the same cast silhouette.
                d.img[:] = np.clip(under * (1 - f) + d.img * f, 0, 255)
            # Wet floor holds a more open broken light. Window of reflection is clipped by the water.
            if surf == "floor":
                self.floor_shadow = m

    def drain(self):
        c, r, d = self.c, self.r, self.d
        dr = c.drain

        def point(x, y, z=0):
            return dr + v(x, y, z)

        def rect(l, t, rr, b, z, co):
            self.poly(
                [point(l, t, z), point(rr, t, z), point(rr, b, z), point(l, b, z)],
                co,
                1,
                0.5,
            )

        rect(-0.365, -0.276, 0.355, 0.278, 0.004, "968b76")
        rect(-0.322, -0.242, 0.318, 0.238, 0.006, "424b49")
        rect(-0.298, -0.218, 0.289, 0.216, 0.009, "786e5f")
        self.line(
            [
                point(-0.295, 0.215, 0.01),
                point(-0.295, -0.213, 0.01),
                point(0.281, -0.213, 0.01),
            ],
            "b6a285",
            1.7,
        )
        for i in range(7):
            x = -0.244 + i * 0.0795
            pp = [
                point(x + dx, y, 0.014)
                for dx, y in [
                    (0, -0.153),
                    (0.014, -0.176),
                    (0.047, -0.168),
                    (0.05, 0.137),
                    (0.04, 0.157),
                    (0.006, 0.157),
                ]
            ]
            self.poly(pp, "303e3e", 1, 0.27)
            self.line([pp[4], pp[5], pp[0]], "baa98d", 0.95, 0.91)
        for x in [-0.244, 0.241]:
            for y in [-0.192, 0.19]:
                p = self.P(point(x, y, 0.015))
                d.dab(p, 1.6, 0.86, "484b43", 0.12)
                d.dab(p + v(-0.32, -0.31), 0.78, 0.4, "d0b996")
        for j in range(36):
            x = r.uniform(-0.30, 0.27)
            y = r.choice([-0.198, 0.187]) + r.gauss(0, 0.01)
            p = self.P(point(x, y, 0.02))
            d.dab(p, r.uniform(0.35, 1.8), r.uniform(0.3, 0.68), "af7957", 0.3, 0.80)

    def stairs(self):
        d, r, c = self.d, self.r, self.c
        l, ri = c.left, c.right
        ht = c.n * c.rise

        def sp(y, z):
            return v(ri + 0.001, y, z)

        stair = c.stair()
        side = []
        for nm, j, p in stair:
            if nm == "side":
                side.extend([p[3], p[2]])
        side += [v(ri, c.land + c.n * c.run, 0), v(ri, 0, 0)]
        self.poly(side, "b8a78d", 1, 0.48, 2.0, 1.0)

        # Unequal sandstone blocks, with old mortar rubbed almost away between some courses.
        def ymax(z):
            return c.land + (c.n - math.floor(max(0, z - 0.0001) / c.rise)) * c.run

        zs = [0, 0.27, 0.59, 0.86, 1.20, 1.49, 1.79, 2.12, 2.41, 2.70, 2.98, 3.28]
        for z, z2 in zip(zs, zs[1:]):
            y = 0
            while y < ymax(z2) - 0.002:
                w = min(r.uniform(0.54, 1.18), ymax(z2) - y)
                if w < 0.021:
                    break
                pts = [
                    sp(y + 0.009, z + 0.009),
                    sp(y + w - 0.038, z + 0.01),
                    sp(y + w - 0.008, z + 0.031),
                    sp(y + w - 0.006, z2 - 0.012),
                    sp(y + 0.025, z2 - 0.006),
                    sp(y + 0.006, z2 - 0.035),
                ]
                self.poly(
                    pts,
                    r.choice(
                        [
                            "b4a38f",
                            "c9b699",
                            "ada08e",
                            "c4b199",
                            "cfbba3",
                            "baa48e",
                            "ae9c8d",
                        ]
                    ),
                    r.uniform(0.46, 0.9),
                    0.67,
                    1.9,
                    0.79,
                )
                if r.random() < 0.87:
                    self.line(
                        [
                            sp(y + 0.012, z + 0.019),
                            sp(y + w * 0.27, z + 0.012),
                            sp(y + w * r.uniform(0.47, 0.98), z + 0.009),
                        ],
                        "7f786e",
                        r.uniform(0.75, 1.25),
                        0.74,
                    )
                if r.random() < 0.80:
                    self.line(
                        [sp(y + w - 0.015, z + 0.02), sp(y + w - 0.004, z2 - 0.03)],
                        "81776c",
                        r.uniform(0.65, 1.25),
                        0.69,
                    )
                for k in range(r.randint(3, 9)):
                    qy = r.uniform(y, y + w)
                    qz = r.uniform(z + 0.026, z2 - 0.016)
                    self.line(
                        [
                            sp(qy, qz),
                            sp(
                                qy + r.uniform(0.013, 0.095),
                                qz + r.uniform(-0.02, 0.01),
                            ),
                        ],
                        r.choice(["917d70", "8e8273", "e0ccb0"]),
                        r.uniform(0.5, 1.4),
                        0.55,
                    )
                y += w
        # Narrow round-headed under-stair store. Jamb, masonry arch and battened door share one plane.
        mid = 1.10
        rad = 0.41
        spring = 1.03

        def arch(width, base, bot):
            return (
                [sp(mid - width, bot)]
                + [
                    sp(mid + math.cos(a) * width, base + math.sin(a) * width)
                    for a in np.linspace(math.pi, 0, 29)
                ]
                + [sp(mid + width, bot)]
            )

        self.poly(arch(rad + 0.11, spring, 0.015), "c6b298", 1, 0.74, 1.4)
        self.poly(arch(rad + 0.012, spring, 0.027), "777970", 1, 0.47, 1.4)
        self.poly(arch(rad - 0.038, spring, 0.031), "90948a", 1, 0.57, 1.55)
        for i in range(7):
            y = mid - rad + 0.067 + i * (2 * rad - 0.13) / 6
            zt = spring + math.sqrt(max(0, (rad - 0.036) ** 2 - (y - mid) ** 2))
            self.line([sp(y, 0.041), sp(y + 0.004, zt - 0.02)], "626e68", 1.1, 0.84)
            self.line(
                [sp(y + 0.014, 0.06), sp(y + 0.012, zt - 0.055)], "adae98", 0.9, 0.82
            )
        for angle in np.linspace(0.12, math.pi - 0.12, 8):
            self.line(
                [
                    sp(mid + rad * math.cos(angle), spring + rad * math.sin(angle)),
                    sp(
                        mid + (rad + 0.105) * math.cos(angle),
                        spring + (rad + 0.105) * math.sin(angle),
                    ),
                ],
                "827d71",
                1.15,
                0.79,
            )
        # A few darker hatch groups follow the inward turn of the recess and the foot of the flight.
        nr = random.Random(119)
        for y0, z0, num in [
            (0.47, 0.2, 8),
            (1.55, 1.20, 13),
            (0.19, 2.10, 6),
            (3.23, 0.82, 10),
            (2.8, 0.13, 16),
            (4.66, 0.33, 8),
            (1.88, 1.9, 7),
        ]:
            for k in range(num):
                y = y0 + k * 0.014 + nr.uniform(-0.008, 0.008)
                z = z0 + nr.uniform(-0.024, 0.024)
                L = nr.uniform(0.059, 0.157)
                self.line(
                    [sp(y, z), sp(y + 0.050, z + L * 0.70), sp(y + 0.064, z + L)],
                    "6f7168",
                    nr.uniform(0.51, 1.04),
                    0.66,
                    0.17,
                )
        for z in [0.29, 0.91]:
            self.poly(
                [
                    sp(mid + 0.31, z - 0.032),
                    sp(mid - 0.07, z - 0.024),
                    sp(mid - 0.13, z + 0.003),
                    sp(mid + 0.31, z + 0.033),
                ],
                "61716b",
                0.8,
                0.13,
            )
            for y in [mid + 0.27, mid, mid - 0.07]:
                d.dab(self.P(sp(y, z)), 0.75, 0.85, "4d5852")
        latch = self.P(sp(mid - 0.26, 0.62))
        d.ink(ellipse(latch, 1.7, 3.3, 0.15), "4b5951", 1.1)
        # Face, nosing and battered beds of every tread. No continuous outline around the flight.
        for j in range(c.n):
            a = 0.0 if j == 0 else c.land + j * c.run
            b = c.land + (j + 1) * c.run
            h = ht - j * c.rise
            p = [v(l, b, h - c.rise), v(ri, b, h - c.rise), v(ri, b, h), v(l, b, h)]
            self.poly(
                p, tint("b7a68f", "dac5a3", r.uniform(0.17, 0.86)), 1, 0.59, 1.8, 0.9
            )
            # Water propagates along beds. Pools cluster at the string end and beneath the nose.
            for k in range(6):
                x = r.uniform(l - 0.01, ri - 0.11)
                length = min(r.uniform(0.06, 0.64), ri - x)
                self.poly(
                    [
                        v(x, b, h - 0.022),
                        v(x + length, b, h - 0.031),
                        v(x + length * 0.78, b, h - 0.067 - r.random() * 0.046),
                        v(x + length * 0.34, b, h - 0.064),
                    ],
                    "8f897f",
                    r.uniform(0.12, 0.29),
                    0.92,
                )
            self.line(
                [
                    v(l + 0.01, b, h - 0.042),
                    v(l + 0.34, b, h - 0.040),
                    v(ri - 0.08, b, h - 0.044),
                ],
                "6a695f",
                r.uniform(1.1, 2.05),
                0.77,
            )
            self.line(
                [
                    v(l + 0.025, b, h - c.rise + 0.009),
                    v(l + r.uniform(0.30, 0.78), b, h - c.rise + 0.009),
                ],
                "8f8575",
                1.1,
                0.70,
            )
            if j in (0, 2, 5, 6, 7, 10, 13, 15):
                x = (l + ri) / 2 + r.uniform(-0.41, 0.36)
                self.line(
                    [
                        v(x, b, h - 0.048),
                        v(x - 0.014, b, h - 0.089),
                        v(x + 0.003, b, h - c.rise + 0.009),
                    ],
                    "847d6e",
                    0.94,
                    0.77,
                )
            top = [
                v(l, a, h),
                v(ri, a, h),
                v(ri + 0.024, b + 0.045, h),
                v(l - 0.015, b + 0.045, h),
            ]
            self.poly(
                top,
                r.choice(["e8dabe", "eee1c5", "e0d5bb", "e8d9bf"]),
                1,
                0.56,
                1.7,
                0.72,
            )
            self.poly(
                [top[3], top[2], top[2] + v(0, 0, -0.039), top[3] + v(0, 0, -0.038)],
                "c6b599",
                1,
                0.45,
                1.8,
                0.7,
            )
            self.poly(
                [top[1], top[2], top[2] + v(0, 0, -0.043), top[1] + v(0, 0, -0.048)],
                "908d82",
                1,
                0.48,
                1.4,
            )
            # Ragged, intermittent top highlights and dry reed marks.
            start = r.uniform(0.0, 0.19)
            end = r.uniform(0.58, 0.95)
            self.line(
                [
                    mix(top[3], top[2], start),
                    mix(top[3], top[2], 0.41),
                    mix(top[3], top[2], end),
                ],
                "fbefd1",
                r.uniform(1.5, 2.6),
                0.95,
                0.48,
            )
            self.line(
                [
                    top[3] + v(0, 0, -0.04),
                    mix(top[3], top[2], r.uniform(0.29, 0.7)) + v(0, 0, -0.039),
                ],
                "797669",
                1.3,
                0.77,
            )
            self.line(
                [top[2] + v(0, 0, -0.041), top[1] + v(0, 0, -0.041)],
                "62675f",
                1.35,
                0.82,
            )
            for k in range(r.randint(9, 18)):
                x = r.uniform(l + 0.02, ri - 0.10)
                y = r.uniform(a + 0.018, b)
                self.line(
                    [
                        v(x, y, h + 0.002),
                        v(
                            min(ri - 0.012, x + r.uniform(0.017, 0.13)),
                            y + r.uniform(-0.012, 0.013),
                            h + 0.002,
                        ),
                    ],
                    r.choice(["887f6c", "c0b395", "aa9c85", "f9efd5"]),
                    r.uniform(0.58, 1.45),
                    r.uniform(0.35, 0.78),
                )
            # An occasional nick exposes a dark aggregate in the pale nosing.
            for k in range(r.randint(1, 4)):
                x = r.uniform(l, ri - 0.06)
                # Old flakes take out different portions of a nose and occasionally expose the joint.
                nr = random.Random(9000 + j * 33 + k)
                width = nr.uniform(0.017, 0.09)
                depth = nr.uniform(0.004, 0.025)
                if nr.random() < 0.72:
                    self.poly(
                        [
                            v(x, b + 0.046, h),
                            v(x + width, b + 0.045, h),
                            v(x + width * 0.64, b + 0.045, h - depth * 0.61),
                            v(x + width * 0.26, b + 0.045, h - depth),
                        ],
                        "968b78",
                        0.71,
                        0.18,
                    )
            if j in (1, 4, 8, 11, 14, 15):
                nr = random.Random(712 + j)
                x0 = l + nr.uniform(0.09, 1.27)
                for k in range(nr.randint(5, 12)):
                    x = x0 + 0.019 * k + nr.uniform(-0.006, 0.006)
                    self.line(
                        [
                            v(x, b, h - 0.052),
                            v(x + 0.018, b, h - 0.065),
                            v(x + 0.025, b, h - nr.uniform(0.085, 0.122)),
                        ],
                        "7f786b",
                        nr.uniform(0.47, 0.91),
                        0.64,
                        0.16,
                    )
        for a, b, w in c.rail():
            self.line([a, b], "4e524b", w * 118 + 1.1, 0.97, 0.30)
            self.line(
                [a + v(0, 0, 0.012), b + v(0, 0, 0.012)], "777a68", w * 55, 0.90, 0.18
            )
            if abs(a[1] - b[1]) < 0.001:
                foot = self.P(a)
                d.dab(foot, 3.4, 1.4, "50564e", 0.08)
                self.line([a + v(0, 0, 0.034), a + v(0, 0, 0.085)], "3c4540", 5.2, 0.91)
                self.line([b - v(0, 0, 0.04), b - v(0, 0, 0.092)], "4b5146", 4.9, 0.95)
            else:
                self.line(
                    [
                        mix(a, b, 0.05) + v(0, 0, 0.017),
                        mix(a, b, 0.60) + v(0, 0, 0.018),
                    ],
                    "bbb99e",
                    1.0,
                    0.81,
                )
        # Seeping damp in the joints and sparse saxifrage at the foot of the stone.
        for cy in [0.32, 2.09, 2.64, 4.17, 5.70]:
            for k in range(14):
                x = ri + r.uniform(0.012, 0.075)
                y = cy + r.gauss(0, 0.082)
                h = r.uniform(0.025, 0.106)
                root = v(x, y, 0)
                end = root + v(r.uniform(-0.05, 0.07), r.uniform(-0.07, 0.06), h)
                self.line(
                    [root, mix(root, end, 0.6) + v(-0.018, 0, 0.012), end],
                    r.choice(["71806a", "728472", "827e65", "667766"]),
                    r.uniform(0.9, 1.9),
                    0.79,
                )
