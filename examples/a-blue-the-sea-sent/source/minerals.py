"""The tide-pool bed, banded rock, sea-glass and the receding waterline."""

import math
import numpy as np
import cv2
from pencil import rgb, blend, smooth, oval
from scene import POLYP_OFFSET, BANK_OFFSET
from math import sin, cos, pi


def union_mask(p, polygons):
    out = np.zeros(p.im.shape[:2], np.uint8)
    for poly in polygons:
        out = cv2.bitwise_or(out, p.mask(poly))
    return out


def tint(p, mask, color, amount):
    alpha = (mask.astype("float32") / 255 * amount)[:, :, None]
    p.im = np.uint8(np.clip(p.im * (1 - alpha) + rgb(color) * alpha, 0, 255))


def field(base, value, hue=None, huevec=None):
    col = rgb(base).astype("float32") + value[:, :, None]
    if hue is not None:
        col = col + hue[:, :, None] * np.array(huevec, "float32")
    return col


def water_floor(sc):
    p = sc.p
    x, y = p.x, p.y
    land = union_mask(p, [f[0] for f in sc.rock_forms])
    depth = (
        cv2.distanceTransform(255 - (land > 127).astype("uint8") * 255, cv2.DIST_L2, 5) / p.s
    )
    g = np.exp(-depth / 32)
    flow = (0.40 * x + 0.91 * y + 11 * p.broad + 3 * p.mid) / 22
    wav = np.sin(flow + 1.2 * np.sin(x / 86))
    pool_x, pool_y = sc.P([539, 542])
    weed_x, weed_y = sc.P([905, 207])
    shard_x, shard_y = sc.P(sc.g.mean(axis=0))
    shadow = 17 * g + 9 * np.exp(-((x - pool_x) ** 2 / 115000 + (y - pool_y) ** 2 / 72000))
    underbank = 19 * np.exp(-(((x - weed_x) / 242) ** 2) - ((y - weed_y) / 114) ** 2) + 10 * np.exp(
        -(((x - shard_x) / 189) ** 2) - ((y - shard_y) / 121) ** 2
    )
    bed = field(
        sc.params["shallow_water"],
        p.broad * 10 + p.mid * 4 + p.small * 1.7 + wav * 3.8 - shadow - underbank,
        p.broad * 0.62 + g * 1.2 + np.sin(x / 173 + y / 226) * 0.7,
        [11, 2, -9],
    )
    p.put(bed)
    # Overlapping, slanting runs give the shallow bed a directional pencil nap.
    water = np.full(land.shape, 255, np.uint8)
    p.strokes(
        water,
        2700,
        lambda x, y: -0.25 + 0.15 * sin(x / 73 + y / 102),
        (3, 22),
        ["#d0d2b3", "#7c9e96", "#709795", "#e1d7ba", "#9aa684"],
        490,
        0.15,
        (3, 11),
    )
    r = np.random.default_rng(sc.seed + 3)
    for i in range(13200):
        px, py = r.uniform(0, p.width / p.s), r.uniform(0, p.height / p.s)
        ix, iy = int(px * p.s), int(py * p.s)
        dist = depth[iy, ix]
        if dist < 1 or r.random() > (
            0.12 + 0.62 * math.exp(-dist / 27) + 0.45 * max(0, sin(px / 47 + py / 62)) ** 3
        ):
            continue
        radius = r.uniform(0.5, 2.4)
        if r.random() < 0.12:
            radius = r.uniform(2.9, 6.5)
        cx, cy = px, py
        a = r.uniform(-pi, pi)
        u = np.linspace(0, 2 * pi, 9)[:-1]
        scale = r.uniform(0.82, 1.17, len(u))
        dx, dy = scale * radius * np.cos(u), scale * radius * r.uniform(0.4, 0.85) * np.sin(u)
        outline = np.array([cx + dx * cos(a) - dy * sin(a), cy + dx * sin(a) + dy * cos(a)]).T
        col = blend(
            p.color(cx, cy),
            r.choice(["#626c66", "#d3c4aa", "#a29278", "#638687", "#d7c9bb", "#887f77"]),
            r.uniform(0.28, 0.73),
        )
        outline = smooth(outline, steps=3, tension=0.25)
        if radius > 2:
            p.fill(outline + [0.6, 1.1], blend(col, "#596e6c", 0.39))
        p.fill(outline, col)
        if radius > 2:
            p.fill(
                (outline - [cx, cy]) * 0.72 + [cx - 0.7, cy - 0.6], blend(col, "#b5b8a0", 0.17)
            )
            p.line(outline[12:20], blend(col, "#d7d9c2", 0.48), 0.78)
    # Project the top boundary to the floor along one light vector.
    cast = []
    for base, top, wp, wt, h in sc.rock_forms:
        projected = sc.P(wt + h[:, None] * sc.sun, 0)
        cast.append(projected)
        for j in range(0, len(wt), 4):
            k = (j + 4) % len(wt)
            cast.append([projected[j], projected[k], base[k], base[j]])
    sh = np.zeros(land.shape, np.uint8)
    cv2.fillPoly(sh, [p.coords(cast[0])], 255, shift=4)
    for c in cast[1:]:
        cv2.fillPoly(sh, [p.coords(c)], 255, shift=4)
    tint(p, cv2.GaussianBlur(sh, (0, 0), 4.3 * p.s), "#466a69", 0.42)
    tint(p, cv2.GaussianBlur(sh, (0, 0), 0.8 * p.s), "#485f65", 0.16)
    sc.land_mask = land


def sea_glass(sc):
    p = sc.p
    # A slight hollow on one side and a tilted upper face are remnants of a vessel wall.
    g = sc.g.copy()
    g[:, 0] += 2.5 * np.sin((g[:, 1] - 350) / 47)
    g[:, 1] += 2.4 * np.sin((g[:, 0] - 515) / 47)
    z = 13 + 8 * (g[:, 0] - g[:, 0].min()) / np.ptp(g[:, 0])
    upper = sc.P(g, z)
    bottom = sc.P(g, 3) + [0.4, 1.4]
    m = p.mask(upper)
    side = p.mask(bottom)
    full = cv2.bitwise_or(m, side)

    # Straddling pebbles are part of the underlying bed, then seen a second time
    # through the angled, thinning glass. Their interrupted edge is intentional.
    def bedstone(cx, cy, rx, ry, ang, palette):
        rim = smooth(
            [
                (-1, -0.10),
                (-0.88, -0.56),
                (-0.2, -0.79),
                (0.37, -0.58),
                (0.91, -0.30),
                (1, 0.13),
                (0.63, 0.52),
                (0.09, 0.69),
                (-0.61, 0.54),
            ],
            tension=0.49,
        )
        rim *= np.array([rx, ry])
        q = rim @ np.array([[cos(ang), sin(ang)], [-sin(ang), cos(ang)]]) + [cx, cy]
        p.fill(q + [1.7, 2.6], blend(p.color(cx, cy), "#536f69", 0.58))
        p.fill(q, palette[0])
        for k in range(1, 6):
            t = k / 6
            w = (q - [cx, cy]) * (1 - 0.78 * t) + [cx - rx * 0.13 * t, cy - ry * 0.25 * t]
            p.fill(w, blend(palette[0], palette[1], t))
        p.line(q[8:20], blend(palette[1], "#e8dcc3", 0.60), 0.8)
        for j in range(23):
            a = (j * 9.91) % 6.28
            u = ((j * 17) % 29) / 35
            px = cx + cos(a) * rx * u * 0.8
            py = cy + sin(a) * ry * u * 0.56
            p.line(
                [(px, py), (px + 1.3, py - 0.35)],
                blend(p.color(px, py), palette[1], 0.54),
                0.60,
            )

    low = upper[np.argmax(upper[:, 1])]
    left = upper[np.argmin(upper[:, 0])]
    # Actual neighboring forms; their lower part remains uncovered.
    bedstone(*(low + [9, -1.5]), 15, 10, -0.32, ["#717c71", "#d1c7a9"])
    bedstone(*(low + [29, -2]), 5.8, 3.8, 0.2, ["#738779", "#bcb899"])
    bedstone(*(left + [0, 37]), 10, 6, -0.6, ["#748b80", "#c7cdb2"])
    bedstone(*(low + [50, -20]), 9, 6, 0.24, ["#6b8079", "#aebba5"])
    floor = p.im.copy()
    sh = p.mask(sc.P(g + sc.sun * z[:, None], 0))
    tint(p, cv2.GaussianBlur(sh, (0, 0), 4.7 * p.s), "#2a5964", 0.59)
    light = p.mask(sc.P(g + sc.sun * (z + 4)[:, None], 0))
    tint(p, cv2.GaussianBlur(light, (0, 0), 2.4 * p.s), "#4dacae", 0.28)
    # The underside becomes lighter where the shard itself narrows.
    ys, xs = np.where(m > 0)
    cx = (xs.min() + xs.max()) / 2 / p.s
    cy = (ys.min() + ys.max()) / 2 / p.s
    xx, yy = (p.x - cx), (p.y - cy)
    shore = np.clip((yy + 19) / 60, 0, 1)
    base = field("#254e76", 2 * p.mid, shore, [10, 21, 17])
    base += np.exp(-(((xx + 35) / 49) ** 2))[:, :, None] * [0, 10, 8]
    p.put(base, side)
    dist = cv2.distanceTransform((m > 127).astype("uint8"), cv2.DIST_L2, 5) / p.s
    dx = cv2.Sobel(dist, cv2.CV_32F, 1, 0, ksize=3) * p.s / 8
    dy = cv2.Sobel(dist, cv2.CV_32F, 0, 1, ksize=3) * p.s / 8
    edge = np.exp(-dist / (7 + 6.5 * shore))
    # Thickness in mm and Snell displacement of the bed image along bevel normals.
    thickness = 1.1 + 5.6 * (1 - np.exp(-dist / 18)) + 0.7 * np.tanh((xx - yy) / 47)
    ior = 1.51
    displacement = thickness * (1 - 1 / ior)
    u = ((p.x + displacement * (0.97 + dx * 1.5)) * p.s).astype("float32")
    v = ((p.y + displacement * (1.83 + dy * 1.2)) * p.s).astype("float32")
    seen = cv2.remap(floor, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    seen = cv2.GaussianBlur(seen, (0, 0), 0.52 * p.s).astype("float32")
    # The submerged centre absorbs warm wavelengths. Thin ground edges transmit
    # the bed's light and contrast, including the partially covered ochre pebble.
    tau = np.exp(-thickness[:, :, None] * np.array([0.54, 0.27, 0.135], "float32"))
    cobalt = rgb(sc.params["cobalt"])
    col = cobalt * 0.72 + seen * tau * np.array([0.80, 0.94, 0.82], "float32")
    face = np.exp(-(((xx + 31 + yy * 0.32) / 37) ** 2) - ((yy + 4) / 40) ** 2)
    col += (
        face[:, :, None] * [2, 15, 22]
        + (p.broad * 2.3 + p.mid * 1.15 + p.small * 0.6)[:, :, None]
    )
    # Broad sky reflected by the sloping bevel. Short glints float inside its soft limits.
    facing = np.clip(0.53 * dx + 0.81 * dy + 0.11, 0, 1)
    rim = np.exp(-(((dist - 4.1) / (3.2 + 1.4 * shore)) ** 2))
    col += rim[:, :, None] * (0.21 + 0.78 * facing[:, :, None]) * [56, 65, 49]
    col += edge[:, :, None] * [-1, 10, 3]
    # Turn of the old glass surface: one blue, one nearly colorless soft reflection.
    rise = yy + 0.52 * xx - 2.9 * np.sin(xx / 27)
    beam = np.exp(-(((rise + 24) / 5.1) ** 2) - ((xx + 19) / 42) ** 2)
    beam2 = np.exp(-(((rise + 14) / 2.05) ** 2) - ((xx + 26) / 26) ** 2)
    col += beam[:, :, None] * [20, 25, 26] + beam2[:, :, None] * [14, 20, 17]
    # Subtle tide-worn clouding survives near the perimeter; keep the interior transparent.
    frost = np.clip(0.34 + 0.36 * p.mid + 0.37 * p.small, 0, 1) * (0.19 + 0.81 * edge)
    col += frost[:, :, None] * [15, 17, 14]
    # Rim of the left stone shades the face beneath the contact.
    shadow_on_glass = np.zeros(m.shape, np.uint8)
    for base, top, wp, wt, h in sc.rock_forms[:2]:
        above = np.maximum(0, h - 17)
        q = sc.P(wt + above[:, None] * sc.sun, 17)
        cv2.fillPoly(shadow_on_glass, [p.coords(q)], 255, shift=4)
    shade = cv2.GaussianBlur(shadow_on_glass, (0, 0), 1.6 * p.s) / 255
    col *= 1 - shade[:, :, None] * 0.36
    p.put(col, m)
    hard = np.uint8((dist > 1.2) & (dist < 12.0)) * 255
    p.strokes(
        hard,
        118,
        lambda x, y: -0.43 + 0.005 * (x - cx),
        (1.5, 7.7),
        ["#a7cccc", "#476aa1", "#7cadd0", "#c8d9d2"],
        946,
        0.23,
        (2, 7),
    )
    p.strokes(
        m,
        92,
        lambda x, y: -0.48 + 0.002 * (y - cy),
        (3, 14),
        ["#6486aa", "#35538d", "#566f9b"],
        211,
        0.19,
        (2, 7),
    )
    r = np.random.default_rng(653)
    for k in range(900):
        x = r.uniform(xs.min(), xs.max()) / p.s
        y = r.uniform(ys.min(), ys.max()) / p.s
        iy, ix = int(y * p.s), int(x * p.s)
        if not m[iy, ix] or r.random() > 0.048 + 0.77 * math.exp(-dist[iy, ix] / 6.8):
            continue
        w = r.uniform(0.32, 0.85)
        p.line(
            [(x, y), (x + w * 1.7, y - w * 0.5)],
            blend(p.color(x, y), "#d8e3dc", r.uniform(0.17, 0.59)),
            w,
        )
    for j, nseg in [(40, 11), (54, 5), (63, 9), (134, 5), (145, 7), (155, 3)]:
        curve = upper[j : j + nseg]
        if len(curve) > 1:
            k = len(curve) // 2
            p.line(
                curve,
                blend(p.color(*curve[k]), "#d8e5d8", r.uniform(0.61, 0.84)),
                r.uniform(0.8, 1.4),
            )
    # Two incomplete arcs of conchoidal abrasion at hand-polished scale.
    for off, radius, t0, t1 in [
        ((21, -17), 10, 0.37, 1.48),
        ((-25, 34), 7.9, 1.0, 2.08),
        ((-29, 32), 6.1, 1.14, 1.81),
        ((10, 14), 5, 3.4, 4.28),
    ]:
        u = np.linspace(t0, t1, 18)
        qx = cx + off[0] + radius * np.cos(u)
        qy = cy + off[1] + radius * 0.78 * np.sin(u)
        p.line(np.stack([qx, qy], 1), blend(p.color(qx[8], qy[8]), "#b7d2d7", 0.45), 0.62)
    sc.glass_mask = full


def stone(sc, idx, form):
    p = sc.p
    base, top, wp, wt, h = form
    base_mask = p.mask(base)
    cap = p.mask(top)
    original = p.im.copy()
    p.fill(base, "#4c5a63")
    # Weathered steps in the sides and a change of hatch at each plane.
    for j in range(len(top)):
        k = (j + 1) % len(top)
        tangent = base[k] - base[j]
        ln = np.linalg.norm(tangent) + 1e-5
        facing = (tangent[0] * 0.82 - tangent[1] * 0.5) / ln
        c = blend("#505d67", "#9a8c7f", 0.34 + 0.27 * facing + 0.08 * sin(j * 0.25))
        quad = [base[j], base[k], top[k], top[j]]
        p.fill(quad, c)
        for band, co in [
            (0.0, "#475654"),
            (0.16, "#5a685f"),
            (0.31, "#80796b"),
            (0.41, "#646c72"),
            (0.68, "#a09487"),
        ]:
            fraction = 0.11 + 0.031 * sin(j * 0.11 + band)
            lo = np.array([base[j], base[k]]) * (1 - band) + np.array([top[j], top[k]]) * band
            hi = np.array([base[j], base[k]]) * (1 - band - fraction) + np.array(
                [top[j], top[k]]
            ) * (band + fraction)
            p.fill(np.vstack([lo, hi[::-1]]), blend(c, co, 0.45 + 0.18 * cos(j * 0.12 + band)))
        if j % 4:
            f = 0.3 + 0.09 * sin(j * 0.6)
            s0 = base[j] * (1 - f) + top[j] * f
            s1 = base[k] * (1 - f) + top[k] * f
            p.line([s0, s1], blend(c, "#384755", 0.30), 0.9)
        if j % 12 == 0:
            p.line([base[j], top[j]], blend(c, "#4c4854", 0.26), 0.8)
    # Sinuous mineral beds cross the cap. A few broader ochre seams break the greys.
    x, y = p.x, p.y
    phi = [-0.115, 0.70, -0.42, -0.21][idx]
    along = x * cos(phi) + y * sin(phi)
    normal = -x * sin(phi) + y * cos(phi)
    fold = (
        normal
        + 15 * np.sin(along / 114 + idx)
        + 7 * np.sin(along / 43 + idx * 0.8)
        + 9 * p.broad
        + 3 * p.mid
    )
    layers = (
        0.53 * np.sin(fold / 10 + np.sin(fold / 32))
        + 0.23 * np.sin(fold / 3.8 + along / 96)
        + 0.24 * np.sin(fold / 27 + idx)
    )
    band = np.maximum(0, np.cos(fold / 18 + [0.37, 0.82, 0.23, 1.34][idx])) ** 5
    lith = (
        np.sin(fold / 42 + idx * 2 + np.cos(along / 122) * 0.8) + p.broad * 0.76 + p.mid * 0.28
    )
    rust = np.clip(lith - 0.42, 0, 1.2)
    basecol = ["#aaa79f", "#a09991", "#828f88", "#a6a89b"][idx]
    # Cool mineral at the wet edge, dry paper and warmer ochre in the crown.
    d = cv2.distanceTransform((cap > 127).astype("uint8"), cv2.DIST_L2, 5) / p.s
    wet = np.exp(-d / (9.0 + 2.2 * np.sin(along / 74)))
    # Broad bevel and separate mineral beds are shaped before the pencil cross-hatch.
    ridge = np.exp(-(((d - 17 - 4 * np.sin(along / 37)) / 13) ** 2))
    facets = 6 * np.tanh((fold + 6 * p.mid) % 79 / 10 - 2.2) + 3 * np.tanh(
        (fold % 38) / 10 - 1.6
    )
    value = (
        layers * 12
        + facets
        + 5 * ridge
        + p.broad * 12
        + p.mid * 6
        + p.small * 2.7
        + band * 4
        - 15 * wet
    )
    colors = field(basecol, value, rust, [11, 3, -11])
    colors += np.clip(-lith, 0, 1.4)[:, :, None] * [-8, -6, 1] + wet[:, :, None] * [-7, 1, 5]
    # A quartz stringer cuts through a small number of differently colored beds.
    # Each strand follows its sibling around folds, then thins into the stone.
    veinpaths = [
        [
            (-69, 361), (-33, 359), (4, 368), (43, 376), (81, 389), (118, 381),
            (154, 387), (191, 386), (220, 395), (250, 390), (283, 392), (316, 368),
            (338, 363), (375, 369), (401, 363), (424, 363),
        ],
        [
            (722, 573), (748, 543), (759, 509), (777, 496), (787, 466), (805, 445),
            (808, 416), (822, 404), (838, 370), (868, 352), (877, 335), (900, 314),
            (932, 298), (955, 277), (987, 271), (1021, 242), (1055, 236),
        ],
        [(134, 762), (171, 769), (194, 762), (237, 762), (279, 739), (307, 736), (323, 723)],
        [],
    ]
    p.put(colors, cap)
    if veinpaths[idx]:
        world = np.asarray(veinpaths[idx])
        if idx == 2:
            world = world + POLYP_OFFSET
        ve = sc.P(smooth(world, False, 10, 0.34), h.mean())
        for j in range(0, len(ve) - 3, 2):
            seg = ve[j : j + 4]
            u = j / (len(ve) - 1)
            if not (0 < seg[0, 0] * p.s < p.width and 0 < seg[0, 1] * p.s < p.height):
                continue
            if cap[int(seg[0, 1] * p.s), int(seg[0, 0] * p.s)] < 240:
                continue
            cl = p.color(*seg[0])
            wd = 0.7 + 4.8 * (0.32 + 0.68 * sin(u * pi) ** 2) * (
                0.62 + 0.38 * sin(u * 20 + idx)
            )
            p.line(seg, blend(cl, "#776b74", 0.44), wd + 1)
            p.line(seg + [0, -0.5], blend(cl, "#eacdaa", 0.66), wd)
            if sin(j * 0.21) > 0.0:
                p.line(seg + [-0.42, -1.3], blend(cl, "#f5e8c8", 0.60), max(0.5, wd * 0.29))
            if 0.19 < u < 0.74:
                seg = seg + [0, 4.6 * sin((u - 0.19) * pi / 0.55)]
                p.line(seg, blend(cl, "#e0c6a7", 0.53), 0.8)
    r = np.random.default_rng(9201 + idx)

    def rockangle(x, y):
        return phi + 0.14 * sin((x * cos(phi) + y * sin(phi)) / 82) + 0.10 * cos(y / 41 + idx)

    p.strokes(
        cap,
        [1300, 2180, 950, 230][idx],
        rockangle,
        (4, 25),
        ["#666673", "#d1c7aa", "#b9aa92", "#776d69", "#d4cdb9", "#929488"],
        9400 + idx,
        0.18,
        (4, 16),
    )
    p.strokes(
        cap,
        [360, 530, 290, 80][idx],
        phi - 0.65,
        (3, 12),
        ["#736d74", "#d6c9b7", "#8a817c"],
        9310 + idx,
        0.32,
        (4, 12),
    )
    # Pin mineral: uneven masses of pale feldspar and dark mica, with cleft-like edges.
    yy, xx = np.where(cap[::4, ::4] > 180)
    if len(yy):
        for k in r.integers(0, len(xx), size=int(len(xx) * 0.06 + 140)):
            x0, y0 = xx[k] * 4 / p.s, yy[k] * 4 / p.s
            cl = p.color(x0, y0)
            L = r.lognormal(0.08, 0.79)
            w = L * r.uniform(0.18, 0.49)
            a = rockangle(x0, y0) + r.normal(0, 0.51)
            v = np.array([cos(a), sin(a)])
            n = np.array([-v[1], v[0]])
            org = np.array([x0, y0])
            shape = [
                org - v * L,
                org + v * L * 0.2 - n * w,
                org + v * L,
                org + v * L * 0.35 + n * w,
            ]
            target = r.choice(["#5d625e", "#645963", "#d6cbb7", "#cec1a3", "#ede2cd"])
            p.fill(shape, blend(cl, target, r.uniform(0.31, 0.67)))
    # Long fractures fork, disappear into seams, and re-emerge. Kept on the cap.
    for j in range([28, 50, 24, 8][idx]):
        if not len(xx):
            break
        k = r.integers(len(xx))
        x0, y0 = xx[k] * 4 / p.s, yy[k] * 4 / p.s
        a = phi + r.choice([-0.94, 0.07, 0.21, 1.02], p=[0.20, 0.48, 0.16, 0.16])
        points = [np.array([x0, y0])]
        nseg = r.integers(4, 16)
        for l in range(nseg):
            b = a + r.normal(0, 0.32) + 0.30 * sin(l * 0.83 + j)
            L = r.uniform(3, 16)
            points.append(points[-1] + [L * cos(b), L * sin(b)])
        line = smooth(points, False, 3, 0.19)
        cl = p.color(x0, y0)
        dark = blend(cl, "#484554", r.uniform(0.4, 0.74))
        for off in range(0, len(line) - 2, 4):
            if r.random() < 0.13:
                continue
            pts = line[off : off + 5]
            p.line(
                pts + [0, 0.95], blend(cl, "#e4d2b8", r.uniform(0.3, 0.65)), r.uniform(0.6, 1.6)
            )
            p.line(pts, dark, r.uniform(0.45, 1.1))
        if j % 3 == 0:
            k = len(points) // 2
            org = points[k]
            v = np.array([cos(a - 1.1), sin(a - 1.1)])
            p.line([org, org + v * 4, org + v * 8 + [1.5, 1]], dark, 0.7)
    # Restore the clipped side against the cap decoration.
    mask = cv2.bitwise_or(base_mask, cap)
    for j in range(len(base)):
        cv2.fillPoly(
            mask,
            [p.coords([base[j], base[(j + 1) % len(base)], top[(j + 1) % len(top)], top[j]])],
            255,
            shift=4,
        )
    np.copyto(p.im, original, where=(mask == 0)[:, :, None])
    for j in range(0, len(top) - 5, 6):
        if r.random() < 0.53:
            cl = p.color(*top[j])
            p.line(
                top[j : j + int(r.integers(3, 8))],
                blend(cl, "#e1d6bd", r.uniform(0.3, 0.78)),
                r.uniform(0.6, 1.7),
            )
    sc.land_mask = cv2.bitwise_or(sc.land_mask, mask)
    # A few attached barnacle colonies, under the seaweed and among the wet steps.
    anchors = [
        [(390, 348, 14), (170, 336, 9), (476, 366, 8)],
        [(764, 444, 19), (834, 513, 9), (810, 671, 12), (969, 371, 10)],
        [(152, 684, 17), (286, 731, 9)],
        [(170, 9, 8)],
    ][idx]
    for ind, (wx, wy, num) in enumerate(anchors):
        anchor = np.array([wx, wy])
        if idx == 2:
            anchor += POLYP_OFFSET
        elif idx == 3:
            anchor += BANK_OFFSET
        cx, cy = sc.P(anchor, h.mean())
        for i in range(num):
            x0 = cx + r.normal(0, 13)
            y0 = cy + r.normal(0, 8)
            ix, iy = int(x0 * p.s), int(y0 * p.s)
            if ix < 0 or iy < 0 or ix >= p.width or iy >= p.height or cap[iy, ix] < 200:
                continue
            size = r.uniform(2.0, 5.5) * (1.28 if i % 6 == 0 else 1)
            barnacle(p, x0, y0, size, r)


def barnacle(p, x, y, s, r):
    a = r.uniform(-0.8, 0.8)
    col = blend(p.color(x, y), "#e2d7bb", r.uniform(0.42, 0.78))
    p.ellipse(x + 0.48, y + 0.78, s * 1.03, s * 0.75, blend(col, "#494e54", 0.64), a)
    ext = oval(x, y, s, s * 0.75, a, 11)
    ext += (r.random((11, 2)) - 0.5) * s * 0.22
    center = np.array([x - s * 0.12, y - s * 0.16])
    rim = center + (ext - center) * 0.45
    p.fill(ext, col)
    for j in range(11):
        k = (j + 1) % 11
        c = blend(col, "#6e6866", 0.13 + 0.22 * (1 + sin(j * pi / 5)) * 0.5)
        if j % 2:
            p.fill([ext[j], ext[k], rim[k], rim[j]], c)
    p.fill(rim, blend(col, "#4d4752", 0.81))
    p.line([rim[1], center, rim[6]], blend(col, "#b4a797", 0.32), 0.6)


def surface(sc):
    p = sc.p
    r = np.random.default_rng(2294)
    start = p.im.copy()
    # Broken menisci follow each actual occluding edge; islands of spume accumulate in hollows.
    water = (sc.land_mask < 120) & (sc.glass_mask < 160)
    for idx, (base, top, wp, wt, h) in enumerate(sc.rock_forms):
        c = base.mean(0)
        v = base - c
        v /= np.linalg.norm(v, axis=1)[:, None] + 0.01
        for j in range(0, len(base) - 7, 5):
            q = base[j : j + int(r.integers(3, 11))]
            n = v[j : j + len(q)]
            if r.random() < 0.56:
                b = q + n * r.uniform(1.1, 3.1) + [0, 1]
                col = blend(p.color(*b[len(b) // 2]), "#ecedd6", r.uniform(0.38, 0.79))
                p.line(b, col, r.uniform(0.65, 1.55))
            if r.random() < 0.17:
                origin = q[0] + n[0] * r.uniform(2.6, 8)
                for _ in range(r.integers(3, 16)):
                    xx, yy = origin + r.normal(0, [4.5, 2.5])
                    sz = r.uniform(0.42, 1.9)
                    p.line(
                        oval(xx, yy, sz * 1.2, sz * 0.8, -0.35, 15),
                        blend(p.color(xx, yy), "#e9e8c9", r.uniform(0.36, 0.7)),
                        0.55,
                        True,
                    )
    # Reflected slivers of a winter sky. Each family spans a short patch of still water.
    for wx, wy, span, n in [
        (287, 163, 108, 15),
        (594, 163, 95, 15),
        (77, 514, 88, 14),
        (570, 578, 101, 22),
        (443, 720, 94, 13),
        (885, 234, 73, 12),
    ]:
        cx, cy = sc.P([wx, wy], 17)
        for j in range(n):
            x0 = cx + r.normal(0, span * 0.39)
            y0 = cy + r.normal(0, span * 0.15)
            l = r.uniform(9, span * 0.72)
            u = np.linspace(0, 1, 13)
            wave = np.sin(u * pi * 2 + r.uniform(0, pi)) * r.uniform(0.6, 2.3)
            pts = np.stack([x0 + l * u, y0 - u * l * 0.10 + wave], 1)
            p.line(
                pts,
                blend(p.color(x0, y0), "#e4e7ce", r.uniform(0.2, 0.58)),
                r.uniform(0.42, 1.28),
            )
    # Exposed rocks, fronds and polyp crowns interrupt water-surface strokes.
    water &= sc.life_mask == 0
    np.copyto(p.im, start, where=(~water)[:, :, None])
