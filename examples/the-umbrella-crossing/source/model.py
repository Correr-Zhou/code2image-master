"""Shared orthographic street, umbrella cloth, and articulated pedestrians, in metres."""

import random, json
from pathlib import Path
from math import sin, cos, pi, radians, sqrt
from dataclasses import dataclass

W, H = 1280, 720
PALETTE = {}  # Populated from the five physical swatches in parameters.json.


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, k):
    return tuple(x * k for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def length(a):
    return sqrt(dot(a, a))


def norm(a):
    return mul(a, 1 / max(1e-9, length(a)))


def lerp(a, b, k):
    return add(a, mul(sub(b, a), k))


def unit(t):
    return (cos(t), sin(t))


def num(x):
    return f"{x:.2f}"


def pt(p):
    return " ".join(num(x) for x in p[:2])


def polygon(points):
    return "M" + " L".join(pt(p) for p in points) + " Z"


def path(d, fill="n", stroke=None, width=1, attrs=""):
    return (
        f'<path d="{d}" fill="{PALETTE.get(fill,fill)}" '
        + (
            f'stroke="{PALETTE.get(stroke,stroke)}" stroke-width="{num(width)}" stroke-linecap="round" stroke-linejoin="round" '
            if stroke
            else ""
        )
        + attrs
        + "/>"
    )


def poly(points, c, stroke=None, width=1):
    return path(polygon(points), c, stroke, width)


def line(points, c, w):
    return path("M" + " L".join(pt(p) for p in points), "none", c, w)


def circle(c, r, k):
    return f'<circle cx="{num(c[0])}" cy="{num(c[1])}" r="{num(r)}" fill="{PALETTE.get(k,k)}"/>'


def group(name, s):
    return f'<g id="{name}">{s}</g>'


@dataclass
class Cam:
    yaw: float = 34
    elev: float = 57
    span: float = 10.1
    ox: float = 0
    oy: float = 0

    def project(self, v):
        a, e = radians(self.yaw), radians(self.elev)
        x, y, z = sub(v, (self.ox, self.oy, 0))
        k = W / self.span
        return (
            W * 0.5 + k * (cos(a) * x + sin(a) * y),
            H * 0.57 + k * (sin(e) * (sin(a) * x - cos(a) * y) - cos(e) * (z - 1.15)),
        )

    def at(self, u, v, z):
        a, e = radians(self.yaw), radians(self.elev)
        dx = (u - W * 0.5) * self.span / W
        q = ((v - H * 0.57) * self.span / W + cos(e) * (z - 1.15)) / sin(e)
        return (cos(a) * dx + sin(a) * q + self.ox, sin(a) * dx - cos(a) * q + self.oy, z)

    def depth(self, v):
        a, e = radians(self.yaw), radians(self.elev)
        return cos(e) * (sin(a) * v[0] - cos(a) * v[1]) + sin(e) * v[2]


class Person:
    def __init__(self, spec):
        self.id = spec["id"]
        self.h = spec["height_m"]
        self.r = spec["radius_m"]
        self.ribs = spec["panels"]
        self.rot = radians(spec["rotation_deg"])
        self.step = spec["stride_m"]
        self.base = spec["base"]
        self.tilt = spec["tilt"]
        self.fabric_name = spec["fabric"]
        self.grip_reach = spec.get("grip_reach_m", (0, 0))
        self.coat = spec["coat"]
        self.carrying = spec["carrying"]
        self.forward = (*unit(radians(spec["bearing_deg"])), 0)
        self.side = (-self.forward[1], self.forward[0], 0)
        self.origin = (*spec["position_m"], 0)
        self.poleHeight = self.h * 1.13
        self.crown = self.r * {
            "domino": 0.48,
            "confetti": 0.44,
            "pinwheel": 0.37,
            "double-stripe": 0.49,
        }.get(self.fabric_name, 0.40)

    def loc(self, f, s, z):
        return add(self.origin, add(mul(self.forward, f), add(mul(self.side, s), (0, 0, z))))

    def pole(self, z):
        # Lean the shaft about its fixed canopy socket when a walker gathers
        # the handle toward the front of the coat.
        u = max(0, (self.poleHeight - z) / (self.poleHeight - 0.74 * self.h))
        fore, side = self.grip_reach
        return add(
            self.loc(0.11 * self.h + u * fore, -0.070 * self.h + u * side, z),
            (self.tilt[0] * (z - self.h), self.tilt[1] * (z - self.h), 0),
        )

    def fabric(self, j, u, t):
        a = self.rot + j * 2 * pi / self.ribs
        b = a + 2 * pi / self.ribs
        va, vb = unit(a), unit(b)
        x, y = mul(lerp(va, vb, u), self.r * t)
        # Rib curvature, tension sag between bows, upward scallop along the hem.
        mid = 4 * u * (1 - u)
        z = (
            self.poleHeight
            + self.crown * (1 - t**1.72)
            - self.tilt[0] * x
            - self.tilt[1] * y
            + mid * self.r * (0.070 * t**4 - 0.034 * sin(pi * t))
        )
        return add(self.pole(self.poleHeight), (x, y, z - self.poleHeight))


def ik(root, target, pole, a, b):
    axis = norm(sub(target, root))
    dist = min(a + b - 1e-6, max(abs(a - b) + 1e-6, length(sub(target, root))))
    bend = norm(sub(sub(pole, root), mul(axis, dot(sub(pole, root), axis))))
    along = (a * a - b * b + dist * dist) / (2 * dist)
    return [
        root,
        add(root, add(mul(axis, along), mul(bend, sqrt(max(0, a * a - along * along))))),
        add(root, mul(axis, dist)),
    ]


def pose(person):
    P = person
    h = P.h
    legs = []
    arms = []
    for side in [-1, 1]:
        lateral = side * 0.066 * h
        hip = P.loc(
            -0.024 * h,
            lateral,
            min(
                0.491 * h,
                0.044 * h + sqrt(max(0.01, (0.494 * h) ** 2 - (abs(P.step) + 0.025 * h) ** 2)),
            ),
        )
        foot = P.loc(
            side * P.step,
            lateral + side * 0.019 * h,
            (0.045 + (0.036 if side * P.step < 0 else 0)) * h,
        )
        legs.append(ik(hip, foot, P.loc(0.63 * h, lateral, 0.28 * h), 0.256 * h, 0.248 * h))
        shoulder = P.loc(0.048 * h, side * 0.112 * h, 0.821 * h)
        hand = P.pole(h * 0.74) if side < 0 else P.loc(-P.step * 0.62, side * 0.18 * h, 0.54 * h)
        arms.append(
            ik(shoulder, hand, P.loc(-0.21 * h, side * 0.26 * h, 0.64 * h), 0.187 * h, 0.167 * h)
        )
    return legs, arms


def panel(P, C, j):
    seq = (
        [(0, i / 14) for i in range(15)]
        + [(i / 12, 1) for i in range(1, 13)]
        + [(1, i / 14) for i in range(13, -1, -1)]
    )
    return [C.project(P.fabric(j, u, t)) for u, t in seq]
