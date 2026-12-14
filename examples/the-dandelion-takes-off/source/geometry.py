"""Editable vector construction shared between the selected viewpoint and painting."""

import math, random
from math import sin, cos, pi, sqrt

CAMERAS = {"close-low": (9, -6, 1.13, 482, 277)}
W, H = 1000, 562.5

P = {}


def N(x):
    return f"{x:.3f}"


def path(d, fill, stroke="none", sw=1, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def ellipse(x, y, rx, ry, fill, stroke="none", sw=1, rot=0):
    return f'<ellipse cx="{N(x)}" cy="{N(y)}" rx="{N(rx)}" ry="{N(ry)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({rot:.2f} {x:.3f} {y:.3f})"/>'


def group(id, items, tr=""):
    return f'<g id="{id}" transform="{tr}">' + "".join(items) + "</g>"


class Camera:
    def __init__(self, name, override=None):
        az, el, self.s, self.cx, self.cy = override or CAMERAS[name]
        self.az, self.el = math.radians(az), math.radians(el)

    def at(self, x, y, z):
        a, e = self.az, self.el
        xx, yy = x - 500, y - 280
        return self.cx + self.s * (cos(a) * xx + sin(a) * z), self.cy + self.s * (
            cos(e) * yy + sin(e) * (cos(a) * z - sin(a) * xx)
        )

    def plane(self, z):
        p = self.at(0, 0, z)
        q = self.at(1, 0, z)
        r = self.at(0, 1, z)
        return f"matrix({N(q[0]-p[0])} {N(q[1]-p[1])} {N(r[0]-p[0])} {N(r[1]-p[1])} {N(p[0])} {N(p[1])})"


def pp(p):
    return " ".join(N(x) for x in p)


def pline(pts, fill, stroke="none", sw=1, closed=False):
    return path(
        "M" + " L".join(pp(p) for p in pts) + (" Z" if closed else ""), fill, stroke, sw
    )


def qr(a, b, c, stroke, sw):
    return path("M" + pp(a) + " Q" + pp(b) + " " + pp(c), "none", stroke, sw)


def stem_samples(grip, hub, load, ts):
    # Beam bending under a transverse tip load, fixed at the wrist. The
    # chord subtracts end travel so the authored receptacle remains attached.
    x, y, z = grip
    dx, dy, dz = [v - u for u, v in zip(grip, hub)]
    return [
        (
            x + dx * t + load * (t * t * (3 - t) / 2 - t),
            y + dy * t + load * 0.45 * (t * t * (3 - t) / 2 - t),
            z + dz * t,
        )
        for t in ts
    ]


def paper(content):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 {W} {H}">'
        + "".join(content)
        + "</svg>"
    )


def blade(x, y, dx, h, w, bend):
    return f"M{N(x-w/2)} {N(y)} Q{N(x+dx*.42)} {N(y-h*.32)} {N(x+dx)} {N(y-h)} Q{N(x+dx*.61+bend)} {N(y-h*.48)} {N(x+w/2)} {N(y)}Z"


def bank_tuft(x, y, s, colors):
    dark, light = colors
    q = []
    # Individual spear and folded blade silhouettes, organised around one root.
    blades = [
        (-5, -7, 29, 3.4),
        (-1, 9, 42, 4.7),
        (1, 23, 35, 6.2),
        (2, 28, 22, 4),
        (2, 36, 16, 3),
        (3, 9, 15, 5),
        (-2, -12, 17, 2.7),
    ]
    for bx, dx, h, w in blades:
        q.append(path(blade(bx, 0, dx, h, w, 2), dark))
    q.append(path("M0 -1 Q3 -22 9 -42 Q2 -28 -1 -6Z", light))
    q.append(path("M2 -1 Q12 -24 24 -35 Q15 -27 1 -5Z", light))
    return group(f"grass-tuft-{x}", q, f"translate({x} {y}) scale({s})")
