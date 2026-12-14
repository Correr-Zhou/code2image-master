"""Courtyard geometry in metres, including the light rays and the working pose."""

import math
import numpy as np

A = np.array


def v(*p):
    return A(p, dtype=float)


def unit(p):
    return p / max(0.00001, np.linalg.norm(p))


def mix(a, b, t):
    return A(a) * (1 - t) + A(b) * t


class Camera:
    def __init__(self, az, el, span, tx, ty, tz):
        a, e = np.radians([az, el])
        self.r = v(math.cos(a), -math.sin(a), 0)
        self.f = v(math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))
        self.u = np.cross(self.r, self.f)
        self.t = v(tx, ty, tz)
        self.k = 1280 / span

    def __call__(self, p):
        d = A(p) - self.t
        k = self.k / (1 - np.dot(d, self.f) / 22)
        return v(640 + np.dot(d, self.r) * k, 360 - np.dot(d, self.u) * k)


def clip(poly, axis):
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        if p[axis] >= 0:
            out.append(p)
        if (p[axis] < 0) != (q[axis] < 0):
            out.append(mix(p, q, p[axis] / (p[axis] - q[axis])))
    return out


class Court:
    def __init__(self, settings):
        g = settings["stair"]
        self.n = g["count"]
        self.rise = g["rise"]
        self.run = g["going"]
        self.land = g["landing"]
        self.left = g["left"]
        self.right = g["right"]
        self.ray = A(settings["sun_ray"])
        self.base = A(settings["caretaker"])
        self.drain = A(settings["drain"])

    def stair(self):
        f = []
        l, r = self.left, self.right
        for j in range(self.n):
            a = 0 if j == 0 else self.land + j * self.run
            b = self.land + (j + 1) * self.run
            h = (self.n - j) * self.rise
            f.append(("side", j, [v(r, a, 0), v(r, b, 0), v(r, b, h), v(r, a, h)]))
            f.append(
                (
                    "riser",
                    j,
                    [
                        v(l, b, h - self.rise),
                        v(r, b, h - self.rise),
                        v(r, b, h),
                        v(l, b, h),
                    ],
                )
            )
            f.append(("top", j, [v(l, a, h), v(r, a, h), v(r, b, h), v(l, b, h)]))
        return f

    def rail(self):
        r = self.right - 0.10
        y0 = self.land + 0.18
        y1 = y0 + (self.n - 1) * self.run
        h = lambda y: self.n * self.rise - (y - y0) * self.rise / self.run + 0.75
        out = [
            (v(r, 0, h(y0)), v(r, y0, h(y0)), 0.043),
            (v(r, y0, h(y0)), v(r, y1, h(y1)), 0.043),
        ]
        for j in range(0, self.n, 3):
            y = y0 + j * self.run
            out.append((v(r, y, h(y) - 0.76), v(r, y, h(y)), 0.035))
        return out

    def shadow(self, recv):
        ray = self.ray
        axis = 1 if recv == "wall" else 2
        shape = [p for _, _, p in self.stair()]
        for a, b, w in self.rail():
            u = unit(b - a)
            # ray-facing cross section of the round iron section
            n = unit(np.cross(u, ray)) * w * 0.5
            shape.append([a + n, b + n, b - n, a - n])
        for p in shape:
            q = [vtx - ray * (vtx[axis] / ray[axis]) for vtx in p]
            out = clip(q, 2 if axis == 1 else 1)
            if len(out) > 2:
                yield out


def solve(root, target, pole, l, m):
    d = target - root
    u = unit(d)
    k = np.linalg.norm(d)
    a = (l * l - m * m + k * k) / (2 * k)
    p = unit(pole - root - u * np.dot(pole - root, u))
    return root + u * a + p * math.sqrt(max(0, l * l - a * a))


class Pose:
    """The worker reaches in positive local x; the drawing reflects that axis to face the stair."""

    def __init__(self, base):
        self.base = base
        self.tip = v(1.22, 0.19, 0)
        self.tie = v(1.04, 0.14, 0.25)
        self.end = v(0.625, -0.045, 1.64)
        self.hip = [v(-0.025, -0.085, 0.87), v(-0.06, 0.095, 0.88)]
        self.sh = [v(0.40, -0.08, 1.33), v(0.35, 0.14, 1.32)]
        self.ank = [v(0.27, -0.14, 0.082), v(-0.34, 0.16, 0.082)]
        self.hand = [mix(self.tie, self.end, 0.81), mix(self.tie, self.end, 0.56)]
        self.knee = [
            solve(r, t, v(0.8, y, 0.65), 0.456, 0.433)
            for r, t, y in zip(self.hip, self.ank, [-0.14, 0.16])
        ]
        self.elbow = [
            solve(self.sh[0], self.hand[0], v(0.78, -0.26, 0.98), 0.31, 0.276),
            solve(self.sh[1], self.hand[1], v(-0.37, 0.24, 0.88), 0.31, 0.276),
        ]

    def mass_projection(self):
        # Relative weights of head, trunk/pelvis, thighs, shins, arms, feet.
        parts = [(v(0.37, 0, 1.52), 0.079), (v(0.035, 0, 1.035), 0.50)]
        for i in (0, 1):
            parts.extend(
                [
                    (mix(self.hip[i], self.knee[i], 0.45), 0.10),
                    (mix(self.ank[i], self.knee[i], 0.60), 0.047),
                    (mix(self.elbow[i], self.sh[i], 0.46), 0.047),
                    (self.ank[i], 0.013),
                ]
            )
        return sum(p * w for p, w in parts) / sum(w for p, w in parts)
