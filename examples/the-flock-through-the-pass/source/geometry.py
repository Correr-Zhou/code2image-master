"""Native two-dimensional drawing primitives and the shared three-dimensional projection."""

import math
from math import cos, sin, pi
import numpy as np
from PIL import Image, ImageDraw


def spline(points, closed=True, tension=0.46, steps=6):
    a = np.asarray(points, float)
    n = len(a)
    result = []
    for i in range(n if closed else n - 1):
        b = a[i]
        c = a[(i + 1) % n]
        v = (c - a[(i - 1) % n if closed else max(0, i - 1)]) * tension
        w = (a[(i + 2) % n if closed else min(n - 1, i + 2)] - b) * tension
        for j in range(steps):
            t = j / steps
            tt = t * t
            ttt = tt * t
            result.append(
                tuple(
                    (2 * ttt - 3 * tt + 1) * b
                    + (ttt - 2 * tt + t) * v
                    + (-2 * ttt + 3 * tt) * c
                    + (ttt - tt) * w
                )
            )
    if not closed:
        result.append(tuple(a[-1]))
    return result


class Surface:
    def section(self, name):
        """A bitmap is drawn in place. The editable vector backend names each group."""
        pass

    def __init__(self, scale=2):
        self.scale = scale
        self.image = Image.new("RGB", (round(1000 * scale), round(540 * scale)))
        self.draw = ImageDraw.Draw(self.image)


class Pen:
    def __init__(self, surface, transform=None):
        self.surface = surface
        self.transform = transform or (lambda x, y: (x, y))

    def child(self, x, y, sx=1, sy=None, shear=0):
        sy = sx if sy is None else sy
        return type(self)(self.surface, lambda u, v: self.transform(x + sx * u, y + sy * v + shear * u))

    def pts(self, points):
        k = self.surface.scale
        return [(round(x * k), round(y * k)) for x, y in (self.transform(*p) for p in points)]

    def poly(self, p, c):
        self.surface.draw.polygon(self.pts(p), fill=c)

    def blob(self, p, c, t=0.46):
        self.poly(spline(p, tension=t), c)

    def line(self, p, c, w=1):
        # Width is in picture units for an unscaled pen, local units for a child.
        u, v = self.transform(0, 0)
        x, y = self.transform(0, 1)
        s = math.hypot(x - u, y - v)
        self.surface.draw.line(
            self.pts(p), fill=c, width=max(1, round(s * self.surface.scale * w)), joint="curve"
        )

    def stroke(self, p, c, w=1):
        self.line(spline(p, False), c, w)

    def oval(self, x, y, rx, ry, c):
        self.poly([(x + rx * cos(i * pi / 20), y + ry * sin(i * pi / 20)) for i in range(40)], c)

    def diamond(self, x, y, w, h, c):
        self.poly([(x - w, y), (x, y - h), (x + w, y), (x, y + h)], c)


class Camera:
    def __init__(self, az, el, scale, cx, cy):
        self.a = math.radians(az)
        self.e = math.radians(el)
        self.scale = scale
        self.cx = cx
        self.cy = cy

    def depth(self, x, y, z=0):
        return (x * sin(self.a) + y * cos(self.a)) * cos(self.e) + z * sin(self.e)

    def __call__(self, x, y, z=0):
        f = x * sin(self.a) + y * cos(self.a)
        k = self.scale * 36 / (36 - self.depth(x, y, z))
        return (
            self.cx + (x * cos(self.a) - y * sin(self.a)) * k,
            self.cy + (f * sin(self.e) - z * cos(self.e)) * k,
        )


def ik(a, b, l, m, side):
    a, b = np.array(a), np.array(b)
    d = np.linalg.norm(b - a)
    u = (b - a) / d
    t = (l * l - m * m + d * d) / (2 * d)
    return tuple(a + t * u + side * math.sqrt(max(0, l * l - t * t)) * np.array([-u[1], u[0]]))


def shepherd_chains():
    hip = (-1, -51)
    shoulder = (1, -80)
    chains = [
        (hip, (-14, -4), 26, 24, -1),
        (hip, (15, -3), 26, 25, -1),
        (shoulder, (-9, -49), 18, 16, 1),
        (shoulder, (20, -64), 18, 16, 1),
    ]
    return [(a, ik(a, b, l, m, side), b) for a, b, l, m, side in chains]
