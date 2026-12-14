"""Anatomical silhouettes, visible planes and lithographic crayon marks."""

from functools import lru_cache
import math
import random
import numpy as np
from geometry import BODY, NECKS, HEAD, TAIL, POLL, CHAINS, leg, curve, head_coords, world
from plate import blend

# The live contour is carried through rump, abdominal sling and breast.
BARREL = [
    """M 12 67 C 15 57 22 49 32 45 Q 46 38 59 43 C 82 51 95 53 110 48 Q 122 42 133 38
 Q 145 38 151 53 C 157 68 159 81 148 94 Q 144 101 135 106 Q 133 109 129 110
 C 118 108 107 112 93 111 Q 70 111 57 101 Q 50 100 45 108 Q 38 115 27 108
 C 15 102 8 82 12 67 Z""",
    """M 13 69 C 16 56 24 47 37 43 Q 49 38 63 45 C 80 53 104 53 122 44 Q 130 40 140 39
 Q 152 41 155 62 C 160 78 153 93 141 101 Q 132 109 124 106 C 99 116 75 111 58 99
 Q 51 98 46 105 Q 40 110 31 107 C 18 101 10 85 13 69 Z""",
    """M 13 66 C 17 52 27 45 41 41 C 56 39 67 48 80 51 Q 103 54 121 44 Q 137 35 147 44
 C 156 54 158 76 151 89 Q 144 101 134 104 C 108 112 85 113 64 103 Q 56 98 50 102
 Q 43 112 34 109 C 15 102 10 83 13 66 Z""",
]


@lru_cache(maxsize=2048)
def path(s):
    return curve(s)


class Horse:
    def __init__(self, plate, cam, anchor, i, ink, seed):
        self.plate = plate
        self.cam = cam
        self.anchor = anchor
        self.i = i
        self.ink = ink
        self.rng = random.Random(seed + 1337 * i)
        self.parts = []

    def proj(self, p, side=0):
        pt = np.array(p)
        # Legs turn gradually from the shared shoulder/hip to their offset
        # footprints. This keeps the overlapping roots inside the breast.
        depth = side * np.clip((pt[:, 1] - 80) / 32, 0, 1) if side != 0 else 0
        return self.cam.project(world(p, self.anchor, depth))

    def shape(self, p, c, side=0, face=False):
        p = path(p) if isinstance(p, str) else np.asarray(p)
        if face:
            p = head_coords(p, self.i)
        self.plate.poly(self.proj(p, side), c)

    def hair(self, p, width, c, side=0, face=False, profile=None):
        p = path(p) if isinstance(p, str) else np.asarray(p)
        if face:
            p = head_coords(p, self.i)
        q = self.proj(p, side)
        scale = np.linalg.norm(
            self.proj([[90, 80], [90, 81]], side)[1] - self.proj([[90, 80], [90, 81]], side)[0]
        )
        self.plate.brush(
            q, np.array(profile if profile else [0.15, 0.95, 0.82, 0.15]) * width * scale, c
        )

    def base(self):
        i = self.i
        ink = self.ink
        dark = blend(ink, (26, 33, 39), 0.65)
        far = blend(ink, (129, 124, 107), 0.30)
        for k, ch in enumerate(CHAINS[i][:2]):
            self.shape(leg(ch, k == 0), far, 0.22)
        self.shape(TAIL, dark, 0.02)
        for k, ch in enumerate(CHAINS[i][2:]):
            q = leg(ch, k == 0)
            if k == 1:
                q[:, 0] -= 4.7 * np.clip((108 - q[:, 1]) / 32, 0, 1)
            self.shape(q, ink, -0.21)
        self.shape(BARREL[i], ink)
        self.shape(NECKS[i], ink)
        self.shape(HEAD, ink, face=True)

    def shadow(self):
        # Diffuse contact pool from the projected opaque chest/body and hoof soles.
        body = world(path(BARREL[self.i]), self.anchor)
        projected = body.copy()
        projected[:, :2] += body[:, 2, None] * np.array([0.21, -0.14])
        projected[:, 2] = 0
        xy = self.cam.project(projected)
        center = xy.mean(axis=0)
        b = self.cam.project(
            [[self.anchor[0], self.anchor[1], 0], [self.anchor[0], self.anchor[1] - 0.39, 0]]
        )
        wy = abs(b[1, 1] - b[0, 1])
        x0, x1 = xy[:, 0].min() - 9, xy[:, 0].max() + 10
        for j in range(95):
            x = self.rng.uniform(x0, x1)
            u = 2 * (x - x0) / (x1 - x0) - 1
            y = center[1] + self.rng.gauss(0, wy * 0.36) * max(0.2, 1 - u * u) - u * 5
            self.plate.line(
                [(x, y), (x + self.rng.uniform(2, 13), y - 0.4)],
                self.rng.choice(
                    [(154, 145, 114), (160, 149, 116), (143, 141, 116), (178, 163, 126)]
                ),
                self.rng.uniform(0.3, 1.3),
            )

    def finish(self):
        i = self.i
        P = self.plate
        ink = self.ink
        r = self.rng
        deep = blend(ink, (21, 30, 36), 0.83)
        lit = [(103, 107, 104), (177, 130, 88), (131, 143, 136)][i]
        shadow = blend(ink, (32, 38, 41), 0.49)
        mids = blend(ink, lit, 0.48)

        def rub(s, w, light, side=0, face=False):
            self.hair(s, w, light, side, face)

        # Distinct longer planes across the barrel, lower haunch and shoulder.
        self.shape(
            "M 17 69 Q 24 49 39 46 C 50 42 57 46 68 50 Q 58 50 53 55 C 40 56 25 73 18 87 Q 14 82 17 69 Z",
            blend(ink, lit, 0.48),
        )
        self.shape(
            "M 19 83 Q 31 59 44 57 C 56 55 61 57 69 60 Q 58 60 54 68 Q 43 76 42 89 Q 40 98 33 103 L 28 103 Q 33 88 40 77 Q 26 88 23 96 Q 17 94 19 83 Z",
            blend(ink, lit, 0.23),
        )
        self.shape(
            "M 54 95 Q 69 101 88 102 Q 106 103 119 94 Q 123 91 128 83 Q 125 99 115 105 C 92 113 67 106 54 99 Z",
            shadow,
        )
        self.shape(
            "M 119 52 Q 132 45 145 44 Q 140 55 133 67 Q 124 83 120 97 Q 115 99 110 102 Q 113 89 115 80 Q 116 68 119 52 Z",
            blend(ink, lit, 0.35),
        )
        self.shape(
            "M 133 72 Q 145 61 150 51 Q 155 70 149 84 Q 146 94 137 99 L 128 103 Q 129 88 133 72 Z",
            shadow,
        )
        # The marks arise from authored muscular flow lines; vary their length
        # and pressure, leaving adjacent quiet planes of liquid tusche.
        families = [
            ("M 18 80 C 20 58 40 41 59 48", 25, 2.7, 2.3),
            ("M 21 91 C 30 85 34 65 51 61", 25, 3.8, 2.4),
            ("M 31 104 C 40 96 43 80 59 71", 23, 3.3, 2.3),
            ("M 55 51 Q 83 65 111 54", 21, 1.1, 2.3),
            ("M 56 62 C 72 55 98 59 112 54", 19, 2.6, 2.6),
            ("M 67 89 C 83 103 103 105 116 96", 25, 3.0, 2.0),
            ("M 115 95 C 121 79 121 63 139 48", 36, 2.8, 3.1),
            ("M 127 96 Q 141 85 149 68", 20, 1.6, 2.5),
        ]

        def flow(s, n, sx, sy, brightness=0.66, face=False):
            base = path(s)
            for j in range(n):
                count = len(base)
                start = r.randrange(max(1, count // 2))
                end = r.randint(min(count, start + 3), count)
                q = base[start:end].copy()
                if len(q) < 2:
                    continue
                q[:, 0] += r.gauss(0, sx)
                q[:, 1] += r.gauss(0, sy)
                tone = (
                    blend(ink, lit, r.uniform(0.11, brightness))
                    if r.random() > 0.26
                    else blend(ink, deep, r.uniform(0.2, 0.8))
                )
                self.hair(q, r.uniform(0.25, 1.17), tone, face=face)

        for fam in families:
            flow(*fam)
        # Cross-rubs across the broad ribcage go on at low pressure. They
        # peter out well before the crisp mane and soft belly turn.
        for j in range(138):
            x = r.uniform(55, 114)
            cy = 72 + 3 * math.sin(x * 0.04)
            y = r.gauss(cy, 8.2)
            if not 55 < y < 94:
                continue
            dx = r.uniform(3, 16)
            dy = -r.uniform(1, 9)
            val = 0.18 + 0.55 * max(0, 1 - ((x - 87) / 34) ** 2 - ((y - 68) / 24) ** 2)
            tint = blend(ink, lit, val * r.uniform(0.12, 0.52))
            rub(f"M {x-dx/2} {y-dy/2} Q {x+1} {y+1} {x+dx/2} {y+dy/2}", r.uniform(0.48, 2.1), tint)
        # Two neck muscles splay from the point of the shoulder. Their upper
        # track and lower sweep differ for listening, walking, and reaching.
        upper = [
            "M 138 48 Q 154 21 177 12",
            "M 137 48 C 155 43 178 30 192 28",
            "M 139 48 Q 172 53 205 40",
        ][i]
        lower = [
            "M 139 77 Q 151 52 170 33",
            "M 136 80 Q 157 54 189 42",
            "M 137 81 Q 162 56 200 52",
        ][i]
        rub(upper, 9, blend(ink, lit, 0.27))
        rub(lower, 4, blend(ink, lit, 0.37))
        flow(upper, 40, 2.1, 2.7, 0.69)
        flow(lower, 29, 1.9, 2.7, 0.60)
        for k, ch in enumerate(CHAINS[i][2:]):
            p = np.array(ch)
            x, y = p[1]
            x2, y2 = p[2]
            x3, y3 = p[3]
            xh, yh = p[4]
            rub(f"M {x-3} {y+1} Q {x-5} {y+5} {x2-2} {y2-1}", 3, blend(ink, lit, 0.42), -0.21)
            rub(
                f"M {x2-1} {y2+4} Q {(x2+x3)/2-2} {(y2+y3)/2} {x3-2} {y3-2}",
                1.8,
                blend(ink, lit, 0.66),
                -0.21,
            )
            self.shape(
                f"M {xh-4} {yh-6} L {xh+3} {yh-7} L {xh+6} {yh-.2} L {xh-5} {yh-.9} Z", deep, -0.21
            )
            rub(f"M {xh-4} {yh-5} Q {xh-2} {yh-6} {xh+2} {yh-6}", 1, blend(ink, lit, 0.8), -0.21)
        # Facial planes on each horse are drawn in the poll frame.
        self.shape(
            "M -11 18 Q -8 8 -1 6 Q 2 2 8 4 L 9 11 Q 1 12 -3 17 Q -7 24 -8 27 Q -12 25 -11 18 Z",
            blend(ink, lit, 0.53),
            face=True,
        )
        self.shape(
            "M 13 5 Q 18 7 18 14 Q 19 24 27 38 L 23 41 Q 18 31 14 27 L 9 19 Z",
            blend(ink, lit, 0.57),
            face=True,
        )
        self.shape(
            "M -9 25 Q -4 28 1 24 Q 5 19 7 18 Q 7 28 2 31 Q -4 32 -9 28 Z", shadow, face=True
        )
        if i == 1:
            self.shape(
                "M 10 3 Q 13 2 14 5 L 15 8 L 14 10 Q 15 17 16 22 L 18 29 L 17 30 Q 13 23 12 19 L 12 14 L 10 10 L 8 7 Z",
                blend(ink, (233, 217, 178), 0.73),
                face=True,
            )
            rub("M 16 23 Q 18 28 20 33", 0.86, blend(ink, (234, 216, 179), 0.70), face=True)
        self.shape(
            "M 15 40 Q 20 39 24 36 Q 29 39 31 44 L 29 48 Q 25 52 19 49 L 16 47 Z",
            blend(ink, (139, 132, 118), 0.54),
            face=True,
        )
        self.shape("M 23 40 Q 25 37 28 40 Q 29 43 24 43 Q 22 43 23 40 Z", deep, face=True)
        rub("M 17 47 Q 23 48 29 46", 0.85, deep, face=True)
        self.shape("M 6 13 Q 9 9 13 12 Q 11 15 8 15 Z", deep, face=True)
        rub("M 6 12 Q 9 9 13 11", 1.1, blend(ink, lit, 0.93), face=True)
        self.shape("M 9.2 12 Q 10.2 11 10.8 12 L 10.2 12.9 Z", (211, 204, 178), face=True)
        rub("M 4 -11 Q 7 -6 6 0", 2.0, blend(ink, lit, 0.81), face=True)
        rub("M 16 -8 L 14 0", 1, blend(ink, lit, 0.74), face=True)
        flow("M -8 23 Q -4 11 2 10", 13, 0.7, 1.25, 0.68, True)
        # Untrimmed mane: a shared flowing root and tapered, unequal locks.
        roots = path(
            [
                "M 181 5 C 165 1 150 18 138 32 Q 130 41 116 47",
                "M 199 22 Q 189 18 173 27 Q 153 37 130 40",
                "M 208 35 Q 193 31 177 38 Q 153 46 129 41",
            ][i]
        )
        loweredge = roots.copy()
        f = np.sin(np.linspace(0, math.pi, len(roots))) ** 0.65
        loweredge[:, 0] -= 2 * f
        loweredge[:, 1] += f * (6 + 2 * np.sin(np.linspace(0, 26, len(roots))))
        self.shape(np.concatenate([roots, loweredge[::-1]]), deep)
        for j in range(126):
            k = r.randrange(len(roots))
            x, y = roots[k]
            l = r.uniform(3, 11) * (0.35 + f[k] * 0.75)
            dx = r.uniform(0.55, 1.2) * l
            rub(
                f"M {x+r.uniform(-.9,1.1)} {y-1} Q {x-dx*.8} {y+r.uniform(.2,4)} {x-dx} {y+l}",
                r.uniform(0.55, 1.55),
                r.choice([deep, deep, shadow, blend(deep, lit, 0.29)]),
            )
        for j in range(24):
            x = r.uniform(2, 11)
            y = r.uniform(-0.3, 4.4)
            rub(
                f"M {x} {y} Q {x+3} {y+1} {x+r.uniform(2,7)} {y+r.uniform(5,13)}",
                r.uniform(0.6, 1.3),
                r.choice([deep, shadow]),
                face=True,
            )
        # Tail strands follow gravity and a small crosswind.
        for j in range(62):
            x = r.uniform(11, 20)
            y = r.uniform(63, 78)
            end = r.uniform(-21, 4)
            rub(
                f"M {x} {y} C {x-11} {y+13} {x+2} 119 {end} {r.uniform(132,147)}",
                r.uniform(0.37, 1.25),
                r.choice([deep, shadow, blend(deep, lit, 0.37)]),
            )
