"""The Windfall. Native triangulated guide, in fruit-scale world coordinates."""

import math, random
import numpy as np
from math import pi, sin, cos

V = np.array


def unit(v):
    return np.asarray(v) / max(np.linalg.norm(v), 1e-9)


def rgb(s):
    return tuple(bytes.fromhex(s.lstrip("#")))


class Camera:
    def __init__(self, p, w, h):
        eye, look, span = p
        self.eye = V(eye)
        self.f = unit(V(look) - self.eye)
        self.r = unit(np.cross(self.f, [0, 0, 1]))
        self.u = np.cross(self.r, self.f)
        self.lens = w * np.linalg.norm(V(look) - self.eye) / span
        self.w = w
        self.h = h

    def project(self, pts):
        d = np.array(pts) - self.eye
        z = d @ self.f
        return np.stack(
            [
                self.w / 2 + self.lens * (d @ self.r) / z,
                self.h / 2 - self.lens * (d @ self.u) / z,
                z,
            ],
            axis=-1,
        )


class Scene:
    def __init__(self, p, formal=False):
        self.p = p
        self.formal = formal
        self.r = random.Random(p["seed"])
        self.tri = []
        self.norm = []
        self.cols = []
        self.tags = []
        self.objects = []
        self.anchors = {}
        self.blocks = []
        self.uv = []

    def obj(self, kind, **kw):
        self.tag = len(self.objects)
        self.objects.append(dict(kind=kind, **kw))
        return self.tag

    def triangle(self, pts, col, n=None, uv=None):
        ps = V(pts, dtype=float)
        if n is None:
            n = unit(np.cross(ps[1] - ps[0], ps[2] - ps[0]))
            n = np.tile(n, (3, 1))
        self.tri.append(ps)
        self.norm.append(n)
        self.uv.append(uv if uv is not None else ((0, 0), (0, 0), (0, 0)))
        self.cols.append(col)
        self.tags.append(self.tag)

    def fan(self, ps, col, n=None):
        for i in range(1, len(ps) - 1):
            self.triangle([ps[0], ps[i], ps[i + 1]], col, n)

    def h(self, x, y):
        return self.p["slope"][0] * x + self.p["slope"][1] * y

    def at(self, x, y, height=0):
        return V([x, y, self.h(x, y) + height])

    def ground(self):
        self.obj("grout")
        for x in range(-30, 30, 3):
            for y in range(-24, 36, 3):
                self.fan(
                    [
                        self.at(x, y, -0.11),
                        self.at(x + 3, y, -0.11),
                        self.at(x + 3, y + 3, -0.11),
                        self.at(x, y + 3, -0.11),
                    ],
                    rgb("5a605e"),
                )
        # Staggered courses with a shared, gently bowed joint; crown and wear vary by sett.
        rng = self.r

        def xy(x, y):
            return (
                x + 0.11 * y,
                y
                + 0.14 * sin(x * 0.8 + y * 0.18)
                + 0.055 * x
                + 0.055 * sin(2.3 * x + 0.9 * y),
            )

        stone_palette = self.p["stone_colors"]
        for row in range(-12, 17):
            h = 0.66
            y = row * h
            x = -14 + rng.uniform(-0.8, 0.7)
            while x < 14:
                length = rng.uniform(0.68, 1.70)
                left = x + 0.015
                right = x + length - 0.012
                x += length
                bottom = y + 0.007
                top = y + h - 0.013
                rounding = rng.uniform(0.08, 0.21)
                corners = [
                    (left + rounding, bottom),
                    (right - rounding * 0.75, bottom),
                    (right, bottom + rounding * 0.82),
                    (right, top - rounding),
                    (right - rounding * 1.2, top),
                    (left + rounding, top),
                    (left, top - rounding * 0.85),
                    (left, bottom + rounding),
                ]
                cx, cy = xy((left + right) / 2, (bottom + top) / 2)
                level = rng.uniform(-0.028, 0.084)
                self.blocks.append((cx, cy, (right - left) / 2, 0.335, level))
                base = V(rgb(rng.choice(stone_palette)))
                self.obj("stone", seed=rng.uniform(0, 40))
                low = []
                mid = []
                hi = []
                for a, b in corners:
                    xx, yy = xy(
                        a + rng.uniform(-0.054, 0.054), b + rng.uniform(-0.054, 0.054)
                    )
                    low.append(self.at(xx, yy, -0.106))
                    mid.append(
                        self.at(xx, yy, level - 0.04 + rng.uniform(-0.022, 0.01))
                    )
                    hi.append(
                        self.at(
                            cx + (xx - cx) * rng.uniform(0.86, 0.94),
                            cy + (yy - cy) * rng.uniform(0.77, 0.9),
                            level + rng.uniform(-0.012, 0.015),
                        )
                    )
                for j in range(8):
                    k = (j + 1) % 8
                    self.fan([low[j], low[k], mid[k], mid[j]], base * 0.78)
                    self.fan([mid[j], mid[k], hi[k], hi[j]], base * 0.95)
                    self.triangle([hi[j], hi[k], self.at(cx, cy, level + 0.016)], base)

    def support(self, x, y):
        b = min(
            self.blocks,
            key=lambda b: ((x - b[0]) / b[2]) ** 2 + ((y - b[1]) / b[3]) ** 2,
        )
        return b[4] + 0.013

    def fruit(self, c, r, i, packed=False):
        rng = random.Random(440 + i)
        scales = V([rng.uniform(0.97, 1.045), 1, rng.uniform(0.92, 1.01)]) * r
        stem = unit(
            [rng.uniform(-0.85, 0.8), rng.uniform(-0.9, 0.5), rng.uniform(0.25, 1)]
        )
        e = unit(np.cross(stem, [0, 1, 0]))
        f = np.cross(stem, e)
        self.obj(
            "fruit", center=list(c), radius=r, seed=i, pole=stem.tolist(), packed=packed
        )
        cols = ["ef7928", "ed7625", "e56723", "f48a28", "e35e25", "f39332", "dd6523"]
        col = rgb(cols[i % len(cols)])
        m = 28 if self.formal else 16
        n = 16 if self.formal else 9
        ps = []
        ns = []
        for v in range(n + 1):
            ang = pi * v / n
            for j in range(m):
                a = 2 * pi * j / m
                normal = cos(ang) * stem + sin(ang) * (cos(a) * e + sin(a) * f)
                rad = (
                    1
                    + 0.018 * sin(3 * a + i) * sin(ang) ** 2
                    + 0.011 * cos(5 * a + 2 * ang)
                )
                dip = 0.085 * math.exp(-((ang / 0.24) ** 2)) - 0.035 * math.exp(
                    -(((pi - ang) / 0.17) ** 2)
                )
                ps.append(c + scales * (normal * rad - stem * dip))
                ns.append(normal)
        for v in range(n):
            for j in range(m):
                a = v * m + j
                b = v * m + (j + 1) % m
                for inds in ((a, b, a + m), (b, b + m, a + m)):
                    self.triangle([ps[k] for k in inds], col, [ns[k] for k in inds])
        tip = c + stem * scales * 0.926
        self.calyx(tip, stem, e, f, r, i)
        return tip

    def calyx(self, tip, n, e, f, r, seed):
        # Five unequal sepals lap down over the dimple in the rind.
        rng = random.Random(670 + seed)
        if seed % 5 == 2 and seed != 12:
            return
        self.obj("calyx", seed=seed)
        phase = rng.uniform(0, 2 * pi)
        if seed in (13, 14, 32, 33, 36, 3, 5, 8):
            # On some fruit the calyx has fallen away, leaving a small corky scar.
            radius = r * 0.069
            cc = tip + n * r * 0.054
            for j in range(12):
                a = j * 2 * pi / 12
                b = a + pi / 6
                self.triangle(
                    [
                        cc + n * 0.004,
                        cc + radius * (cos(a) * e + sin(a) * f),
                        cc + radius * (cos(b) * e + sin(b) * f),
                    ],
                    rgb("9c733e") if j < 7 else rgb("a78842"),
                )
            return
        for i in range(5):
            a = phase + i * 2 * pi / 5
            tang = cos(a) * e + sin(a) * f
            across = -sin(a) * e + cos(a) * f
            p = tip + n * r * 0.037
            end = p + tang * r * rng.uniform(0.106, 0.192) + n * r * 0.008
            self.fan(
                [
                    p + across * r * 0.076,
                    p + tang * r * 0.10 + across * r * 0.063,
                    end,
                    p - across * r * 0.069,
                ],
                rgb(rng.choice(["81704c", "8b773f", "87834c", "665939"])),
            )
        self.obj("stem", seed=seed)
        rad = r * 0.039
        t = tip + n * r * 0.044
        top = t + n * r * (0.08 if seed % 4 else 0.16) + e * r * 0.049
        for j in range(6):
            a = j * 2 * pi / 6
            b = a + 2 * pi / 6
            d = (cos(a) * e + sin(a) * f) * rad
            q = (cos(b) * e + sin(b) * f) * rad
            self.fan([t + d, t + q, top + q * 0.71, top + d * 0.71], rgb("66543a"))
        if seed in [12, 15, 34]:
            direction = unit(
                V([-0.87, -0.56, 0.10])
                if seed == 12
                else V([0.91, -0.38, -0.18]) if seed == 34 else V([0.60, 0.46, 0.29])
            )
            spine = unit(np.cross(direction, [0, 0.2, 1]))
            length = r * (1.45 if seed != 34 else 0.9)
            self.obj("leaf", seed=seed)
            for j in range(10):

                def leaf(j, v):
                    t = j / 10
                    w = r * 0.37 * max(0, sin(pi * t)) ** 0.85
                    return (
                        top
                        + direction * length * t
                        + spine * w * v
                        + V([0, 0, 0.53 * w * v])
                        + V(
                            [
                                0,
                                0,
                                r
                                * (
                                    0.23 * sin(pi * t)
                                    - 0.26 * t
                                    + 0.09 * sin(8 * t) * t
                                )
                                + 0.38 * w * (1 - abs(v)),
                            ]
                        )
                    )

                for a, b, c in [(-1, 0, "536048"), (0, 1, "73805a")]:
                    self.fan(
                        [leaf(j, a), leaf(j + 1, a), leaf(j + 1, b), leaf(j, b)], rgb(c)
                    )

    # Coordinate system shared by all crate members. Heights perpendicular to its base.
    def wood(self, pts, thick, axis, col):
        self.obj("wood", axis=axis, seed=self.r.uniform(0, 20))
        front = [self.cr(*q) for q in pts]
        back = [q + V(thick) for q in front]
        self.fan(front, col)
        self.fan(back[::-1], col)
        for j in range(len(pts)):
            k = (j + 1) % len(pts)
            self.fan([front[j], back[j], back[k], front[k]], V(col) * 1.05)

    def cr(self, a, b, h):
        return self.at(-2.50 + a, 1.20 + b, 0.077 + h)

    def crate(self):
        c = self.cr
        width = 2.68
        depth = 1.75
        l = -width / 2
        rr = -l
        b = -depth / 2
        t = -b
        self.wood(
            [(l, b, 0.12), (rr, b, 0.12), (rr, t, 0.12), (l, t, 0.12)],
            [0, 0, -0.10],
            0,
            rgb("967955"),
        )
        for j in range(3):
            h = 0.16 + j * 0.31
            top = h + 0.265
            self.wood(
                [(l, t, h), (rr, t, h), (rr, t, top), (l, t, top)],
                [0, 0.055, 0],
                0,
                rgb(["ae8961", "be9970", "c1a37c"][j]),
            )
            for a in [l, rr]:
                self.wood(
                    [(a, b, h), (a, t, h), (a, t, top), (a, b, top)],
                    [0.057 * np.sign(a), 0, 0],
                    1,
                    rgb(["a37d55", "a7805d", "b48c62"][j]),
                )
            # The front is snapped at unequal distances along the grain.
            end = [0.12, -0.08, -0.25][j]
            # Separate triangular tongue pieces keep the notch concave.
            self.wood(
                [
                    (l, b - 0.045, h),
                    (end, b - 0.045, h),
                    (end + 0.12, b - 0.045, top),
                    (l, b - 0.045, top),
                ],
                [0, 0.066, 0],
                0,
                rgb(["bb9167", "bf9263", "c6a277"][j]),
            )
            for q in range(3):
                bh = h + 0.265 * q / 3
                self.wood(
                    [
                        (end - 0.04, b - 0.046, bh),
                        (
                            end + 0.22 + 0.09 * (q == 1) + 0.09 * sin(j + q),
                            b - 0.046,
                            bh + 0.042,
                        ),
                        (end + 0.12, b - 0.046, bh + 0.087),
                    ],
                    [0, 0.044, 0],
                    0,
                    rgb(["b68a60", "c49c72", "ceb188"][q]),
                )
            self.wood(
                [(rr - 0.18, b, h), (rr, b, h), (rr, b, top), (rr - 0.12, b, top)],
                [0, 0.06, 0],
                0,
                rgb("aa835b"),
            )
        for a in [l + 0.095, rr - 0.095]:
            for y in [b + 0.03, t - 0.03]:
                self.wood(
                    [
                        (a - 0.085, y, 0),
                        (a + 0.085, y, 0),
                        (a + 0.085, y, 1.13),
                        (a - 0.085, y, 1.13),
                    ],
                    [0, 0.15, 0],
                    2,
                    rgb("ab8866"),
                )
        # nail heads remember where the end standards are, even on the broken stave.
        for a in [l + 0.114, rr - 0.105]:
            for j in range(3):
                cc = c(a, b - 0.048, 0.27 + j * 0.31)
                for side in [0, 1]:
                    off = V([0.038 * side, -0.003, 0.045 * side])
                    self.obj("iron", seed=j)
                    ring = [
                        cc + off + V([0.022 * cos(t), -0.003, 0.019 * sin(t)])
                        for t in np.linspace(0, 2 * pi, 10)[:-1]
                    ]
                    self.fan(ring, rgb("4d4a43"))
                    self.fan(
                        [
                            cc + off + V([-0.012, -0.006, 0.006]),
                            cc + off + V([0.003, -0.006, 0.015]),
                            cc + off + V([0.009, -0.006, 0.009]),
                        ],
                        rgb("c3b398"),
                    )
        self.anchors["crate"] = np.array(
            [c(l, b, 0), c(rr, b, 0), c(rr, t, 1.13), c(l, t, 1.13)]
        )
        # Two layers of fruit occupy a shallow slatted field box.
        for j in range(2):
            for i in range(4):
                a = -0.93 + i * 0.61 + 0.045 * sin(4 * i + j)
                y = -0.41 + j * 0.76
                self.fruit(c(a, y, 0.55), 0.325, i + j * 4, True)
        for i, (a, y, z, r) in enumerate(
            [
                (-0.88, -0.13, 0.96, 0.32),
                (-0.34, 0.28, 1, 0.36),
                (0.26, 0.31, 0.96, 0.34),
                (0.85, 0.45, 0.90, 0.34),
                (-1.05, 0.44, 0.90, 0.31),
            ]
        ):
            self.fruit(c(a, y, z), r, 12 + i, True)

    def paper(self):
        self.obj("paper", seed=0)
        nu, nv = (39, 20) if self.formal else (20, 9)
        ps = []
        for j in range(nv + 1):
            v = j / nv
            p = self.cr(1.15, -0.22 + 1.65 * v, -0.039)
            for i in range(nu + 1):
                u = i / nu
                if i:
                    # Width survives the lifted turn; the leading two corners
                    # see different wind pressure. Integrate inextensible fibers.
                    a = self.p["wind"] * (
                        0.08
                        + 1.39 * math.exp(-(((u - 0.58 - 0.11 * v) / 0.23) ** 2))
                        - 0.29 * u
                        + 0.39 * v * u
                        + 0.17 * sin(v * 6.3) * u
                    )
                    yaw = -0.22 + 0.40 * v + 0.14 * sin(u * 4)
                    ds = (2.53 + 0.22 * v) / nu
                    p = p + ds * V([cos(a) * cos(yaw), cos(a) * sin(yaw), sin(a)])
                crease = (
                    0.065 * (abs(v - 0.62 + 0.15 * sin(4 * u)) - 0.27) * sin(pi * u)
                )
                curl = max(0, u - 0.76) / 0.24
                ps.append(
                    p
                    + V(
                        [
                            0.10 * u * u * sin(5 * v) + 0.18 * curl * (1 - v) ** 2,
                            0.067 * u * sin(7 * v + u),
                            0.11 * u * sin(6 * v + 3 * u)
                            + crease
                            - 0.075 * u**3
                            - 0.11 * curl * v,
                        ]
                    )
                )
        for j in range(nv):
            for i in range(nu):
                a = j * (nu + 1) + i
                for ks in [[a, a + 1, a + nu + 1], [a + 1, a + nu + 2, a + nu + 1]]:
                    self.triangle(
                        [ps[k] for k in ks],
                        rgb("d8d3c0"),
                        uv=[((k % (nu + 1)) / nu, (k // (nu + 1)) / nv) for k in ks],
                    )

    def spill(self):
        trail = [
            (-1.67, -0.10, 0.34),
            (-1.25, -0.62, 0.34),
            (-0.62, -0.47, 0.318),
            (0.13, -0.96, 0.35),
            (0.82, -0.34, 0.31),
            (2.81, -0.67, 0.352),
        ]
        for i, (x, y, r) in enumerate(trail):
            self.fruit(self.at(x, y, r * 0.94 + self.support(x, y)), r, 31 + i)
        self.impact(2.00, -1.83)
        x, y = -1.95, -0.28

        def chip(u, v, h):
            return self.at(
                x + u * 0.89 + 0.45 * v, y + u * 0.45 - 0.89 * v, 0.113 + h + 0.016 * u
            )

        profile = [
            (-0.72, -0.09),
            (0.43, -0.088),
            (0.32, -0.043),
            (0.66, -0.054),
            (0.43, -0.014),
            (0.80, 0.012),
            (0.31, 0.033),
            (0.50, 0.079),
            (-0.68, 0.087),
        ]
        self.obj("wood", axis=3, seed=6.4)
        top = [chip(a, b, 0.046) for a, b in profile]
        bot = [chip(a, b, 0.002) for a, b in profile]
        self.fan(top, rgb("af8b67"))
        for j in range(len(top)):
            k = (j + 1) % len(top)
            self.fan([top[j], top[k], bot[k], bot[j]], rgb("7c604d"))

    def impact(self, x, y):
        r = 0.43
        g = self.support(x, y)
        c = self.at(x, y, g + 0.305)
        n = unit([-0.57, -0.48, 0.68])
        e = unit(np.cross([0, 0, 1], n))
        f = np.cross(n, e)

        def pinch(a):
            return (
                1
                + 0.09 * cos(3 * a + 0.5)
                + 0.045 * sin(5 * a)
                - 0.36
                * math.exp(-(((math.atan2(sin(a + 0.7), cos(a + 0.7))) / 0.53) ** 2))
            )

        def lip(a):
            return (
                0.10
                + 0.21 * sin(2 * a)
                + 0.12 * cos(5 * a + 0.3)
                + 0.055 * sin(12 * a)
                + 0.022 * sin(25 * a)
            )

        def pos(a, t, h):
            return c + r * ((cos(a) * e + sin(a) * f) * t * pinch(a) + n * h)

        count = 72
        self.obj("peel", seed=2)
        for j in range(count):
            a, b = [2 * pi * k / count for k in [j, j + 1]]

            def k(a, i):
                t = i / 9 * pi / 2
                return pos(
                    a,
                    max(0.01, sin(t)) * (1 + 0.23 * sin(2 * t)),
                    lip(a) * sin(t) - 1.12 * cos(t),
                )

            for i in range(9):
                self.fan([k(a, i), k(b, i), k(b, i + 1), k(a, i + 1)], rgb("eb762b"))
        self.obj("pith")

        def rind(a, t):
            return pos(a, t, lip(a) * t + 0.008)

        for j in range(count):
            a, b = [2 * pi * k / count for k in [j, j + 1]]
            self.triangle([c, rind(a, 1), rind(b, 1)], rgb("f2c092"))
        parts = [0, 0.62, 1.13, 1.83, 2.39, 3.02, 3.52, 4.22, 4.97, 5.73, 2 * pi]
        for j, (a, b) in enumerate(zip(parts, parts[1:])):
            self.obj(
                "flesh",
                seed=j,
                center=c.tolist(),
                radius=r,
                face=n.tolist(),
                e=e.tolist(),
                f=f.tolist(),
            )
            col = rgb(
                [
                    "891937",
                    "b22940",
                    "a12233",
                    "be3540",
                    "a32236",
                    "b02437",
                    "8d1833",
                    "ac203c",
                    "8a1c37",
                    "9b2032",
                ][j]
            )
            for h in range(9):
                q1 = a + 0.025 + (b - a - 0.052) * h / 9
                q2 = a + 0.025 + (b - a - 0.052) * (h + 1) / 9
                for t0, t1 in [(0.095, 0.53), (0.53, 0.90)]:

                    def meat(q, t):
                        t = t + 0.027 * sin(12 * q) * t
                        # Rupture pulls the edge of two segments away from their
                        # septa; tips differ in height and come loose together.
                        if j in [1, 2, 6, 7, 8]:
                            q += 0.133 * sin(5.4 * t + j) * sin(pi * t) + 0.05 * sin(
                                17 * t + j
                            )
                            t += 0.072 * sin(q * 34 + j) * t * t
                        return pos(q, t, lip(q) * t + 0.034 + 0.08 * sin(pi * t))

                    self.fan(
                        [meat(q1, t0), meat(q2, t0), meat(q2, t1), meat(q1, t1)], col
                    )

        # Independent ruptured lobe retains a rind hinge, folds outward at the stone.
        def tongue():
            nonlocal x, y
            basis = [
                (-0.10, -0.13, 0.20),
                (-0.06, -0.34, 0.20),
                (0.16, -0.49, 0.318),
                (0.40, -0.45, 0.311),
                (0.51, -0.35, 0.295),
                (0.32, -0.26, 0.296),
                (0.09, -0.11, 0.23),
            ]
            ps = [self.at(x + a, y + b, g + h) for a, b, h in basis]
            center = np.mean(ps, axis=0)
            self.obj("peel", seed=9)
            for j in range(len(ps)):
                a, b = ps[j], ps[(j + 1) % len(ps)]
                self.fan([a, b, b - [0, 0, 0.057], a - [0, 0, 0.052]], rgb("dc6629"))
            self.obj("pith")
            self.fan(ps, rgb("efbd8f"))
            self.obj("flesh", seed=13, center=center.tolist(), radius=0.27)
            for j in range(len(ps)):
                a, b = ps[j], ps[(j + 1) % len(ps)]
                self.triangle(
                    [
                        center + [0, 0, 0.073],
                        center + 0.88 * (a - center) + [0, 0, 0.013],
                        center + 0.88 * (b - center) + [0, 0, 0.008],
                    ],
                    rgb("ae2540"),
                )

        cx, cy = x + 0.39, y - 0.53
        foot = [
            (-0.42, -0.20),
            (-0.08, -0.34),
            (0.45, -0.24),
            (0.55, 0.02),
            (0.32, 0.28),
            (-0.18, 0.32),
            (-0.39, 0.17),
            (-0.38, 0.03),
            (-0.35, -0.02),
            (-0.41, -0.09),
        ]
        low = [self.at(cx + a, cy + b, -0.024) for a, b in foot]
        hi = [
            self.at(cx + a * 0.89, cy + b * 0.88, 0.288 - 0.10 * a + 0.048 * sin(4 * b))
            for a, b in foot
        ]
        self.obj("stone", seed=9.7)
        self.fan(hi, rgb("8b8a83"))
        for j in range(len(low)):
            k = (j + 1) % len(low)
            self.fan([low[j], low[k], hi[k], hi[j]], rgb("666971"))
        tongue()
        # Crushed, slippery juice sacs hang over the torn membrane. Trace the
        # displaced lobe and the high rock together, leaving the contact visible.
        rng = random.Random(769)
        for j in range(32):
            if j < 17:
                u = rng.random()
                a = -0.035 + 0.43 * u + rng.uniform(-0.060, 0.03)
                b = -0.275 - 0.12 * u + rng.uniform(-0.060, 0.054)
                dz = 0.325 + 0.024 * sin(4 * u)
            else:
                a = 0.26 + rng.uniform(-0.04, 0.19)
                b = -0.52 + rng.uniform(-0.027, 0.045)
                dz = 0.31 - 0.075 * a
            cc = self.at(x + a, y + b, g + dz)
            self.obj("juice", seed=j)
            aa = rng.uniform(-0.7, 1)
            long = V([cos(aa), sin(aa), -0.06]) * rng.uniform(0.018, 0.044)
            wide = V([-sin(aa), cos(aa), 0.03]) * rng.uniform(0.008, 0.023)
            hue = rgb(
                rng.choice(["aa2740", "cf3446", "dd5150", "b9334f", "e86454", "941a40"])
            )
            tip = cc + V([0, 0, 0.009])
            ring = [
                cc - long,
                cc - long * 0.4 + wide,
                cc + long * 0.8 + wide * 0.42,
                cc + long,
                cc + long * 0.5 - wide * 0.70,
                cc - long * 0.6 - wide * 0.81,
            ]
            for k in range(6):
                self.triangle(
                    [tip, ring[k], ring[(k + 1) % 6]],
                    np.array(hue) * (1.15 if k == 2 else 1),
                )
        self.anchors["impact"] = np.array(
            [rind(q, 1) for q in np.linspace(0, 2 * pi, 72)]
        )

    def build(self):
        self.ground()
        self.crate()
        self.paper()
        self.spill()
        self.uv = np.array(self.uv, np.float32)
        self.tri = np.array(self.tri, np.float32)
        self.norm = np.array(self.norm, np.float32)
        self.cols = np.array(self.cols, np.float32)
        self.tags = np.array(self.tags, np.int32)
        return self
