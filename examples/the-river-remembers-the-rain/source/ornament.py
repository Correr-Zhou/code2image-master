"""Pigment fields and curved mark families for the large fish."""

from math import pi, sin, hypot
from geometry import cheek, curve, dorsal, flank, lobe, mix, sample
from marks import dotrow, local_line, mark, region


def body(g, settings):
    density = settings["mark_spacing"]

    # Mildly swelling pigmentation between belly, shoulder and tail.
    def skin(u, v):
        return flank(u, v + sin(pi * v) * (0.042 * sin(7 * u + 0.2) - 0.021 * sin(12 * u)))

    region(g, skin, 0, 1, 0, 1, "night", "ink", 2.7, 100)
    bands = [
        (0.025, 0.06, "blue"),
        (0.135, 0.169, "jade"),
        (0.17, 0.55, "teal"),
        (0.49, 0.558, "blue"),
        (0.56, 0.653, "jade"),
        (0.665, 0.81, "yellow"),
        (0.79, 0.816, "flame"),
        (0.83, 0.967, "blue"),
    ]
    for va, vb, c in bands:
        region(g, skin, 0, 0.997, va, vb, c, n=90)
    if not g.detail:
        return
    for v, c, w in [
        (0.02, "teal", 0.85),
        (0.145, "ink", 1.1),
        (0.168, "cream", 1),
        (0.535, "jade", 0.95),
        (0.555, "ink", 1.5),
        (0.656, "ink", 1),
        (0.665, "cream", 1.1),
        (0.823, "ink", 1.4),
        (0.856, "jade", 0.92),
        (0.972, "jade", 0.9),
    ]:
        g.line(sample(lambda u: skin(u, v), 0.19, 0.982, 110), c, w)
    # Short, oblique, paired strokes lying along the dorsal ridge.
    n = round(64 / density)
    for i in range(n):
        u = 0.20 + 0.777 * (i + 0.5) / n
        mark(
            g,
            skin,
            u,
            0.092,
            0.0075,
            -0.052,
            0.0062,
            "celadon" if i % 4 else "yellow",
            0.0008,
        )
        if i % 3 != 0:
            mark(g, skin, u + 0.003, 0.092, 0.004, -0.026, 0.004, "jade", 0.0005)
    # Each scallop has its own trailing rim and a small deposit at its crown.
    # Four offset rows narrow and turn with the shared flank, like overlapping armor.
    n = round(20 / density)
    du = 0.76 / n
    for row in range(4):
        mid = 0.209 + row * 0.084
        for i in range(n + 1):
            u = 0.217 + (i + 0.5 * (row % 2)) * du
            if u > 0.97:
                continue
            wob = 0.0023 * sin(2.5 * i + row * 7.8)
            u += wob
            w = du * 0.83
            h = 0.048
            # A half-open scallop points towards the caudal. Two ink weights mark its rim.
            nodes = [
                (u - w * 0.43, mid - h),
                (u + w * 0.51, mid - h * 0.94),
                (u + w * 0.65, mid + h * 0.67),
                (u - w * 0.34, mid + h),
            ]
            local_line(g, skin, nodes, "night", 1.9 if u < 0.80 else 1.2)
            inner = [(a - 0.0015, b + 0.003) for a, b in nodes]
            local_line(
                g,
                skin,
                inner,
                "celadon" if (i + row * 2) % 5 else "cream",
                1.05 if u < 0.82 else 0.7,
            )
            local_line(
                g,
                skin,
                [
                    (u - w * 0.27, mid - h * 0.60),
                    (u + w * 0.25, mid - h * 0.56),
                    (u + w * 0.28, mid + h * 0.31),
                    (u - w * 0.24, mid + h * 0.54),
                ],
                "jade",
                0.87,
            )
            # Fine curved teeth nest into the sweep of each plate. They remain
            # short near the trailing third, where the body narrows rapidly.
            for j in range(3 if u < 0.77 else 2):
                top = mid - h * (0.66 - 0.27 * j)
                local_line(
                    g,
                    skin,
                    [
                        (u - w * 0.37, top),
                        (u - w * 0.22, top - 0.003),
                        (u - w * 0.14, top + 0.003),
                        (u - w * (0.095 - 0.077 * j), top + 0.008),
                    ],
                    "jade",
                    0.94 if u < 0.80 else 0.66,
                )
            if i % 3 == row % 3 and u < 0.76:
                g.circle(skin(u - w * 0.31, mid + 0.028), 0.72, "cream")
            mark(
                g,
                skin,
                u - w * 0.012,
                mid - 0.0006,
                w * 0.39,
                0.008,
                0.009,
                "cream" if (i + row) % 4 == 0 else "celadon",
                0.0002,
            )
            if u < 0.74 and (i + row) % 3 != 0:
                g.circle(skin(u - w * 0.15, mid + 0.020), 0.8, "night")
    # Narrow, pale lateral wave with an unbroken dark spine and kernels on either side.
    g.line(sample(lambda u: skin(u, 0.60 + 0.009 * sin(u * 23)), 0.22, 0.985), "teal", 1.65)
    n = round(58 / density)
    for i in range(n):
        u = 0.218 + 0.759 * (i + 0.5) / n
        mark(g, skin, u, 0.584, 0.006, -0.041, 0.0053, "cream", 0.0007)
        mark(g, skin, u + 0.0015, 0.624, 0.005, 0.028, 0.006, "teal", 0.00055)
    # Bolder ochre band: black seed-shaped lozenges contain one clay-colored seed.
    n = round(23 / density)
    span = 0.76 / n
    for i in range(n):
        u = 0.21 + (i + 0.5) * span
        h = 0.050 * (0.92 + 0.08 * sin(i * 2))
        mark(g, skin, u, 0.726, span * 0.86, -0.016, h, "night", 0.0009, lean=0.008)
        mark(
            g,
            skin,
            u + 0.001,
            0.726,
            span * 0.52,
            -0.013,
            h * 0.56,
            "flame" if i % 3 else "jade",
            0.0005,
            lean=0.006,
        )
        if u < 0.86:
            g.circle(skin(u - 0.0006, 0.727), 1.08, "cream")
        g.circle(skin(u - span * 0.42, 0.774), 0.86 if u < 0.76 else 0.49, "wine")
    # V-shaped strokes along the underside turn over the belly, tightening at the peduncle.
    n = round(50 / density)
    for i in range(n):
        u = 0.20 + 0.78 * (i + 0.5) / n
        local_line(
            g,
            skin,
            [
                (u - 0.004, 0.866),
                (u - 0.001, 0.89),
                (u + 0.003, 0.898),
                (u + 0.005, 0.902),
                (u + 0.001, 0.916),
                (u - 0.001, 0.939),
                (u - 0.004, 0.947),
            ],
            "jade" if i % 4 else "cream",
            1.36 if u < 0.8 else 0.85,
        )
        if i % 2 == 0:
            g.circle(skin(u + 0.004, 0.949), 0.86, "yellow")
    # Pin-pricked line along the painted belly rim.
    dotrow(g, skin, 0.239, 0.91, 0.984, 90, "celadon", 0.68)


def tail_joint(g):
    g.push("caudal-junction")
    # An oblique crescent cups both membranes; its concave front edge follows
    # the last body cross-section. Seam rays branch into the fins.
    border = [
        (885, 229),
        (891, 219),
        (897, 205),
        (906, 195),
        (909, 204),
        (917, 209),
        (925, 209),
        (932, 209),
        (939, 207),
        (946, 204),
        (939, 216),
        (931, 227),
        (918, 236),
        (909, 237),
        (897, 232),
        (885, 229),
    ]
    g.path(sample(lambda t: curve(border, t), n=72), "teal", "ink", 1.6)
    for j in range(6):
        v = (j + 0.5) / 6
        start = mix((891, 225), (914, 235), v)
        neck = mix((898, 216), (923, 228), v)
        end = mix((905, 204), (934, 216), v)
        u, vv = neck
        g.line(
            sample(lambda t: curve([start, (u - 2, vv + 1), (u + 1, vv), end], t), n=18),
            "celadon" if j % 2 else "yellow",
            1.1,
        )
    g.pop()


def fin_surface(g, k, c):
    f = lambda u, v: lobe(k, u, v)
    g.push(k)
    region(g, f, 0, 1, 0, 1, c, "ink", 2.5, 75)
    if g.detail:
        if k == "lower-tail":
            base, shade, light, mid = "yellow", "wine", "cream", "flame"
        elif k == "anal":
            base, shade, light, mid = "teal", "night", "cream", "jade"
        else:
            base, shade, light, mid = "red", "wine", "cream", "flame"
        # Each membrane has a dark leading border and an array of fin rays.
        region(g, f, 0, 0.997, 0, 0.11, shade, n=62)
        region(g, f, 0, 0.998, 0.84, 1, shade, n=62)
        for j in range(1, 8):
            v = j / 8

            def rib(t):
                return f(t, v + 0.052 * sin(pi * t) * sin(v * pi * 2 + 0.5))

            g.line(
                sample(rib, 0.018, 0.983, 45),
                shade,
                1.9 if k not in ("anal", "pelvic") else 1.1,
            )

            def bright(t):
                return f(t, v + 0.013 + 0.052 * sin(pi * t) * sin(v * pi * 2 + 0.5))

            g.line(sample(bright, 0.05, 0.965, 45), light, 1.02)
            for i in range(11 if "tail" in k else 8):
                u = 0.12 + i * (0.73 / (11 if "tail" in k else 8)) + 0.02 * sin(j)
                vv = v - 0.049
                mark(g, f, u, vv, 0.024, -0.039, 0.015, mid, 0.0008)
        for u in [0.12 + i * 0.026 for i in range(26)]:
            g.circle(f(u, 0.055), 0.76, "yellow" if c != "yellow" else "cream")
    g.pop()


def sail(g):
    f = dorsal
    g.push("dorsal-sail")
    region(g, f, 0, 1, 0, 1, "red", "ink", 2.75, 200)
    if g.detail:
        for ua, ub, c in [
            (0.10, 0.206, "flame"),
            (0.271, 0.364, "wine"),
            (0.402, 0.468, "flame"),
            (0.527, 0.617, "wine"),
            (0.672, 0.718, "flame"),
            (0.792, 0.846, "wine"),
        ]:
            region(g, f, ua, ub, 0.012, 0.995, c, n=28)
        # Basal arc and long ribs emerge from connected roots below the back.
        for j in range(1, 35):
            u = j / 35

            def rib(v):
                return f(u - 0.054 * sin(pi * v) * sin(pi * u), v)

            c = "cream" if j % 4 in (0, 1) else "wine"
            g.line(sample(rib, 0, 0.962, 32), c, 1.3 if j % 4 == 0 else 0.85)
            for i in range(5):
                v = 0.16 + 0.139 * i
                if j % 3 == 0:
                    g.circle(rib(v), 1.2 if i < 3 else 0.8, "yellow")
        g.line(sample(lambda u: f(u, 0.94), 0.015, 0.99, 145), "wine", 1.35)
        g.line(sample(lambda u: f(u, 0.072), 0, 1, 90), "yellow", 1.2)
    g.pop()


def head(g):
    g.push("operculum-and-eye")

    def face(u, v):
        return flank(u * cheek(v), v)

    region(g, face, 0, 1, 0, 1, "yellow", "ink", 2.85, 42)
    if g.detail:
        region(g, face, 0.0, 0.995, 0.75, 1, "#e9a343", n=42)

        # Broad ring of gill cover, with tapered quill-like marks across the rings.
        def ring(u, v):
            return flank(cheek(v) - 0.118 * (1 - u) * (0.36 + 0.64 * sin(pi * v) ** 0.72), v)

        region(g, ring, 0, 0.992, 0, 1, "#e8a346", n=45)
        region(g, ring, 0.39, 0.55, 0.008, 0.997, "red", n=50)
        region(g, ring, 0.65, 0.80, 0.006, 0.996, "cream", n=45)
        for u, c, w in [
            (0, "wine", 1.4),
            (0.38, "ink", 1.6),
            (0.54, "wine", 1.4),
            (0.654, "wine", 1.1),
            (0.8, "wine", 1.2),
            (0.98, "ink", 2.1),
        ]:
            g.line(sample(lambda v: ring(u, v), 0.012, 0.988, 82), c, w)
        for i in range(31):
            v = 0.046 + i * 0.030
            local_line(
                g,
                ring,
                [
                    (0.06, v + 0.011),
                    (0.15, v + 0.012),
                    (0.24, v + 0.008),
                    (0.32, v - 0.006),
                ],
                "wine",
                1.0,
            )
            g.circle(ring(0.725, v), 0.90, "ink")
            local_line(
                g,
                ring,
                [
                    (0.825, v + 0.009),
                    (0.861, v + 0.012),
                    (0.9, v + 0.004),
                    (0.963, v - 0.008),
                ],
                "red",
                1.18,
            )
        for i in range(24):
            v = 0.04 + 0.92 * (i + 0.5) / 24
            mark(g, ring, 0.462, v, 0.08, -0.008, 0.005, "yellow", 0.004)
        # Marks hugging the orbit leave an unbroken zone of flat pigment around the pupil.
        for row in range(5):
            for j in range(18):
                u = 0.18 + j * 0.038 + 0.012 * (row % 2)
                v = 0.11 + row * 0.16 + 0.026 * sin(j * 0.8 + row)
                p = face(u, v)
                if hypot(p[0] - 264, (p[1] - 331) * 1.06) < 23 or u > 0.79 - 0.21 * sin(v * pi):
                    continue
                mark(
                    g,
                    face,
                    u,
                    v,
                    0.031,
                    0.012,
                    0.013,
                    "#ac653e" if row in (0, 4) else "#c8813e",
                    0.0008,
                )

    def sweep(pts, c, w):
        g.line(sample(lambda t: curve(pts, t), n=40), c, w)

    # Almond orbit and rounded iris; the dark pupil leans into the oncoming water.
    pts = [
        (242, 334),
        (247, 322),
        (253, 312),
        (265, 312),
        (276, 311),
        (282, 321),
        (286, 331),
        (280, 340),
        (273, 348),
        (263, 349),
        (250, 348),
        (247, 339),
        (242, 334),
    ]
    g.path(sample(lambda t: curve(pts, t), n=60), "cream", "ink", 1.9)
    for p, r, c in [
        ((264, 330), 14, "ink"),
        ((263.8, 329.8), 11.5, "yellow"),
        ((263.2, 329.7), 8.4, "#ce803b"),
        ((260.7, 330.5), 6.4, "ink"),
        ((258.8, 327.9), 1.9, "cream"),
    ]:
        g.circle(p, r, c)
    sweep([(246, 319), (255, 303), (277, 301), (286, 318)], "wine", 1.65)
    sweep([(250, 351), (264, 359), (283, 350), (289, 337)], "wine", 1.1)
    g.circle((233, 332), 2.3, "ink")
    g.circle((232.6, 331.1), 0.67, "cream")
    # Thin lower lip and sensory barbels cross the pulse in opposite curvatures.
    sweep([(214, 344), (225, 342), (236, 350), (247, 342)], "wine", 3.4)
    sweep([(214, 344), (226, 342), (235, 348), (246, 342)], "ink", 1.35)
    if g.detail:
        sweep(
            [
                (217, 350),
                (209, 358),
                (195, 355),
                (188, 348),
                (182, 343),
                (176, 344),
                (173, 349),
            ],
            "ink",
            1.8,
        )
        sweep(
            [
                (229, 355),
                (223, 365),
                (208, 378),
                (196, 370),
                (191, 367),
                (193, 363),
                (197, 363),
            ],
            "wine",
            1.35,
        )
    g.pop()
