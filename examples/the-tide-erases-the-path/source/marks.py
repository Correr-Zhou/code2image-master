"""Plate marks and local relief. Drawing functions work in the orientation of the print."""

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, map_coordinates
from scipy.interpolate import PchipInterpolator
from coast import shapes


def sat(v):
    return np.clip(v, 0, 1)


def ease(v):
    t = sat(v)
    return t * t * (3 - 2 * t)


def tint(rgb, col, alpha):
    """Deposit or lift ink in place."""
    a = sat(alpha)[..., None]
    rgb += a * (np.asarray(col, dtype=np.float32) - rgb)


class Grain:
    """Independent value lattices. Coordinates belong to the plate or to the beach."""

    def __init__(self, seed):
        self.seed = seed
        self.tables = {}

    def __call__(self, x, y, n):
        if n not in self.tables:
            self.tables[n] = (
                np.random.default_rng(self.seed + n * 101)
                .normal(0, 1, (373, 373))
                .astype("float32")
            )
        tab = self.tables[n]
        ix = np.floor(x).astype(np.int32)
        iy = np.floor(y).astype(np.int32)
        a = ease(np.asarray(x - ix, dtype=np.float32))
        b = ease(np.asarray(y - iy, dtype=np.float32))
        ix %= 372
        iy %= 372
        return (tab[iy, ix] * (1 - a) + tab[iy, (ix + 1) % 372] * a) * (1 - b) + (
            tab[(iy + 1) % 372, ix] * (1 - a) + tab[(iy + 1) % 372, (ix + 1) % 372] * a
        ) * b


def signed_profile(index, side, angle):
    """Form the plantar hollow, spoil ridge, and visibility of a low oblique light."""
    scale = 530
    cx, cy = 196, 345
    ny, nx = 698, 394
    p = Image.new("L", (nx, ny))
    draw = ImageDraw.Draw(p)
    for poly in shapes(index):
        draw.polygon(list(map(tuple, poly * scale + [cx, cy])), fill=255)
    inside = np.asarray(p) > 0
    sdf = (
        (distance_transform_edt(inside) - distance_transform_edt(~inside)) / scale
    ).astype("float32")
    yy, xx = np.mgrid[:ny, :nx].astype("float32")
    t = (xx - cx) / scale
    s = (yy - cy) / scale
    heel = np.exp(-(((s + 0.381) / 0.14) ** 2) - ((t - 0.004) / 0.15) ** 2)
    ball = np.exp(-(((s - 0.18) / 0.105) ** 2) - ((t + 0.043) / 0.15) ** 2)
    hinge = np.exp(-(((s + 0.08) / 0.109) ** 2))
    pressure = 0.54 + 0.44 * heel + 0.38 * ball + 0.20 * (s > 0.32) - 0.15 * hinge
    bed = ease((sdf + 0.004) / 0.069) * pressure
    heap = np.exp(-(((sdf + 0.026) / 0.024) ** 2)) * (0.22 + 0.2 * heel + 0.17 * ball)
    relief = -0.078 * bed + 0.030 * heap
    # Light comes from the seaward left. Rotate its vector into this foot's local axes.
    lx = (-0.80 * np.cos(angle) - 0.60 * np.sin(angle)) * side
    ly = -0.80 * np.sin(angle) + 0.60 * np.cos(angle)
    dzdy, dzdx = np.gradient(relief, 1 / scale)
    illumination = np.clip(
        (-dzdx * lx - dzdy * ly + 0.51) / np.sqrt(1 + dzdx * dzdx + dzdy * dzdy),
        -0.3,
        1,
    )
    intercept = np.zeros_like(relief)
    for distance in [0.015, 0.032, 0.056, 0.084, 0.112]:
        upstream = map_coordinates(
            relief,
            [yy + ly * distance * scale, xx + lx * distance * scale],
            order=1,
            mode="nearest",
        )
        intercept = np.maximum(intercept, upstream - relief - 0.51 * distance)
    shade = ease(intercept / 0.021)
    return [sdf, bed, heap, illumination, shade], (scale, cx, cy)


def press_feet(plate, rgb):
    p = plate
    grain = p.grain
    prior_depth = 0.0
    for x0, y0, a, side, length, index in p.walk:
        # Bound the worked ground generously enough for heel drags and squeezed sand.
        limit = length * 0.91
        corner = p.project(
            x0 + np.array([-1, -1, 1, 1]) * limit, y0 + np.array([-1, 1, -1, 1]) * limit
        )
        x1, y1 = np.maximum(0, np.floor(corner.min(axis=0)) - 2).astype(int)
        x2, y2 = np.minimum([p.w, p.h], np.ceil(corner.max(axis=0)) + 2).astype(int)
        if x2 <= x1 or y2 <= y1:
            continue
        box = np.s_[y1:y2, x1:x2]
        x, y = p.x[box], p.y[box]
        d = p.distance[box]
        dx = x - x0
        dy = y - y0
        t = (dx * np.cos(a) - dy * np.sin(a)) * side / length
        s = (dx * np.sin(a) + dy * np.cos(a)) / length
        wet = sat(np.maximum(0, d + 0.06) * 0.95)
        crag = grain(x * 136, y * 136, 31)
        bleed = grain(x * 27, y * 19, 29)
        # Edge crumbs on the exposed mould; flow draws out only the drowned mould.
        tu = (
            t
            + 0.0085 * bleed
            + 0.0042 * crag
            + wet * (0.115 * grain(x * 36, y * 25, 37) + 0.09 * np.sin(y * 59 + x * 18))
        )
        su = (
            s
            + 0.007 * grain(x * 63, y * 60, 39)
            + 0.0045 * crag
            + wet * (0.035 * bleed + 0.048 * grain(x * 31, y * 65, 33))
        )
        maps, (scale, cx, cy) = signed_profile(index, side, a)
        ij = [su * scale + cy, tu * scale + cx]
        sdf, bed, ridge, illum, shadow = [
            map_coordinates(m, ij, order=1, mode="nearest") for m in maps
        ]
        flow = grain(x * 17 + 2 * bleed, y * 51 + 3 * bleed, 36)
        # A pressed heel or toe pocket retains sediment while the shallow
        # arch scours through. Inside the sheet, the islands lose area first.
        submerged = np.maximum(0, d)
        reached = np.maximum(submerged, prior_depth * 0.75)
        prior_depth = max(prior_depth, float(y0 - p.front(x0)))
        fraction = ease((reached + 0.05) / 1.42)
        hollows = (
            0.33 * np.cos((s + 0.07) * 14)
            + 0.32 * np.tanh(flow * 1.65)
            + 0.22 * np.sin(32 * s + 19 * t + index)
        )
        holes = ease((fraction * 1.41 - 0.63 + hollows) * 2.2)
        material = (1 - holes * 0.99) * (1 - ease((reached - 0.82) / 1.23) * 0.92)
        cover = ease((sdf + 0.030) / 0.045) * material
        im = rgb[box]
        # The high shore-lit side and the sand carried into the hollow share its relief.
        film = sat(
            0.37 + 0.46 * bed + 0.19 * shadow - 0.28 * (illum - 0.32) + 0.09 * crag
        )
        tint(im, p.colors["foot_ink"], cover * film)
        tint(im, [51, 57, 56], cover * wet * (0.34 + 0.33 * bed))
        leak = ease((illum - 0.56) * 2.4) * (0.30 + 0.09 * crag)
        tint(im, [211, 179, 134], cover * leak * (1 - 0.8 * shadow))
        tint(im, [50, 46, 41], shadow * cover * 0.32)
        tint(
            im,
            [241, 216, 172],
            ridge * (0.47 + 0.49 * sat(illum)) * (0.8 + 0.2 * crag) * material,
        )
        # Offset fringe of dislodged sand is strongest beside the ball and toes.
        fringe = np.exp(-(((sdf + 0.063) / 0.040) ** 2)) * sat((s + 0.32) * 1.4 + 0.16)
        grit = grain(x * 203, y * 214, 48) + 0.6 * grain(x * 77, y * 73, 49)
        tint(im, [100, 82, 62], fringe * ease((grit - 0.47) * 1.6) * 0.66 * material)
        tint(im, [235, 213, 174], fringe * ease((-grit - 0.38) * 2.0) * 0.69 * material)
        # Silt lifted off the last pressure pockets. The little remnants share their bed.
        tail = np.exp(
            -(((t - 0.04) / (0.10 + 0.07 * wet)) ** 2) - ((s + 0.25) / 0.29) ** 2
        )
        tint(im, [87, 101, 94], tail * wet * (1 - wet * 0.72) * (0.14 + 0.13 * flow))


def wave_wipe(p, rgb, stroke):
    """Pressure-varying, torn cloth swipe following a drawn spine across the water."""
    start, end, knots, radius, color, weight, seed = stroke
    x1 = max(0, int(start * p.w))
    x2 = min(p.w, int(end * p.w) + 1)
    y1 = max(0, int((min(knots) - radius * 2) * p.h))
    y2 = min(p.h, int((max(knots) + radius * 2) * p.h) + 1)
    if x2 <= x1 or y2 <= y1:
        return
    sl = np.s_[y1:y2, x1:x2]
    u = p.u[sl]
    v = p.v[sl]
    t = sat((u - start) / (end - start))
    g = p.grain
    spine = PchipInterpolator(np.linspace(0, 1, len(knots)), knots)(t[0]).astype(
        "float32"
    )[None, :]
    env = sat(np.sin(t * np.pi)) ** 0.53
    strand = g(t * 13.2, v * 232, 61) + 0.45 * g(t * 32, v * 444, 63)
    meander = radius * (
        0.19 * g(t * 6.8, seed * 0.74, rawid(seed))
        + 0.061 * g(t * 21.1, seed * 0.38, rawid(seed))
    )
    norm = (v - spine - meander) / (radius * (0.12 + 0.88 * env))
    wick = g(t * 17 + norm * 0.76, norm * 3.3 + seed, 67)
    body = ease((1 - np.abs(norm) + 0.32 * wick + 0.13 * strand) * 2.5)
    comb = sat(0.72 + 0.30 * strand + 0.17 * wick)
    load = ease(t * 8) * ease((1 - t) * 6) * (0.66 + 0.30 * g(t * 5.4, seed * 0.79, 62))
    coverage = body * comb * load * p.water_mask[sl]
    tint(rgb[sl], color, coverage * weight)
    # Ink collects unevenly along the trailing side of the lifted strip.
    edge = np.exp(-(((norm - 0.93 - 0.17 * wick) / 0.17) ** 2))
    tint(
        rgb[sl],
        p.colors["undertow"],
        edge * comb * load * weight * 0.46 * p.water_mask[sl],
    )


def rawid(seed):
    return 70 + int(seed) % 13


def foam_lace(p):
    """A warped network of draining bubbles only in the broken front of the swash."""
    d = p.distance
    mask = (d > -0.075) & (d < 0.53)
    x = p.x[mask]
    y = p.y[mask]
    dd = d[mask]
    g = p.grain
    wax = g(x * 9.2, y * 9.2, 20)
    # Flatten and pull cells sideways, then gather them into irregular pockets.
    a = x * 43.0 + y * 13.3 + 0.75 * wax + 0.54 * g(x * 26, y * 34, 21)
    b = dd * 85.0 + x * 3.2 + 0.77 * g(x * 13, y * 17, 22) + wax
    ix = np.floor(a).astype(np.int32)
    iy = np.floor(b).astype(np.int32)
    rng = np.random.default_rng(p.p["seed"] + 83)
    jit = rng.uniform(0.06, 0.94, (257, 257, 2)).astype("float32")
    d1 = np.full_like(dd, 5)
    d2 = d1.copy()
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            dots = jit[(iy + j) % 257, (ix + i) % 257]
            dist = (ix + i + dots[:, 0] - a) ** 2 + (iy + j + dots[:, 1] - b) ** 2
            d2 = np.minimum(d2, np.maximum(d1, dist))
            d1 = np.minimum(d1, dist)
    net = 1 - ease((np.sqrt(d2) - np.sqrt(d1) - 0.035) / 0.22)
    pockets = g(x * 4 + 0.3 * wax, y * 8, 24) * 0.56 + 0.38 * g(x * 13, y * 27, 26)
    env = np.exp(-(((dd - 0.041) / (0.060 + 0.048 * sat(pockets + 0.52))) ** 2))
    broken = env * sat(0.65 + pockets) + 0.43 * np.exp(
        -(((dd - 0.19 - 0.045 * wax) / 0.091) ** 2)
    ) * sat(pockets - 0.25)
    bead = ease((wax + 0.47 * g(x * 49, y * 43, 27) - 0.33) * 2)
    area = np.zeros_like(d)
    area[mask] = sat((net * 0.88 + 0.34 * bead) * broken)
    return area
