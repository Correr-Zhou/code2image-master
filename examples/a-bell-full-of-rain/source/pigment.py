"""Pigment field construction and material-specific illumination."""

from math import pi

import numpy as np
from geometry import (
    BODY,
    BOLT,
    BRICK,
    Camera,
    DOOR,
    END,
    GLASS,
    GROUND,
    INSIDE,
    IRON,
    LIP,
    MOULD,
    RAIL,
    RECESS,
    ROOF,
    RUST,
    SAND,
    SILL,
    SLEEP,
    WATER,
    guides,
    norm,
    raster,
)


def mix(a, b, t):
    t = np.clip(t, 0, 1)
    return a + (b - a) * t[..., None] if isinstance(t, np.ndarray) else a + (b - a) * t


def rgb(*c):
    return np.array(c, float)


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


rng = np.random.default_rng(75809)
TABLE = rng.uniform(-1, 1, (509, 509))


def noise(x, y):
    i = np.floor(x).astype(int)
    j = np.floor(y).astype(int)
    u = smooth(x - i)
    v = smooth(y - j)
    i %= 509
    j %= 509
    ii = (i + 1) % 509
    jj = (j + 1) % 509
    return (TABLE[j, i] * (1 - u) + TABLE[j, ii] * u) * (1 - v) + (
        TABLE[jj, i] * (1 - u) + TABLE[jj, ii] * u
    ) * v


def grain(x, y):
    return (
        noise(x, y) * 0.54
        + noise(x * 2.09 + 9, y * 2.18) * 0.28
        + noise(x * 4.27, y * 4.5 + 7) * 0.13
        + noise(x * 8.9, y * 8.7) * 0.05
    )


LIGHT = norm(np.array([-0.84, 0.21, 0.48]))


def sunlight(s, p, tag):
    cam = Camera(LIGHT * 80 + [0, 0, 0.6], [0, 0, 0.6], 2.6)
    w, h = 1000, 1000
    depth, _ = raster(cam.project(s.tris, w, h), w, h)
    uv = cam.project(p, w, h)
    u, v = uv[..., 0], uv[..., 1]
    valid = (u >= 2) & (u < w - 2) & (v >= 2) & (v < h - 2) & (tag > 0)
    u = np.clip(u.astype(int), 2, w - 3)
    v = np.clip(v.astype(int), 2, h - 3)
    value = np.zeros_like(v, dtype=float)
    for dy, dx in [(0, 0), (1, 1), (-2, 0), (0, 2), (-1, -1)]:
        value += (depth[v + dy, u + dx] + 0.07 >= uv[..., 2]) * 0.2
    return np.where(valid, value, 1)


def skyfield(direction, cfg, mirror=False):
    az = np.arctan2(direction[..., 1], direction[..., 0])
    el = np.arcsin(np.clip(direction[..., 2], -1, 1))
    cloud = grain(az * 3.7 + 4, el * 14 + 2)
    horizon = np.array(cfg["dawn_rgb"], float)
    col = mix(
        horizon + rgb(17, 1, -10), rgb(112, 132, 150), smooth((el + 0.012) / 0.32)
    )
    col = mix(col, rgb(164, 144, 145), smooth((-0.045 - cloud) * 3.35) * 0.72)
    col = mix(col, rgb(206, 177, 148), smooth((cloud - 0.055) * 3) * 0.8)
    if mirror:
        col = mix(rgb(114, 157, 173), rgb(197, 207, 201), 0.46 + 0.49 * cloud)
    return col


def bronze_material(s, k, local, li, ref):
    u, v, t = local.T
    a = np.arctan2(v, u)
    arc = (a + np.pi) * 1.28
    n1 = grain(np.cos(a) * 3.83 + np.sin(a) * 1.34 + 0.9 * t, 3.32 * t + np.sin(a))
    n2 = grain(arc * 8.32 + t * 0.83, t * 14 + n1 * 0.9)
    n3 = noise(arc * 32 + t * 3, t * 61 + n2 * 1.3)
    if k == INSIDE:
        # Broad cold shed reflections travelling up the lower inside wall,
        # a warmer sunlit plane on the far sound bow, broken ochre near the lip.
        cold = smooth((ref[:, 2] + 0.21) * 1.36)
        sweep = (
            0.43 * np.sin(a * 1.4 - 1)
            + 0.18 * np.sin(a * 4.2 + t * 0.90)
            + 0.12 * np.sin(a * 8.3 - t * 1.2)
        )
        warm = np.clip(0.19 + li * 0.73 + sweep * 0.41 + 0.26 * n1, 0, 1)
        c = mix(rgb(47, 43, 48), rgb(183, 121, 67), warm)
        c = mix(c, rgb(95, 107, 102), cold * (0.29 + 0.29 * (1 - li)))
        # Ring of accumulated dampness beside the horizontal water surface.
        world = s.world(local)
        above = world[:, 2] - s.water_height
        wet = np.exp(-np.maximum(0, above) / 0.065) * 0.75
        c = mix(c, rgb(47, 62, 61), wet * (0.6 + 0.23 * n2))
        c += (7 * n2 + 7 * n3)[:, None] * rgb(1.08, 0.86, 0.58)
    else:
        wave = 0.5 + 0.5 * np.sin(2 * a + 0.3 + 0.27 * np.sin(t * 5))
        stripe = smooth((ref[:, 2] + 0.05) * 1.65)
        c = mix(rgb(44, 43, 48), rgb(185, 126, 67), 0.10 + 0.82 * li + 0.16 * n1)
        c = mix(c, rgb(136, 154, 148), stripe * (0.22 + 0.32 * li))
        polished = smooth((0.59 * wave + 0.41 * stripe + n1 * 0.46 - 0.36) * 1.9)
        c = mix(c, rgb(154, 113, 69), polished * 0.49)
        c += n1[:, None] * rgb(32, 26, 19) + n2[:, None] * rgb(22, 15, 9)
        # Narrow foliate foundry frieze cast into the shoulder. A row of inverted
        # ogives with a trefoil at each point, worn at different heights.
        if k == BODY:
            cell = (a / (2 * pi) * 22 + 0.16) % 1 - 0.5
            arch = 0.48 + 0.221 * (1 - abs(cell) * 2) ** 1.45
            dist = np.abs(t - arch)
            h = np.exp(-((dist / 0.010) ** 2))
            foot = np.exp(
                -(((abs(cell) - 0.38) / 0.085) ** 2) - ((t - 0.525) / 0.019) ** 2
            )
            bud = np.exp(-((cell / 0.095) ** 2) - ((t - 0.695) / 0.031) ** 2)
            relief = (h + foot + bud) * (0.62 + 0.49 * smooth(n2 * 3 + 0.48))
            lower = np.exp(-(((t - arch + 0.014) / 0.010) ** 2))
            c += relief[:, None] * rgb(41, 32, 16) - lower[:, None] * rgb(18, 17, 12)
            for z1 in [0.452, 0.468, 0.745]:
                c += np.exp(-(((t - z1) / 0.009) ** 2))[:, None] * rgb(27, 20, 12)
        if k == MOULD:
            c = mix(c, rgb(189, 147, 93), 0.25 + 0.37 * li + 0.12 * n2)
        if k == LIP:
            level = (
                0.55 * np.sin(2 * a + 0.50)
                + 0.36 * np.cos(4.9 * a - 0.28)
                + 0.17 * np.sin(16 * a + 1)
            )
            wear = smooth((level + n2 * 0.75 + 0.15) * 1.5) * (
                0.62 + 0.32 * smooth((t - 2.005) * 12)
            )
            c = mix(c, rgb(199, 150, 88), 0.13 + li * 0.25)
            c = mix(c, rgb(222, 188, 130), wear * 0.83)
            ox = smooth((grain(arc * 11, t * 36) + 0.43 * n3 - 0.25) * 3)
            c = mix(c, rgb(83, 72, 59), ox * 0.54)
    # Patches of active verdigris cluster around the weather-facing ribs. Broken
    # crusts are defined by their local contour and an inflected mineral edge.
    blot = np.zeros_like(t)
    for cu, cv, ct, ru, rv, rt, amp in [
        (0.25, -0.75, 1.11, 0.48, 0.35, 0.34, 1),
        (-0.45, -0.90, 1.58, 0.32, 0.28, 0.18, 0.82),
        (0.20, -0.8, 0.51, 0.25, 0.27, 0.12, 0.58),
        (-1.1, -0.55, 1.90, 0.26, 0.25, 0.13, 0.70),
    ]:
        blot += amp * np.exp(
            -(((u - cu) / ru) ** 2) - ((v - cv) / rv) ** 2 - ((t - ct) / rt) ** 2
        )
    threshold = blot + 0.62 * n2 + 0.20 * n3
    crust = smooth((threshold - 0.57) * 5) * (1 if k != LIP else 0.13)
    if k == INSIDE:
        crust *= 0.48
    c = mix(c, rgb(47, 79, 68), smooth((threshold - 0.49) * 4) * 0.6)
    mineral = (
        np.array(s.cfg["oxide_rgb"])
        + n1[:, None] * rgb(31, 34, 26)
        + n3[:, None] * rgb(13, 18, 14)
    )
    c = mix(c, mineral, crust * 0.93)
    return c, crust, n1


def wood_material(k, p, ns, li):
    x, y, z = p.T
    along = np.where(k == SLEEP, y, x)
    transverse = (y if k != SLEEP else x) * abs(ns[:, 2]) + z * (1 - abs(ns[:, 2]))
    bend = (
        noise(along * 1.04 + 7, transverse * 2.7) * 0.10
        + np.sin(along * 2 + transverse) * 0.047
    )
    grain_coord = (transverse + bend) * 29.3
    vein = grain(along * 1.72, grain_coord)
    f = grain(along * 4.1 + 2, grain_coord * 4.7 + vein * 2.5)
    c = mix(rgb(28, 34, 40), rgb(135, 99, 72), 0.1 + 0.81 * li + vein * 0.45)
    c += f[:, None] * rgb(28, 24, 19)
    sides = 1 - abs(ns[:, 2])
    side = ns[:, 1]
    # Split along the fibre at unequal lengths. Tiny cool lights remain along a few splits.
    split = np.zeros_like(z)
    ridge = split.copy()
    for j, (h, mid, length) in enumerate(
        [
            (0.39, -0.4, 1.13),
            (0.45, -1.83, 0.48),
            (0.57, -1.05, 1.6),
            (0.69, 0.81, 0.70),
            (0.84, -0.78, 0.46),
            (1.01, 0.78, 0.51),
        ]
    ):
        path = (
            h
            + 0.018 * np.sin(x * 2.8 + j * 2)
            + 0.007 * np.sin(x * 12 + j)
            + 0.01 * (x - mid)
        )
        run = np.exp(-(((along - mid) / length) ** 4))
        split += np.exp(-(((z - path) / (0.005 + 0.001 * j)) ** 2)) * run
        ridge += np.exp(-(((z - path - 0.008) / 0.003) ** 2)) * run
    c -= split[:, None] * rgb(30, 25, 20) * sides[:, None]
    c += ridge[:, None] * rgb(24, 23, 21) * sides[:, None]
    if k == END:
        a = (y - 0.25) * 1.7
        b = z - 0.46
        ring = np.sqrt((a * 0.66) ** 2 + (b * 1.7) ** 2) + noise(y * 13, z * 12) * 0.007
        c = mix(c, rgb(145, 103, 75), 0.37 + 0.17 * vein)
        c += (np.sin(ring * 180) * 0.6 + noise(y * 19, z * 22) * 0.8)[:, None] * rgb(
            15, 13, 11
        )
    else:
        slick = smooth((grain(along * 1.36 + 6, transverse * 17) + 0.32) * 1.8) * abs(
            ns[:, 2]
        )
        c = mix(c, rgb(151, 156, 151), slick * (0.29 + 0.22 * li))
        c += smooth((vein + f * 0.35 - 0.37) * 4)[:, None] * rgb(31, 26, 20)
    if k == RAIL:
        # Water on the upper arris of the left stock picks up the cold sky in
        # slender, intermittent ribbons. The upright face remains oil-dark.
        top = smooth((ns[:, 2] - 0.72) * 4)
        tracks = np.zeros_like(x)
        for mid, cy, run, radius in [
            (-2.03, -0.811, 0.38, 0.015),
            (-1.91, -0.856, 0.30, 0.011),
            (-2.23, -0.632, 0.15, 0.009),
            (-1.85, -0.875, 0.38, 0.012),
            (-0.81, -0.731, 0.27, 0.013),
            (0.77, -0.710, 0.18, 0.019),
        ]:
            bore = cy + 0.018 * np.sin(x * 3.4) + 0.003 * noise(x * 12, y * 4)
            body = np.exp(-(((x - mid) / run) ** 4) - ((y - bore) / radius) ** 2)
            tracks = np.maximum(tracks, body * smooth(0.81 + f * 0.7 + vein * 0.53))
        film = np.exp(-(((x + 2.04) / 0.48) ** 4) - ((y + 0.786) / 0.116) ** 4) * (
            0.54 + 0.32 * vein
        )
        c = mix(
            c, rgb(119, 138, 147), np.clip(top * (film * 0.51 + tracks * 0.78), 0, 0.86)
        )
        c += tracks[:, None] * top[:, None] * rgb(23, 22, 18)
    return c


def yardfloor(p, li, ref):
    x, y, z = p.T
    # Slightly displaced, unequal setts with individual shoulders. Pooling
    # wipes out the joints where stones disappear below a common water level.
    warp = grain(x * 0.87, y * 0.91)
    yy = y + noise(x * 0.72 + 8, y * 0.87) * 0.028
    row = np.floor(yy / 0.39)
    offset = noise(row, np.zeros_like(row)) * 0.38
    xx = x + offset + (row % 2) * 0.32 + noise(x * 0.68, y * 1.9) * 0.039
    u = xx / 0.68
    v = yy / 0.39
    col = np.floor(u)
    seed = TABLE[row.astype(int) % 509, col.astype(int) % 509]
    bx = (u - col - 0.5) * 2
    by = (v - row - 0.5) * 2
    bevel = (
        np.maximum(abs(bx), abs(by))
        + 0.029 * np.maximum(0, (abs(bx) + abs(by) - 1.45)) * 7
    )
    micro = grain(x * 7.82 + 2, y * 8.9)
    edge = smooth((bevel + 0.055 * micro - 0.815) * 6)
    pooling = noise(x * 0.47 + 8, y * 0.77) + grain(x * 1.32, y * 1.9) * 0.49
    pool = smooth((pooling + 0.21 - 0.19 * (1 - edge)) * 4.9)
    c = mix(
        rgb(50, 53, 63),
        rgb(162, 137, 115),
        0.11 + 0.62 * li + 0.35 * warp + 0.13 * seed,
    )
    c += micro[:, None] * rgb(23, 19, 18)
    c -= edge[:, None] * rgb(23, 18, 17)
    c += (np.exp(-(((by + 0.79) / 0.12) ** 2)) * (0.61 + 0.38 * seed) * li)[
        :, None
    ] * rgb(27, 21, 18)
    # An inverted shed silhouette interrupts the warm sky in standing water,
    # traced to the same facade plane as the painted workshop.
    dist = (8.79 - y) / np.maximum(0.0001, ref[:, 1])
    hx = x + ref[:, 0] * dist
    hz = ref[:, 2] * dist
    blocked = (
        (dist > 0)
        & (ref[:, 1] > 0)
        & (hx > -5)
        & (hx < 20)
        & (hz < 3.6 + 0.2 * np.sin(hx))
    )
    watery = skyfield(ref, {"dawn_rgb": [172, 146, 132]})
    watery = mix(watery, rgb(76, 76, 85), blocked.astype(float) * 0.72)
    watery = mix(watery, rgb(113, 132, 143), 0.25 + 0.19 * warp)
    c = mix(c, watery, pool * (0.31 + 0.38 * li))
    rim = np.exp(-(((pooling + 0.17 - 0.19 * (1 - edge)) / 0.052) ** 2))
    c += rim[:, None] * rgb(12, 11, 9)
    # Wide, irregular pans of rain settle into the low courses of the apron.
    # The thinner patch nearest the bell lets individual stone crowns show.
    basins = np.zeros_like(x)
    for midx, midy, sx, sy in [
        (-13.4, 5.8, 8.0, 2.25),
        (-27.0, 12.2, 12.0, 1.55),
        (-5.8, 0.39, 3.70, 0.54),
    ]:
        rad = ((x - midx) / sx) ** 2 + ((y - midy + 0.12 * (x - midx)) / sy) ** 2
        basins = np.maximum(
            basins, smooth((1.03 - rad + 0.48 * warp + 0.23 * micro) * 4.8)
        )
    reflection = mix(
        rgb(104, 125, 143), rgb(181, 156, 141), smooth((y + 1.8) / 17.0 + warp * 0.31)
    )
    reflection = mix(reflection, rgb(72, 79, 89), blocked.astype(float) * 0.57)
    reflective = basins * (0.73 + 0.12 * edge + 0.11 * micro)
    c = mix(c, reflection, reflective)
    c += ((1.0 - edge) * basins * np.exp(-(((by + 0.72) / 0.15) ** 2)) * 5.0)[:, None]
    return c


def masonry(k, p, ns, li):
    x, y, z = p.T
    g = grain(x * 0.89 + y * 0.39, z * 1.42 + 0.33 * y)
    q = grain(x * 5.1 + y * 0.4, z * 5.05)
    if k == BRICK:
        yy = z / 0.087 + noise(x * 1.4, z * 2) * 0.058
        row = np.floor(yy)
        uu = (x * abs(ns[:, 1]) + y * (1 - abs(ns[:, 1]))) / 0.245 + row % 2 * 0.51
        block = TABLE[np.int32(row) % 509, np.floor(uu).astype(int) % 509]
        mortar = smooth(
            (
                0.107
                - np.minimum(
                    np.minimum(uu % 1, 1 - uu % 1) * 1.9, np.minimum(yy % 1, 1 - yy % 1)
                )
            )
            * 11
        )
        c = mix(
            rgb(68, 60, 66),
            rgb(156, 106, 82),
            0.29 + 0.67 * li + 0.41 * g + 0.14 * block,
        )
        c = mix(c, rgb(148, 129, 114), mortar * (0.20 + 0.092 * block))
        c += q[:, None] * rgb(13, 10, 10)
        c = mix(
            c,
            rgb(60, 66, 67),
            np.exp(-z / 0.48) * (0.37 + 0.4 * noise(x * 0.9, y * 0.5)),
        )
    elif k == GLASS:
        # Individual panes contain unequal, soft bands of morning reflection.
        j = np.floor((x + 0.019) * 2.49)
        v = np.floor((z + 0.04) * 1.42)
        flick = TABLE[v.astype(int) % 509, j.astype(int) % 509]
        c = mix(
            rgb(44, 54, 63),
            rgb(160, 154, 135),
            0.31 + 0.27 * li + 0.22 * flick + 0.19 * g,
        )
        c = mix(c, rgb(151, 146, 143), 0.21 + 0.12 * q)
    elif k == ROOF:
        seam = np.exp(-((np.sin((x + 0.02) * 9.6) / 0.17) ** 2))
        c = mix(rgb(70, 70, 81), rgb(145, 132, 128), 0.25 + 0.63 * li + g * 0.33)
        c += (0.19 * seam + q * 0.33)[:, None] * rgb(32, 29, 20)
    elif k == DOOR:
        seam = np.exp(-((np.sin(x * 28) / 0.17) ** 2))
        c = (
            mix(rgb(38, 46, 50), rgb(125, 98, 79), 0.17 + 0.61 * li + 0.33 * g)
            - seam[:, None] * 12
        )
    else:
        pairs = {
            RECESS: ((29, 35, 42), (59, 58, 56)),
            RUST: ((55, 47, 52), (162, 96, 62)),
            IRON: ((40, 43, 49), (106, 104, 99)),
            SAND: ((42, 41, 43), (108, 90, 76)),
            BOLT: ((41, 46, 44), (149, 151, 134)),
            SILL: ((72, 73, 75), (131, 124, 119)),
        }
        a, b = pairs.get(k, ((65, 65, 70), (136, 118, 105)))
        c = mix(rgb(*a), rgb(*b), 0.15 + 0.72 * li + 0.46 * g + 0.21 * q)
    return c


def color_scene(s, cam, w, h):
    pos, n, tag, d = guides(s, cam, w, h)
    light = sunlight(s, pos, tag)
    canvas = np.zeros((h, w, 3), np.float32)
    angle = np.zeros((h, w), np.float32)
    load = np.zeros((h, w), np.float32)
    inv = np.linalg.inv(s.rot.T)
    for k in np.unique(tag):
        m = tag == k
        p = pos[m]
        ns = n[m]
        dr = d[m]
        x, y, z = p.T
        li = np.maximum(0, ns @ LIGHT) * (0.12 + 0.88 * light[m])
        ref = dr - 2 * (ns * dr).sum(1)[:, None] * ns

        def direction(vec):
            return np.arctan2(-vec @ cam.up, vec @ cam.right)

        if k == 0:
            c = skyfield(dr, s.cfg)
            ang = 0.015 + 0.045 * np.sin(dr[:, 0] * 11)
            th = 0.16
        elif k in (BODY, INSIDE, LIP, MOULD):
            local = (p - s.origin) @ inv
            a = np.arctan2(local[:, 1], local[:, 0])
            c, pat, mark = bronze_material(s, k, local, li, ref)
            tangent = np.stack([-np.sin(a), np.cos(a), np.zeros_like(a)], 1) @ s.rot.T
            ang = direction(tangent)
            # Inside, a series of broad blended pulls climbs the curved wall;
            # others turn with the soundbow. The outside has shorter knife planes.
            if k == INSIDE:
                rr = (
                    np.stack([0.65 * np.cos(a), 0.65 * np.sin(a), np.ones_like(a)], 1)
                    @ s.rot.T
                )
                ang = np.where(
                    np.sin(a * 2.3 + local[:, 2] * 2) + mark * 0.9 > 0.48,
                    direction(rr),
                    ang,
                )
            th = 0.51 + 0.82 * li + pat * 0.34 + (0.60 if k == LIP else 0)
        elif k == WATER:
            local = (p - s.origin) @ inv
            rr = ref @ inv
            delta = (2.10 - local[:, 2]) / np.maximum(0.0001, rr[:, 2])
            radius = np.linalg.norm(local[:, :2] + rr[:, :2] * delta[:, None], axis=1)
            riff = grain(x * 3.7 + y, y * 20 + 7)
            clear = smooth((1.76 - radius + 0.035 * riff) / 0.27)
            c = mix(
                rgb(65, 76, 76),
                rgb(122, 123, 105),
                0.38 + 0.59 * grain(x * 3.2 + 6, y * 5.2),
            )
            reflected = skyfield(ref, s.cfg, True)
            cloud = smooth(
                (0.51 + noise(x * 1.98 + 6.7, y * 8.95 + 3) * 0.91 + riff * 0.17) * 1.63
            )
            reflected = mix(reflected, np.array(s.cfg["sky_glint_rgb"]), cloud * 0.98)
            c = mix(c, reflected, clear)
            ang = 0.008 + 0.030 * riff
            th = 0.22 + 0.53 * clear * cloud
        elif k in (RAIL, SLEEP, END):
            c = wood_material(k, p, ns, li)
            ang = (
                direction(np.array([1, 0, 0] if k != SLEEP else [0, 1, 0]))
                if k != END
                else -0.81
            )
            th = 0.25 + li * 0.48 + abs(ns[:, 2]) * 0.19
        elif k == GROUND:
            c = yardfloor(p, li, ref)
            ang = (
                0.025
                + 0.07 * np.sin(x * 0.42 + y * 0.38)
                + 0.11 * (1 - li) * np.sin(x * 0.76)
            )
            th = 0.19 + 0.29 * li
        else:
            c = masonry(k, p, ns, li)
            ang = (
                direction(np.array([1, 0, 0]))
                if k in [BRICK, ROOF, IRON, RUST, SILL]
                else 1.5
            )
            th = 0.19 + li * 0.31
        if k != 0:
            dist = np.linalg.norm(p - cam.eye, axis=1)
            fog = 1 - np.exp(-np.maximum(0, dist - 5.1) * 0.042)
            c = mix(c, rgb(166, 153, 150), fog * 0.90)
        canvas[m] = c
        angle[m] = ang
        load[m] = th
    return np.uint8(np.clip(canvas, 0, 255)), tag, angle, load
