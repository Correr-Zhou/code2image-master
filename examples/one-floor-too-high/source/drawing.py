"""Original vector drawing primitives, local figure construction and projection."""

from math import *
from html import escape
import json
from pathlib import Path

P = json.loads(Path(__file__).with_name("parameters.json").read_text())

ink = P["palette"]["ink"]
parts = []


def fmt(n):
    return f"{n:.3f}".rstrip("0").rstrip(".")


def xy(p):
    return ",".join(fmt(float(z)) for z in p[:2])


def el(tag, **attrs):
    parts.append(
        "<"
        + tag
        + " "
        + " ".join(f'{k.replace("_","-")}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
        + "/>"
    )


def grp(name="", t=""):
    parts.append(f'<g id="{name}" transform="{t}">')


def end():
    parts.append("</g>")


def path(d, c="none", s=ink, w=1.5):
    el("path", d=d, fill=c, stroke=s, stroke_width=fmt(w))


def poly(points, c, s=ink, w=1.45):
    el(
        "polygon",
        points=" ".join(xy(p) for p in points),
        fill=c,
        stroke=s,
        stroke_width=fmt(w),
    )


def line(points, c=ink, w=1.45):
    el(
        "polyline",
        points=" ".join(xy(p) for p in points),
        fill="none",
        stroke=c,
        stroke_width=fmt(w),
    )


def oval(x, y, rx, ry, c, s=ink, w=1.5):
    el(
        "ellipse",
        cx=fmt(x),
        cy=fmt(y),
        rx=fmt(rx),
        ry=fmt(ry),
        fill=c,
        stroke=s,
        stroke_width=fmt(w),
    )


def box(x, y, w, h, c, s=ink, sw=1.5):
    el(
        "rect",
        x=fmt(x),
        y=fmt(y),
        width=fmt(w),
        height=fmt(h),
        fill=c,
        stroke=s,
        stroke_width=fmt(sw),
    )


def start():
    parts.clear()
    parts.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1200 675" stroke-linecap="round" stroke-linejoin="round"><title>One Floor Too High</title>'
    )


def save(file):
    open(file, "w").write("\n".join(parts) + "</svg>")


def ik(a, b, L, M, sign):
    dx, dy = b[0] - a[0], b[1] - a[1]
    dist = hypot(dx, dy)
    assert abs(L - M) < dist < L + M, (a, b, dist, L, M)
    u = (dx / dist, dy / dist)
    t = (L * L - M * M + dist * dist) / (2 * dist)
    v = sign * sqrt(max(0, L * L - t * t))
    return (a, (a[0] + t * u[0] - v * u[1], a[1] + t * u[1] + v * u[0]), b)


class Room:
    def __init__(self, cam):
        th, el, self.scale, self.cx, self.cz = cam
        self.ct, self.st, self.ce, self.se = (
            cos(radians(th)),
            sin(radians(th)),
            cos(radians(el)),
            sin(radians(el)),
        )
        self.left = P["stairs"]["start"]
        self.count = P["stairs"]["count"]
        self.run = P["stairs"]["run"]
        self.rise = P["stairs"]["rise"]
        self.high = self.count * self.rise
        self.right = self.left + self.count * self.run
        self.rear = 1.46
        self.front = -0.48
        self.courier = (self.right + 0.52, 1.02, self.high)
        self.resident = (0.94, 1.23, 0)

    def p(self, x, y, z):
        x -= self.cx
        y -= 0.45
        z -= self.cz
        return 600 + self.scale * (self.ct * x - self.st * y), 337.5 - self.scale * (
            self.se * (self.st * x + self.ct * y) + self.ce * z
        )

    def projpoly(self, pts, c, s=ink, w=1.45):
        poly([self.p(*p) for p in pts], c, s, w)

    def projline(self, pts, c=ink, w=1.45):
        line([self.p(*p) for p in pts], c, w)

    def wallplane(self, y):
        return self.plane((0, y, 0), (1, 0, 0), (0, 0, -1))

    def plane(self, o, x, y):
        a = self.p(*o)

        def dif(v):
            b = self.p(*(i + j for i, j in zip(o, v)))
            return b[0] - a[0], b[1] - a[1]

        b, c = dif(x), dif(y)
        return "matrix(" + " ".join(fmt(v) for v in (*b, *c, *a)) + ")"
