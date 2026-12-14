"""Original vector drawing on a 1280 x 720 working grid. All geometry is regenerated."""

import json
import random
import sys
from pathlib import Path
from math import sin
from html import escape
from geometry import body_depth, camera, current, curve, sample, school, sub, unit

BASE = Path(__file__).resolve().parent
SETTINGS = json.loads((BASE / "parameters.json").read_text())
P = SETTINGS["palette"]


def color(s):
    return P.get(s, s)


class Paper:
    def __init__(self, detail=True):
        self.parts = []
        self.subject = False
        self.z = -22
        self.detail = detail
        self.rng = random.Random(SETTINGS["seed"])

    def project(self, p):
        x, y = p
        if self.subject:
            z = body_depth(x, y) + self.z
            dx, dy = SETTINGS["fish_offset"]
            p = x + dx, y + dy
        else:
            z = self.z
        return camera(p, z, SETTINGS["camera"])

    def push(self, name):
        self.parts.append(f'<g id="{name}">')

    def pop(self):
        self.parts.append("</g>")

    def path(self, pts, fill="none", edge="none", width=1, close=True, attr=""):
        d = (
            "M"
            + " ".join(f"{x:.2f},{y:.2f}" for x, y in map(self.project, pts))
            + ("Z" if close else "")
        )
        self.parts.append(
            f'<path d="{d}" fill="{color(fill)}" stroke="{color(edge)}" stroke-width="{width:.2f}" {attr}/>'
        )

    def line(self, pts, ink, width, attr=""):
        self.path(pts, "none", ink, width, False, attr)

    def circle(self, p, r, ink):
        x, y = self.project(p)
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{color(ink)}"/>')

    def svg(self):
        w, h = SETTINGS["size"]
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 1280 720" stroke-linejoin="round" stroke-linecap="round"><title>{escape(SETTINGS["title"])}</title>'
            + "".join(self.parts)
            + "</svg>"
        )


def closed_curve(g, nodes, c, edge="none", w=1):
    g.path(sample(lambda t: curve(nodes, t), n=max(24, len(nodes) * 2)), c, edge, w)


def tiny(g, i, t, off, sz):
    x, y = current(t, off)
    v = sub(current(t + 0.001, off), current(t - 0.001, off))
    ca, sa = unit(v)
    h = 1 + 0.18 * sin(5.2 * i)
    s = sz / 100

    def at(p):
        u, v = p
        v = h * v + (u / 55) ** 2 * 4.8 * sin(0.9 + i)
        return x + s * (ca * u - sa * v), y + s * (sa * u + ca * v)

    def shell(pts, c, w=1.5):
        closed_curve(g, [at(p) for p in pts], c, "ink", w * s)

    shell(
        [
            (-26, -2),
            (-37, -5),
            (-46, -13),
            (-54, -16),
            (-54, -9),
            (-49, -3),
            (-44, 0),
            (-47, 4),
            (-53, 10),
            (-54, 16),
            (-42, 13),
            (-32, 6),
            (-26, 2),
        ],
        ["yellow", "flame", "jade"][i % 3],
    )
    shell(
        [
            (-13, -8),
            (-4, -14),
            (1, -20),
            (8, -21),
            (9, -17),
            (13, -13),
            (16, -11),
            (-2, -7),
            (-10, -7),
            (-13, -8),
        ],
        "red",
        1.1,
    )
    shell(
        [
            (-33, 0),
            (-18, -4),
            (-2, -14),
            (12, -12),
            (25, -11),
            (36, -4),
            (43, 1),
            (40, 6),
            (23, 12),
            (9, 13),
            (-7, 15),
            (-23, 3),
            (-33, 0),
        ],
        ["blue", "jade", "red", "teal", "night", "flame", "jade"][i % 7],
    )

    def stroke(points, col, width):
        g.line([at(p) for p in sample(lambda t: curve(points, t), n=16)], col, width * s)

    if g.detail:
        # A visible collar makes each head readable even in the muddy entry cluster.
        stroke([(14, -10), (19, -5), (20, 6), (13, 11)], "ink", 2.2)
        stroke([(11, -9), (16, -5), (17, 5), (11, 10)], "cream", 1.15)
        stroke([(-29, -0.7), (-10, -1), (2, 2), (12, 2)], "yellow", 2)
        for j in range(6):
            u = -22 + j * 5.6
            v = (j + 1) / 7
            stroke(
                [
                    (u, -2.1),
                    (u + 2, -2.3),
                    (u + 3, -2.2 - v * 3),
                    (u + 4, -2.4 - v * 4.6),
                ],
                "cream",
                1.4,
            )
            stroke(
                [
                    (u, 2.6),
                    (u + 2, 3.0),
                    (u + 3, 3.2 + v * 2.6),
                    (u + 4, 3.2 + v * 3.5),
                ],
                "celadon" if i % 3 != 2 else "cream",
                1.1,
            )
        for v in [-10.4, -5.8, 6.5, 11]:
            stroke([(-31, 0), (-38, v * 0.25), (-44, v * 0.7), (-49, v)], "wine", 0.9)
        for j in range(3):
            g.circle(at((21 + j * 2.1, 4 + j * 0.05)), 0.74 * s, "cream")
    g.circle(at((28, -2)), 3.65 * s, "ink")
    g.circle(at((28, -2)), 2.72 * s, "cream")
    g.circle(at((29, -2.3)), 1.61 * s, "ink")


def shoal(g):
    g.push("returning-school")
    for i, (t, off, sz) in enumerate(school):
        g.z = -15 + (i % 4) * 8
        g.push(f"school-fish-{i+1:02d}")
        tiny(g, i, t, off, sz)
        g.pop()
    g.pop()


def giant(g):
    from ornament import fin_surface, sail, body, head, tail_joint

    g.push("large-river-fish")
    g.subject = True
    g.z = -7
    for k, c in [
        ("upper-tail", "red"),
        ("lower-tail", "yellow"),
        ("anal", "teal"),
        ("pelvic", "red"),
    ]:
        fin_surface(g, k, c)
    sail(g)
    g.z = 0
    g.push("curved-flank")
    body(g, SETTINGS)
    g.pop()
    head(g)
    if g.detail:
        tail_joint(g)
    g.z = 1
    fin_surface(g, "pectoral", "red")
    g.subject = False
    g.pop()


def paper_grain(g):
    # Two translucent grain colors on a large paper repeat also gently break up solid ink.
    rng = random.Random(SETTINGS["seed"] + 91)
    g.parts.append(
        '<defs><pattern id="grain" width="209" height="181" patternUnits="userSpaceOnUse">'
    )
    for shade, alpha in [("#553d2a", 0.095), ("#fff8df", 0.17)]:
        d = []
        for i in range(2600):
            x = rng.uniform(0, 209)
            y = rng.uniform(0, 181)
            w = rng.uniform(0.16, 0.71)
            h = rng.uniform(0.18, 0.8)
            if i % 24 == 0:
                w *= 3.7
                h *= 0.5
            d.append(
                f"M{x:.2f},{y:.2f}l{w:.2f},{-h*.17:.2f}l{w*.13:.2f},{h:.2f}l{-w*.89:.2f},{h*.16:.2f}Z"
            )
        strokes = "".join(d)
        g.parts.append(f'<path d="{strokes}" fill="{shade}" opacity="{alpha}"/>')
    g.parts.append(
        '</pattern></defs><rect id="paper-tooth" width="1280" height="720" fill="url(#grain)"/>'
    )


def draw(detail=True):
    g = Paper(detail)
    g.parts.append(f'<rect width="1280" height="720" fill="{P["paper"]}"/>')
    from river import field

    field(g)
    shoal(g)
    giant(g)
    if detail:
        paper_grain(g)
    return g.svg()


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(draw("--construction" not in sys.argv))
