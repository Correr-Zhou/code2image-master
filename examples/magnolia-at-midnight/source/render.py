"""Magnolia at Midnight. Native cut inlay, painted from the bough to the airborne tepals."""

import argparse, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import json
import geometry as layout
from nacre import noise, shell


def curve(points, count=44):
    a, b, c, d = np.asarray(points, float).reshape(4, 2)
    t = np.linspace(0, 1, count)[:, None]
    return (
        (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t**2 * c + t**3 * d
    )


# Three different tepal blanks, with broad lips, concave scallops and winged shoulders.
EDGE = [
    [
        (0, 0, 0.23, -0.15, 0.42, -0.69, 0.72, -0.82),
        (0.72, -0.82, 0.85, -0.87, 1.00, -0.62, 1.01, -0.31),
        (1.01, -0.31, 1.00, -0.10, 0.96, 0.03, 0.97, 0.23),
        (0.97, 0.23, 0.96, 0.52, 0.84, 0.86, 0.59, 0.82),
        (0.59, 0.82, 0.36, 0.73, 0.20, 0.22, 0, 0),
    ],
    [
        (0, 0, 0.20, -0.12, 0.46, -0.80, 0.72, -0.94),
        (0.72, -0.94, 0.85, -1.01, 0.95, -0.86, 0.97, -0.69),
        (0.97, -0.69, 1.00, -0.46, 0.96, -0.25, 1.01, 0.06),
        (1.01, 0.06, 1.08, 0.37, 0.93, 0.59, 0.74, 0.62),
        (0.74, 0.62, 0.48, 0.68, 0.23, 0.29, 0, 0),
    ],
    [
        (0, 0, 0.16, -0.10, 0.42, -0.90, 0.67, -0.96),
        (0.67, -0.96, 0.85, -1.00, 0.91, -0.70, 0.95, -0.55),
        (0.95, -0.55, 1.02, -0.27, 0.97, -0.08, 1.0, 0.12),
        (1.0, 0.12, 0.98, 0.32, 0.80, 0.53, 0.61, 0.56),
        (0.61, 0.56, 0.40, 0.63, 0.24, 0.25, 0, 0),
    ],
]


def unit(angle):
    r = math.radians(angle)
    return np.array([math.cos(r), math.sin(r)]), np.array([-math.sin(r), math.cos(r)])


def bendline(u, bend):
    return bend * 3.8 * u * (1 - u) + 0.05 * np.sin(u * math.pi * 2)


def petal(x, y, L, W, deg, bend, kind, val, k):
    uvec, vvec = unit(deg)
    ring = np.vstack([curve(c, 45) for c in EDGE[kind]])
    ring[:, 1] += bendline(ring[:, 0], bend)
    xy = np.array([x, y]) + ring[:, :1] * L * uvec + ring[:, 1:] * W * vvec
    poly = xy * S
    box = (
        max(0, int(poly[:, 0].min()) - 2),
        max(0, int(poly[:, 1].min()) - 2),
        min(im.width, int(poly[:, 0].max()) + 3),
        min(im.height, int(poly[:, 1].max()) + 3),
    )
    x0, y0, x1, y1 = box
    if x0 >= x1 or y0 >= y1:
        return
    py, px = np.mgrid[y0:y1, x0:x1] / S
    u = ((px - x) * uvec[0] + (py - y) * uvec[1]) / L
    v = ((px - x) * vvec[0] + (py - y) * vvec[1]) / W - bendline(u, bend)
    patch = Image.fromarray(shell(u, v, px, py, L, W, deg, bend, val, k, par))
    mask = Image.new("L", (x1 - x0, y1 - y0))
    md = ImageDraw.Draw(mask)
    pts = [tuple(p) for p in poly - [x0, y0]]
    md.polygon(pts, fill=255)
    md.line(pts + [pts[0]], fill=0, width=max(1, round(1.1 * S)))
    im.paste((16, 20, 23), box, mask_from(pts, mask.size))
    im.paste(patch, box, mask)


def mask_from(points, size):
    m = Image.new("L", size)
    ImageDraw.Draw(m).polygon(points, fill=255)
    return m


def bark(ctrl, start, end, key):
    """Draw narrow cut bark fragments along the tangent of the branching line."""
    rng = np.random.default_rng(par["seed"] + key * 31)
    t = np.linspace(0, 1, 170)
    line = curve(ctrl, len(t))
    dif = np.gradient(line, axis=0)
    normal = np.stack([-dif[:, 1], dif[:, 0]], axis=1)
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    kink = np.sin(12 * t + 0.35 * key) * np.sin(np.pi * t) ** 2 * (start * 0.075)
    line = line + normal * kink[:, None]
    w = (start * (1 - t) + end * t) * (
        1 + 0.11 * np.sin(t * 15 + key) + 0.045 * np.sin(27 * t + key)
    )
    # Healed knots broaden the limb to one side at forks.
    swell = 0.22 * np.exp(-(((t - (0.32 + 0.05 * (key % 4))) / 0.054) ** 2))

    def ribbon(a, b, col, lo=0, hi=170):
        a = np.broadcast_to(a, t.shape)
        b = np.broadcast_to(b, t.shape)
        pa = line + normal * (w * a)[:, None]
        pb = line + normal * (w * b)[:, None]
        pts = np.vstack((pa[lo:hi], pb[lo:hi][::-1]))
        if len(pts) >= 3:
            dr.polygon([tuple(q * S) for q in pts], fill=col)

    ribbon(-0.51 - swell, 0.53, (60, 65, 66))
    ribbon(-0.48 - swell, -0.18 + 0.08 * np.sin(14 * t + key), (114, 109, 97))
    ribbon(-0.22 + 0.10 * np.sin(7 * t), 0.26 + 0.085 * np.sin(11 * t), (77, 73, 70))
    ribbon(0.31 + 0.10 * np.sin(8 * t), 0.51, (44, 49, 52))
    colors = [
        (138, 140, 125),
        (86, 109, 107),
        (158, 143, 121),
        (94, 92, 88),
        (117, 108, 106),
        (69, 91, 87),
        (118, 126, 133),
        (156, 143, 128),
    ]
    for q in range(round(2 * start + 14)):
        lo = int(rng.integers(0, 161))
        hi = min(170, lo + int(rng.integers(3, 27)))
        yt = float(rng.uniform(-0.48, 0.42))
        amp = float(rng.uniform(0.035, 0.14))
        r = np.clip((np.arange(170) - lo) / max(1, hi - lo - 1), 0, 1)
        mid = yt + 0.07 * np.sin(r * np.pi + q) + 0.07 * r
        thickness = amp * np.sin(np.pi * r) ** 0.66
        ribbon(
            np.maximum(-0.49 - swell, mid - thickness),
            np.minimum(0.51, mid + thickness * 0.55),
            colors[q % len(colors)],
            lo,
            hi,
        )
    for lo in rng.integers(15, 149, size=max(1, int(start * 0.18))):
        r = np.clip((np.arange(170) - lo) / 12.0, 0, 1)
        mid = -0.48 + 0.65 * r
        ribbon(mid - 0.023, mid + 0.028, (41, 46, 48), lo, lo + 12)
    # Tapered bud-scale scars curve across the wood.
    for lo in [37, 109, 135] if start > 9 else [70]:
        r = np.clip((np.arange(170) - lo) / 7.0, 0, 1)
        mid = -0.46 + 0.86 * r
        ribbon(mid - 0.03, mid + 0.055, (133, 126, 108), lo, lo + 7)
        ribbon(mid + 0.07, mid + 0.108, (43, 47, 49), lo, lo + 7)


def bud(x, y, L, W, angle, key):
    # Egg-shaped swell and two silky enclosing scales, distinct from a flying petal.
    axis, side = unit(angle)

    def point(t, h):
        return np.array([x, y]) + axis * (L * t) + side * (W * h)

    rng = np.random.default_rng(par["seed"] + key * 17)
    t = np.linspace(0, 1, 65)
    w = (np.sin(np.pi * t) ** 0.71) * (0.45 + 0.68 * t)
    c = 0.18 * np.sin(np.pi * t) - 0.12 * t

    def region(low, high, col):
        pts = np.vstack(
            [point(tt, v) for tt, v in zip(t, c + low)]
            + [point(tt, v) for tt, v in reversed(list(zip(t, c + high)))]
        )
        dr.polygon([tuple(q * S) for q in pts], fill=col)

    region(-w, w, (95, 89, 82))
    region(-w, -0.24 * w, (169, 152, 126))
    region(-0.25 * w, 0.35 * w, (131, 126, 110))
    for i in range(35):
        lo = rng.uniform(0.02, 0.87)
        hi = min(0.975, lo + rng.uniform(0.08, 0.24))
        yp = rng.uniform(-0.85, 0.78)
        pts = []
        for tt in np.linspace(lo, hi, 10):
            ww = (np.sin(np.pi * tt) ** 0.71) * (0.45 + 0.68 * tt)
            pts.append(
                tuple(
                    point(
                        tt,
                        0.18 * np.sin(np.pi * tt)
                        - 0.12 * tt
                        + yp * ww
                        + 0.05 * (tt - lo),
                    )
                    * S
                )
            )
        dr.line(
            pts,
            fill=[(189, 179, 152), (150, 141, 124), (97, 103, 93)][i % 3],
            width=max(1, round(S * 0.57)),
        )
    # Short dark triangular scale at the base.
    pts = [
        point(0, 0),
        point(0.13, -0.30),
        point(0.48, -0.40),
        point(0.27, 0.09),
        point(0.16, 0.35),
    ]
    dr.polygon([tuple(p * S) for p in pts], fill=(89, 76, 66))


def spike(x, y, sc, rot):
    rng = np.random.default_rng(par["seed"] + int(x))
    a, b = unit(rot - 84)

    def point(ax, lat):
        return (np.array([x, y]) + sc * (ax * a + lat * b)) * S

    def poly(p, col):
        dr.polygon([tuple(point(ax, lat)) for ax, lat in p], fill=col)

    # Magnolia's receptacle bears spiralling carpels above a short ring of stamens.
    poly(
        [(-1, -5), (12, -8), (27, -5), (39, -1), (41, 1), (31, 6), (12, 9), (0, 6)],
        (111, 91, 73),
    )
    for row in range(13):
        t = row / 13
        spread = 8.7 * np.sin(np.pi * (0.13 + 0.85 * t)) ** 0.66
        for j in range(5):
            f = (j + 0.5 * (row % 2)) / 4 - 0.55
            if abs(f) > 0.62:
                continue
            lat = f * spread * 1.63
            h = 9 + row * 2.23 + 1.3 * np.cos(f * np.pi)
            bright = 1.0 - abs(f) * 0.45
            poly(
                [
                    (h - 2.4, lat - 1.5),
                    (h + 0.2, lat - 2.2),
                    (h + 3.7, lat - 0.5),
                    (h + 5, lat + 1),
                    (h + 1.0, lat + 1.7),
                ],
                (
                    round((214 + 18 * t) * bright),
                    round((182 + 31 * t) * bright),
                    round((141 + 27 * t) * bright),
                ),
            )
            dr.line(
                [tuple(point(h + 1, lat - 1.2)), tuple(point(h + 3.6, lat - 0.3))],
                fill=(238, 219, 168),
                width=max(1, round(0.52 * sc * S)),
            )
    for j in range(35):
        side = -1 if j % 2 else 1
        lat = rng.uniform(0.4, 7.8) * side
        h = rng.uniform(0, 9.2)
        reach = rng.uniform(5, 14)
        lean = side * rng.uniform(1.2, 6.2)
        mid = point(h + reach * 0.45, lat + lean * 0.8)
        q = point(h + reach, lat + lean)
        dr.line(
            [tuple(point(h, lat)), tuple(mid), tuple(q)],
            fill=(168, 124, 93),
            width=max(1, round(0.78 * sc * S)),
        )
        poly(
            [
                (h + reach - 2.7, lat + lean - 0.7),
                (h + reach + 1.2, lat + lean - 0.9),
                (h + reach + 2.5, lat + lean),
                (h + reach - 0.7, lat + lean + 1.05),
            ],
            (229, 191, 136),
        )


def flower(x, y, sc, rot, typ):
    axes = unit(rot)
    data = layout.OPEN if typ == "open" else layout.TIGHT
    for j, (dx, dy, l, w, angle, bend, kind, val) in enumerate(data):
        if j == len(data) - 1:
            spike(x, y, sc, rot)
        p = np.array([x, y]) + sc * (dx * axes[0] + dy * axes[1])
        petal(*p, l * sc, w * sc, angle + rot, bend, kind, val, j + 2)
    # Small imbricated outer bract at the stem junction.
    petal(x - 3 * sc, y + 4 * sc, 26 * sc, 8 * sc, rot - 160, 0.25, 2, 0.47, 7)


def render(design, width, out):
    global S, im, dr
    S = width / 1280
    im = Image.new(
        "RGB",
        (width, round(width * par["height"] / par["width"])),
        tuple(par["lacquerRGB"]),
    )
    dr = ImageDraw.Draw(im)
    branches, flowers, buds, drift = design()
    for i, (ctrl, start, end) in enumerate(branches):
        bark(ctrl, start, end, i)
    for i, (x, y, L, W, ang) in enumerate(buds):
        bud(x, y, L, W, ang, i)
    for f in flowers:
        flower(*f)
    for i, (x, y, L, W, ang, bend, kind) in enumerate(drift):
        petal(x, y, L, W, ang, bend, kind, 0.95 - i * 0.065, i + 13)
    # A single weak, broad reflection travels across flush shell and lacquer.
    # Process by strip to keep memory modest during a full-resolution render.
    for top in range(0, im.height, 128):
        bottom = min(top + 128, im.height)
        yy, xx = np.mgrid[top:bottom, 0 : im.width] / S
        h = (yy + 0.16 * xx - 180) / 135
        sheen = par["surfaceSheen"] * (
            3.1 * np.exp(-h * h) + 0.55 * np.exp(-(((h - 0.65) / 0.19) ** 2))
        )
        drift = noise(xx / 405, yy / 257, 42) * 0.45
        fine = noise(xx * S, yy * S, 44) * 0.38
        pixel = np.asarray(im.crop((0, top, im.width, bottom)), dtype=float)
        rgb = pixel + (sheen + drift + fine)[..., None] * np.array([0.75, 0.88, 1.0])
        im.paste(Image.fromarray(np.uint8(np.clip(rgb, 0, 255))), (0, top))
    im.save(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("output", nargs="?", default="magnolia.png")
    p.add_argument("--width", type=int)
    a = p.parse_args()
    par = json.loads(Path(__file__).with_name("parameters.json").read_text())
    if par["width"] * 9 != par["height"] * 16:
        p.error("The design field requires a 16:9 canvas.")
    render(layout.crest, a.width or par["width"], a.output)
