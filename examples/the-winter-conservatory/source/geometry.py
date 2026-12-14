"""Metres in the conservatory. Curves, rails, foliage and light share this frame."""

from pathlib import Path
from math import sin, cos, pi
import math
import json
import random
import numpy as np

BASE = Path(__file__).resolve().parent
cfg = json.loads((BASE / "parameters.json").read_text())
ink, plate, paper = (cfg[k] for k in ("ink", "plate", "paper"))


def vec(*coords):
    return np.array(coords, dtype=float)


def unit(v):
    return v / max(1.0e-9, np.linalg.norm(v))


def lerp(a, b, t):
    return (1 - t) * a + t * b


def quad(p, m, e, t):
    return p * (1 - t) ** 2 + m * (2 * t * (1 - t)) + e * t * t


def pts(d):
    return " ".join(f"{p[0]:.2f},{p[1]:.2f}" for p in d)


def tint(a, b, t):
    a = tuple(int(a[i : i + 2], 16) for i in (1, 3, 5))
    b = tuple(int(b[i : i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(x+(y-x)*min(1,max(0,t))):02x}" for x, y in zip(a, b))


def tone(weight):
    return tint(plate, ink, weight)


class Camera:
    def __init__(self):
        values = cfg["camera"]
        self.eye = vec(*values["eye"])
        self.f = values["focal"]
        self.forward = unit(vec(*values["aim"]) - self.eye)
        self.right = unit(np.cross(vec(0, 1, 0), self.forward))
        self.up = np.cross(self.forward, self.right)

    def depth(self, p):
        return np.dot(p - self.eye, self.forward)

    def scale(self, p):
        return self.f / max(0.35, self.depth(p))

    def proj(self, p):
        d = p - self.eye
        s = self.scale(p)
        return vec(800 + s * np.dot(d, self.right), 425 - s * np.dot(d, self.up))


class Plate:
    def __init__(self, detail=True):
        self.cam = Camera()
        self.detail = detail
        self.data = []
        self.defs = []
        self.counter = 0

    def line(self, points, w=0.75, c=ink):
        if len(points) > 1:
            self.data.append(
                f'<polyline points="{pts(points)}" fill="none" stroke="{c}" stroke-width="{w:.3f}"/>'
            )

    def poly(self, points, fill, edge="none", w=0):
        self.data.append(
            f'<polygon points="{pts(points)}" fill="{fill}" stroke="{edge}" stroke-width="{w:.3f}"/>'
        )

    def dot(self, p, rx, ry, c):
        self.data.append(
            f'<ellipse cx="{p[0]:.2f}" cy="{p[1]:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{c}"/>'
        )

    def clip(self, points):
        self.counter += 1
        name = f"cut-{self.counter}"
        self.defs.append(f'<clipPath id="{name}"><polygon points="{pts(points)}"/></clipPath>')
        self.data.append(f'<g clip-path="url(#{name})">')

    def group(self, name):
        self.data.append(f'<g id="{name}">')

    def end(self):
        self.data.append("</g>")

    def pp(self, points):
        return [self.cam.proj(p) for p in points]

    def wire(self, points, w=0.75, c=ink):
        self.line(self.pp(points), w, c)

    def face(self, points, fill, edge="none", w=0):
        self.poly(self.pp(points), fill, edge, w)

    def wline(self, a, b, width, c):
        self.wire([a, b], max(0.20, self.cam.scale((a + b) * 0.5) * width), c)

    def write(self, filename):
        from html import escape

        title = escape(cfg["title"])
        filename.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1600 900"><title>{title}</title><defs><clipPath id="plate"><rect x="40" y="31" width="1520" height="797"/></clipPath>{"".join(self.defs)}</defs><rect width="1600" height="900" fill="{paper}"/><rect x="38.5" y="29.7" width="1522.6" height="799.6" fill="none" stroke="{tone(.23)}" stroke-width=".8"/><rect x="39" y="30.5" width="1522" height="799" fill="{plate}"/><g stroke-linecap="round" stroke-linejoin="round">{"".join(self.data)}</g><path d="M0 0 H1600 V900 H0 Z M40 31 V828 H1560 V31 Z" fill="{paper}" fill-rule="evenodd"/><rect x="38.6" y="29.6" width="1522.8" height="799.8" fill="none" stroke="{tone(.20)}" stroke-width=".65"/><text id="caption" x="800" y="870" font-family="Liberation Serif" font-style="italic" font-size="27" letter-spacing="1.2" text-anchor="middle" fill="{ink}">{title}</text></svg>'
        )


archdata = cfg["architecture"]
AisleX = archdata["gate_center"]
gateZ = archdata["gate_depth"]
gateR = archdata["gate_radius"]
spring = archdata["gate_spring"]
spacing = archdata["bay_spacing"]
bays = np.arange(gateZ - 2 * spacing, 27, spacing)
crown = vec(*cfg["palm"]["crown"])
foot = vec(*cfg["palm"]["foot"])
fronds = [
    (-2.43, -0.63, -0.22, 0.94),
    (-1.95, 0.63, -1.05, 1.1),
    (-2.18, 1.36, 1.36, 1.20),
    (-1.07, 2.05, 0.69, 0.89),
    (-0.29, 1.93, 1.8, 0.9),
    (1.34, 1.25, 1.3, 1.09),
    (1.89, 0.5, 0.45, 1.06),
    (0.41, -0.57, -1.18, 1.01),
    (-0.76, -0.77, -1.49, 0.79),
    (1.87, -0.32, 2.12, cfg["palm"]["low_frond_rise"]),
]


def rachis(k, t):
    x, y, z, load = fronds[k]
    return (
        crown
        + vec(x, y, z) * t
        + vec(0.09 * sin(t * pi) * (k % 3 - 1), load * 3.6 * t * (1 - t), 0)
    )


def blades(k):
    count = cfg["palm"]["pinnae_per_side"]
    rng = random.Random(192 + k * 31)
    along = unit(vec(fronds[k][0], 0, fronds[k][2]))
    side = vec(-along[2], 0, along[0])
    for i in range(count):
        for sign in (-1, 1):
            t = 0.10 + 0.875 * (i + rng.uniform(-0.28, 0.28)) / count
            p = rachis(k, t)
            length = (
                (0.20 + 0.77 * sin(pi * t) ** 0.65)
                * (1.17 if k == 9 else 0.95)
                * rng.uniform(0.82, 1.12)
            )
            length *= min(1, ((1 - i / (count - 1)) * 2.9 + 0.025) ** 0.93)
            e = p + length * (
                side * sign * rng.uniform(0.39, 0.79)
                + along * (0.22 + 0.42 * t)
                + vec(0, -(0.50 + 0.42 * t), 0)
            )
            m = (p + e) * 0.5 + vec(0, length * 0.24, 0)
            yield p, m, e, length, sign, i


def roof(theta, z, inset=0):
    return vec((3.96 - inset) * cos(theta), 3.15 + (2.56 - inset) * sin(theta), z)


def bedge(s, z):
    return AisleX + s * (1.12 + 0.39 * math.exp(-(((z - 0.6) / 1.9) ** 2)))


def arch(r=gateR, z=gateZ):
    return (
        [vec(AisleX - r, 0, z)]
        + [vec(AisleX + r * cos(a), spring + r * sin(a), z) for a in np.linspace(pi, 0, 65)]
        + [vec(AisleX + r, 0, z)]
    )


def shadow(p):
    dx, dz = cfg["light_shear"]
    return vec(p[0] + dx * p[1], 0.002, p[2] + dz * p[1])
