"""The snow front, distant fell, grazing ground and individual dry growth."""

import math, random
import numpy as np
from PIL import Image
from plate import field_noise, smooth_step, blend


def interp(x, xs, ys):
    return np.interp(x, xs, ys)


def ridge(x, ys, freq=1):
    """Profile of a fell, plus smaller rock and gully breaks."""
    xa = np.asarray(x)
    xx = np.linspace(-12, 1212, len(ys))
    yy = interp(xa, xx, ys)
    return yy + freq * (
        np.sin(xa * 0.040)
        + 0.47 * np.sin(xa * 0.114)
        + 0.4 * np.sin(xa * 0.213)
        + 0.13 * np.sin(xa * 1.05)
    )


def terrain(P, cam, p):
    w, h = P.size
    sc = P.scale
    sz = P.size
    seed = p["seed"]
    rr = random.Random(seed)
    x = np.arange(w, dtype="float32")[None, :] / sc
    y = np.arange(h, dtype="float32")[:, None] / sc
    horizon = cam.horizon

    def n(a, b, k):
        return field_noise(sz, (a, b), seed + k)

    broad = n(8, 5, 11)
    mid = n(37, 19, 14)
    fine = n(128, 66, 3)
    col = np.zeros((h, w, 3), "float32")

    def coat(rgb, a):
        a = np.clip(a, 0, 1)
        for k in range(3):
            col[:, :, k] += a * (rgb[k] - col[:, :, k])

    col[:] = [225, 222, 202]
    # Cold evening light widens below a shelved cloud bank.
    fade = np.clip((horizon + 3 - y) / 218, 0, 1)
    coat((114, 144, 153), 0.18 + 0.49 * fade + 0.11 * broad + 0.035 * mid)
    edge = ridge(x, [83, 93, 78, 70, 84, 58, 64, 56, 47, 48, 22, 34, 17, 18, -8, -17, -25], 1.5)
    cloud = smooth_step((edge - y + 17 * broad + 9 * mid + 3 * fine) / 33 + 0.69)
    coat((98, 124, 137), cloud * (0.73 + 0.12 * broad + 0.09 * mid))
    # Unequal dry strokes within the cloud, all carried across the weather.
    bank = ridge(x, [49, 68, 66, 48, 53, 49, 31, 41, 36, 22, 12, 19, 3, -3, -13, -18, -22], 1)
    coat(
        (78, 104, 119),
        (0.20 + 0.18 * smooth_step((bank - y + 10 * mid) / 22))
        * smooth_step((bank - y + 13 * broad + 5 * mid) / 15),
    )
    skirt = ridge(x, [103, 117, 116, 101, 112, 91, 104, 85, 88, 78, 85, 77, 55, 63, 58, 48], 0.7)
    coat(
        (197, 202, 193),
        smooth_step((skirt - y) / 18 + 0.1 * mid)
        * smooth_step((y - edge) / 17 + 0.21 * broad)
        * 0.61,
    )
    # Veils streak diagonally downwind from the darker source across the hills.
    oblique = x + 0.46 * y
    phase = (
        np.sin(oblique * 0.031) + 0.62 * np.sin(oblique * 0.079) + 0.37 * np.sin(oblique * 0.155)
    ) * 0.23
    veil = smooth_step((840 - oblique) / 518) * smooth_step((y - 28) / 125)
    coat(
        (208, 214, 205),
        np.clip(veil * (0.63 + phase + 0.16 * broad + 0.06 * mid) * p["snow_curtain"], 0, 0.90),
    )
    # Long-distance ridge breaks in three planes, with tapered pale snow combes.
    ridges = [
        (
            [
                -70,
                -72,
                -82,
                -64,
                -66,
                -82,
                -94,
                -92,
                -97,
                -83,
                -67,
                -58,
                -50,
                -44,
                -47,
                -45,
                -33,
                -29,
                -29,
                -38,
                -55,
                -66,
                -77,
                -76,
                -68,
            ],
            (154, 177, 181),
            (199, 208, 196),
        ),
        (
            [
                -34,
                -37,
                -43,
                -51,
                -47,
                -59,
                -62,
                -58,
                -67,
                -69,
                -61,
                -46,
                -22,
                -13,
                -4,
                -2,
                -12,
                -19,
                -15,
                -30,
                -37,
                -33,
                -46,
                -52,
                -41,
            ],
            (127, 153, 159),
            (184, 195, 185),
        ),
        (
            [
                2,
                5,
                1,
                3,
                -4,
                -8,
                -13,
                -12,
                -24,
                -15,
                -4,
                -1,
                -6,
                -2,
                -5,
                -12,
                -20,
                -18,
                -31,
                -33,
                -38,
                -25,
                -19,
                -5,
                -1,
            ],
            (124, 146, 145),
            (162, 175, 159),
        ),
    ]
    profiles = []
    for j, (heights, dark, light) in enumerate(ridges):
        top = horizon + ridge(x, heights, (j + 1) * 0.42)
        profiles.append(top[0].copy())
        inside = smooth_step((y - top) * 0.95 + fine * 0.5 + 0.5)
        tone = np.clip(
            0.3 + 0.14 * broad + 0.20 * mid + 0.07 * fine + 0.10 * np.sin(x * 0.011 + j), 0, 1
        )
        coat(dark, inside)
        coat(light, inside * tone)
        # Short, merging shoulders and the bands left under their shelved faces.
        diagonal = y - top - 0.050 * (x % 164)
        facets = smooth_step(
            (np.sin((x + 0.94 * y) * 0.025 + j * 2) + mid * 0.69 + 0.28 * fine - 0.43) * 3
        )
        coat(
            light,
            inside * facets * np.exp(-np.maximum(diagonal, 0) / (10 + 4 * j)) * (0.47 - j * 0.08),
        )
        if j < 2:
            coat((221, 223, 207), inside * veil * (0.21 + phase * 0.14) * p["snow_curtain"])
    # Unequal shafts break and partially erase the crest beneath the cloud.
    # They taper downward and slide obliquely across its furrows.
    for origin, breadth, opacity in [
        (71, 63, 0.39),
        (188, 32, 0.32),
        (236, 16, 0.21),
        (284, 76, 0.28),
        (377, 29, 0.20),
        (461, 17, 0.17),
    ]:
        stripe = np.exp(-(((x - 0.46 * (y - 78) - origin + 8 * broad + 4 * mid) / breadth) ** 2))
        fall = smooth_step((y - edge + 10) / 32) * smooth_step((horizon + 20 - y + 11 * broad) / 77)
        coat((206, 212, 205), stripe * fall * opacity * p["snow_curtain"])
    # Farthest fields merge to bare paper at the right, and become russet downfield.
    land = horizon + ridge(
        x, [30, 31, 27, 22, 28, 21, 21, 20, 24, 18, 17, 11, 9, 7, 10, 9, 8], 0.70
    )
    inside = smooth_step((y - land) * 1.02 + 0.45 * fine)
    near = smooth_step((y - land) / 278)
    coat((183, 179, 147), inside)
    for k, v in enumerate((178, 155, 115)):
        col[:, :, k] += inside * near * (v - col[:, :, k])
    coat((208, 192, 150), inside * (0.26 + mid * 0.15 + broad * 0.26 + fine * 0.064))
    coat(
        (124, 133, 110),
        inside * np.clip(-broad * 0.21 - mid * 0.09, 0.0, 0.52) * (0.24 + 0.76 * near),
    )
    coat((219, 207, 169), inside * smooth_step((44 + land - y) / 39) * (0.59 + 0.09 * mid))
    # Buff and sage runs. Their scale opens towards the viewer.
    bands = (
        0.45 * np.sin(y * 0.063 + x * 0.009)
        + 0.34 * np.sin(y * 0.12 - x * 0.013 + np.sin(x * 0.012))
        + 0.32 * mid
        + 0.17 * fine
    )
    coat((121, 133, 112), inside * smooth_step((bands - 0.18) * 1.85) * (0.12 + 0.22 * near))
    coat((225, 208, 159), inside * smooth_step((-bands - 0.18) * 1.7) * (0.21 + 0.29 * near))
    # A footworn sweep is computed on the ground, running between the two wall-ends.
    path_xy = []
    for u in np.linspace(0, 1, 160):
        path_xy.append((-3 + 12 * u, -5.5 + 10.8 * u + 1.05 * math.sin(u * 5.4), 0))
    proj = cam.project(path_xy)
    path_y = np.interp(x, proj[:, 0], proj[:, 1])
    worn = np.exp(-(((y - path_y - 6 * broad - 2 * mid) / (10 + 23 * near)) ** 2))
    coat((216, 201, 159), inside * worn * (0.34 + 0.13 * mid))
    P.load(col)
    return profiles, land[0], path_y[0]


def fell_marks(P, cam, p, profiles, land):
    r = random.Random(p["seed"] + 150)
    sc = P.scale
    h = cam.horizon

    def y_at(a, x):
        return a[max(0, min(len(a) - 1, int(x * sc)))]

    # The crags are interrupted streaks, with chinks of snow on their shoulders.
    for j, top in enumerate(profiles):
        for k in range([1150, 1250, 1600][j]):
            x = r.uniform(-5, 1205)
            floor = y_at(profiles[j + 1] if j < 2 else land, x)
            ceiling = y_at(top, x)
            if floor < ceiling + 1:
                continue
            y = r.uniform(ceiling + 0.2, floor - 0.3)
            depth = (y - ceiling) / max(1, floor - ceiling)
            L = r.uniform(1, 11) * (1.15 - 0.38 * depth)
            sl = r.gauss(0.08, 0.13)
            if j == 0:
                col = r.choice([(184, 198, 194), (191, 202, 194), (159, 179, 182)])
            elif j == 1:
                col = r.choice([(157, 176, 174), (142, 161, 161), (177, 188, 179)])
            else:
                col = r.choice([(142, 157, 146), (155, 170, 152), (129, 149, 141), (169, 177, 157)])
            P.line(
                [(x, y), (x + L * 0.45, y + sl * L * 0.42), (x + L, y + sl * L)],
                col,
                r.uniform(0.32, 1.05),
            )
    # A handful of remote stone field divisions cross and disappear into the moor.
    for index, (x0, x1, off, drop) in enumerate(
        [(0, 238, 9, 20), (124, 410, 6, 9), (545, 761, 5, 1), (766, 934, 8, 12), (854, 1199, 2, 12)]
    ):
        for x in np.arange(x0, x1, 2):
            f = (x - x0) / (x1 - x0)
            y = y_at(land, x) + off + drop * f + 1.4 * math.sin(f * 7)
            if r.random() > 0.28:
                P.line(
                    [(x, y), (x + r.uniform(1, 3), y + 0.13)],
                    r.choice([(156, 163, 141), (155, 156, 134), (170, 172, 146)]),
                    r.uniform(0.43, 0.94),
                )
    # A sparse crest of outcropping grit on the middle fell.
    for xc, num in [(362, 12), (398, 6), (733, 7), (916, 19), (965, 9)]:
        for k in range(num):
            x = xc + r.gauss(0, 10)
            y = y_at(profiles[2], x)
            width = r.uniform(0.8, 6.7)
            height = r.uniform(0.5, 2.8)
            P.poly(
                [
                    (x, y + 0.6),
                    (x + width * 0.16, y - height * 0.62),
                    (x + width * 0.58, y - height),
                    (x + width, y - 0.2),
                ],
                r.choice([(134, 151, 147), (143, 161, 154), (154, 168, 157)]),
            )


def growth(P, cam, p, land, path_y):
    r = random.Random(p["seed"] + 401)
    s = P.scale
    H = P.size[1] / s
    h = cam.horizon

    def floor(x):
        return land[max(0, min(len(land) - 1, int(x * s)))]

    colors = [
        (146, 140, 109),
        (155, 146, 112),
        (178, 158, 115),
        (192, 171, 126),
        (207, 185, 140),
        (220, 202, 158),
        (155, 158, 128),
        (169, 161, 123),
    ]
    # Grass rubbed on the side of the stick: thin scattered strands in moving
    # families of strokes, interrupted by strips of bare grazed ground.
    for k in range(round(18500 * p["grass_density"])):
        x = r.uniform(-10, 1210)
        y = r.uniform(h + 1, H + 2)
        if y < floor(x):
            continue
        dist = max(0.07, min(1, (y - h - 5) / 395))
        cross = math.sin(y * 0.10 + x * 0.014 + math.sin(x * 0.02)) + math.sin(
            y * 0.036 - x * 0.007
        )
        if r.random() < 0.52 and cross > 0.65:
            continue
        L = r.uniform(0.7, 5.2) * (dist * 2 + 0.20)
        ang = -0.21 - 0.17 * math.sin(y * 0.032 + x * 0.017) + r.gauss(0, 0.14)
        col = blend(r.choice(colors), (208, 198, 161), 0.65 * (1 - dist))
        P.line(
            [(x, y), (x + L * 0.64, y + L * ang * 0.58), (x + L, y + L * ang)],
            col,
            r.uniform(0.23, 1.0) * (0.60 + 0.6 * dist),
        )
    # Loose heather mats, with patches connected by their sheltered dips.
    patches = []
    for xc, yc, spread, n in [
        (34, H - 34, 105, 42),
        (214, H - 84, 66, 18),
        (970, H - 55, 102, 32),
        (1162, H - 15, 92, 44),
        (592, H - 28, 71, 15),
        (48, h + 141, 53, 12),
        (690, h + 147, 73, 14),
        (1035, h + 130, 60, 16),
        (431, h + 74, 24, 6),
    ]:
        for k in range(n):
            x = r.gauss(xc, spread * 0.58)
            y = r.gauss(yc, spread * 0.095) + math.sin(x * 0.031) * 8
            if 0 < x < 1200 and y < H + 8:
                patches.append((x, y, min(1.03, max(0.16, (y - h) / 365))))
    for x, y, d in sorted(patches, key=lambda t: t[1]):
        rad = r.uniform(8, 29) * d
        for k in range(r.randint(28, 74)):
            xx = x + r.gauss(0, rad * 0.46)
            frac = math.exp(-(((xx - x) / max(1, rad)) ** 2))
            yy = y + r.gauss(0, rad * 0.09) - r.uniform(0, 3) * frac * d
            H1 = r.uniform(1, 6) * frac * d
            dx = r.uniform(-4, 5) * d
            col = r.choice(
                [
                    (123, 117, 98),
                    (143, 123, 100),
                    (144, 140, 111),
                    (155, 137, 110),
                    (171, 152, 124),
                    (128, 132, 105),
                ]
            )
            P.line(
                [(xx, yy), (xx + dx * 0.55, yy - H1 * 0.65), (xx + dx, yy - H1)],
                col,
                r.uniform(0.36, 1.6) * d,
            )
            if r.random() < 0.36:
                P.line(
                    [(xx + dx, yy - H1), (xx + dx + 2.2 * d, yy - H1 - 0.5 * d)],
                    blend(col, (221, 200, 152), 0.45),
                    0.58 * d,
                )
    # Sedge tussocks. Flat fans have broken leaf edges, inner folds, seed-heads,
    # and swept tips. Size and the color contrast both diminish in depth.
    seeds = []
    for k in range(round(1850 * p["grass_density"])):
        x = r.uniform(-8, 1208)
        y = r.uniform(h + 27, H + 15)
        dist = max(0.06, min(1.15, (y - h - 10) / 345))
        if abs(y - path_y[min(len(path_y) - 1, max(0, int(x * s)))]) < 15 and r.random() < 0.78:
            continue
        if (
            math.sin(x * 0.026 + y * 0.073) + 0.6 * math.sin(x * 0.008 - y * 0.029) > 1.04
            and r.random() < 0.74
        ):
            continue
        seeds.append((x, y, dist))
    for x, y, dist in sorted(seeds, key=lambda t: t[1]):
        ht = r.uniform(2.9, 13.2) * (dist**1.3)
        wide = ht * r.uniform(0.18, 0.43)
        for k in range(r.randint(4, 9)):
            dx = r.gauss(0.24, 0.64) * ht
            hh = ht * r.uniform(0.25, 1.06)
            bx = x + r.uniform(-wide, wide)
            by = y + r.uniform(-1, 1) * dist
            tip = (bx + dx, by - hh)
            mid = (bx + dx * 0.32, by - hh * 0.67)
            col = blend(r.choice(colors), (204, 194, 155), 0.48 * max(0, 1 - dist))
            P.poly(
                [
                    (bx - 0.48 * dist, by),
                    mid,
                    tip,
                    (mid[0] + 0.64 * dist, mid[1] + 0.49 * dist),
                    (bx + 0.6 * dist, by),
                ],
                col,
            )
    # Selected dry flowering stems at the near edge, drawn from the node out.
    for cx, cy, count in [
        (20, H - 5, 13),
        (112, H - 19, 6),
        (267, H + 2, 5),
        (683, H - 6, 8),
        (951, H - 30, 5),
        (1156, H + 5, 17),
    ]:
        for k in range(count):
            x = cx + r.gauss(0, 17)
            y = cy + r.gauss(0, 7)
            L = r.uniform(14, 43)
            dx = r.uniform(-11, 17)
            col = r.choice([(119, 116, 94), (140, 127, 97), (151, 137, 99), (179, 153, 105)])
            P.brush(
                [
                    (x, y),
                    (x + dx * 0.15, y - L * 0.46),
                    (x + dx * 0.63, y - L * 0.84),
                    (x + dx, y - L),
                ],
                [1.4, 1.15, 0.76, 0.4],
                col,
            )
            for j in range(r.randint(4, 9)):
                a = r.uniform(0.44, 0.96)
                xx = x + dx * a * a
                yy = y - L * a
                dd = r.choice([-1, 1]) * r.uniform(1.6, 6) * (1.35 - a)
                P.line([(xx, yy), (xx + dd, yy - r.uniform(1.5, 4))], col, 0.55)
                P.brush(
                    [(xx + dd, yy - 2), (xx + 1.6 * dd, yy - 4), (xx + 1.8 * dd, yy - 6)],
                    [0.35, 1.9, 0.25],
                    blend(col, (115, 98, 80), 0.3),
                )


def sedge_heads(P, cam, p):
    """Small groups of rush and bent-grass panicles closest to the plate edge."""
    r = random.Random(p["seed"] + 781)
    H = P.size[1] / P.scale
    for x0, y0, spread, count in [
        (22, H - 2, 12, 17),
        (102, H + 5, 17, 9),
        (302, H - 4, 10, 7),
        (713, H + 6, 7, 6),
        (968, H - 6, 11, 10),
        (1174, H + 11, 16, 23),
    ]:
        for j in range(count):
            x = x0 + r.gauss(0, spread)
            y = y0 + r.uniform(-4, 6)
            L = r.uniform(22, 53)
            dx = r.uniform(-16, 25)
            stem = r.choice([(138, 118, 85), (166, 144, 97), (128, 128, 96), (174, 149, 104)])
            a = np.linspace(0, 1, 16)
            pts = np.column_stack((x + dx * (a**1.68), y - L * a))
            P.brush(pts, [1.25, 1, 0.76, 0.28], stem)
            for k in range(r.randint(4, 8)):
                f = r.uniform(0.58, 0.98)
                sx = x + dx * f**1.68
                sy = y - L * f
                side = r.choice([-1, 1])
                span = L * (1.08 - f) * r.uniform(0.35, 0.67)
                tx = sx + side * span
                ty = sy - r.uniform(1.7, 6)
                P.brush([(sx, sy), (tx - side * 0.5, ty + 0.7), (tx, ty)], [0.41, 0.65, 0.27], stem)
                P.brush(
                    [(tx, ty), (tx + side * 1.12, ty - 2), (tx + side * 2.6, ty - 4.7)],
                    [0.27, 1.55, 0.12],
                    blend(stem, (106, 102, 77), 0.45),
                )
            for k in range(r.randint(3, 6)):
                hh = L * r.uniform(0.22, 0.72)
                dd = r.uniform(-0.7, 0.9) * hh
                P.brush(
                    [(x + r.uniform(-1, 1), y), (x + 0.26 * dd, y - 0.63 * hh), (x + dd, y - hh)],
                    [0.80, 1.8, 0.10],
                    r.choice([(190, 167, 115), (160, 151, 109), (208, 185, 137), (157, 139, 98)]),
                )
