"""The working figure and besom. Contours wrap the positions solved in geometry.Pose."""

import math, random
import numpy as np
from geometry import v, unit, mix, Pose
from paint import color, tint, smooth, ellipse


class Worker:
    def __init__(self, yard):
        self.y = yard
        self.d = yard.d
        self.P = yard.P
        self.ps = Pose(yard.c.base)
        self.r = random.Random(yard.param["seed"] + 20)
        self.s = np.linalg.norm(self.pr(v(0, 0, 1)) - self.pr(v(0, 0, 0))) / 112

    def pr(self, p):
        return self.P(self.ps.base + p * v(-1, 1, 1))

    def form(self, points, co, edge=None, w=1):
        pp = smooth(points, sub=5)
        self.d.wash(pp, co, 1, 0.28, 1.24, 0.62)
        if edge:
            self.d.ink(np.vstack([pp, pp[0]]), edge, w, 0.78, 0.21, 0.5)

    def line(self, p, co, w=1, a=1):
        self.d.ink(smooth(p, False, 4), co, w * self.s, a, 0.20)

    def local(self, orig, points, co, edge=None, w=1):
        self.form([orig + v(x, y) * self.s for x, y in points], co, edge, w)

    def leg(self, i):
        ps = self.ps
        d = self.d
        q = self.s
        h, k, a = [self.pr(x[i]) for x in [ps.hip, ps.knee, ps.ank]]

        def o(p, x, y):
            return p + v(x, y) * q

        main = ["59676b", "48575c"][i]
        shadow = ["454f54", "34494e"][i]
        leg = [
            o(h, -12, -4),
            o(h, 8, -7),
            o(h, 15, 4),
            o(k, 8, -8),
            o(k, 8.4, 2),
            o(mix(k, a, 0.63), 8, 0),
            o(a, 8.5, -3),
            o(a, 5, 1),
            o(a, -6, 0.7),
            o(a, -8.2, -1.4),
            o(mix(k, a, 0.42), -7, 1.0),
            o(k, -8, -1),
            o(k, -7, -8),
        ]
        self.form(leg, main, shadow, 0.93)
        pp = [
            o(h, 7, 3),
            o(h, 13, 3),
            o(k, 7, -6),
            o(k, 7.5, 2),
            o(a, 6, -2),
            o(a, 1, -2),
            o(k, 1, 3),
            o(k, 2, -6),
        ]
        self.d.brush(pp, shadow, 0.64, 0.39)
        self.line([o(k, -6, -3), o(k, -1, -6), o(k, 4, -7)], "92928c", 1.2, 0.82)
        self.line([o(k, -5, -0.8), o(k, -0.8, -2.5), o(k, 3, -2.2)], shadow, 0.92, 0.85)
        self.local(
            a,
            [(-8, -4), (-2, -2), (7, -4.6), (8, -1.5), (2, 0.9), (-6.5, 0.7)],
            "777e75",
            shadow,
            0.63,
        )
        shoe = [
            (-6, -0.1),
            (-1, 1.2),
            (5, -1.6),
            (6.8, 0.4),
            (7.7, 6.4),
            (5.3, 9),
            (0, 9.7),
            (-2.5, 8.1),
            (-6.8, 8.7),
            (-14, 8.2),
            (-16.7, 6.4),
            (-15.6, 3.8),
            (-10.3, 2),
        ]
        self.local(a, shoe, "454943", "36403e", 0.92)
        self.line(
            [o(a, -15, 6.7), o(a, -10, 7.3), o(a, -4, 7.2), o(a, -0.5, 6)],
            "938b74",
            0.85,
            0.93,
        )
        self.line([o(a, -11, 3.8), o(a, -7, 2.6), o(a, -4, 2.3)], "7c8275", 1.25, 0.75)

    def body(self):
        ps = self.ps
        q = self.s
        d = self.d
        h = self.pr((ps.hip[0] + ps.hip[1]) * 0.5)
        s = self.pr((ps.sh[0] + ps.sh[1]) * 0.5)
        head = self.pr(v(0.42, 0, 1.52))
        o = lambda p, x, y: p + v(x, y) * q
        # Garment extends around both shoulders, across the back, down to the working hip.
        tunic = [
            o(s, -12, -2),
            o(s, -7, -9),
            o(s, 1, -10),
            o(s, 14, -5),
            o(s, 18, 4),
            o(mix(s, h, 0.60), 15, 0),
            o(h, 15, -1),
            o(h, 16, 11),
            o(h, 6, 15),
            o(h, -12, 12),
            o(h, -16, 5),
            o(h, -11, -9),
            o(s, -6, 15),
        ]
        self.form(tunic, "a7b9aa", "596e68", 1.0)
        self.d.brush(
            [
                o(s, 3, -7),
                o(s, 15, -3),
                o(s, 18, 10),
                o(h, 12, 2),
                o(h, 4, 7),
                o(mix(s, h, 0.58), 1, -3),
            ],
            "688a82",
            0.61,
            0.42,
        )
        self.d.brush(
            [o(s, -8, -4), o(s, -2, -7), o(s, 6, 1), o(s, 8, 13), o(s, 2, 9)],
            "d6d4bb",
            0.75,
            0.26,
        )
        for a, b, cv in [(0.31, 0.47, -4), (0.54, 0.63, 7), (0.48, 0.74, 11)]:
            self.line(
                [
                    o(mix(s, h, a), -5, 0),
                    o(mix(s, h, (a + b) * 0.5), cv * 0.5, 1),
                    o(mix(s, h, b), cv, 0),
                ],
                "728a7f",
                1,
                0.71,
            )
        # Apron is tied around the waist, falls against the front thigh, with uneven hem.
        waist = mix(s, h, 0.60)
        ap = self.y.pal["apron"]
        self.form(
            [
                o(waist, -13, 2),
                o(waist, -6, 0),
                o(waist, 9, -2),
                o(waist, 13, -3),
                o(h, 11, 3),
                o(h, 12, 14),
                o(h, 15, 27),
                o(h, 8, 28),
                o(h, 1, 26),
                o(h, -8, 29),
                o(h, -18, 25),
                o(h, -21, 23),
                o(h, -18, 11),
                o(h, -15, 4),
            ],
            ap,
            "344f53",
            1,
        )
        self.d.brush(
            [
                o(waist, -10, 4),
                o(waist, -6, 3),
                o(h, -7, 2),
                o(h, -12, 23),
                o(h, -18, 23),
                o(h, -16, 10),
            ],
            "6b8b8a",
            0.65,
            0.31,
        )
        self.d.brush(
            [
                o(waist, 3, 1),
                o(waist, 8, 0),
                o(h, 5, 12),
                o(h, 8, 26),
                o(h, 2, 26),
                o(h, -2, 12),
            ],
            "244d58",
            0.82,
            0.44,
        )
        self.line(
            [
                o(waist, -12, 3),
                o(waist, -3, 2.7),
                o(waist, 8, -0.5),
                o(waist, 14, -2.4),
            ],
            "91a49a",
            2.5,
            0.85,
        )
        self.line(
            [o(h, -19, 21), o(h, -10, 25), o(h, 0, 23), o(h, 11, 25)],
            "91a39a",
            0.83,
            0.83,
        )
        self.line([o(waist, -3, 5), o(h, -7, 4), o(h, -11, 16)], "7d9892", 0.65, 0.83)
        self.line([o(waist, 4, 4), o(h, 0.4, -1), o(h, 1.1, 4)], "264c59", 1, 0.83)
        # The pocket sags toward the outer seam.
        self.form(
            [o(h, -1, 0.5), o(h, 8, -1.8), o(h, 9, 7), o(h, 6, 10), o(h, 1, 10.5)],
            "507881",
        )
        self.line([o(h, -2, 0.5), o(h, 3, 0.4), o(h, 8, -1.1)], "b0b8a6", 1.03, 0.79)
        self.line(
            [o(waist, 12, -2), o(waist, 18, 0), o(waist, 21, 6), o(waist, 17, 11)],
            "3f6269",
            2.7,
            0.93,
        )
        self.line(
            [
                o(waist, 12, -2),
                o(waist, 17, -4),
                o(waist, 21, -2.2),
                o(waist, 16, -0.5),
            ],
            "577c7b",
            2.15,
            0.95,
        )
        # Neck and collar on the shoulder mass, the nape going up into the hair.
        self.form(
            [
                o(head, -1, 8),
                o(head, 7, 7),
                o(head, 12, 4),
                o(head, 12, 11),
                o(s, 2, -8),
                o(s, 5, -4),
                o(s, 1, -0.3),
                o(s, -7, -3),
                o(head, 1, 14),
            ],
            "bb8d73",
            "786d60",
            0.87,
        )
        self.form(
            [
                o(s, -8, -5),
                o(s, -5, -8),
                o(s, 2, -7),
                o(s, 6, -4),
                o(s, 2, 0.2),
                o(s, -0.7, -1),
                o(s, -4, 1.8),
            ],
            "d0ccad",
            "778a7e",
            0.80,
        )

    def face(self):
        q = self.s
        h = self.pr(v(0.42, 0, 1.52))
        d = self.d
        line = lambda pp, co, w=0.85, a=1: self.line(
            [h + v(x, y) * q for x, y in pp], co, w, a
        )
        self.local(
            h,
            [
                (-8, -9),
                (-3, -14),
                (7, -12),
                (12, -5),
                (10, 3),
                (7, 10),
                (2, 12),
                (-1, 14),
                (-5, 13.2),
                (-5.7, 11),
                (-8.2, 10.3),
                (-8, 8.7),
                (-10.2, 7.6),
                (-9.4, 5.2),
                (-13.6, 4.9),
                (-14, 3.2),
                (-11.1, -0.2),
                (-10.7, -3.6),
            ],
            "d6ab8b",
            "635e55",
            0.94,
        )
        self.local(
            h,
            [
                (-3, -7),
                (4, -9),
                (10, -5),
                (8, 1),
                (5.8, 4),
                (4.5, 8.3),
                (0, 11.8),
                (-4.6, 12),
                (-2, 8.8),
                (-1.8, 5.1),
                (-4.8, 2.7),
            ],
            "c19477",
        )
        line([(-10.7, -3.9), (-8.1, -4.6), (-4.7, -3.6)], "6f6259", 1.25)
        line([(-10.3, -1.6), (-8.4, -1.3), (-6.4, -2)], "4c514c", 1.04)
        line([(-12.5, 4.7), (-10.5, 4.5), (-9.3, 3.7)], "936f5d", 0.76)
        line([(-8.8, 8.4), (-6.8, 8.0), (-4.8, 7.6)], "925e55", 0.89)
        line([(-6.3, 11.8), (-3.4, 11.7), (-1, 10.7)], "e7c3a0", 1.0)
        line([(-5.5, 2.8), (-2.7, 2.7), (-1.3, 2)], "ae8873", 0.65)
        self.local(
            h,
            [
                (2, -8),
                (9, -9),
                (14, -3),
                (13, 4),
                (10, 7),
                (8.3, 4.2),
                (8.5, 0.8),
                (6, 1.1),
                (5, -1),
                (2, -2),
            ],
            "666d61",
        )
        self.local(
            h,
            [(5.8, -0.7), (7.6, -1.2), (9, 0.8), (8.1, 3.6), (6.1, 5), (4.7, 3.4)],
            "cfa586",
        )
        line([(6.2, -0.1), (7.6, 1.1), (6.1, 3.1)], "926f59", 0.75)
        # Rolled indigo/madder kerchief. Several folds narrow into the knot above the nape.
        self.local(
            h,
            [
                (-12.4, -6.7),
                (-11.7, -11.9),
                (-7.4, -16.2),
                (-0.7, -17.7),
                (7.1, -15.7),
                (12.8, -10),
                (13.7, -4.2),
                (11.1, -0.7),
                (5.6, -4.5),
                (0.3, -7.5),
                (-5.3, -8.1),
            ],
            "a85c4b",
            "674f46",
            0.97,
        )
        self.local(
            h,
            [
                (-11.2, -9.8),
                (-5, -15.2),
                (0.6, -16.2),
                (7.2, -13.1),
                (4.2, -12.3),
                (-1.3, -13.1),
                (-8.7, -9.8),
            ],
            "ce8a69",
        )
        line(
            [(-11, -8.6), (-5.7, -10.4), (0.8, -9.6), (6.4, -6.3), (10.7, -3.1)],
            "e1b388",
            1.25,
        )
        line([(-1.2, -15.3), (5.5, -12), (8.7, -7.6)], "845145", 0.95)
        self.local(
            h,
            [
                (10.8, -5.7),
                (15.1, -6.3),
                (17.4, -4.4),
                (16.4, -1.6),
                (13.5, -0.3),
                (10.2, -2.3),
            ],
            "8c5146",
            "775145",
            0.65,
        )
        self.local(
            h,
            [
                (13.7, -1.6),
                (18.2, 1.7),
                (20.6, 7.8),
                (17.4, 6.6),
                (15.3, 7),
                (15.7, 3.5),
            ],
            "b86d55",
        )
        line([(-9.9, -7.1), (-8.9, -5.3), (-6.2, -6.6), (-4.5, -6.3)], "b4b3a1", 1.45)

    def arm(self, i):
        q = self.s
        ps = self.ps
        d = self.d
        a, b, c = [self.pr(x[i]) for x in (ps.sh, ps.elbow, ps.hand)]
        u = unit(b - a)
        n = v(-u[1], u[0])
        u2 = unit(c - b)
        n2 = v(-u2[1], u2[0])
        o = lambda a, x, y: a + v(x, y) * q
        # One sleeve around deltoid and elbow; a rolled cuff hides only the forearm root.
        root = a - u * 4.0 * q
        cu = b - u * 1.5 * q
        self.form(
            [
                root + n * 5 * q,
                a + n * 8.1 * q,
                mix(a, b, 0.50) + n * 7.3 * q,
                cu + n * 6.5 * q,
                b + u * 1.6 * q + n * 2 * q,
                b + u * 1.2 * q - n * 5.9 * q,
                mix(a, b, 0.64) - n * 7.2 * q,
                a - n * 8.7 * q,
                root - n * 4 * q,
            ],
            ["859e96", "c1c9b5"][i],
            "61786f",
            0.92,
        )
        d.brush(
            [
                a + n * 5 * q,
                mix(a, b, 0.47) + n * 7 * q,
                cu + n * 6.1 * q,
                cu + n * 2 * q,
                mix(a, b, 0.45) + n * 1.7 * q,
            ],
            ["798c7d", "9daa98"][i],
            0.77,
            0.24,
        )
        self.line(
            [
                a - n * 5 * q,
                mix(a, b, 0.36) - n * 4.2 * q,
                mix(a, b, 0.67) - n * 5.5 * q,
            ],
            "d7d8c0",
            1.2,
            0.81,
        )
        wrist = c - u2 * 2.93 * q
        self.form(
            [
                b - u2 * 2.7 * q + n2 * 3.8 * q,
                b + n2 * 5.2 * q,
                mix(b, wrist, 0.32) + n2 * 5.1 * q,
                mix(b, wrist, 0.76) + n2 * 3.5 * q,
                wrist + n2 * 2.8 * q,
                wrist - n2 * 2.7 * q,
                mix(b, wrist, 0.45) - n2 * 3.8 * q,
                b - n2 * 4.1 * q,
            ],
            ["bd8c70", "d2a486"][i],
            "866e5e",
            0.78,
        )
        self.line(
            [
                b + n2 * 3.5 * q,
                mix(b, c, 0.38) + n2 * 4.2 * q,
                mix(b, c, 0.78) + n2 * 2.9 * q,
            ],
            "e1bb96",
            1.35,
            0.83,
        )
        self.form(
            [
                cu - u * 3.6 * q + n * 6.5 * q,
                cu - u * 4 * q - n * 6.3 * q,
                cu - n * 6.8 * q,
                cu + u * 2 * q - n * 4.8 * q,
                cu + u * 1.4 * q + n * 6 * q,
            ],
            ["bec6b1", "d6d9c2"][i],
            "667e73",
            0.82,
        )

    def broom(self):
        ps = self.ps
        q = self.s
        d = self.d
        r = self.r
        a = self.pr(ps.end)
        b = self.pr(ps.tie)
        n = unit(v(-(a - b)[1], (a - b)[0]))
        self.form(
            [a + n * 1.75 * q, a - n * 1.7 * q, b - n * 2.30 * q, b + n * 2.4 * q],
            "aa835e",
            "675d4d",
            0.81,
        )
        self.line(
            [a + n * 0.70 * q, mix(a, b, 0.52) + n * 0.90 * q, b + n * 0.9 * q],
            "d7b68a",
            1,
            0.80,
        )
        # Flexible birch/twig fan. The longer twigs ride along the stone before lifting.
        head = self.pr(ps.tip)
        br = []
        for j in range(76):
            f = (j + r.random()) / 76
            end = ps.tip + v(
                -0.135 + 0.35 * f, -0.095 + 0.16 * f + r.uniform(-0.035, 0.035), 0
            )
            # Tips that exceed the unloaded length bend horizontally against the floor.
            lay = r.uniform(0.018, 0.12) * (f * 0.8 + 0.35)
            contact = end + v(lay, r.uniform(-0.035, 0.04), 0.003)
            anchor = ps.tie + v((f - 0.5) * 0.060, 0, 0.035 + r.uniform(-0.012, 0.010))
            mid = mix(anchor, end, 0.57) + v(-0.018, 0.016, 0.016)
            ps2 = [
                self.pr(anchor),
                self.pr(mid),
                self.pr(end + v(-0.010, 0, 0.008)),
                self.pr(contact),
            ]
            br.append(ps2)
        self.form(
            [
                br[0][0],
                br[0][1],
                br[0][2],
                br[7][-1],
                br[40][-1],
                br[-1][-1],
                br[-1][1],
                br[-1][0],
            ],
            "af946a",
        )
        for pts in br:
            self.line(
                pts,
                r.choice(
                    [
                        "7f745a",
                        "a1895e",
                        "d7bb88",
                        "baa071",
                        "95815d",
                        "d1b488",
                        "b9a27a",
                    ]
                ),
                r.uniform(0.42, 1.37),
                r.uniform(0.72, 1),
            )
        for tt in [0.03, 0.105, 0.16]:
            x = mix(br[0][0], br[0][1], tt + 0.03)
            y = mix(br[-1][0], br[-1][1], tt + 0.03)
            self.line(
                [x - v(0.4, 0), mix(x, y, 0.5) + v(0, 1.1), y + v(0.9, 0.1)],
                "5c6558",
                1.44,
                0.98,
            )

    def hands(self):
        q = self.s
        ps = self.ps
        for i in range(2):
            c = self.pr(ps.hand[i])
            origin = c
            # The backs of the long fingers flatten on the far edge of the
            # stick; the flexed thumb comes across the visible knuckle plane.
            outline = [
                (-3.4, -3.0),
                (-2.3, -4.1),
                (0.5, -4.0),
                (1.8, -3.2),
                (3.4, -2.6),
                (4.4, -0.1),
                (4.0, 2.2),
                (2.0, 3.6),
                (-0.2, 2.7),
                (-1.2, 1.45),
                (-3.8, 0.4),
                (-4.17, -0.7),
                (-3.8, -1.5),
            ]
            self.local(origin, outline, ["c79c80", "d9af8c"][i], "7c695a", 0.73)
            self.local(
                origin,
                [
                    (1.4, -3.1),
                    (2.8, -2.9),
                    (3.5, -1.2),
                    (3.6, 0.3),
                    (2.4, 0.8),
                    (1.4, -0.2),
                    (0.4, -1.5),
                    (-0.5, -2.1),
                ],
                "e4bc99",
                "a7866d",
                0.44,
            )
            for j in range(2):
                self.line(
                    [
                        c + v(-3, -1.9 + j * 1.9) * q,
                        c + v(-0.75, -0.82 + j * 2) * q,
                        c + v(0.84, -0.67 + j * 1.9) * q,
                    ],
                    "a17e66",
                    0.68,
                    0.86,
                )
            self.line(
                [c + v(0.4, -3.2) * q, c + v(2.0, -1.1) * q, c + v(3, 0) * q],
                "eed0a8",
                0.99,
                0.86,
            )

    def draw(self):
        self.leg(0)
        self.leg(1)
        self.body()
        self.arm(0)
        self.arm(1)
        self.face()
        self.broom()
        self.hands()
