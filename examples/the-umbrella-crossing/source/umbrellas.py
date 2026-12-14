"""Pattern pieces on bent umbrella gores. All fabric marks follow (panel, across, rib)."""

from model import *
from figure import smooth


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def illumination(p, j, u, t, sky):
    du = sub(p.fabric(j, u + 0.004, t), p.fabric(j, u - 0.004, t))
    dv = sub(p.fabric(j, u, t + 0.004), p.fabric(j, u, t - 0.004))
    return dot(norm(cross(dv, du)), sky)


def gore_art(p, c, j, sky, seed):
    rng = random.Random(seed + sum(map(ord, p.id)) * 17 + j * 131)
    name = p.fabric_name

    def xy(u, t):
        return c.project(p.fabric(j, u, t))

    def across(t):
        return [xy(i / 12, t) for i in range(13)]

    def band(t, b, ink):
        return poly(across(t) + across(b)[::-1], ink)

    def warp(u0, u1, lo, hi, ink):
        l = [xy(u0, lo + (hi - lo) * i / 10) for i in range(11)]
        r = [xy(u1, lo + (hi - lo) * i / 10) for i in range(11)]
        return poly(l + r[::-1], ink)

    pts = panel(p, c, j)
    base = p.base
    if name == "pinwheel" and j % 4 == 0:
        base = "n"
    if name == "plaid" and j % 4 == 2:
        base = "n"
    if name == "harbor" and p.id == "parcel" and j in (1, 2, 3):
        base = "p"
    if name == "double-stripe" and j % 4 == 1:
        base = "t"
    if name == "regatta" and j % 3 == 0:
        base = "t" if base == "n" else "n"
    if name == "domino" and j in (4, 5):
        base = "n"
    light = illumination(p, j, 0.5, 0.74, sky)
    out = poly(pts, base, base, 0.80)
    # Larger, printable areas of cloth pattern, expressly different per umbrella.
    if name == "harbor":
        out += band(0.68, 0.82, "t") + band(0.865, 0.889, "p" if base == "n" else "n")
        if j % 2 == 0:
            out += band(0.925, 0.95, "t")
    elif name == "plaid":
        for u in (0.25, 0.40, 0.80):
            out += warp(u, u + 0.025, 0.15, 1, "t" if base == "n" else "n")
        for t in (0.46, 0.51, 0.78, 0.82):
            out += band(t, t + 0.022, "t" if base == "n" else "n")
    elif name == "regatta":
        out += band(0.76, 0.87, "p" if base == "t" else "t")
        out += band(0.905, 0.923, "p")
    elif name == "double-stripe":
        for a, b in [(0.52, 0.56), (0.61, 0.71), (0.89, 0.91)]:
            out += band(a, b, "n" if base == "p" else "p")
    elif name == "pinwheel":
        s = "t" if base == "n" else "p"
        out += warp(0.89, 0.982, 0.09, 0.98, s)
        if p.id == "reader":
            out += band(0.89, 0.914, s)
        elif j % 2 == 0:
            for k in range(3):
                t = 0.67 + k * 0.079
                out += poly(
                    [xy(0.37, t), xy(0.39, t - 0.023), xy(0.63, t - 0.065), xy(0.60, t - 0.027)], s
                )
    elif name == "domino":
        # Woven windowpanes. The weft changes direction at each sewn joint.
        for a in (0.26, 0.51, 0.76):
            out += warp(a, a + 0.030, 0.12, 0.98, "t")
        for a in (0.31, 0.53, 0.72, 0.88):
            out += band(a, a + 0.021, "t")
        out += band(0.92, 0.97, "n" if base == "p" else "p")
    elif name == "confetti":
        # Cream raindrop-shaped dots printed on the small yellow umbrella.
        for k, (u, t) in enumerate([(0.49, 0.42), (0.22, 0.72), (0.74, 0.69), (0.50, 0.90)]):
            if j % 2 and k == 0:
                continue
            rr = 0.032 if k < 3 else 0.025
            shape = [
                xy(u + rr * 1.7 / t * cos(i * pi / 8), t + rr * sin(i * pi / 8)) for i in range(16)
            ]
            out += path(smooth(shape, 0.15), "r" if (j + k) % 4 == 0 else "p")
        out += band(0.935, 0.959, "r")
    elif name == "vermilion":
        out += band(0.906, 0.926, "g")
        out += band(0.955, 0.966, "g")
    # Dot screen on cloth in the part of each panel that turns away from the light.
    # Dots stay in the panel; spacing follows the screen, cut boundary follows the cloth.
    if light < 0.57 and name not in ("plaid", "domino", "confetti"):
        value = min(1, (0.60 - light) / 0.85)
        start = 0.61 - 0.19 * value
        wedge = [
            xy(0, start),
            xy(0.22, start + 0.07),
            xy(0.52, start + 0.17),
            xy(0.79, start + 0.20),
            xy(1, start + 0.11),
        ]
        shape = polygon(
            wedge
            + [xy(1, t) for t in (0.89, 0.98)]
            + [xy(i / 12, 0.977) for i in range(12, -1, -1)]
            + [xy(0, 0.82)]
        )
        pattern = "dots-" + ("sea" if base == "n" else "dark")
        out += path(shape, "url(#" + pattern + ")")
    # Needle-thin contrast on selected folds, with a broader tapered glint at the shoulder.
    if light > 0.58 and j % 2 == 0:
        ink = "g" if name == "vermilion" else ("t" if base == "p" else "p")
        t0 = 0.16 + rng.uniform(0, 0.06)
        out += poly(
            [
                xy(0.145, t0),
                xy(0.186, t0 + 0.088),
                xy(0.22, 0.53),
                xy(0.199, 0.69),
                xy(0.178, 0.48),
            ],
            ink,
        )
        if name == "vermilion" or name == "regatta":
            out += poly([xy(0.245, 0.34), xy(0.268, 0.395), xy(0.265, 0.525)], "p")
    elif name == "vermilion" and j % 2:
        out += poly([xy(0.04, 0.27), xy(0.084, 0.47), xy(0.082, 0.84), xy(0.061, 0.68)], "g")
    # Single dark seam with a thicker stitch entrance and a foil-colored rib tip.
    seam_ink = "t" if base == "n" else "n"
    start = 0.065 if name == "vermilion" else 0.085
    rr = [xy(0.012, start + (1 - start) * i / 22) for i in range(23)]
    out += path(smooth(rr, 0.12, False), "none", seam_ink, 1.45 if p.id == "adult" else 1.10)
    out += poly([xy(0.018, 0.90), xy(0.041, 0.975), xy(0.019, 1.0), xy(0, 0.99)], seam_ink)
    # A few drops beading along the curved outer slopes leave narrow oval reserves.
    if (j + len(p.id)) % 3 == 0:
        for ix in range(2 if name != "vermilion" else 4):
            t = rng.uniform(0.47, 0.865)
            u = rng.uniform(0.20, 0.84)
            y = xy(u, t)
            tip = xy(u + 0.008, t + 0.029)
            w = 1.25 if name == "vermilion" else 0.86
            out += path(
                smooth(
                    [
                        add(y, (-w, -0.3)),
                        add(y, (0.1, -1.1)),
                        add(tip, (0.75, 0)),
                        add(tip, (-0.25, 0.6)),
                    ],
                    0.17,
                ),
                "p" if base != "p" else "t",
            )
    return out


def canopy(p, c, sky, seed):
    order = sorted(range(p.ribs), key=lambda j: c.depth(p.fabric(j, 0.5, 0.78)))
    out = ""
    # Union underprint and glancing view of the dark folded hem.
    for j in order:
        pts = panel(p, c, j)
        out += poly(pts, "n", "n", 3.3 if p.id == "adult" else 2.55)
        near = c.depth(p.fabric(j, 0.5, 1)) > c.depth(p.pole(p.poleHeight))
        if near:
            s = [c.project(p.fabric(j, i / 15, 1)) for i in range(16)]
            b = [add(x, (0, 1.3 + 2.5 * sin(i / 15 * pi))) for i, x in enumerate(s)]
            out += poly(s + b[::-1], "n", "n", 1.3)
    for j in order:
        out += gore_art(p, c, j, sky, seed)
    # Metal tips and finial are printed after the fabric.
    for j in order:
        v = p.fabric(j, 0, 1)
        if c.depth(v) > c.depth(p.pole(p.poleHeight)):
            q = c.project(v)
            vec = norm(sub(q, c.project(p.fabric(j, 0, 0.97))))
            out += line([q, add(q, mul(vec, 2.5))], "n", 2.1)
    ap = p.fabric(0, 0, 0)
    q = c.project(ap)
    top = c.project(add(ap, (p.tilt[0] * 0.036, p.tilt[1] * 0.036, 0.044)))
    out += circle(q, 4.35 if p.id == "adult" else 3.25, "n")
    out += line([q, top], "n", 2.8)
    out += circle(add(q, (-0.92, -0.7)), 1.26, "g" if p.id == "adult" else "p")
    return group("umbrella-" + p.id, out)


def screens():
    out = ""
    for id, ink in [("dark", "n"), ("sea", "t")]:
        out += (
            f'<pattern id="dots-{id}" width="4.3" height="4.3" patternUnits="userSpaceOnUse" patternTransform="rotate(23)">'
            + circle((2.15, 2.15), 0.79, ink)
            + "</pattern>"
        )
    return "<defs>" + out + "</defs>"
