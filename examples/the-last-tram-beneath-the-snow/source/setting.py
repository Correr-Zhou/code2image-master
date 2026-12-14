"""Distant dawn, plowing scars, grouped snow crests and structures in depth."""

from pixels import *


def atmosphere(c):
    horizon = H / 2 + c.f * c.forward[1] / c.up[1]
    sky = Image.new("L", (W, H), idx["night"])
    dr = ImageDraw.Draw(sky)

    def fill(pts, color):
        dr.polygon([(round(x), round(y)) for x, y in pts], fill=idx[color])

    def path(pts, color):
        dr.line([(round(x), round(y)) for x, y in pts], fill=idx[color])

    def layer(dy, wave, color):
        a = [(x, horizon + dy + wave(x)) for x in range(-2, W + 3, 2)]
        fill(a + [(W, H), (-2, H)], color)

    layer(-37, lambda x: 3 * math.sin(0.017 * x) + 2 * math.sin(0.05 * x), "blue")
    layer(
        -22, lambda x: 3 * math.sin(0.023 * x + 1) + 1.2 * math.cos(0.082 * x), "plum"
    )
    layer(
        -12,
        lambda x: 1.8 * math.sin(0.026 * x + 0.3) + 0.8 * math.sin(x * 0.1),
        "smoke",
    )
    layer(-6, lambda x: 1.4 * math.cos(0.019 * x), "rose")
    layer(-1, lambda x: 1.8 * math.sin(x * 0.034 + 0.4), "dawn")
    # Coherent horizontal cloud banks with incomplete undersides. The open interval over left sky stays quiet.
    for x, y, l in [
        (8, -30, 42),
        (66, -20, 34),
        (205, -27, 50),
        (239, -14, 78),
        (309, -8, 44),
    ]:
        shape = [
            (x - l * 0.57, y),
            (x - l * 0.34, y - 1),
            (x - l * 0.24, y - 2),
            (x + l * 0.18, y - 2),
            (x + l * 0.26, y - 1),
            (x + l * 0.46, y - 1),
            (x + l * 0.55, y),
            (x - l * 0.2, y + 1),
        ]
        fill([(a, b + horizon) for a, b in shape], "blue" if y < -22 else "plum")
    for x0, y0, n in [(178, -7, 28), (118, -12, 10), (17, -10, 24), (265, -5, 45)]:
        path([(x0, horizon + y0), (x0 + n, horizon + y0 - 1)], "rose")
    # A waning crescent and just three fading stars above the last cloud bank.
    cx, cy = 64, round(horizon) - 32
    fill(
        [
            (cx - 2, cy - 3),
            (cx - 2, cy),
            (cx, cy + 2),
            (cx + 3, cy + 2),
            (cx + 4, cy + 1),
            (cx + 3, cy + 3),
            (cx, cy + 4),
            (cx - 3, cy + 2),
            (cx - 4, cy),
        ],
        "ice",
    )
    for a, b in [(25, 12), (102, 9), (290, 8)]:
        dr.point((a, b), fill=idx["haze"])
    peaks = [
        (-3, 2),
        (13, 0),
        (26, -3),
        (34, -3),
        (52, -7),
        (59, -9),
        (67, -6),
        (77, -5),
        (89, -2),
        (110, 1),
        (125, -2),
        (148, -7),
        (159, -4),
        (168, -5),
        (188, 0),
        (210, -3),
        (225, -1),
        (243, -4),
        (260, -3),
        (278, -6),
        (292, -7),
        (308, -3),
        (325, -4),
    ]
    fill([(x, horizon + y) for x, y in peaks] + [(325, 120), (-3, 120)], "hill")
    for x, y in [(56, -8), (147, -7), (290, -7)]:
        fill(
            [
                (x - 7, horizon + y + 4),
                (x + 1, horizon + y),
                (x + 5, horizon + y + 2),
                (x + 1, horizon + y + 1),
                (x - 1, horizon + y + 2),
                (x, horizon + y + 3),
                (x - 3, horizon + y + 2),
            ],
            "smoke",
        )
    layer(2, lambda x: 2.5 * math.sin(x * 0.047) + 1.5 * math.cos(x * 0.079), "far")
    rng = random.Random(41)
    for x in range(-2, W + 3, 2):
        y = horizon + 7 + 2 * math.sin(x * 0.06)
        h = rng.uniform(1, 3) + 2.8 * (1 + math.cos(x * 0.062)) * 0.5
        fill(
            [
                (x - 1, y),
                (x - 1, y - h * 0.38),
                (x, y - h * 0.63),
                (x, y - h),
                (x + 1, y - h * 0.46),
                (x + 2, y),
            ],
            "woods",
        )
    layer(7, lambda x: 1.3 * math.sin(x * 0.06), "woods")
    c.inner[:] = np.asarray(sky)


def snowbanks(c):
    rng = random.Random(PARAM["seed"])
    # Every ridge grows from two unequal toes and a locally cresting lip. Some drift into adjacent heaps.
    for z0, spacing in [
        (-29, 7),
        (-17.3, 7.4),
        (-9.2, 6.4),
        (-4.35, 8.7),
        (3.45, 8.9),
        (9.5, 7.3),
        (15.4, 8.5),
    ]:
        for j in range(-5, 13):
            x = j * spacing + rng.uniform(-2, 2)
            z = z0 + rng.uniform(-0.5, 0.5)
            l = rng.uniform(3.2, 6.7)
            w = rng.uniform(0.48, 1.00)
            h = rng.uniform(0.27, 0.82)
            # The cleared turnout peels off toward the active line. Preserve the crossing.
            f = min(1, max(0, (x + 18) / 44))
            branch = 6 - 6 * f * f * (3 - 2 * f)
            if z > 0 and abs(z - branch) < 1.95:
                continue
            tops = []
            lower = []
            back = []
            for a, fr, dx in [
                (-1, 0.03, 0.01),
                (-0.79, 0.31, 0.22),
                (-0.61, 0.68, 0.1),
                (-0.32, 0.85, 0.14),
                (-0.12, 1, 0.24),
                (0.06, 0.84, 0.19),
                (0.22, 0.79, 0.26),
                (0.5, 0.5, 0.03),
                (0.65, 0.50, 0.1),
                (0.91, 0.12, 0),
                (1, 0.01, 0),
            ]:
                v = h * fr * (1 + rng.uniform(-0.17, 0.14))
                xx = x + l * a
                tops.append((xx, v, z + w * dx))
                lower.append((xx, 0.005, z + w * (0.32 + 0.87 * fr)))
                back.append((xx, 0.035, z - w * (0.18 + 0.95 * fr)))
            for n in range(len(tops) - 1):
                a, b = tops[n : n + 2]
                c.poly(
                    [a, b, lower[n + 1], lower[n]],
                    "haze" if n in [0, 3, 6, 9] else "bank",
                )
                c.poly(
                    [a, b, back[n + 1], back[n]],
                    "ice" if n in [1, 2, 3, 4, 6, 7] else "snow",
                    0.00001,
                )
            if z > -9 and h > 0.46:
                for n in [2, 3, 6]:
                    a, b = tops[n : n + 2]
                    c.line(
                        [mul(a, b, 0.25), mul(a, b, 0.94)],
                        "frost" if n == 3 else "ice",
                        1,
                        0.00018,
                    )
                a, b = lower[2], lower[4]
                c.line([mul(a, b, 0.18), mul(a, b, 0.69)], "steel", 1, 0.00002)


def scribes(c):
    # Wind polish runs along the yard. Cluster size varies with perspective in world units.
    rng = random.Random(PARAM["seed"] + 14)
    for _ in range(405):
        x = rng.uniform(-19, 58)
        z = rng.choice([-15, -6.6, -2.6, 2.5, 4.15, 8.5, 11.1, 15]) + rng.uniform(
            -0.48, 0.48
        )
        f = np.clip((x + 18) / 44, 0, 1)
        mid = 6 - 6 * f * f * (3 - 2 * f)
        if abs(z - mid) < 1.4:
            continue
        length = rng.uniform(0.19, 1.55)
        co = rng.choice(["haze", "ice", "snow", "snow"])
        c.line(
            [
                (x, 0.035, z),
                (x + length * 0.47, 0.035, z - 0.035),
                (x + length, 0.035, z + 0.01),
            ],
            co,
        )


def depot(c):
    for x, z, l, h in [
        (-19, -18, 10, 3),
        (35, -12, 11, 4.8),
        (51, -14, 7, 3.7),
        (72, -20, 16, 3.7),
    ]:
        c.box(x, x + l, 0, h, z - 5, z, ("ice", "woods", "far"))
        ridge = z - 2.45
        roof = [
            (x - 0.46, h, z + 0.4),
            (x + l + 0.5, h, z + 0.4),
            (x + l + 0.5, h + 1.5, ridge),
            (x - 0.46, h + 1.5, ridge),
        ]
        c.poly(roof, "ice")
        c.poly(
            [(x - 0.4, h, z + 0.41), (x - 0.4, h + 1.5, ridge), (x - 0.4, h, z - 5.4)],
            "haze",
        )
        c.line(
            [(x - 0.4, h, z + 0.42), (x + l + 0.46, h, z + 0.42)], "steel", 1, 0.0002
        )
        for q in [x + 0.77, x + l - 3.7]:
            c.box(q, q + 2.4, 0, h - 0.8, z + 0.02, z + 0.10, ("bank", "wood", "steel"))
            c.line(
                [(q + 0.25, h - 0.95, z + 0.13), (q + 2.16, h - 0.95, z + 0.13)], "haze"
            )
            c.line([(q + 1.15, 0, z + 0.12), (q + 1.15, h - 0.9, z + 0.12)], "dark")
        for frac in [0.27, 0.66]:
            a = x + l * frac
            c.box(
                a,
                a + 0.61,
                h + 0.58,
                h + 2.42,
                ridge - 0.60,
                ridge,
                ("haze", "steel", "wood"),
            )
            c.box(
                a - 0.12,
                a + 0.75,
                h + 2.38,
                h + 2.63,
                ridge - 0.72,
                ridge + 0.12,
                ("snow", "wood", "steel"),
            )
        if x == 35:
            c.box(
                x + l - 0.12,
                x + l + 3.45,
                0,
                2.3,
                z - 2.9,
                z + 0.66,
                ("snow", "steel", "woods"),
            )
            c.line([(x + l - 0.15, 2.4, z + 0.8), (x + l + 3.46, 2.4, z + 0.8)], "ice")
    # Thin yard fences in short stretches, outside the primary service opening.
    for x0, z, n in [(22, -8.8, 8), (-16, -6.8, 4)]:
        for i in range(n):
            x = x0 + i * 1.53
            c.line([(x, 0.05, z), (x, 0.93, z)], "steel")
        for h in [0.32, 0.76]:
            c.line([(x0, h, z), (x0 + (n - 1) * 1.53, h, z)], "bank")


def wires(c):
    for n, x in enumerate([-61, -35, -9, 17, 43, 69, 95]):
        z = -3.75
        h = 6.72
        c.box(
            x - 0.15, x + 0.15, 0, 0.64, z - 0.21, z + 0.21, ("snow", "bank", "steel")
        )
        c.line([(x, 0.2, z), (x, h + 0.12, z)], "wood", 2)
        c.line(
            [(x - 0.08, 0.78, z + 0.055), (x - 0.08, h - 0.26, z + 0.055)],
            "steel",
            1,
            0.00008,
        )
        c.line([(x, h - 0.5, z - 0.47), (x, h - 0.5, 0.16)], "wood")
        c.line([(x, h - 2, z), (x, h - 0.52, 0.08)], "steel")
        c.line([(x, h - 0.5, 0), (x, 5, 0)], "steel")
        c.line([(x, 5.05, -0.23), (x, 5.05, 0.25)], "wood")
        # Messenger and the near-level contact line attach to the same crossarm.
        for zz, y, sag, co in [(0, 5, 0.01, "wood"), (0, 6.24, 0.52, "steel")]:
            c.line(
                [
                    (x + s * 26, y - 4 * sag * s * (1 - s), zz)
                    for s in np.linspace(0, 1, 27)
                ],
                co,
            )
        for s in [0.36, 0.71]:
            c.line(
                [(x + s * 26, 6.24 - 2.08 * s * (1 - s), 0), (x + s * 26, 5.02, 0)],
                "steel",
            )
        # Compact box and insulator mounted to the nearer two station masts.
        if x in [-9, 17]:
            c.box(
                x - 0.19,
                x + 0.26,
                1.1,
                1.75,
                z + 0.05,
                z + 0.3,
                ("snow", "wood", "dark"),
            )
            c.line([(x, 0.80, z + 0.28), (x, 1.1, z + 0.28)], "dark")
            for y in [6.1, 6.23]:
                c.line([(x, y, z - 0.11), (x, y, z + 0.25)], "bank", 1, 0.0002)


def stands(c):
    # Counterweighted manual switch, with connecting rod and a dark disk edged by snow.
    for x, z, k in [
        (-7.3, 8.75, 0.85),
        (15, 3.0, 0.68),
        (-12, -7.5, 0.69),
        (37, -4.8, 0.55),
    ]:
        b = c.box
        base = 0.03
        b(
            x - 0.51 * k,
            x + 0.50 * k,
            0,
            0.26 * k,
            z - 0.40 * k,
            z + 0.40 * k,
            ("snow", "wood", "dark"),
        )
        c.line([(x, 0.25 * k, z), (x, 1.38 * k, z)], "dark", 2)
        c.line([(x, 0.44 * k, z), (x - 0.7 * k, 1.12 * k, z)], "wood", 2)
        c.line([(x - 0.8 * k, 1.05 * k, z), (x - 0.64 * k, 1.2 * k, z)], "steel", 2)
        p = [
            (x + 0.32 * k * math.cos(t), 1.67 * k + 0.33 * k * math.sin(t), z)
            for t in np.linspace(0, 2 * math.pi, 17)
        ]
        c.poly(p, "wood")
        c.line(p[1:7], "ice", 1, 0.00016)
        c.line(
            [
                (x - 0.15 * k, 0.12, z),
                (x - 0.19 * k, 0.12, z - 1.5 * k),
                (x - 0.50 * k, 0.12, z - 2 * k),
            ],
            "steel",
        )


def spruce_groves(c):
    # Fir groups on the windward edge of the depot. Long intervals open the view of the works deck.
    rng = random.Random(PARAM["seed"] + 6)
    for x0, z0, n in [(-2, -33, 19), (69, -29, 11)]:
        for i in range(n):
            x = x0 + i * rng.uniform(0.60, 0.88)
            z = z0 + rng.uniform(-2, 2)
            h = rng.uniform(2.9, 6.4)
            w = rng.uniform(0.13, 0.21) * h
            points = [
                (0, 1),
                (-0.25, 0.76),
                (-0.13, 0.78),
                (-0.48, 0.52),
                (-0.3, 0.55),
                (-0.77, 0.32),
                (-0.50, 0.36),
                (-1, 0.13),
                (-0.32, 0.11),
                (0, 0.05),
                (0.83, 0.16),
                (0.54, 0.36),
                (0.69, 0.32),
                (0.37, 0.54),
                (0.49, 0.51),
                (0.17, 0.78),
                (0.28, 0.76),
            ]
            c.poly(
                [(x + u * w, vv * h, z) for u, vv in points],
                "woods" if i % 4 else "far",
            )
            if i % 3 != 1:
                c.line(
                    [
                        (x - 0.43 * w, 0.53 * h, z + 0.02),
                        (x - 0.16 * w, 0.62 * h, z + 0.02),
                    ],
                    "haze",
                    1,
                    0.00010,
                )
                c.line(
                    [
                        (x - 0.7 * w, 0.32 * h, z + 0.02),
                        (x - 0.37 * w, 0.39 * h, z + 0.02),
                    ],
                    "bank",
                    1,
                    0.00010,
                )
