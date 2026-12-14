"""Where the Current Splits. All coordinates and chips are generated here."""

import argparse, json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, PngImagePlugin
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial.distance import cdist

BASE = Path(__file__).resolve().parent
CAMERAS = {
    "kingfisher": (-6, 76, 1.06, 489, 279),
    "skimming": (9, 54, 1.16, 475, 259),
    "upstream": (-14, 68, 1.07, 489, 266),
    "perch": (3, 86, 1.05, 490, 277),
    "downstream": (15, 70, 1.08, 493, 263),
    "lowbank": (-3, 51, 1.18, 482, 275),
    "paper": (0, 90, 1, 500, 281.25),
}
TAU = 2 * math.pi


def rgb(s):
    return np.frombuffer(bytes.fromhex(s), np.uint8).astype(float)


def blend(a, b, t):
    return a * (1 - t) + b * t


def norm(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True).clip(1e-8)


def wave(x):
    return (
        0.56 * np.sin(x) + 0.27 * np.sin(2.17 * x + 1.1) + 0.17 * np.sin(0.64 * x - 2.3)
    )


def color(c):
    return tuple(np.clip(c, 0, 255).astype("uint8"))


def P(x, y, z=0):
    x, y, z = np.broadcast_arrays(x, y, z)
    return np.stack([x, y, z], axis=-1)


class Painter:
    def __init__(self, settings, args):
        self.s = settings
        self.rng = random.Random(settings["seed"])
        self.width = args.width
        self.stage = args.stage
        self.full = args.stage == "formal"
        self.built = args.stage in ("construction", "formal")
        self.collect = False
        self.substrate = False
        self.size = (args.width, round(args.width * 9 / 16))
        self.factor = 1.6 if self.built else 1.35
        self.im = Image.new(
            "RGB", tuple(round(i * self.factor) for i in self.size), (58, 65, 59)
        )
        self.dr = ImageDraw.Draw(self.im)
        yaw, pitch, scale, cx, cy = CAMERAS[args.camera or settings["camera"]]
        self.rot = math.radians(yaw)
        self.elev = math.radians(pitch)
        self.zoom = scale
        self.focus = (cx, cy)
        self.scl = args.width * self.factor / 1000
        self.rock = np.array(settings["rock"])
        self.direct = settings["layout"] == "fan"
        self.measures = {}
        self.metricpolys = {}

    def project(self, a):
        x = a[..., 0] - self.focus[0]
        y = a[..., 1] - self.focus[1]
        z = a[..., 2]
        c = math.cos(self.rot)
        s = math.sin(self.rot)
        return np.stack(
            [
                500 + self.zoom * (x * c + y * s),
                281.25
                + self.zoom
                * ((y * c - x * s) * math.sin(self.elev) - z * math.cos(self.elev)),
            ],
            axis=-1,
        )

    def polygon(self, a, c, project=True):
        if self.collect:
            return
        p = self.project(a) if project else a
        self.dr.polygon(
            [tuple(i) for i in np.round(p * self.scl).astype(int)], fill=color(c)
        )

    def shadow(self, poly, z, c):
        # Project a blocker onto the bed at z=0 along the shared oblique light.
        p = poly.copy()
        p[..., 0] += p[..., 2] * 0.49
        p[..., 1] += p[..., 2] * 0.70
        p[..., 2] = z
        if self.collect:
            self.shadowdraw.polygon([tuple(x) for x in self.project(p)], fill=184)
        elif not self.built:
            self.polygon(p, c)

    def tile(self, pts, base, jitter=1):
        if self.collect:
            return
        p = self.project(pts)
        r = self.rng
        if (
            p[:, 0].max() < -2
            or p[:, 0].min() > 1002
            or p[:, 1].max() < -2
            or p[:, 1].min() > 565
        ):
            return
        if len(p) > 2:
            mid = p.mean(0)
            delta = mid - p
            l = np.linalg.norm(delta, axis=1).clip(0.01)
            inset = (
                self.s["grout"] * (0.56 if self.built else 0.33) * r.uniform(0.72, 1.18)
            )
            if self.built:
                prev = np.roll(p, 1, axis=0) - p
                nxt = np.roll(p, -1, axis=0) - p
                A = norm(prev)
                B = norm(nxt)
                inward = norm(A + B)
                sign = np.sign(np.sum(inward * delta, axis=1))
                inward *= sign[:, None]
                distance = np.maximum(
                    np.abs(A[:, 0] * inward[:, 1] - A[:, 1] * inward[:, 0]), 0.36
                )
                p = p + inward * np.minimum(inset / distance, l * 0.34)[:, None]
                if self.full and r.random() < 0.39 and len(p) == 4:
                    j = r.randrange(4)
                    old = p[j]
                    pa = old + 0.11 * r.random() * (p[(j - 1) % 4] - old)
                    pb = old + (0.04 + 0.12 * r.random()) * (p[(j + 1) % 4] - old)
                    p = np.concatenate([p[:j], pa[None], pb[None], p[j + 1 :]])
            else:
                p = p + delta / l[:, None] * inset
            if self.built and self.substrate:
                ix = int(np.clip(mid[0], 0, 999))
                iy = int(np.clip(mid[1], 0, 561))
                shade = self.bedshade[iy, ix] / 255
                base = blend(base, rgb("203d44"), shade * 0.73)
        var = r.gauss(0, 4.4 if self.full else 2.8) * jitter
        cc = base + np.array([var * 1.05, var, var * 0.89])
        self.polygon(p, cc, False)
        if not self.full:
            return
        if r.random() < 0.24:
            # Fracture or translucent inclusion fully contained in this individual chip.
            axis = r.randrange(len(p))
            q = p[axis]
            q1 = p[(axis + 1) % len(p)]
            v = blend(q, q1, r.uniform(0.17, 0.72))
            m = blend(v, mid, r.uniform(0.34, 0.88))
            t = blend(v, p[(axis + 2) % len(p)], r.uniform(0.2, 0.44))
            self.polygon(
                np.array([m, t, blend(m, mid, 0.11)]), cc + r.uniform(-18, 17), False
            )
        # Short chipped arrises on the lit sides, varying lengths and mineral planes.
        for i in range(len(p)):
            a = p[i]
            b = p[(i + 1) % len(p)]
            v = b - a
            L = np.linalg.norm(v)
            if L < 2.5 or r.random() > 0.44:
                continue
            n = norm(mid - (a + b) * 0.5)
            lit = n[0] * 0.60 + n[1] * 0.80
            if abs(lit) < 0.36:
                continue
            t0 = r.uniform(0.03, 0.28)
            t1 = r.uniform(0.65, 0.98)
            q = a + v * t0
            w = a + v * t1
            self.polygon(
                np.array(
                    [q, w, w + n * r.uniform(0.08, 0.26), q + n * r.uniform(0.19, 0.47)]
                ),
                cc + (12 * lit),
                False,
            )
        if r.random() < 0.17:
            i = r.randrange(len(p))
            a = p[i]
            b = p[(i + 1) % len(p)]
            q = blend(a, b, r.uniform(0.15, 0.6))
            q1 = blend(q, b, r.uniform(0.18, 0.42))
            q2 = blend(q, mid, r.uniform(0.14, 0.50))
            self.polygon(np.array([q, q1, q2]), cc + r.uniform(-10, 10), False)

    def bend(self, u):
        return (
            0.042 * u + 17 * np.sin(u / 127) + 8 * np.sin(u / 282 + 0.5)
            if not self.direct
            else -0.32 * u + 24 * np.sin(u / 190)
        )

    def flowxy(self, u, v):
        x, y, rx, ry = self.rock
        # Invert psi = Y(1 - 1/(X²+Y²)) at fixed X. Signed streamline
        # labels conserve flux upstream, around the blocking rock, and downstream.
        U = u / rx
        av = np.abs(v) / ry
        lo = np.sqrt(np.maximum(0, 1 - U * U))
        hi = av + 1.35
        for _ in range(20):
            m = (lo + hi) * 0.5
            f = m * (1 - 1 / np.maximum(0.000001, U * U + m * m))
            lo = np.where(f < av, m, lo)
            hi = np.where(f < av, hi, m)
        yy = (lo + hi) * 0.5 * ry * np.where(v < 0, -1, 1)
        if self.s["layout"] == "confluence":
            # A wide upstream pool narrows into a single mineral reach. Near the
            # obstacle the unmapped solution forms the two necks of the fork.
            upstream = 1 / (1 + np.exp(np.clip((u + 176) / 29, -50, 50)))
            yy = yy * (1 - 0.46 * upstream) + upstream * (-18 + 12 * np.sin(u / 81))
        return P(x + u, y + self.bend(u) + yy, 0)

    def watercolor(self, vm, x, row):
        base = rgb("26494d") if not self.direct else rgb("477a76")
        q = vm + 4 * np.sin(x / 167 + vm / 90)
        field = (
            0.40 + 0.34 * wave(vm / 54 + x / 366) + 0.18 * np.sin(x / 140 - vm / 220)
        )
        base = blend(base, rgb("52867b"), np.clip(field, 0, 1))
        # Mineral colour veins form interrupted runs inside longer grouped bands.
        for center, bw, col, weight in [
            (-139, 18, "91a792", 0.77),
            (-98, 4, "b8b191", 0.55),
            (-46, 17, "163b46", 0.76),
            (-16, 7, "8faaa0", 0.87),
            (-5, 3, "c1c69d", 0.8),
            (11, 6, "aba789", 0.9),
            (37, 8, "1a4248", 0.85),
            (78, 17, "77998a", 0.66),
            (124, 8, "24444d", 0.77),
            (186, 20, "8eaa94", 0.61),
            (-231, 17, "1d414b", 0.85),
            (255, 12, "28454c", 0.7),
        ]:
            w = (
                math.exp(-(((q - center) / bw) ** 2))
                * weight
                * (0.72 + 0.28 * math.sin(x / 119 + center * 0.21))
            )
            base = blend(base, rgb(col), w)
        if self.s["layout"] == "confluence":
            strength = 0.91 * (0.69 + 0.31 * math.sin(x / 99 + 0.28 * np.sin(x / 52)))
            for off, bw, col in [
                (-23, 13, "9db29d"),
                (-8, 4, "c6caaa"),
                (14, 7, "9ab6a4"),
                (32, 3, "c5b895"),
            ]:
                base = blend(
                    base, rgb(col), math.exp(-(((vm - off) / bw) ** 2)) * strength
                )
        rr = (
            0.30 * math.sin(row * 2.37)
            + 0.36 * wave(x / 41 + row * 1.71)
            + 0.26 * math.sin(x / 19 - row * 1.3)
        )
        if self.built:
            # Long seams exposed in the shallows start, skip a few courses and return.
            inter = 0.5 + 0.5 * math.sin(x / 37 + 0.51 * math.sin(x / 18) + row * 1.20)
            patches = max(0, math.sin(x / 103 + vm / 93 - 0.9)) ** 2
            if row % 7 in (1, 2):
                base = blend(base, rgb("a8ae8b"), 0.31 * patches * inter)
            if row % 13 in (3, 4) and vm > 0:
                base = blend(base, rgb("687660"), 0.52 * patches)
            high = (
                0.32
                * max(0, math.sin(x / 44 + row * 0.22))
                * max(0, math.sin(vm / 19 + 0.41))
            )
            base = blend(base, rgb("8eac9e"), high)
        return base + np.array([8, 8, 6]) * rr

    def water(self):
        x0, y0, rx, ry = self.rock
        r = self.rng
        step = 6.15 if self.full else 12.4
        # Independent stations for strip ends, shared interpolated banks for neighbours.
        edges = [0.0]
        while edges[-1] < 680:
            edges.append(
                edges[-1]
                + step * r.uniform(0.89, 1.14) * (1 + 0.13 * min(1, edges[-1] / 130))
            )
        edges = np.array(edges)
        for side in (-1, 1):
            for row in range(len(edges) - 1):
                va = side * edges[row]
                vb = side * edges[row + 1]
                vm = (va + vb) / 2

                def bank(u, v, idx):
                    amp = 0 if idx == 0 else min(1, abs(v) / 9) * step * 0.093
                    v = v + amp * (
                        np.sin(u / 20 + idx * 1.73) + 0.6 * np.sin(u / 47 - idx * 2.1)
                    )
                    return self.flowxy(u, v + side * 1e-6)

                # Each course slightly changes cut angle and chip length.
                us = [-860 + r.uniform(-8, 0)]
                while us[-1] < 860:
                    j = us[-1]
                    length = (
                        step
                        * (1.17 + 0.28 * (1 + math.sin(vm / 66 + j / 165)))
                        * r.uniform(0.73, 1.37)
                    )
                    us.append(j + length)
                ua = np.asarray(us)
                sl = np.array([r.uniform(-0.21, 0.21) * step for _ in us])
                a = bank(ua + sl, va, row)
                b = bank(ua - sl, vb, row + 1)
                for i in range(len(ua) - 1):
                    px = x0 + ua[i]
                    ps = np.array([a[i], a[i + 1], b[i + 1], b[i]])
                    if px < -210 or px > 1230:
                        continue
                    self.tile(ps, self.watercolor(vm, ua[i], row), 1.02)

    def stonexy(self, r, th, z=None):
        x, y, rx, ry = self.rock
        ir = (
            1
            + 0.066 * np.sin(3 * th + 0.44)
            + 0.042 * np.sin(5 * th + 1.08)
            + 0.024 * np.cos(8 * th - 0.25)
        )
        u = rx * r * np.cos(th) * ir
        return P(
            x + u,
            y + self.bend(u) + ry * r * np.sin(th) * ir,
            (1 - r**2) * 15 + 4 if z is None else z,
        )

    def flank_courses(self):
        # Small fitted pieces at the stagnation points. Each local crescent narrows
        # into the bed course to meet it without leaving a bare pocket of mortar.
        r = self.rng
        _, _, rx, ry = self.rock
        for pole in (0.0, math.pi):
            spread = 1.16 if pole == 0 else 1.23

            def guide(t, level):
                theta = pole + t
                lip = np.maximum(0, np.cos(t / spread * math.pi / 2)) ** 1.25
                width = (0.35 if pole == 0 else 0.45) * lip
                rad = 0.987 + width * level
                q = self.stonexy(rad, theta, z=0)
                return q

            times = np.linspace(-spread, spread, 65)
            self.polygon(
                np.concatenate([guide(times, 0), guide(times[::-1], 1)]), rgb("46514c")
            )
            for j in range(4):
                a = j / 4
                b = (j + 1) / 4
                ts = [-spread]
                while ts[-1] < spread:
                    ts.append(min(spread, ts[-1] + r.uniform(0.077, 0.136)))
                for x, y in zip(ts, ts[1:]):
                    t = (x + y) * 0.5
                    theta = pole + t
                    light = np.sin(theta) < 0
                    target = (
                        ["45605b", "709084", "a1ad94", "7c9c8c"]
                        if light
                        else ["405451", "678577", "a39f7c", "7e9080"]
                    )
                    cc = rgb(target[j])
                    q = guide(t, 0.5 * (a + b))
                    cc = blend(
                        cc,
                        self.watercolor(7 * np.sin(theta), q[0] - self.rock[0], j),
                        0.31 + 0.23 * abs(t) / spread,
                    )
                    self.tile(
                        np.array([guide(x, a), guide(y, a), guide(y, b), guide(x, b)]),
                        cc,
                        0.83,
                    )

    def stone(self):
        th = np.linspace(0, TAU, 120)
        edge = self.stonexy(1, th)
        self.shadow(edge, 0, rgb("253c40"))
        self.polygon(edge, rgb("44423f"))
        self.metricpolys["stone"] = self.project(edge)
        # Stone chips circle its irregular footprint. Break concentricity by moving
        # the inner source off-centre and by crossing courses with geological planes.
        rings = 11 if self.full else 7
        r = self.rng

        def sample(rad, t):
            p = self.stonexy(rad, t)
            p[..., :2] += np.array([-17.0, -10.0]) * (1 - rad) ** 1.25
            return p

        levels = np.linspace(0, 1, rings + 1)
        dark = rgb("48464a")
        lit = rgb("a89883")
        for k in range(rings):
            a, b = levels[k : k + 2]
            m = (a + b) / 2
            n = max(5, round(TAU * (m * 73 + 2) / (7.9 if self.full else 12)))
            ts = np.linspace(0, TAU, n + 1) + r.random() * 0.45
            ts[1:-1] += [r.uniform(-0.18, 0.18) * TAU / n for i in range(n - 1)]
            tilts = np.array([r.uniform(-0.002, 0.002) for t in ts])
            tilts[-1] = tilts[0]
            pa = sample(a, ts + tilts)
            pb = sample(b, ts - tilts)
            for i in range(n):
                t = (ts[i] + ts[i + 1]) / 2
                x = m * np.cos(t)
                y = m * np.sin(t)
                N = norm(np.array([x * 0.68, y * 0.72, 1.0]))
                light = max(0, np.dot(N, norm(np.array([-0.49, -0.70, 1.0]))))
                cc = blend(dark, lit, np.clip((light - 0.38) * 1.16, 0, 1))
                vein = y + 0.35 * x + 0.12 * np.sin(x * 7)
                if vein < -0.4:
                    cc = blend(cc, rgb("a4a08d"), 0.27)
                if -0.16 < vein < -0.075:
                    cc = blend(cc, rgb("bdb7a2"), 0.60)
                if vein > 0.30:
                    cc = blend(cc, rgb("49464b"), 0.46)
                if x + y > 0.99:
                    cc = blend(cc, rgb("48494d"), 0.54)
                if self.built:
                    if y + 0.63 * x > 0.27:
                        cc = blend(cc, rgb("514952"), 0.46)
                    blue = 0.5 + 0.5 * math.sin(vein * 13 + x * 1.8)
                    cc = blend(cc, rgb("667775"), 0.19 * blue)
                    seam = y + 0.30 * x + 0.08 * math.sin(4.6 * x + 0.45)
                    if -0.31 < seam < -0.23:
                        cc = blend(cc, rgb("c1b297"), 0.64)
                    if y < -0.22 and x < 0.3:
                        cc = blend(cc, rgb("9d9a84"), 0.21)
                self.tile(np.array([pa[i], pa[i + 1], pb[i + 1], pb[i]]), cc, 1.44)

    def fish(self, f):
        points = np.array(f["spine"], float)
        span = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
        L = span[-1]
        span /= L
        sp = CubicSpline(span, points, axis=0)
        w = f["half_width"]
        z = f["height"]
        copper = f["color"] == "copper"
        side = 1 if copper else -1
        r = self.rng
        # Width of the joined caudal peduncle, powerful flank, cheek and blunt snout.
        width = PchipInterpolator(
            [0, 0.07, 0.17, 0.33, 0.54, 0.69, 0.76, 0.83, 0.91, 0.965, 0.99, 1],
            [0.16, 0.13, 0.31, 0.62, 0.89, 1, 0.96, 0.83, 0.60, 0.34, 0.14, 0.011],
        )

        def fishmap(t, v, lift=0):
            t, v = np.broadcast_arrays(np.array(t), np.array(v))
            ct = sp(t)
            d = norm(sp(t, 1))
            n = np.stack([-d[..., 1], d[..., 0]], axis=-1)
            xy = ct + n * (v * width(t) * w)[..., None]
            return P(
                xy[..., 0],
                xy[..., 1],
                z + 3.8 * np.sqrt(np.maximum(0, 1 - v * v)) * np.sin(np.pi * t) + lift,
            )

        ts = np.linspace(0, 1, 95)
        outline = np.vstack([fishmap(ts, -1), fishmap(ts[::-1], 1)])
        self.metricpolys[f["color"]] = self.project(outline)
        # Fins have their own ray courses and connect to the body underneath.
        palette = [
            rgb(i)
            for i in (
                ["562f2f", "a8533c", "e1734d", "ecad67", "c18a56", "725547", "e7c68a"]
                if copper
                else [
                    "3d4948",
                    "58675a",
                    "8e9265",
                    "c7bd80",
                    "ae985e",
                    "796b55",
                    "ddd09c",
                ]
            )
        ]

        def fin(A, B, C, D, kind):
            A, B, C, D = [np.asarray(k, float) for k in (A, B, C, D)]

            def g(t, s):
                st = A * (1 - t) + B * t
                end = C * (1 - t) + D * t
                if kind == "tail":
                    end = end + np.array([1, 0]) * math.sin(math.pi * t) ** 1.24 * 24
                    if self.built:
                        end += np.array([-1.0, 0]) * math.sin(2 * math.pi * t) ** 2 * 9
                else:
                    end = end + np.array(
                        [4 * math.sin(np.pi * t), side * 2 * math.sin(np.pi * t)]
                    )
                a = blend(st, end, s)
                if self.built and kind != "tail":
                    a += np.array(
                        [
                            -3 * math.sin(np.pi * s) * np.sin(np.pi * t),
                            1.5 * math.sin(t * 9) * s**2,
                        ]
                    )
                    a = blend(a, st, 0.19 * s * (1 - t) ** 1.6)
                return P(a[0], a[1], z - 2 + s * 0.4)

            outer = np.array(
                [g(0, 0)] + [g(t, 1) for t in np.linspace(0, 1, 20)] + [g(1, 0)]
            )
            self.shadow(outer, 0, rgb("2c4948"))
            self.polygon(outer, rgb("4b4340"))
            cnt = (
                (12 if kind == "tail" else 8)
                if self.full
                else (8 if kind == "tail" else 5)
            )
            for i in range(cnt):
                t0 = i / cnt
                t1 = (i + 1) / cnt
                mid = (t0 + t1) / 2
                nl = max(
                    2,
                    int(
                        np.linalg.norm(g(mid, 1) - g(mid, 0))
                        / (7.3 if self.full else 12)
                    ),
                )
                off = (
                    [0]
                    + sorted([(j + r.uniform(-0.18, 0.18)) / nl for j in range(1, nl)])
                    + [1]
                )
                for j, (s0, s1) in enumerate(zip(off, off[1:])):
                    cc = blend(
                        palette[1],
                        palette[4],
                        0.15 + 0.42 * math.sin(mid * np.pi) + 0.22 * (i % 3 == 0),
                    )
                    cc = blend(cc, palette[3], 0.31 * (i % 2 == 0) + 0.20 * (s1 > 0.95))
                    self.tile(
                        np.array([g(t0, s0), g(t1, s0), g(t1, s1), g(t0, s1)]), cc
                    )

        def vecframe(t):
            d = norm(sp(t, 1))
            return sp(t), d, np.array([-d[1], d[0]])

        cen, d, n = vecframe(0.015)

        def cp(xx, yy):
            return cen + d * xx + n * yy

        fin(
            cp(2, -w * 0.15),
            cp(2, w * 0.15),
            cp(-42, -w * 0.98) + n * w * f["tail_angle"],
            cp(-48, w * 0.85) + n * w * f["tail_angle"],
            "tail",
        )
        for t, sg, size in [
            (0.74, 1, 1),
            (0.72, -1, 0.82),
            (0.46, -1, 0.74),
            (0.43, 1, 0.62),
        ]:
            p, d, n = vecframe(t)
            a = p + n * sg * w * width(t) * 0.68
            fin(
                a + d * 9,
                a - d * 12,
                a - d * 17 + n * sg * w * 0.93 * size,
                a - d * 35 + n * sg * w * 0.73 * size,
                "side",
            )
        self.shadow(outline, 0, rgb("304949"))
        self.polygon(outline, rgb("54453b") if copper else rgb("494c43"))
        courses = [(0, 1, 7)]
        if self.full:
            courses = [
                (0, 0.13, 3),
                (0.13, 0.27, 5),
                (0.27, 0.40, 8),
                (0.40, 0.80, 11),
                (0.80, 0.90, 9),
                (0.90, 0.967, 6),
                (0.967, 1, 3),
            ]
        for tl, tr, rows in courses:
            vb = np.linspace(-1, 1, rows + 1)
            for k in range(rows):
                v0, v1 = vb[k : k + 2]
                v = (v0 + v1) * 0.5
                us = [tl]
                while us[-1] < tr:
                    us.append(
                        min(
                            tr,
                            us[-1]
                            + r.uniform(0.78, 1.2)
                            * (6.4 if self.full else 13.0)
                            / L
                            * (1 + 0.25 * abs(v)),
                        )
                    )
                for aa, bb in zip(us, us[1:]):
                    t = (aa + bb) * 0.5

                    # Slipped joints lean toward the tail along the outer flank. A separate
                    # opercular turn divides the cheek from the staggered scales.
                    def skew(tt, vv):
                        return min(
                            1,
                            max(
                                0, tt + 0.012 * (1 - vv * vv) * np.sin(np.pi * tt * 1.1)
                            ),
                        )

                    A = np.array(
                        [
                            fishmap(skew(aa, v0), v0),
                            fishmap(skew(bb, v0), v0),
                            fishmap(skew(bb, v1), v1),
                            fishmap(skew(aa, v1), v1),
                        ]
                    )
                    cc = blend(palette[0], palette[1], 0.65)
                    if v < -0.50:
                        cc = blend(palette[5], palette[1], 0.36 + 0.17 * np.sin(t * 15))
                    elif v < -0.06:
                        cc = blend(
                            palette[1], palette[2], 0.62 + 0.22 * wave(t * 26 + k)
                        )
                    elif v < 0.36:
                        cc = blend(palette[2], palette[3], 0.57 + 0.20 * np.sin(t * 23))
                    else:
                        cc = blend(palette[3], palette[6], 0.10 + 0.55 * (v - 0.36))
                    if v < 0.25 and 0.18 < t < 0.76:
                        # Staggered pairs of brown trout ocelli; asymmetry follows each spine.
                        spot = math.sin(
                            t * (75 if copper else 88) + k * 2.45 + 0.9 * np.sin(t * 31)
                        ) + 0.62 * math.sin(k * 2.7 - t * 52)
                        if spot > 1.06:
                            cc = blend(cc, palette[0], 0.8)
                        elif spot > 0.85:
                            cc = blend(cc, palette[4], 0.7)
                    if t > 0.78:
                        cc = blend(
                            cc, palette[3 if copper else 4], 0.28 + 0.2 * np.sin(v * 6)
                        )
                    if self.built:
                        if copper:
                            cc = blend(
                                cc,
                                rgb("d6633d"),
                                0.48 * math.exp(-(((v + 0.15) / 0.55) ** 2)),
                            )
                        else:
                            cc = blend(
                                cc,
                                rgb("718477"),
                                0.39 * math.exp(-(((v + 0.16) / 0.65) ** 2)),
                            )
                        # The lateral line drifts, dark parr bars gather on the shoulder, and
                        # individual pale-edged ocelli become dark, russet or turquoise cuts.
                        lat = 0.18 + 0.09 * np.sin(t * 11 + 0.6)
                        if abs(v - lat) < 0.081 and 0.12 < t < 0.82:
                            cc = blend(cc, palette[6], 0.61)
                        if t < 0.76 and t > 0.22 and v < 0.29:
                            bar = (0.5 + 0.5 * np.cos(70 * t + v * 0.75)) ** 4 * np.exp(
                                -(((v + 0.34) / 0.36) ** 2)
                            )
                            cc = blend(
                                cc,
                                rgb("855543") if copper else rgb("546c62"),
                                bar * 0.77,
                            )
                        if self.full and 0.13 < t < 0.80 and v < 0.52:
                            ph = t * 62.7 + 0.64 * np.sin(v * 15) + k * 1.93
                            if np.cos(ph) > 0.84 and np.cos(k * 2.41 + t * 30) > 0.12:
                                cc = blend(
                                    cc, rgb("563d36") if copper else rgb("394f4a"), 0.81
                                )
                            elif np.cos(ph) > 0.53 and v < 0.25:
                                cc = blend(cc, palette[6], 0.42)
                        if t > 0.82 and v < -0.2:
                            cc = blend(
                                cc, rgb("934c37") if copper else rgb("657667"), 0.4
                            )
                    self.tile(A, cc)

        def stroke(coords, c, thick):
            if self.collect:
                return
            pp = self.project(np.array(coords)) * self.scl
            self.dr.line(
                [tuple(i) for i in pp],
                fill=color(c),
                width=max(1, round(thick * self.scl)),
                joint="curve",
            )

        if self.full:
            # Rosettes set between running flank courses. Each broken halo is a few
            # pale cuts laid around one dark, cobalt or fired-clay tessera.
            for j in range(17):
                t = (
                    0.235
                    + (j % 9) * 0.064
                    + (0.021 if j > 8 else 0)
                    + 0.008 * math.sin(j * 20.6)
                )
                v = (-0.43 if j < 9 else -0.035) + 0.13 * math.sin(j * 2.23)
                uv = fishmap(t, v, 1.1)
                d = norm(sp(t, 1))
                n = np.array([-d[1], d[0]])
                rad = (1.48 + 0.63 * (1 + math.sin(j * 3.31)) * 0.5) * (
                    1 if copper else 0.87
                )

                def op(angle, rr):
                    q = uv.copy()
                    q[:2] += rr * (d * np.cos(angle) * 1.22 + n * np.sin(angle))
                    return q

                count = 6 if j % 4 else 5
                angles = np.linspace(0, TAU, count + 1) + j * 0.52
                outline = np.array([op(a, rad * 1.35) for a in angles[:-1]])
                self.polygon(outline, palette[5])
                for k in range(count):
                    a, b = angles[k : k + 2]
                    cc = palette[6] if (j + k) % 4 else palette[4]
                    self.polygon(
                        np.array(
                            [
                                op(a + 0.06, rad * 0.76),
                                op(a + 0.08, rad * 1.31),
                                op(b - 0.10, rad * 1.26),
                                op(b - 0.06, rad * 0.76),
                            ]
                        ),
                        cc,
                    )
                self.polygon(
                    np.array([op(a, rad * 0.77) for a in angles[:-1]]),
                    rgb("843e30") if copper and j % 3 == 0 else rgb("374641"),
                )
        # Inlaid curved gill cover is an articulated line of separate small cuts.
        for sign in [-1, 1]:
            vs = np.linspace(0, sign * 0.90, 7)
            u = 0.798 + 0.054 * (vs**2) - 0.024 * np.cos(vs * 2)
            for i in range(len(vs) - 1):
                va, vb = vs[i : i + 2]
                ta, tb = u[i : i + 2]
                da = 0.0091 if self.full else 0.007
                # One cut-wide cheek arc, broad enough to remain distinct from grout.
                col = (
                    blend(palette[0], palette[5], 0.20 + 0.09 * (i % 3))
                    if copper
                    else blend(rgb("354641"), palette[5], 0.24)
                )
                self.tile(
                    np.array(
                        [
                            fishmap(ta, va, 1),
                            fishmap(tb, vb, 1),
                            fishmap(tb + da, vb, 1),
                            fishmap(ta + da, va, 1),
                        ]
                    ),
                    col,
                    0.44,
                )
        # Mosaic eyes, an inlaid dark pupil in a warm irregular stone surround.
        for sg in [-1, 1]:
            e = fishmap(0.888, sg * 0.69, 1)
            es = 3.8 if copper else 3.4

            def orb(rad, col):
                a = np.linspace(0, TAU, 14)[:-1]
                pp = np.tile(e, (len(a), 1))
                pp[:, 0] += np.cos(a) * rad
                pp[:, 1] += np.sin(a) * rad
                self.polygon(pp, col)

            orb(es * 1.24, palette[0])
            orb(es * 0.90, palette[6])
            orb(es * 0.56, rgb("292f32"))
            if self.full:
                st = e.copy()
                st[:2] -= 0.68
                self.polygon(
                    np.array(
                        [
                            st + [-0.35, 0, 0],
                            st + [0.3, -0.45, 0],
                            st + [0.5, 0.28, 0],
                            st + [-0.2, 0.5, 0],
                        ]
                    ),
                    rgb("ead9ab"),
                )
        for sg in [-1, 1]:
            stroke(
                [
                    fishmap(0.975, sg * 0.60, 0.3),
                    fishmap(0.986, sg * 0.24, 0.3),
                    fishmap(0.991, 0, 0.3),
                ],
                palette[5],
                0.7,
            )

    def finish(self, out):
        if self.built:
            self.collect = True
            self.shadowmap = Image.new("L", (1000, 563))
            self.shadowdraw = ImageDraw.Draw(self.shadowmap)
            state = self.rng.getstate()
            self.stone()
            for f in self.s["fish"]:
                self.fish(f)
            self.rng.setstate(state)
            self.bedshade = np.asarray(
                self.shadowmap.filter(ImageFilter.GaussianBlur(1.4))
            )
            self.collect = False
        self.substrate = True
        self.water()
        if self.full:
            rng_state = self.rng.getstate()
            self.flank_courses()
            self.rng.setstate(rng_state)
        self.substrate = False
        self.stone()
        for f in self.s["fish"]:
            self.fish(f)
        im = self.im.resize(self.size, Image.Resampling.LANCZOS)
        if self.full:
            # Fine uneven stone grain and granular mortar share the physical surface.
            rng = np.random.default_rng(self.s["seed"] + 320)
            arr = np.asarray(im).astype(np.int16)
            grain = rng.normal(0, 1.68, self.size[::-1]).astype(np.int16)
            arr += grain[:, :, None]
            im = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"))
        meta = PngImagePlugin.PngInfo()
        meta.add_text("Title", self.s["title"])
        im.save(out, pnginfo=meta, compress_level=5)
        for k, p in self.metricpolys.items():
            area = (
                abs(
                    np.sum(
                        p[:, 0] * np.roll(p[:, 1], 1) - p[:, 1] * np.roll(p[:, 0], 1)
                    )
                )
                / 2
            )
            self.measures[k] = dict(
                center=np.round(p.mean(0), 1).tolist(),
                frame_percent=round(area / (1000 * 562.5) * 100, 2),
                bounds=np.round(np.r_[p.min(0), p.max(0)], 1).tolist(),
            )
        rock = self.metricpolys["stone"]
        self.measures["minimum_body_to_rock_gap"] = {
            k: round(float(cdist(v, rock).min()), 1)
            for k, v in self.metricpolys.items()
            if k != "stone"
        }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="render.png")
    p.add_argument("--settings", default=str(BASE / "settings.json"))
    p.add_argument(
        "--stage",
        choices=["camera", "study", "construction", "formal"],
        default="formal",
    )
    p.add_argument("--width", type=int, default=2560)
    p.add_argument("--camera")
    p.add_argument("--measures")
    a = p.parse_args()
    s = json.loads(Path(a.settings).read_text())
    draw = Painter(s, a)
    draw.finish(a.output)
    if a.measures:
        Path(a.measures).write_text(json.dumps(draw.measures, indent=2))


if __name__ == "__main__":
    main()
