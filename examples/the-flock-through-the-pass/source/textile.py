"""A discontinuous-weft sampler and a surface for the loaded hanging.

The cartoon is sampled once per warp end and pick. Changes are yarn returns.
Warp, weft, dye variations and the border use the same deformed coordinates.
"""

import math, random
from math import sin, cos, pi
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def pattern_grid(cartoon, cfg):
    c = cfg["cloth"]
    cols, rows = c["warp_ends"], c["weft_picks"]
    a = np.asarray(cartoon)
    x = np.minimum(a.shape[1] - 1, ((np.arange(cols) + 0.5) * a.shape[1] / cols).astype(int))
    y = np.minimum(a.shape[0] - 1, ((np.arange(rows) + 0.5) * a.shape[0] / rows).astype(int))
    grid = a[y[:, None], x[None, :]]
    return grid.copy()


def cloth_sag(u, c):
    # Small-deflection equilibrium of a loaded span supported at each end:
    # d²y/dx² is constant; the crest of each span is fixed by its top seam.
    anchors = np.array([0, 0.147, 0.374, 0.599, 0.812, 1.0])
    if c["support_intervals"] != 5:
        anchors = np.linspace(0, 1, c["support_intervals"] + 1)
    u = np.clip(u, 0, 1)
    part = np.minimum(len(anchors) - 2, np.searchsorted(anchors, u, "right") - 1)
    w = anchors[part + 1] - anchors[part]
    f = (u - anchors[part]) / w
    return c["sag"] * (w / 0.20) ** 2 * 4 * f * (1 - f)


def upper(u, c):
    return c["top"] + cloth_sag(u, c) + 1.7 * np.sin(24 * u + 1.4) + 0.5 * np.sin(133 * u)


def hem(u, c):
    return (
        c["top"]
        + c["height"]
        + cloth_sag(u, c) * 0.67
        + 3.6 * np.sin(16.2 * u + 0.1)
        + 2.7 * np.sin(35 * u + 0.7)
        + 1.2 * np.sin(78 * u)
    )


def outer_x(v, c, side):
    return (
        c["left"]
        + side * c["width"]
        + 5.6 * np.sin((v * 0.77 + 0.02) * pi * 2 + side * 1.7)
        + 3.7 * np.sin(v * 13.2 + side * 2.8)
        + 1.1 * np.sin(v * 32 + side)
    )


def cloth_coords(x, y, c):
    v0 = (y - c["top"]) / c["height"]
    l = outer_x(v0, c, 0)
    right = outer_x(v0, c, 1)
    u = (x - l) / (right - l)
    top = upper(u, c)
    bottom = hem(u, c)
    v = (y - top) / (bottom - top)
    return u, v


def physical_point(u, v, c):
    l = outer_x(v, c, 0)
    rr = outer_x(v, c, 1)
    return (1 - u) * l + u * rr, upper(u, c) * (1 - v) + hem(u, c) * v


def backdrop(c, W, H, seed):
    rng = np.random.default_rng(seed)
    yy, xx = np.indices((H, W), dtype=np.float32)
    value = (1 - xx / W) * 5 + (1 - yy / H) * 4 + np.sin(xx / 590 + yy / 410) * 1.4
    grain = rng.normal(0, 1.6, (H, W)).astype(np.float32)
    wall = np.stack([v + value + grain for v in [83, 77, 72]], axis=-1)
    mask = Image.new("L", (W, H))
    d = ImageDraw.Draw(mask)
    edges = []
    for u in np.linspace(0, 1, 380):
        edges.append(physical_point(u, 0, c))
    for v in np.linspace(0, 1, 100):
        edges.append(physical_point(1, v, c))
    for u in np.linspace(1, 0, 380):
        edges.append(physical_point(u, 1, c))
    for v in np.linspace(1, 0, 100):
        edges.append(physical_point(0, v, c))
    d.polygon([(x + 8, y + 11) for x, y in edges], fill=215)
    shadow = np.asarray(mask.filter(ImageFilter.GaussianBlur(11.8))) / 255
    wall *= 1 - 0.42 * shadow[:, :, None]
    return Image.fromarray(np.uint8(np.clip(wall, 0, 255)))


def fringe(image, c, seed):
    rng = random.Random(seed)
    s = 2
    y0 = round(c["top"] + c["height"] - 9)
    ht = image.height - y0
    w = image.width
    layer = Image.new("RGBA", (w * s, ht * s))
    d = ImageDraw.Draw(layer)

    def line(pts, fill, width):
        d.line(
            [(round(x * s), round((y - y0) * s)) for x, y in pts],
            fill=fill,
            width=max(1, round(width * s)),
            joint="curve",
        )

    knots = max(50, round(c["warp_ends"] / 3.7))
    # Four ends run to a small knot, then hang in uneven combed pairs.
    for j in range(knots):
        u = (j + 0.45) / knots
        x, y = physical_point(u, 1, c)
        seedphase = sin(j * 0.21)
        length = c["fringe"] * (0.81 + 0.15 * seedphase + 0.11 * sin(j * 0.052) + rng.uniform(-0.15, 0.17))
        drift = rng.uniform(-3, 3) + 2.2 * sin(j * 0.09)
        for k in range(6):
            off = (k - 2.5) * 1.42
            ln = length * rng.uniform(0.79, 1.16)
            end = drift + off * 1.12 + rng.uniform(-1, 1)
            delta = rng.uniform(-0.8, 1.1)
            pts = [
                (x + off, y - 1),
                (x + off * 0.54, y + 2.8),
                (x + off * 0.32 + delta, y + 5.9),
                (x + off * 0.42 + delta, y + 9.1),
                (x + off * 0.81 + drift * 0.44, y + ln * 0.62),
                (x + end, y + ln),
            ]
            f = rng.randrange(-19, 19)
            color = (165 + f, 143 + f, 111 + f, 255)
            line([(a + 2.4, b + 3.7) for a, b in pts], (53, 48, 44, 170), 1.4)
            line(pts, (97 + f, 83 + f, 66 + f, 255), 1.65)
            line([(a - 0.35, b - 0.2) for a, b in pts], color, 1.05)
        line([(x - 2.8, y + 4), (x + 1.6, y + 6), (x + 2.8, y + 4.3)], (193, 168, 130, 255), 1.4)
    layer = layer.resize((w, ht), Image.Resampling.LANCZOS)
    image.paste(layer, (0, y0), layer)


def weave(cartoon, cfg):
    c = cfg["cloth"]
    seed = cfg["seed"]
    grid = pattern_grid(cartoon, cfg)
    rows, cols = grid.shape[:2]
    width, height = 2560, 1440
    wall = backdrop(c, width, height, seed)
    fringe(wall, c, seed + 91)
    rng = np.random.default_rng(seed + 37)
    nrows = rows + 2
    ncols = cols + 2
    # Yarn lots differ within the same nominal color. Drift follows the pick.
    lot = rng.normal(0, 0.020, (nrows, 1))
    lot_fine = rng.normal(0, 0.015, (nrows, 49))
    spacing = rng.normal(0, 0.033, rows)
    spacing -= spacing.mean()
    shift = np.r_[0, np.cumsum(spacing)]
    shift -= shift.mean()
    noise = rng.normal(0, 1, (277, 239)).astype("float32")
    slub = rng.uniform(0, 1, (nrows, ncols))
    roll = rng.uniform(0, 2 * pi, (nrows, 1))
    segments = (grid[:, 1:] != grid[:, :-1]).any(axis=2)
    ends = np.pad(segments, ((0, 0), (1, 0)), constant_values=True)
    # A lightly ribbed cylinder conceals almost all of the vertical warp.
    # Alternate turns approach the neighboring color a fraction of one end.
    for y0 in range(0, height, 80):
        h = min(height - y0, 80)
        aa = 2
        y = (y0 + (np.arange(h * aa, dtype="float32") + 0.5) / aa)[:, None]
        x = ((np.arange(width * aa, dtype="float32") + 0.5) / aa)[None, :]
        u, v = cloth_coords(x, y, c)
        wave = (
            0.090 * np.sin(u * 22 + v * 13) + 0.048 * np.sin(u * 107 + v * 27) + 0.024 * np.sin(u * 312 - v * 9)
        )
        pick = v * rows + wave
        pick = pick - shift[np.clip(pick.astype(int), 0, rows)]
        row = np.clip(np.floor(pick).astype(int), 0, rows - 1)
        phase = pick - np.floor(pick)
        warp = u * cols + 0.12 * np.sin(v * 15 + u * 36) + 0.066 * np.sin(u * 87 - v * 39)
        stagger = 0.17 * ((row % 2) * 2 - 1)
        turn_warp = warp + stagger
        col = np.clip(np.floor(turn_warp).astype(int), 0, cols - 1)
        near = np.clip(np.rint(turn_warp).astype(int), 0, cols - 1)
        joint = ends[row, near]
        jdist = np.abs(turn_warp - np.rint(turn_warp))
        # Cross section and the tiny height change as this weft passes each warp.
        arch = np.sin(pi * phase.clip(0, 1)) ** 0.59
        cross = np.cos(pi * warp + (row % 2) * pi)
        cylinders = 0.87 + 0.161 * arch + 0.040 * np.cos(2 * pi * (phase - 0.31))
        cylinders += 0.042 * cross * (0.45 + 0.55 * arch)
        shading = cylinders + lot[row, 0] + lot_fine[row, np.clip((u * 48).astype(int), 0, 48)]
        # Thorn-shaped dark return and the small bright shoulder at an interlock.
        shading -= joint * 0.17 * np.exp(-((jdist / 0.22) ** 2)) * (0.25 + 0.75 * phase)
        shading += joint * 0.043 * np.exp(-(((jdist - 0.26) / 0.13) ** 2)) * arch
        column = np.clip(np.floor(warp).astype(int), 0, cols - 1)
        n = slub[row, column]
        twist = np.sin(2 * pi * (warp * 1.71 + phase * 0.60) + roll[row, 0])
        fine = noise[(y.astype(int) * 3 + row) % 277, (x.astype(int) * 3 + col) % 239]
        shading += 0.016 * twist + 0.014 * fine + (n - 0.5) * 0.038
        # Slow variation of the surface normal over a heavy, nearly flat hanging.
        folds = 0.024 * np.cos(2 * pi * (u * 4.82 + 0.11 * v)) + 0.013 * np.sin(2 * pi * (u * 9.86 - 0.14 * v))
        folds += 0.015 * np.sin(u * 32 + 0.4) * np.cos(v * 4)
        shading += folds
        yarn = grid[row, col].astype("float32")
        # Pale wool lifts more at its crown; fibres also gleam above the dark yarn.
        rgb = yarn * shading[:, :, None] + (arch + cross * 0.30)[:, :, None] * 2.1
        # Continuous corded selvage, with a rounded bound weft at each side.
        width_px = c["width"] * np.minimum(u, 1 - u)
        side = width_px < 2.65
        rib = 0.77 + 0.21 * np.sin(y * 1.63 + width_px * 0.35)
        edge = np.stack([rib * k for k in [153, 115, 82]], axis=-1)
        rgb = np.where(side[:, :, None], edge, rgb)
        inside = (width_px >= 0.22 * np.sin(y * 1.4)) & (v >= 0) & (v <= 1)
        stripe = Image.fromarray(np.uint8(np.clip(rgb, 0, 255))).resize((width, h), Image.Resampling.LANCZOS)
        mask = Image.fromarray(np.uint8(inside) * 255).resize((width, h), Image.Resampling.LANCZOS)
        wall.paste(stripe, (0, y0), mask)
    return wall
