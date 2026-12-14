"""Draw Berth Folio from a parameterized folding assembly.

The shared coordinates are x across the wall, y into the compartment, and z up.
The right section uses rigid rotations about the wall pin R and the book hinge F.
Render groups are emitted directly as editable SVG at twice the drawing scale.
"""

import argparse
import json
import math
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

BASE = Path(__file__).resolve().parent
P = json.loads((BASE / "parameters.json").read_text())
W, H, L, N, D, C, AI = [
    P[k]
    for k in (
        "width",
        "height",
        "pitch",
        "leafWidth",
        "rootDepth",
        "caseDepth",
        "aisleDatum",
    )
]
TH, OFF, BK, TOP = [
    P[k] for k in ("bodyThickness", "bookHingeOffset", "backThickness", "rootToTop")
]
EXT = D + 2 * L
BG, FG, CY, FN, AC = [P[k] for k in ("ground", "outline", "cyan", "fine", "accent")]
MON = "Liberation Mono"
SAN = "Liberation Sans"
S = []


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def pts(q):
    return " ".join(f(x) + "," + f(y) for x, y in q)


def emit(s):
    S.append(s)


def group(name):
    emit('<g id="' + name + '">')


def end():
    emit("</g>")


def rect(x, y, w, h, fill="none", stroke="none", sw=1, r=0):
    emit(
        f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def line(x1, y1, x2, y2, color=FG, sw=1, dash=None):
    more = f' stroke-dasharray="{dash}"' if dash else ""
    emit(
        f'<path d="M {f(x1)} {f(y1)} L {f(x2)} {f(y2)}" fill="none" stroke="{color}" stroke-width="{sw}"{more}/>'
    )


def poly(q, fill="none", stroke=FG, sw=1):
    emit(
        f'<polygon points="{pts(q)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
    )


def circle(x, y, r, fill="none", stroke=FG, sw=1):
    emit(
        f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def txt(
    x, y, s, size=11, color=FG, font=MON, weight="normal", anchor="start", spacing=0
):
    emit(
        f'<text x="{f(x)}" y="{f(y)}" fill="{color}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(str(s))}</text>'
    )


def path(d, stroke=FG, sw=1, fill="none", dash=None):
    more = "" if not dash else f' stroke-dasharray="{dash}"'
    emit(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"{more}/>')


def start(w=1280, h=720):
    S.clear()
    emit(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    )
    rect(0, 0, w, h, BG)


def save(file, sz):
    svg = Path(file).with_suffix(".svg")
    svg.write_text("".join(S) + "</svg>")
    subprocess.run(
        ["node", str(BASE / "raster.cjs"), str(svg), str(file), str(sz)], check=True
    )


def rnd(x0, y0, x1, y1, r, n=6):
    corners = [
        (x1 - r, y0 + r, -90),
        (x1 - r, y1 - r, 0),
        (x0 + r, y1 - r, 90),
        (x0 + r, y0 + r, 180),
    ]
    return [
        (
            x + r * math.cos(math.radians(a + j * 90 / n)),
            y + r * math.sin(math.radians(a + j * 90 / n)),
        )
        for x, y, a in corners
        for j in range(n + 1)
    ]


class Camera:
    def __init__(self, az, elev):
        a, e = map(math.radians, (az, elev))
        self.ca, self.sa, self.ce, self.se = (
            math.cos(a),
            math.sin(a),
            math.cos(e),
            math.sin(e),
        )
        self.v = (self.sa * self.ce, self.ca * self.ce, self.se)
        self.scale = 1
        self.ox = self.oy = 0

    def p(self, v):
        x, y, z = v
        return (
            self.ox + self.scale * (self.ca * x - self.sa * y),
            self.oy
            + self.scale
            * (self.sa * self.se * x + self.ca * self.se * y - self.ce * z),
        )

    def depth(self, p):
        return sum(a * b for a, b in zip(p, self.v))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def extrude(q, axis, hi, lo):
    def make(a, t):
        return [
            (x, t, y) if axis == "y" else (x, y, t) if axis == "z" else (t, x, y)
            for x, y in a
        ]

    top, bot = make(q, hi), make(q, lo)
    return [top, bot] + [
        [top[i], top[(i + 1) % len(q)], bot[(i + 1) % len(q)], bot[i]]
        for i in range(len(q))
    ]


def mesh(cam, faces, facecol, sw=0.9):
    allp = [p for face in faces for p in face]
    ctr = [sum(p[j] for p in allp) / len(allp) for j in range(3)]
    vis = []
    for face in faces:
        n = cross(sub(face[1], face[0]), sub(face[2], face[1]))
        d = dot(n, sub(face[0], ctr))
        if d < 0:
            n = [-v for v in n]
        if dot(n, cam.v) > 1e-7:
            idx = max(range(3), key=lambda i: abs(n[i]))
            col = facecol[idx] if not isinstance(facecol, str) else facecol
            vis.append((sum(cam.depth(p) for p in face) / len(face), face, col))
    for _, face, col in sorted(vis, key=lambda a: a[0]):
        poly([cam.p(p) for p in face], col, FG, sw)


def circ3(cam, p, axis, r, fill="none", stroke=FG, sw=0.8):
    co = [
        (r * math.cos(i * math.tau / 40), r * math.sin(i * math.tau / 40))
        for i in range(40)
    ]

    def off(t):
        return (0, *t) if axis == "x" else (t[0], 0, t[1]) if axis == "y" else (*t, 0)

    poly([cam.p(tuple(a + b for a, b in zip(p, off(t)))) for t in co], fill, stroke, sw)


def cylinder(cam, x0, x1, y, z, r, fill):
    q = [
        (y + r * math.cos(i * math.tau / 32), z + r * math.sin(i * math.tau / 32))
        for i in range(32)
    ]
    # A continuous barrel silhouette plus the nearest circular end.
    from itertools import chain

    p0, p1 = [list(map(cam.p, [(x, yy, zz) for yy, zz in q])) for x in (x0, x1)]
    points = sorted(set(chain(p0, p1)))

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def half(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and cr(h[-2], h[-1], p) <= 0:
                h.pop()
            h.append(p)
        return h[:-1]

    poly(half(points) + half(points[::-1]), fill, FG, 0.8)
    circ3(cam, (x1 if cam.v[0] > 0 else x0, y, z), "x", r, fill, FG, 0.65)


def hero(cam, box, detail=False):
    x, y, w, h = box
    probes = [
        (xx, yy, zz)
        for xx in [-W / 2, W / 2]
        for yy, zz in [(0, TOP), (BK, TOP - H), (C, TOP - H), (D, 0), (EXT, -TH / 2)]
    ]
    raw = [cam.p(p) for p in probes]
    x0, y0 = map(min, zip(*raw))
    x1, y1 = map(max, zip(*raw))
    sc = min(w / (x1 - x0), h / (y1 - y0))
    cam.scale = sc
    cam.ox = x + (w - (x1 - x0) * sc) / 2 - x0 * sc
    cam.oy = y + (h - (y1 - y0) * sc) / 2 - y0 * sc
    # Backplate, four pan-head fasteners, and the journal blocks sit behind the two blades.
    col = ["#367189", "#23546e", "#39778b"]
    mesh(cam, extrude(rnd(-W / 2, TOP - H, W / 2, TOP, 5), "y", BK, 0), col)
    for xx in [-W / 2 + 16, W / 2 - 16]:
        for zz in [TOP - 14, TOP - H + 14]:
            circ3(cam, (xx, BK + 0.1, zz), "y", 3.15, BG, CY, 0.8)
            if detail:
                a, b = cam.p((xx - 2, BK + 0.15, zz)), cam.p((xx + 2, BK + 0.15, zz))
                line(*a, *b, CY, 0.6)
    if detail:
        # Hardware and embossed rails lie on the room-facing surface of the fixed backing.
        def backing(q):
            return [cam.p((a, BK + 0.15, b)) for a, b in q]

        for z in [TOP - H + 13, TOP - 21]:
            poly(
                backing(rnd(-W / 2 + 36, z, W / 2 - 35, z + 2.5, 1.2)),
                "#42778a",
                "#6d99a6",
                0.55,
            )
        cx, cz = -W * 0.285, TOP - H * 0.56
        circ3(cam, (cx, BK + 0.4, cz), "y", 8.4, "#254e65", CY, 0.8)
        circ3(cam, (cx, BK + 0.5, cz), "y", 5.8, "#32657b", FG, 0.65)
        a, b = backing([(cx, cz + 1.2), (cx, cz + 5)])
        line(*a, *b, AC, 1.15)
        for j in range(4):
            a, b = backing(
                [(cx + 13 + j * 3.5, cz - 3), (cx + 13 + j * 3.5, cz - 3 + j * 1.8)]
            )
            line(*a, *b, CY, 0.75)
        # The recessed wiring chase is interrupted by a captive service cover.
        poly(
            backing(rnd(-W * 0.09, TOP - H * 0.68, W * 0.23, TOP - H * 0.46, 2.5)),
            "#285971",
            "#78a0aa",
            0.65,
        )
        for xx in (-W * 0.09 + 4, W * 0.23 - 4):
            circ3(cam, (xx, BK + 0.25, TOP - H * 0.57), "y", 1.15, BG, CY, 0.6)
        for j, lg in enumerate([31, 19, 24]):
            a, b = backing(
                [
                    (-W * 0.09 + 9, TOP - H * 0.53 - j * 2.9),
                    (-W * 0.09 + 9 + lg, TOP - H * 0.53 - j * 2.9),
                ]
            )
            line(*a, *b, "#7096a0", 0.62)
    ear = [
        (BK, TOP - H + 1),
        (C - 5, TOP - H + 1),
        (C, TOP - H + 6),
        (C, 3),
        (C - 7, TOP),
        (BK, TOP),
    ]

    def bracket(s):
        a, b = sorted((s * (W / 2 - 0.7), s * (N / 2 + 1)))
        mesh(cam, extrude(ear, "x", b, a), col)
        circ3(cam, (s * (W / 2 - 0.7), D, 0), "x", 4.4, "#347087", FG, 0.9)
        circ3(cam, (s * (W / 2 - 0.7), D, 0), "x", 1.6, AC, AC, 0.5)

    near = 1 if cam.v[0] >= 0 else -1
    bracket(-near)
    for n in range(2):
        starty = D + n * L
        endy = starty + L
        mesh(
            cam,
            extrude(
                rnd(
                    -N / 2,
                    starty + (0.5 if n else 0),
                    N / 2,
                    endy - (0.5 if n == 0 else 0),
                    4,
                ),
                "z",
                TH / 2,
                -TH / 2,
            ),
            ["#4c8191", "#315e75", "#78a7af"],
        )
        if cam.se < 0:
            ball = lambda q: [cam.p((xx, yy, -TH / 2 - 0.06)) for xx, yy in q]
            poly(
                ball(rnd(-N / 2 + 5, starty + 5, N / 2 - 5, endy - 5, 5)),
                "#254e66",
                FG,
                0.8,
            )
            poly(
                ball(rnd(-N / 2 + 9, starty + 9, N / 2 - 9, endy - 9, 5)),
                "#b7d5d5",
                FG,
                0.9,
            )
            if detail:
                for xx in range(-int(N / 2) + 15, int(N / 2) - 14, 3):
                    a, b = ball([(xx, starty + 13), (xx, endy - 13)])
                    line(*a, *b, "#85afb5", 0.50)
                for yy in (starty + 11.5, endy - 11.5):
                    a, b = ball([(-N / 2 + 16, yy), (N / 2 - 16, yy)])
                    line(*a, *b, "#f1f4e8", 0.85)
                for xx in (-N / 2 + 4, N / 2 - 4):
                    for yy in (starty + 9, endy - 9):
                        circ3(cam, (xx, yy, -TH / 2 - 0.1), "z", 1.05, BG, CY, 0.45)
    for yy, zz, rad in [(D, 0, 3.5), (D + L, -OFF, 3.1)]:
        for a, b in [
            (-N / 2, -N / 2 + 18),
            (-N / 2 + 19, -N / 2 + 34),
            (N / 2 - 34, N / 2 - 19),
            (N / 2 - 18, N / 2),
        ]:
            cylinder(cam, a, b, yy, zz, rad, "#508497")
        if yy == D + L:
            for a, b in [(-19, -6.5), (-5.5, 5.5), (6.5, 19)]:
                cylinder(cam, a, b, yy, zz, rad, "#508497")
    bracket(near)
    a, b, c = [cam.p(p) for p in ((0, D, 0), (0, D + L, 0), (N / 2, D, 0))]
    metrics = {
        "projected_leaf_pitch_px": round(math.dist(a, b), 1),
        "projected_half_span_px": round(math.dist(a, c), 1),
        "root_to_fold_vertical_drop_px": round(abs(b[1] - a[1]), 1),
        "backplate_height_px": round((H * cam.ce) * sc, 1),
    }
    return metrics


def dh(x1, x2, y, ya, yb, label, color=AC):
    for x, yy in ((x1, ya), (x2, yb)):
        sg = 1 if yy > y else -1
        line(x, yy - 2 * sg, x, y - 3 * sg, FN, 0.7)
    line(x1, y, x2, y, color, 0.7)
    for x, sg in ((x1, 1), (x2, -1)):
        poly([(x, y), (x + sg * 5, y - 1.65), (x + sg * 5, y + 1.65)], color, "none")
    bw = 7.2 * len(str(label)) + 7
    rect((x1 + x2 - bw) / 2, y - 7, bw, 14, BG)
    txt((x1 + x2) / 2, y + 3.8, label, 10.5, color, anchor="middle")


def dv(y1, y2, x, xa, xb, label, color=AC):
    for yy, xx in ((y1, xa), (y2, xb)):
        sg = 1 if xx > x else -1
        line(xx - 2 * sg, yy, x - 3 * sg, yy, FN, 0.7)
    line(x, y1, x, y2, color, 0.7)
    for yy, sg in ((y1, 1), (y2, -1)):
        poly([(x, yy), (x - 1.65, yy + sg * 5), (x + 1.65, yy + sg * 5)], color, "none")
    xx, yy = x, (y1 + y2) / 2
    emit(f'<g transform="translate({f(xx)},{f(yy)}) rotate(-90)">')
    bw = 7.2 * len(str(label)) + 7
    rect(-bw / 2, -7, bw, 14, BG)
    txt(0, 3.8, label, 10.5, color, anchor="middle")
    end()


def label(x, y, t):
    txt(x, y, t, 10, CY, spacing=1)


def axis(x0, y0, x1, y1):
    line(x0, y0, x1, y1, FN, 0.8, "10 3 2 3")


def stowed_front(x, y, s, detail=False):
    # Main fascia is the upper side of leaf 1 when closed. The other leaf nests behind it.
    fw, fh = W * s, H * s
    rect(x, y, fw, fh, "#275773", FG, 1.4, 4 * s)
    xx = x + (W - N) / 2 * s
    yy = y + TOP * s
    rect(xx, yy, N * s, L * s, "#32657c", FG, 1, 3 * s)
    for pos in (x + 3 * s, x + (W - 7) * s):
        rect(pos, y + 2 * s, 4 * s, (H - 4) * s, "#548193", "none", 0.7, 1.5 * s)
    for offs in (6, 11):
        line(xx + 7 * s, yy + offs * s, xx + (N - 7) * s, yy + offs * s, CY, 0.65)
    # A pressed thumb recess belongs to the exposed front face.
    a = xx + N * s * 0.5
    path(
        f"M {f(a-22*s)} {f(yy+(L-2)*s)} q {f(3*s)} {f(-6*s)} {f(8*s)} {f(-6*s)} h {f(28*s)} q {f(5*s)} 0 {f(8*s)} {f(6*s)}",
        CY,
        0.9,
    )
    if detail:
        for i in range(12):
            tx = xx + (16 + i * 2.7) * s
            line(tx, yy + (L - 17) * s, tx, yy + (L - 13) * s, CY, 0.7)
        txt(xx + (N - 13) * s, yy + (L - 14) * s, "BF / 02", 7.8 * s, CY, anchor="end")
    axis(x - 6, yy, x + fw + 6, yy)


def plan_top(x, y, s, detail=False):
    # Top above front, third angle. Wall is at page top and increasing depth goes down.
    xleaf = x + (W - N) / 2 * s
    rect(x, y, W * s, BK * s, "#32627a", FG, 1.1)
    for xx in (x, x + (W - (W - N) / 2 + 1) * s):
        rect(xx, y, ((W - N) / 2 - 1) * s, C * s, "#366b82", FG, 1)
    for i in range(2):
        yy = y + (D + i * L) * s
        rect(xleaf, yy, N * s, L * s, "#25516b", FG, 1.2, 3 * s)
        if detail:
            for ofs in (6, 11):
                line(
                    xleaf + 6 * s,
                    yy + ofs * s,
                    xleaf + (N - 6) * s,
                    yy + ofs * s,
                    CY,
                    0.7,
                )
    for yy in [D, D + L]:
        # A short offset datum sits beyond each solid component. Thin dashes identify the recessed pin.
        axis(x - 9, y + yy * s, x - 1, y + yy * s)
        axis(x + W * s + 1, y + yy * s, x + W * s + 9, y + yy * s)
        line(
            xleaf + 36 * s,
            y + (yy + 2) * s,
            xleaf + (N - 36) * s,
            y + (yy + 2) * s,
            CY,
            0.72,
            "5 3",
        )
        for dx in [0, 19, N - 34, N - 18]:
            a = xleaf + dx * s
            rect(a, y + (yy - 1.5) * s, 14 * s, 3 * s, "#5c8794", FG, 0.75)


def front_open(x, y, s, detail=False):
    rect(x, y, W * s, H * s, "#25546c", FG, 1.2, 4 * s)
    for dx in [16, W - 16]:
        for dy in [14, H - 14]:
            circle(x + dx * s, y + dy * s, 3.15 * s, "none", CY, 0.75)
            if detail:
                line(
                    x + (dx - 4.5) * s,
                    y + dy * s,
                    x + (dx + 4.5) * s,
                    y + dy * s,
                    FN,
                    0.7,
                )
    yy = y + TOP * s
    for xx in [x, x + (W - 8) * s]:
        rect(xx, y, 8 * s, H * s, "#48778a", FG, 0.8, 1.8 * s)
    if detail:
        for v in (TOP - H + 13, TOP - 21):
            rect(
                x + 36 * s,
                y + (TOP - v - 2.5) * s,
                (W - 71) * s,
                2.5 * s,
                "#49798a",
                "none",
            )
        cx = x + (W / 2 - W * 0.285) * s
        cy = y + H * 0.56 * s
        circle(cx, cy, 8.4 * s, BG, CY, 0.75)
        circle(cx, cy, 5.8 * s, "#37687c", FG, 0.55)
        line(cx, cy - 1 * s, cx, cy - 5 * s, AC, 0.9)
        rect(
            x + W * 0.41 * s,
            y + H * 0.46 * s,
            W * 0.32 * s,
            H * 0.22 * s,
            "#2a5970",
            FN,
            0.6,
            2 * s,
        )
    rect(x + (W - N) * s / 2, yy - TH * s / 2, N * s, TH * s, "#78a7af", FG, 0.9)
    axis(x - 5, yy, x + W * s + 5, yy)


def hinge_points(open_root=0, book=0):
    # Body coordinates (depth, up) in the right section, hinge B below leaf centreline.
    root, fold = map(math.radians, (open_root, book))

    def rot(v, a):
        return (
            v[0] * math.cos(a) - v[1] * math.sin(a),
            v[0] * math.sin(a) + v[1] * math.cos(a),
        )

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    R = (D, 0)
    B = add(R, rot((L, -OFF), root))

    def A(u, v):
        return add(R, rot((u, v), root))

    def E(u, v):
        return add(B, rot((u, v + OFF), root + fold))

    return R, B, A, E


def mechanism(x, y, s, root=0, book=0, ghost=False):
    R, B, A, E = hinge_points(root, book)
    p = lambda a: (x + s * a[0], y - s * a[1])
    for fun in (A, E):
        q = [
            p(fun(a, b))
            for a, b in [(0, -TH / 2), (L, -TH / 2), (L, TH / 2), (0, TH / 2)]
        ]
        if ghost:
            for a, b in zip(q, q[1:] + q[:1]):
                line(*a, *b, CY, 0.72, "3 2.5")
        else:
            poly(q, "#a6c8ca", FG, 1)
    for pt, r in ((R, 3.5), (B, 3.1)):
        circle(*p(pt), s * r, BG, AC, 0.9)
        if s > 0.76:
            circle(*p(pt), s * 0.8, AC, "none")


def secback(x, y, s):
    # Smooth metal backing, distinct from the section hatching of the cabin wall.
    rect(x, y - TOP * s, BK * s, H * s, "#3b6a7d", CY, 0.65)
    # Root journal: the rim is cut back in this longitudinal centre section.
    line(x + BK * s, y, x + D * s, y, CY, 2)


def rule(x1, x2, y, t):
    txt(x1, y, t, 11, FG, spacing=0.6)
    line(x1, y + 8, x2, y + 8, FN, 0.65)


def mast():
    txt(40, 42, "ROLLING STOCK   /   COMPARTMENT EQUIPMENT", 10.5, CY, spacing=1)
    line(40, 56, 1240, 56, CY, 0.9)
    txt(38, 115, P["title"], 63, FG, SAN, "bold", spacing=-2.5)
    txt(395, 91, "Fold-flat reading lamp", 21.5, FG, SAN)
    txt(396, 114, "SLEEPER BERTH   /   WALL MOUNT", 10, CY, spacing=0.8)
    txt(1240, 90, "BF–02", 23, AC, MON, anchor="end")
    txt(1240, 112, "ASSEMBLY DRAWING", 10, CY, anchor="end", spacing=0.6)


def foot():
    line(40, 665, 1240, 665, CY, 0.9)
    txt(40, 689, "CONCEPT STUDY    /    ALL DIMENSIONS IN mm", 10, CY, spacing=0.45)
    for x, style, name in [
        (527, None, "VISIBLE"),
        (682, "4 3", "HIDDEN"),
        (824, "10 3 2 3", "AXIS"),
    ]:
        line(x, 686, x + 33, 686, FG, 1, style)
        txt(x + 43, 690, name, 10, CY)
    txt(1240, 690, "BF–02    /    SHEET 1 OF 1", 10, CY, anchor="end")


def paired_cam():
    return Camera(-22, -38)


def section_state(x, y, s, root, book):
    # Filled cut material, profile of far cheek, and actual transformed sections.
    path(
        f"M {f(x+BK*s)} {f(y+(H-TOP)*s)} L {f(x+(C-5)*s)} {f(y+(H-TOP)*s)} L {f(x+C*s)} {f(y+(H-TOP-5)*s)} L {f(x+C*s)} {f(y-3*s)} L {f(x+(C-7)*s)} {f(y-TOP*s)} L {f(x+BK*s)} {f(y-TOP*s)} Z",
        FN,
        0.75,
        "#214961",
    )
    # Sectioned cabin lining ends exactly at the room-facing datum.
    wall_width = 13 * s
    top, bottom = y - 15 * s, y + (H - TOP + 5) * s
    rect(x - wall_width, top, wall_width, bottom - top, "#1d465d")
    for start in range(-13, int((bottom - top) / s) + 1, 6):
        a = max(0, -start)
        b = min(13, (bottom - top) / s - start)
        if b > a:
            line(
                x - a * s,
                top + (start + a) * s,
                x - b * s,
                top + (start + b) * s,
                CY,
                0.7,
            )
    secback(x, y, s)
    mechanism(x, y, s, root, book)
    line(x, top, x, bottom, FG, 1.3)


def minidim(x1, x2, y, ya, yb, label_):
    # Tight setback: put its figure alongside a short, unobscured dimension line.
    for x, yy in ((x1, ya), (x2, yb)):
        line(x, yy + 2, x, y + 3, FN, 0.7)
    line(x1 - 4, y, x2 + 4, y, AC, 0.7)
    for xx, sg in ((x1, 1), (x2, -1)):
        poly([(xx, y), (xx + sg * 4, y - 1.5), (xx + sg * 4, y + 1.5)], AC, "none")
    txt(x2 + 7, y + 3.5, label_, 10, AC)


def pin_mark(x, y, dx, dy, letter):
    line(x + dx * 0.13, y + dy * 0.13, x + dx, y + dy, CY, 0.7)
    txt(
        x + dx + (2 if dx > 0 else -2),
        y + dy + 3,
        letter,
        10,
        AC,
        anchor="start" if dx > 0 else "end",
    )


def assembly_layout(detail=False):
    start()
    mast()
    rule(40, 677, 146, "01    DEPLOYED   /   UNDERSIDE AXONOMETRIC")
    rule(707, 1240, 146, "02    PLAN & FRONT   /   THIRD ANGLE")
    group("deployed-axonometric")
    cam = paired_cam()
    hero(cam, (76, 169, 560, 257), detail)
    if detail:

        def leader(world, px, py, shoulder, label_, sub_):
            a, b = cam.p(world)
            path(f"M {f(a)} {f(b)} L {f(shoulder)} {f(py)} L {f(px)} {f(py)}", CY, 0.8)
            circle(a, b, 1.8, BG, AC, 0.9)
            txt(px, py - 7, label_, 11.5, FG, SAN, "bold")
            txt(px, py + 13, sub_, 9.4, CY)

        leader((-W / 2 + 0.7, D, 0), 42, 220, 135, "Indexed wall pin", "R  /  90°")
        leader(
            (N * 0.30, D + L * 1.57, -TH / 2),
            534,
            205,
            520,
            "Prismatic diffusers",
            f"2 × {L} mm pitch",
        )
        leader(
            (-W * 0.285, BK + 0.5, TOP - H * 0.56),
            46,
            398,
            153,
            "Recessed dimmer",
            "PRESS / TURN",
        )
    end()
    group("aligned-orthographic-views")
    x, y, s = 806, 183, 0.76
    plan_top(x, y, s, detail)
    dh(x, x + W * s, y - 15, y, y, W)
    dv(y, y + EXT * s, x - 20, x, x, EXT)
    yy = y + EXT * s + 22
    for xx in (x, x + W * s):
        line(xx, y + EXT * s + 3, xx, yy - 3, FN, 0.7, "2 3")
    front_open(x, yy, s, detail)
    dv(yy, yy + H * s, x - 20, x, x, H)
    txt(1079, 205, "PLAN", 11, FG, spacing=1)
    txt(1079, 226, "R   Wall pin", 12, CY, SAN)
    txt(1079, 246, "F   Book hinge", 12, CY, SAN)
    dh(
        x + (W - N) / 2 * s,
        x + (W + N) / 2 * s,
        yy + H * s + 12,
        yy + H * s,
        yy + H * s,
        N,
    )
    stowed_front(1079, 280, 0.49, detail)
    txt(1079, 274, "STOWED FASCIA", 9.4, CY, spacing=0.6)
    txt(1079, 371, "FRONT", 11, FG, spacing=1)
    txt(1079, 392, f"{W} × {H} enclosure", 12, CY, SAN)
    for dist, tag in [(D, "R"), (D + L, "F")]:
        yp = y + dist * s
        line(x + W * s + 2, yp, x + W * s + 12, yp, AC, 0.65)
        txt(x + W * s + 14, yp + 3, tag, 9, AC)
    end()
    group("fold-sequence-and-clearance")
    rule(40, 1240, 457, "03    FOLD SEQUENCE   /   CENTRE SECTIONS AT MATCHING SCALE")
    sects = [
        (71, -90, -180, "01   Stowed"),
        (338, 0, -180, "02   Lift 90°"),
        (661, 0, 0, "03   Unfold 180°"),
    ]
    ss = 0.89
    sy = 532
    for i, (xx, rr, bb, title) in enumerate(sects):
        txt(xx - 1, 497, title, 19, FG, SAN, "bold")
        section_state(xx, sy, ss, rr, bb)
        R, B, _, _ = hinge_points(rr, bb)
        pin_mark(xx + R[0] * ss, sy - R[1] * ss, 8, -13, "R")
        pin_mark(
            xx + B[0] * ss,
            sy - B[1] * ss,
            (-12 if i else 14),
            (3 if i == 0 else 17),
            "F",
        )
        txt(xx, 646, "WALL FACE", 9, CY)
        # One uninterrupted witness from the actual contact face through the arrow tips.
        line(xx, sy + (H - TOP + 5) * ss, xx, 630 if i != 1 else 635, CY, 0.65)
        line(xx, 631 if i != 1 else 635, xx, 637, CY, 0.65)
        if i == 0:
            minidim(
                xx, xx + C * ss, 621, sy + (H - TOP) * ss, sy + (H - TOP - 5) * ss, C
            )
            txt(xx + 73, 556, "Leaves nest", 14, FG, SAN)
            txt(xx + 73, 575, "inside the case.", 14, CY, SAN)
        elif i == 1:
            txt(xx + 110, 556, "Raise both leaves", 14, FG, SAN)
            txt(xx + 110, 575, "on the wall pin.", 14, CY, SAN)
        else:
            tip = xx + EXT * ss
            aisle = xx + AI * ss
            line(aisle, 507, aisle, 633, CY, 1.2, "7 3")
            txt(aisle, 495, "AISLE LIMIT*", 10, CY, anchor="middle")
            dh(xx, tip, 591, sy + (H - TOP) * ss, sy + TH * ss / 2, EXT)
            dh(tip, aisle, 591, sy + TH * ss / 2, sy + 5, f"{AI-EXT} CLEAR")
            dh(xx, aisle, 624, sy + (H - TOP) * ss, sy + 20, f"{AI}  WALL TO AISLE")
    txt(1238, 646, f"* {AI} mm installation datum assumed", 10, CY, anchor="end")
    end()
    foot()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    args = parser.parse_args()
    assembly_layout(detail=True)
    save(args.output, 2560)
