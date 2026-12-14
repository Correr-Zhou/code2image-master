"""Continuous alpine DEM. Horizontal units are kilometres; heights are metres."""

import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from PIL import Image
import json
from pathlib import Path

PARAMS = json.loads(Path(__file__).with_name("parameters.json").read_text())
SPAN_X, SPAN_Y = PARAMS["span_x_km"], PARAMS["span_y_km"]
YF = 0.665
NORTH = [
    [-0.17, 0.11],
    [-0.02, 0.19],
    [0.09, 0.245],
    [0.18, 0.265],
    [0.27, 0.326],
    [0.37, 0.315],
    [0.45, 0.348],
    [0.51, 0.425],
    [0.595, 0.462],
    [YF, 0.555],
]
EAST = [
    [-0.17, 0.905],
    [0.015, 0.755],
    [0.10, 0.713],
    [0.17, 0.733],
    [0.29, 0.695],
    [0.35, 0.642],
    [0.45, 0.63],
    [0.54, 0.605],
    [0.60, 0.604],
    [YF, 0.555],
]
MAIN = [
    [YF, 0.555],
    [0.706, 0.55],
    [0.75, 0.581],
    [0.793, 0.598],
    [0.855, 0.568],
    [0.899, 0.58],
    [0.962, 0.621],
    [1.02, 0.612],
    [1.17, 0.70],
]
curves = [
    PchipInterpolator(np.array(a)[:, 0], np.array(a)[:, 1]) for a in [NORTH, EAST, MAIN]
]


def sample_curve(i, y):
    """Branches coincide at the confluence."""
    a, b = [(-0.17, YF), (-0.17, YF), (YF, 1.17)][i]
    y = np.clip(y, a, b)
    d = (
        np.sin(132 * y + 2 * i)
        + 0.47 * np.sin(249 * y + 3 * i)
        + 0.2 * np.sin(411 * y + i)
    )
    return curves[i](y) + 0.0028 * d * np.minimum(1, abs(y - YF) * 55)


def floor(i, y):
    return (
        PARAMS["confluence_m"]
        + [1770, 2020, 1020][i] * (YF - y)
        + (1000 if i < 2 else 140) * np.maximum(0, 0.26 - y) ** 2
    )


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def noise(x, y, k, seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(0, 0.57, (int(2.8 * k) + 18, int(3.5 * k) + 18)).astype("f")
    return ndi.map_coordinates(
        a, [(y + 0.65) * k, (x + 0.65) * k * 1.38], order=3, mode="reflect"
    ).astype("f")


def flute(z, bank, seed):
    """One deterministic incision pass at a fixed physical working scale."""
    from scipy.interpolate import RectBivariateSpline

    m, n = z.shape
    h, w = 400, 554
    xx = np.linspace(0, n - 1, w)
    yy = np.linspace(0, m - 1, h)
    mx, my = np.meshgrid(xx, yy)
    coarse = ndi.map_coordinates(z, [my, mx], order=1)
    smooth_z = ndi.gaussian_filter(coarse, 0.8)
    gy, gx = np.gradient(smooth_z)
    rng = np.random.default_rng(seed + 97)
    px = rng.uniform(1, w - 2, 12000)
    py = rng.uniform(1, h - 2, 12000)
    vx = np.zeros_like(px)
    vy = np.zeros_like(py)
    hits = np.zeros_like(coarse)
    for _ in range(115):
        dx = -ndi.map_coordinates(gx, [py, px], order=1)
        dy = -ndi.map_coordinates(gy, [py, px], order=1)
        length = np.maximum(0.1, np.hypot(dx, dy))
        vx = 0.50 * vx + 0.50 * dx / length
        vy = 0.50 * vy + 0.50 * dy / length
        px = np.clip(px + 0.88 * vx, 0, w - 1)
        py = np.clip(py + 0.88 * vy, 0, h - 1)
        np.add.at(
            hits,
            (np.rint(py).astype(int), np.rint(px).astype(int)),
            np.minimum(length / 14, 1),
        )
    deposit = ndi.gaussian_filter(np.log1p(hits), 0.87)
    ravine = RectBivariateSpline(yy, xx, deposit)(np.arange(m), np.arange(n)).astype(
        "f"
    )
    return z - bank * ravine * 30


def make_scene(n, formal=False):
    m = round(n * SPAN_Y / SPAN_X)
    ys = np.linspace(-0.17, 1.17, m, dtype="f")
    xs = np.linspace(-0.17, 1.17, n, dtype="f")
    x, y = np.meshgrid(xs, ys)
    seed = PARAMS["terrain_seed"]
    n1 = noise(x, y, 4, seed)
    n2 = noise(x, y, 8, seed + 2)
    u = x + 0.032 * n1 + 0.011 * n2
    v = y + 0.035 * noise(x, y, 4, seed + 1) + 0.012 * noise(x, y, 8, seed + 3)
    # Successive octaves in the bedrock model fold with the same coarse strata.
    r = np.zeros_like(x)
    for k, amp in [
        (2.8, 1.0),
        (6, 0.57),
        (12, 0.30),
        (25, 0.16),
        (52, 0.08),
        (96, 0.037),
        (185, 0.018),
    ]:
        r += amp * (0.61 - abs(noise(u, v, k, seed + round(k) * 3)))
    relief = 2630 + 760 * r + 240 * n1 + 510 * (0.4 - y)
    floor_near = np.full_like(x, 8000)
    distance = np.full_like(x, 10)
    ice = np.zeros_like(x)
    crev = np.zeros_like(x)
    thickness = np.zeros_like(x)
    margin = np.zeros_like(x)
    seam = np.zeros_like(x)
    for i in range(3):
        lo, hi = [(0.082, YF), (0.069, YF), (YF, 1.17)][i]
        # Additively weighted squared distance is an ordinary distance to
        # elevated seeds in a 3D KD tree. Its lower envelope stays continuous
        # even where the closest point switches around an inside bend.
        k = [460, 490, 2330][i]
        stations = np.linspace(lo, hi, 660)
        low = float(np.min(floor(i, stations)))
        seeds = np.column_stack(
            [
                sample_curve(i, stations) * SPAN_X,
                stations * SPAN_Y,
                np.sqrt((floor(i, stations) - low) / k),
            ]
        )
        tree = cKDTree(seeds)
        stride = max(1, n // 600)
        inds = np.unique(np.r_[np.arange(0, n, stride), n - 1])
        rows = np.unique(np.r_[np.arange(0, m, stride), m - 1])
        xq, yq = np.meshgrid(xs[inds] * SPAN_X, ys[rows] * SPAN_Y)
        pts = np.stack([xq, yq, np.zeros_like(xq)], axis=-1)
        ds = tree.query(pts)[0]
        coarse = low + k * ds**2
        if stride > 1:
            from scipy.interpolate import RectBivariateSpline

            wall = RectBivariateSpline(ys[rows], xs[inds], coarse)(ys, xs).astype("f")
        else:
            wall = coarse.astype("f")
        t = np.clip(y, lo, hi)
        xx = sample_curve(i, t)
        dx = (x - xx) * SPAN_X
        # Glaciers open into broad U-shaped troughs. Cut the thalweg into the
        # narrow central strip so its grade remains analytic at every station.
        axial = np.hypot(dx, (y - t) * SPAN_Y)
        near = smooth(axial / 0.65)
        rough = 1 + 0.19 * n1 + 0.19 * n2 + 0.14 * r + 0.10 * noise(u, v, 16, seed + 23)
        wall = floor(i, t) + np.maximum(0, wall - floor(i, t)) * rough
        ch = (1 - near) * (floor(i, t) + [122, 145, 410][i] * axial**1.68) + near * wall
        floor_near = np.minimum(floor_near, ch)
        distance = np.minimum(distance, axial)
        if i < 2:
            start, tip = [(0.065, 0.338), (0.048, 0.388)][i]
            rt = (y - start) / (tip - start)
            widen = np.maximum(0, np.sin(np.pi * np.clip(rt, 0, 1))) ** 0.70
            width = [1.12, 0.85][i] * widen * (1.04 - 0.46 * np.clip(rt, 0, 1)) * (
                1 + 0.17 * n2 + 0.07 * n1
            ) + 0.04 * widen
            forkx = xx + [-0.044, 0.048][i] * np.exp(
                -(((y - (start + 0.065)) / 0.051) ** 2)
            )
            fork_width = 0.53 * np.exp(-(((y - (start + 0.065)) / 0.046) ** 2))
            signed = np.maximum(width - abs(dx), fork_width - abs(x - forkx) * SPAN_X)
            iz = smooth((signed + 0.012) / 0.028) * ((rt > 0) & (rt < 1))
            ice = np.maximum(ice, iz)
            inside = smooth(np.maximum(signed, 0) / np.maximum(width, 0.17))
            thickness = np.maximum(
                thickness, iz * (145 * widen * inside**0.61 + 32 * inside)
            )
            margin = np.maximum(margin, iz * (1 - inside) ** 2.2)
            band = np.sin(
                (
                    y * 47
                    + 1.65 * np.abs(dx / np.maximum(width, 0.10)) ** 1.4
                    + 0.27 * n2
                )
                * np.pi
                * 2
            )
            # Crevasse fields and fine moraine ribbons follow ice stream coordinates.
            normalized = dx / np.maximum(width, 0.06)
            streak = normalized - (0.28 * np.sin(8 * y + 2 * i) - 0.18 + 0.08 * n2)
            seam = np.maximum(
                seam,
                iz
                * np.exp(-((streak / 0.033) ** 2))
                * smooth((rt - 0.25) / 0.24)
                * (1 - smooth((rt - 0.86) / 0.11)),
            )
            groups = 0.22 + 0.78 * smooth(
                (np.sin(29 * y + 2.6 * normalized + i) + 0.38) / 1.2
            )
            crev = np.maximum(
                crev,
                iz
                * (np.maximum(0, band - 0.47) / 0.53) ** 2
                * (0.4 + 0.6 * smooth((rt - 0.18) / 0.55))
                * groups,
            )
    # The two lower banks have distinct fluted toes and bounded inclinations.
    # Keep the near (eastern) lip below camera D's line of sight to the bed.
    trunk = sample_curve(2, y)
    axis = (
        0.559
        + 0.055 * np.clip((y - YF) / (1 - YF), 0, 1)
        + 0.008 * np.sin(20 * (y - YF))
    )
    lateral = (x - trunk) * SPAN_X
    offset = np.abs(lateral)
    outer = smooth(offset / 1.05)
    wall_d = np.abs((x - (trunk * (1 - outer) + axis * outer)) * SPAN_X)
    west = lateral < 0
    slope = np.where(west, 1.40, 0.88)
    lift = (np.sqrt(wall_d**2 + 0.035**2) - 0.035) * 1000 * slope
    wall_mod = 1 + outer * (0.20 * n2 + 0.13 * n1 + 0.12 * noise(u, v, 15, seed + 15))
    # A fluted bedrock shoulder, inset on the sunlit west side, traces the
    # incised gorge. Its narrow foot receives the same ENE light as the arête.
    toe_dist = (trunk - x) * SPAN_X
    toe_start = 0.11 + 0.033 * np.sin(43 * y) + 0.045 * n2
    toe = smooth((toe_dist - toe_start) / (0.23 + 0.04 * n1)) * np.exp(
        -np.maximum(0, toe_dist - 0.46) / 0.64
    )
    shoulder = 315 * toe * smooth((y - 0.73) / 0.085) * (1 + 0.13 * n2)
    cut = floor(2, y) + lift * wall_mod + shoulder
    transition = smooth((y - 0.696) / 0.068)
    floor_near = (1 - transition) * floor_near + transition * cut
    softness = 210
    h = np.maximum(softness - abs(floor_near - relief), 0) / softness
    z = np.minimum(floor_near, relief) - softness * 0.25 * h * h
    # Spurred flanks and narrow lateral ravines are carved on the same DEM.
    # Sediment tracks follow the local downhill vector, coalescing at saddles.
    bank = smooth((distance - 0.18) / 0.85)
    z += bank * (
        110 * n2
        + 80 * noise(u, v, 14, seed + 30)
        + 50 * noise(u, v, 29, seed + 5)
        + 22 * noise(u, v, 64, seed + 11)
    )
    z = flute(z, bank, seed)
    # A finite-width wetted bed keeps the sampled water grade strictly
    # downhill under bilinear interpolation, including tight sub-grid bends.
    for i, (a, b) in enumerate([(0.338, YF), (0.388, YF), (YF, 1.17)]):
        water_x = sample_curve(i, y)
        cross = np.abs(x - water_x) * SPAN_X
        wet = (1 - smooth((cross - 0.030) / 0.035)) * ((y >= a) & (y <= b))
        z = z * (1 - wet) + floor(i, y) * wet
    z += thickness
    dx = (xs[1] - xs[0]) * SPAN_X * 1000
    dy = (ys[1] - ys[0]) * SPAN_Y * 1000
    gy, gx = np.gradient(z, dy, dx)
    az, el = np.deg2rad([PARAMS["sun_azimuth_deg"], PARAMS["sun_altitude_deg"]])
    u_s, v_s = np.sin(az) * np.cos(el), -np.cos(az) * np.cos(el)
    diffuse = (-gx * u_s - gy * v_s + np.sin(el)) / np.sqrt(1 + gx * gx + gy * gy)
    # Ray test blockers to the same single morning sun.
    blocked = np.zeros_like(x)
    for ray in np.geomspace(40, 2400, 17 if formal else 9):
        dr = round(-np.cos(az) * ray / dy)
        dc = round(np.sin(az) * ray / dx)
        above = np.roll(z, (-dr, -dc), (0, 1)) - z - ray * np.tan(el)
        blocked = np.maximum(blocked, smooth(above / (28 + 0.055 * ray)))
    stops = np.array(PARAMS["tint_stops_m"])
    inks = np.array(PARAMS["tint_rgb"])
    base = np.stack([np.interp(z, stops, inks[:, i]) for i in range(3)], -1).astype("f")
    light = (np.clip(diffuse, -0.65, 1) - 0.40) * 0.68 - 0.18 * blocked
    if formal:
        # Exposed cuff of bedrock at the west gorge foot: a narrow, worn carapace.
        # The contrasting darker talus below it and sunlit break above it describe
        # a second bank around both bends without covering the channel.
        cliff = (
            smooth((toe_dist - 0.04) / 0.10)
            * (1 - smooth((toe_dist - 0.25 - 0.06 * n2) / 0.18))
            * smooth((y - 0.735) / 0.075)
        )
        base -= cliff[..., None] * np.array([24, 24, 13])
        mineral = smooth((z - 2600) / 500) * smooth((0.75 - diffuse) / 0.9)
        base -= mineral[..., None] * np.array([16, 9, 1])
    base += light[..., None] * np.array([126, 115, 97]) + (6 * r + 2 * n2)[..., None]
    if formal:
        s = PARAMS["contour_interval_m"]
        delta = abs((z + s / 2) % s - s / 2)
        line = 1 - smooth((delta - 0.8) / (1.8 + 0.13 * np.hypot(gx * dx, gy * dy)))
        base -= (line * (11 + 9 * (np.cos(2 * np.pi * z / (s * 5)) > 0.986)))[
            ..., None
        ] * np.array([1, 0.80, 0.60])
    icebase = (
        np.array([195, 222, 222])
        + (np.clip(diffuse, -0.3, 1) - 0.32)[..., None] * np.array([93, 67, 46])
        - blocked[..., None] * np.array([26, 19, 13])
    )
    icebase += np.clip(0.55 * n1 + 0.32 * n2, -1, 1)[..., None] * np.array([19, 12, 8])
    icebase -= margin[..., None] * np.array([16, 12, 7])
    icebase -= crev[..., None] * np.array([40, 26, 12]) * (1 if formal else 0.45)
    if formal:
        icebase -= seam[..., None] * np.array([33, 30, 21])
    base = base * (1 - ice[..., None]) + icebase * ice[..., None]
    return dict(z=z, rgb=np.uint8(np.clip(base, 0, 255)), xs=xs, ys=ys, ice=ice)


def project_xy(x, y, z, view):
    a, b = view
    return x + a * (z - 2050) / (SPAN_X * 1000), y + b * (z - 2050) / (SPAN_Y * 1000)


def image_for_view(scene, w, h, view):
    """Ray-cast the terrain along the chosen rectified parallel projection."""
    xx, yy = np.meshgrid(
        np.linspace(0, 1, w, dtype="f"), np.linspace(0, 1, h, dtype="f")
    )
    z = scene["z"]
    xs = scene["xs"]
    ys = scene["ys"]

    def at(lev):
        x, y = project_xy(xx, yy, lev, (-view[0], -view[1]))
        return (x - xs[0]) / (xs[1] - xs[0]), (y - ys[0]) / (ys[1] - ys[0])

    def hit(lev):
        col, row = at(lev)
        return ndi.map_coordinates(z, [row, col], order=1, mode="nearest")

    if view == (0, 0):
        lev = 0
    else:
        upper = float(z.max() + 50)
        lower = float(z.min() - 50)
        bound = np.full_like(xx, lower)
        assigned = np.zeros_like(xx, dtype=bool)
        previous = upper
        for lev in np.linspace(upper, lower, 22)[1:]:
            crossed = (hit(lev) >= lev) & ~assigned
            bound[crossed] = previous
            assigned |= crossed
            previous = lev
        top = bound
        bottom = top - (upper - lower) / 21
        for _ in range(5):
            mid = (top + bottom) * 0.5
            above = mid > hit(mid)
            top = np.where(above, mid, top)
            bottom = np.where(above, bottom, mid)
        lev = (top + bottom) * 0.5
    col, row = at(lev)
    rgb = np.stack(
        [
            ndi.map_coordinates(
                scene["rgb"][:, :, k], [row, col], order=1, mode="nearest"
            )
            for k in range(3)
        ],
        -1,
    )
    return Image.fromarray(rgb), lev
