"""Shared world is x along channel, z away from observer and h height in brush units."""

from math import sin, cos, radians, tanh
from contour import path

SELECTED_CAMERA = (-11, 22, 1.20, 409, 368)


class Camera:
    def __init__(self, c):
        self.yaw, self.el, self.s, self.cx, self.cy = c

    def proj(self, x, z, h=0):
        a, b = radians(self.yaw), radians(self.el)
        return (
            self.cx + self.s * (cos(a) * x + sin(a) * z),
            self.cy - self.s * (sin(b) * (-sin(a) * x + cos(a) * z) + cos(b) * h),
        )

    def matrix(self, z):
        a, b, c = (
            self.proj(-238, z, 310),
            self.proj(-237, z, 310),
            self.proj(-238, z, 309),
        )
        return (
            "matrix("
            + " ".join(
                f"{v:.6f}"
                for v in [b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1], *a]
            )
            + ")"
        )


def shore(x):
    return 0.28 * x + 94 * tanh(x / 125) - 14 + 35 * sin(x / 136)


def width(x):
    return (
        228
        + 107 * tanh((x - 75) / 138)
        + 33 * cos(x / 150)
        + 90 * (1 + tanh((x - 235) / 180))
    )


def stream(x, f):
    return shore(x) - f * width(x)


def number(n):
    return f"{n:.2f}"


def pts(a):
    return " ".join(f"{number(x)},{number(y)}" for x, y in a)


def poly(a, f, s=None, sw=1):
    return path("M" + pts(a) + "Z", f, s, sw)


def band(cam, lo, hi):
    xs = list(range(-1350, 1501, 8))
    return [cam.proj(x, stream(x, lo)) for x in xs] + [
        cam.proj(x, stream(x, hi)) for x in reversed(xs)
    ]


def resting_ledge(cam):
    # An outcrop along the three contact points edged by different strata;
    # z interpolates the far rear and far fore support and the near rear support.
    xp = [-670, -494, -390, -300, -235, -189, -117, -65, -15, 8, 20]
    zp = [-18, 15, 33, 5, -11, -3, 9, 12, 9, -2, -10]
    line = list(zip(xp, zp))
    base = []
    for i, (x, z) in enumerate(line):
        gain = sin(3.14159 * i / (len(line) - 1))
        base.append((x, z - 55 * gain - 3 * gain * sin(i * 1.4)))
    top = [cam.proj(x, z) for x, z in line]
    bottom = [cam.proj(x, z) for x, z in base]
    return poly(top + bottom[::-1], "#b78060") + poly(
        top
        + [cam.proj(x, z * 0.65 + z2 * 0.35) for (x, z), (_, z2) in zip(line, base)][
            ::-1
        ],
        "#c39671",
    )
