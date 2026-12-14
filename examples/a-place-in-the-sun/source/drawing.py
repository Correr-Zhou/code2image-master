"""Sidewalk set, bentwood chair, projection and figures. Units are metres."""

from pathlib import Path
from math import sin, cos, pi, radians, hypot, sqrt

C = {
    "paper": "#f7edda",
    "ink": "#263d48",
    "glass": "#344f58",
    "teal": "#50767a",
    "frame": "#254b50",
    "wall": "#efd4a5",
    "shadowwall": "#9babaa",
    "floor": "#f7ce8e",
    "shade": "#9cadb7",
    "wood": "#ae563c",
    "woodS": "#764b48",
    "cane": "#f2b86d",
    "shirt": "#f8e8c5",
    "apron": "#245d72",
    "apronD": "#204957",
    "skinW": "#b26c50",
    "skinR": "#e4a57f",
    "coat": "#446b67",
    "coatD": "#304f52",
    "scarf": "#d46341",
    "beret": "#974937",
}
buf = []


def put(s):
    buf.append(s)


def fmt(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def pt(p):
    return " ".join(fmt(q) for q in p[:2])


def path(d, fill, stroke="none", sw=1, extra=""):
    put(
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{fmt(sw)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )


def poly(p, c, stroke="none", sw=1):
    path("M" + " L".join(pt(q) for q in p) + " Z", c, stroke, sw)


def line(p, c, w):
    path("M" + " L".join(pt(q) for q in p), "none", c, w)


def rect(x, y, w, h, c):
    put(
        f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" fill="{c}"/>'
    )


def ellipse(x, y, rx, ry, c):
    put(
        f'<ellipse cx="{fmt(x)}" cy="{fmt(y)}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="{c}"/>'
    )


def group(s=""):
    put("<g " + s + ">")


def end():
    put("</g>")


def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, k):
    return tuple(x * k for x in a)


def length(a):
    return sqrt(sum(x * x for x in a))


def unit(a):
    return mul(a, 1 / max(length(a), 0.000001))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def ik(root, target, pole, l1, l2):
    axis = unit(sub(target, root))
    n = sub(pole, root)
    side = unit(sub(n, mul(axis, dot(axis, n))))
    dist = min(length(sub(target, root)), l1 + l2 - 0.00001)
    reach = (dist * dist + l1 * l1 - l2 * l2) / (2 * dist)
    return add(
        root, add(mul(axis, reach), mul(side, sqrt(max(l1 * l1 - reach * reach, 0))))
    )


class Camera:
    def __init__(self, az=18, el=13, scale=165, cx=186, ground=505):
        self.az = radians(az)
        self.el = radians(el)
        self.s = scale
        self.cx = cx
        self.g = ground

    def __call__(self, p):
        x, y, z = p
        return (
            self.cx + self.s * (cos(self.az) * x + sin(self.az) * y),
            self.g
            - self.s
            * (cos(self.el) * z + sin(self.el) * (cos(self.az) * y - sin(self.az) * x)),
        )

    def depth(self, p):
        return (
            cos(self.el) * (sin(self.az) * p[0] - cos(self.az) * p[1])
            + sin(self.el) * p[2]
        )


# Rays leave the underside of the canopy and travel leftward and toward the wall.
LIGHT = (-0.342, 0.19)
END = 1.22
EAVE = 3.44
FAR = 1.23


def sun_x(z):
    return END + LIGHT[0] * (EAVE - z)


def paint3(ps, color):
    poly([P(p) for p in ps], color)


def stroke3(ps, c, w):
    line([P(p) for p in ps], c, w * P.s)


def wall(x0, z0, x1, z1, c, y=FAR):
    paint3([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], c)


def rnd3(x, y, z, rx, ry, N=34):
    return [
        (x + rx * cos(t * 2 * pi / N), y + ry * sin(t * 2 * pi / N), z)
        for t in range(N)
    ]


def disc3(x, y, z, rx, ry, color):
    paint3(rnd3(x, y, z, rx, ry), color)


class Chair:
    def __init__(self, x, y, tilt):
        self.x = x
        self.y = y
        self.t = radians(tilt)

    def __call__(self, x, y, z):
        # The front shoes stay planted while the back pair rise.
        pivot = 0.257
        return (
            self.x + pivot + (x - pivot) * cos(self.t) + z * sin(self.t),
            self.y + y,
            -(x - pivot) * sin(self.t) + z * cos(self.t),
        )

    def arc(self, rx, ry, h, base, z):
        return [
            self(
                base - 0.04 * sin(t * pi / 40),
                ry * cos(t * pi / 40),
                z + h * sin(t * pi / 40),
            )
            for t in range(41)
        ]

    def parts(self):
        arcs = [
            self.arc(0, 0.205, 0.375, -0.213, 0.54),
            self.arc(0, 0.143, 0.235, -0.215, 0.55),
        ]
        legs = []
        for yy in [0.18, -0.18]:
            legs += [
                [
                    self(-0.27, yy * 1.23, 0),
                    self(-0.214, yy, 0.44),
                    self(-0.213, yy / 0.18 * 0.205, 0.54),
                ],
                [self(0.257, yy * 1.2, 0), self(0.184, yy, 0.459)],
            ]
        return legs, arcs

    def seat(self, z):
        return [self(x, y, z) for x, y, _ in rnd3(0, 0, 0, 0.244, 0.224, 52)]

    def hand(self, near):
        return self(-0.241, -0.147 if near else 0.146, 0.805)


def rib(points, radii, c):
    # Swept contour through painted widths. Smooth joins at the IK bend.
    L = []
    R = []
    for i, p in enumerate(points):
        d = unit(sub(points[min(i + 1, len(points) - 1)], points[max(i - 1, 0)]))
        n = (-d[1], d[0])
        L.append(add(p, mul(n, radii[i])))
        R.append(sub(p, mul(n, radii[i])))
    coords = L + R[::-1]
    d = "M" + pt(mix(coords[-1], coords[0], 0.5))
    for i, q in enumerate(coords):
        d += " Q" + pt(q) + " " + pt(mix(q, coords[(i + 1) % len(coords)], 0.5))
    path(d + " Z", c)


def person_setup(role, c):
    if role == "push":
        return [-0.50, -0.02, 0.84], [-0.145, -0.03, 1.23], 1
    if role == "watch":
        return [-2.53, 1.36, 0.91], [-2.31, 1.24, 1.39], 1
    if role == "wait":
        return [-1.17, -0.18, 0.853], [-1.10, -0.18, 1.298], 1
    return [c.x - 0.04, c.y, 0.534], [c.x - 0.095, c.y + 0.015, 1.04], 1


def pose(role, c):
    hip, should, face = person_setup(role, c)
    hip = tuple(hip)
    should = tuple(should)
    limbs = []
    for near in [False, True]:
        yy = -0.102 if near else 0.107
        h = add(hip, (0, yy, 0))
        sh = add(should, (0, yy, 0))
        if role == "push":
            foot = (-0.80 if near else -0.405, yy - 0.02, 0.07)
            hand = c.hand(near)
        elif role == "watch":
            foot = (hip[0] + (0.03 if near else -0.15), hip[1] + yy, 0.07)
            hand = (-2.04 if near else -2.29, 1.03, 1.065)
        elif role == "wait":
            foot = (hip[0] + (-0.08 if near else 0.07), hip[1] + yy, 0.07)
            hand = (
                hip[0] + (0.39 if near else 0.175),
                hip[1] + yy,
                0.87 if near else 0.88,
            )
        else:
            foot = (hip[0] + (0.455 if near else 0.54), hip[1] + yy, 0.066)
            hand = (
                hip[0] + (0.279 if near else 0.280),
                hip[1] + (yy if near else 0.065),
                0.917 if near else 0.915,
            )
        ankle = foot
        wrist = add(hand, (-face * 0.045, 0, -0.034 if role == "sit" else 0.04))
        knee = ik(h, ankle, add(h, (face * 0.7, 0, -0.2)), 0.419, 0.414)
        elbow = ik(sh, wrist, add(sh, (-face * 0.25, 0, -0.70)), 0.296, 0.283)
        limbs.append((h, knee, ankle, sh, elbow, wrist, hand))
    return limbs


def prepare(W=1200, H=675):
    buf.clear()
    put(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    )
    rect(0, 0, W, H, C["paper"])


def save(file):
    Path(file).write_text("\n".join(buf) + "\n</svg>\n")
