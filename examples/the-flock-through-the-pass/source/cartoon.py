"""Flat-color cartoon, kept in object groups until it is sampled by the loom."""

import math, random
from math import sin, cos, pi
from geometry import Surface, Pen, Camera, spline
from landscape import sky, ground, cypress, ground_plants
from flock import shepherd, sheep


def shadow(p, cam, x, y, w, h, light, col, seed, tree=False):
    dx, dy = light
    if tree:
        # Project the cypress tiers to the receiver. Slight breaks in the last picks
        # register separated tips; all shadows stay under their blockers.
        levels = [
            (0, 0.09),
            (0.08, 0.23),
            (0.18, 0.44),
            (0.31, 0.47),
            (0.48, 0.4),
            (0.7, 0.24),
            (0.86, 0.13),
            (0.99, 0.006),
        ]
    else:
        levels = [(0, 0.33), (0.24, 0.39), (0.44, 0.46), (0.67, 0.50), (0.82, 0.42), (0.98, 0.21)]
    left = []
    right = []
    for t, s in levels:
        length = h * t
        left.append(cam(x + dx * length - s * w, y + dy * length))
        right.append(cam(x + dx * length + s * w, y + dy * length + 0.06))
    p.poly(left + right[::-1], col)


def landscape(cfg, scale=2, surface=None, pen_class=Pen):
    if surface is None:
        surface = Surface(scale)
    p = pen_class(surface)
    pal = cfg["palette"]
    r = random.Random(cfg["seed"])
    # Reserve the outer 2% of the cloth for the woven border.
    t = pen_class(surface, lambda x, y: (20 + 0.96 * x, 19 + y * (502 / 540)))
    cam = Camera(*cfg["camera"])
    surface.section("Sky and distant ridges")
    sky(t, pal, r)
    surface.section("Hills and terrace")
    fr, lo = ground(t, cam, pal, r)
    surface.section("Projected ground shadows")
    objects = []
    for i, (x, y, h, w) in enumerate(cfg["cypresses"]):
        X, Y = cam(x, y)
        height = Y - cam(x, y, h)[1]
        width = cam(x + w / 2, y)[0] - cam(x - w / 2, y)[0]
        shadow(t, cam, x, y, w, h, cfg["light_to_ground"], "#787868", 31 + i, True)
        objects.append((cam.depth(x, y), cypress, (t, X, Y, height, width, i, pal)))
    for i, (x, y, a, sz) in enumerate(cfg["flock"]):
        X, Y = cam(x, y)
        size = abs(cam(x, y, 1.25 * sz)[1] - Y) / cos(cam.e)
        shadow(t, cam, x, y, 1.03 * sz, 0.81 * sz, cfg["light_to_ground"], "#95856b", 730 + i)
        objects.append((cam.depth(x, y), sheep, (t, X, Y, size, math.radians(a) - cam.a, i, pal)))
    x, y = cfg["shepherd"]
    X, Y = cam(x, y)
    h = Y - cam(x, y, 1.82)[1]
    shadow(t, cam, x, y, 0.44, 1.82, cfg["light_to_ground"], "#827866", 61)
    objects.append((cam.depth(x, y), shepherd, (t, X, Y, h, pal)))
    surface.section("Flowering plants and grass")
    ground_plants(t, cam, fr, r)
    for _, func, args in sorted(objects, key=lambda z: z[0]):
        group = func.__name__.capitalize()
        if func in (cypress, sheep):
            group += " " + str(args[-2] + 1)
        surface.section(group)
        func(*args)
    surface.section("Woven border")
    border(p, pal)
    return surface.image


def border(p, pal):
    """Paired guard stripes, a running leaf and lozenge band, four corner stars."""
    routes = [
        (1000, lambda u, v: (u, v)),
        (540, lambda u, v: (1000 - v, u)),
        (1000, lambda u, v: (1000 - u, 540 - v)),
        (540, lambda u, v: (v, 540 - u)),
    ]
    for length, transform in routes:
        e = type(p)(p.surface, transform)
        for a, b, c in [
            (0, 20, pal["border"]),
            (0, 1.5, "#a17559"),
            (1.5, 3, "#82483e"),
            (3, 4, "#d0a275"),
            (4, 5.5, "#4b5556"),
            (15.5, 16.9, "#b68260"),
            (17, 18.5, "#3c4d4c"),
            (18.5, 19.4, "#d0b282"),
            (19.5, 20.1, "#6f6259"),
        ]:
            e.poly([(0, a), (length, a), (length, b), (0, b)], c)
        n = round((length - 42) / 34)
        unit = (length - 40) / n
        for j in range(n):
            x = 20 + (j + 0.5) * unit
            y = 10.4
            e.poly(
                [
                    (x - unit * 0.5, y),
                    (x - unit * 0.25, y - 2.5),
                    (x - 4, y - 0.8),
                    (x, y + 1.6),
                    (x + unit * 0.25, y + 2.5),
                    (x + unit * 0.5, y),
                    (x + unit * 0.25, y + 4.4),
                    (x, y + 3.3),
                    (x - unit * 0.24, y - 0.8),
                ],
                "#a2825f",
            )
            e.diamond(x, y, 6.4, 4.6, "#c7986a" if j % 2 else "#bc7f5c")
            e.diamond(x, y, 3.4, 2.35, "#754f48")
            e.diamond(x, y, 1.45, 1.3, "#e1bc8c")
            e.poly([(x + 6, y + 0.6), (x + 9, y - 2.9), (x + 14, y - 3.5), (x + 11, y - 0.6)], "#89957c")
            e.poly([(x - 6, y - 1), (x - 10, y + 2.8), (x - 14, y + 3.6), (x - 10, y + 0.1)], "#929779")
        for i in range(4, length, 6):
            e.poly([(i, 2), (i + 2, 1.1), (i + 3, 1.25), (i + 1.3, 2.5)], "#cf9b73")
    for x, y in [(10, 10), (990, 10), (990, 530), (10, 530)]:
        p.diamond(x, y, 8.9, 8.1, "#624e49")
        values = [(3.0, 0), (4.6, -4.6), (0, -3.4), (-4.6, -4.6), (-3.1, 0), (-4.6, 4.6), (0, 3.4), (4.6, 4.6)]
        p.poly([(x + a, y + b) for a, b in values], "#c79c71")
        p.diamond(x, y, 2.2, 2.2, "#ead3a1")
