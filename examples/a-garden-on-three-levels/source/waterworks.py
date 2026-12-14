from geometry import *
from random import Random


def cistern(m, z, p, detail):
    m.part = "cistern"
    x, y = 4.04, 2.72
    tile = p["colors"]["glaze"]
    r = 1.24
    m.lathe(
        x,
        y,
        z,
        [
            (0, 1.14, 1.14),
            (0.075, 1.18, 1.18),
            (0.15, 1.15, 1.15),
            (0.21, 1.19, 1.19),
            (0.91, r, r),
            (0.976, 1.29, 1.29),
            (1.04, 1.305, 1.305),
            (1.055, 1.33, 1.33),
            (1.135, 1.33, 1.33),
            (1.17, 1.29, 1.29),
            (1.17, 1.151, 1.151),
            (1.125, 1.123, 1.123),
            (1.015, 1.123, 1.123),
        ],
        tile,
        96,
        False,
    )
    m.lathe(x, y, z, [(1.012, 1.125, 1.125), (1.019, 1.125, 1.125)], "55aba9", 96)
    if detail:
        for h, R, dh, col in [
            (0.085, 1.184, 0.027, "759ca1"),
            (0.216, 1.202, 0.055, "8db7b6"),
            (0.303, 1.208, 0.022, "d7d7bb"),
            (0.789, 1.246, 0.023, "d9d9b9"),
            (0.853, 1.247, 0.045, "80acac"),
            (1.035, 1.312, 0.024, "a7c4bc"),
            (1.124, 1.332, 0.018, "8abbba"),
        ]:
            m.lathe(x, y, z, [(h, R, R), (h + dh, R, R)], col, 96, False)

        # Individually curved tiles. Each cream pointed arch encloses a blue seed.
        def shell(a, h):
            rr = 1.19 + 0.05 * (h - 0.21) / 0.70 + 0.008
            return (x + rr * cos(a), y + rr * sin(a), z + h)

        for i in range(32):
            a = i * 2 * pi / 32
            unit_angle = 2 * pi / 32
            m.face(
                [
                    shell(a, 0.362),
                    shell(a + 0.30 * unit_angle, 0.52),
                    shell(a + 0.42 * unit_angle, 0.62),
                    shell(a, 0.746),
                    shell(a - 0.42 * unit_angle, 0.62),
                    shell(a - 0.30 * unit_angle, 0.52),
                ],
                "dfdcb9",
            )
            m.face(
                [
                    shell(a + 0.003, 0.466),
                    shell(a + 0.20 * unit_angle, 0.59),
                    shell(a + 0.003, 0.684),
                    shell(a - 0.20 * unit_angle, 0.59),
                ],
                "77aaa8",
            )
            t = a + 0.5 * unit_angle
            m.face(
                [
                    shell(t - 0.018, 0.40),
                    shell(t, 0.47),
                    shell(t + 0.018, 0.40),
                    shell(t, 0.357),
                ],
                "d59a6b",
            )
        # A segmented coping makes the wall thickness visible from overhead.
        for i in range(36):
            a = 2 * pi * i / 36
            da = 2 * pi / 36 - 0.012
            m.face(
                [
                    (x + rr * cos(t), y + rr * sin(t), z + 1.172)
                    for rr, t in [
                        (1.155, a),
                        (1.281, a),
                        (1.281, a + da),
                        (1.155, a + da),
                    ]
                ],
                ["87abaf", "82a8ae", "759ea7"][i % 3],
            )
        for dx, dy, rx, ry, a, b in [
            (-0.46, 0.27, 0.27, 0.27, 0.05, 5.2),
            (-0.46, 0.27, 0.44, 0.44, 1.25, 4.6),
            (-0.46, 0.27, 0.62, 0.62, 2.16, 3.9),
            (0.36, -0.17, 0.32, 0.05, 0.1, 2.9),
            (0.15, -0.48, 0.39, 0.036, 1.9, 5.8),
        ]:
            flat_arc(m, x + dx, y + dy, z + 1.023, rx, ry, a, b, 0.017, "b9ddd0")
        m.lathe(
            3.016,
            3.422,
            z,
            [
                (0, 0.184, 0.184),
                (0.067, 0.184, 0.184),
                (0.10, 0.142, 0.142),
                (0.23, 0.112, 0.112),
                (0.42, 0.091, 0.091),
                (0.95, 0.106, 0.106),
                (1.04, 0.145, 0.145),
                (1.17, 0.13, 0.13),
                (1.23, 0.15, 0.15),
                (1.27, 0.14, 0.14),
            ],
            "4d7c70",
            24,
        )
    else:
        m.lathe(3.016, 3.422, z, [(0, 0.14, 0.14), (1.23, 0.11, 0.11)], "4d7c70")
    a = V(3.016, 3.422, z + 1.24)
    b = V(3.58, 2.99, z + 1.35)
    points = [
        a,
        a + V(0.14, -0.10, 0.035),
        b + V(-0.10, 0.07, 0.035),
        b,
        b + V(0.024, -0.01, -0.089),
    ]
    pipe(m, points, [0.077, 0.078, 0.066, 0.063, 0.062], "708d74", 14)
    pipe(
        m,
        [a + V(-0.08, 0.00, -0.045), V(2.93, 3.44, z + 1.075), V(2.88, 3.62, z + 1.05)],
        [0.038, 0.041, 0.039],
        "815e44",
        12,
    )
    if detail:
        pipe(
            m,
            [
                points[-1],
                (b[0] + 0.037, b[1] - 0.011, z + 1.17),
                (b[0] + 0.041, b[1] - 0.011, z + 1.024),
            ],
            [0.024, 0.021, 0.015],
            "b8e4d4",
            10,
        )


def runnel(m, points, z, p, detail, seed):
    m.part = "water"
    P = np.asarray(points)
    rng = Random(seed)
    n = len(P)
    tang = [unit(np.array(b) - np.array(a)) for a, b in zip(P, P[1:])]
    perp = [np.array([-v[1], v[0]]) for v in tang]
    sides = [perp[0]]
    for u, v in zip(perp, perp[1:]):
        sides.append((u + v) / (1 + np.dot(u, v)))
    sides.append(perp[-1])
    w = 0.23
    c = p["colors"]["water"]

    def strip(off1, h1, off2, h2, col):
        for i, j in zip(range(n - 1), range(1, n)):
            m.face(
                [
                    (*a, zz + z)
                    for a, zz in [
                        (P[i] + off1 * sides[i], h1),
                        (P[j] + off1 * sides[j], h1),
                        (P[j] + off2 * sides[j], h2),
                        (P[i] + off2 * sides[i], h2),
                    ]
                ],
                col,
            )

    strip(-w, 0.099, w, 0.099, c)
    for sign in [-1, 1]:
        e = sign * w
        a = sign * (w + 0.079)
        strip(e, 0.099, e, 0.145, "6e9794")
        strip(e, 0.145, a, 0.145, "f4ddbc")
        strip(a, 0.145, a, 0.001, "b88b6b")
        if detail:
            strip(sign * (w - 0.042), 0.101, e, 0.101, "54aaa7")
    if detail:
        for i, (start, end) in enumerate(zip(P, P[1:])):
            u = tang[i]
            v = perp[i]
            d = np.linalg.norm(end - start)
            for j in range(round(d * 5)):
                pos = (
                    start
                    + u * rng.uniform(0.04, d - 0.04)
                    + v * rng.uniform(-0.16, 0.16)
                )
                ln = min(rng.uniform(0.065, 0.26), d * 0.27)
                wid = rng.uniform(0.008, 0.017)
                m.face(
                    [
                        (*(pos + u * e + v * b), z + 0.105)
                        for e, b in [
                            (-ln / 2, 0),
                            (-ln * 0.27, wid),
                            (ln / 2, 0),
                            (ln * 0.25, -wid * 0.45),
                        ]
                    ],
                    rng.choice(["b1ddce", "9cd8cb", "62bbb6"]),
                )


def waterfall(m, x, y, z1, z2, detail):
    m.part = "water"
    rng = Random(round(x * 50))
    upper = z1 + 0.104
    lower = z2 + 0.105
    T = sqrt(2 * (upper - lower) / 9.81)

    def v(t, k):
        return (x + k * (1 - 0.12 * t / T), y + 0.38 * t, upper - 4.905 * t * t)

    bands = [
        (-0.227, 0.227, "79cfc5"),
        (-0.227, -0.17, "5fb6b6"),
        (0.166, 0.199, "9fdbcf"),
    ]
    if detail:
        bands += [
            (-0.145, -0.126, "b5e0d0"),
            (-0.084, -0.075, "d6e8d5"),
            (0.062, 0.089, "a8dacb"),
            (0.207, 0.227, "bce3d2"),
        ]
    for j, (a, b, c) in enumerate(bands):
        steps = np.linspace(0, T, 18)
        for t, u in zip(steps, steps[1:]):

            def front(tt, k):
                xx, yy, zz = v(tt, k)
                return xx, yy + j * 0.0016, zz + j * 0.0014

            m.face([front(t, a), front(t, b), front(u, b), front(u, a)], c)
    if detail:
        impact = y + 0.38 * T
        for i in range(13):
            xx = x + rng.uniform(-0.18, 0.18)
            yy = impact + rng.uniform(-0.03, 0.095)
            r = rng.uniform(0.014, 0.049)
            m.ball((xx, yy, lower + r * 0.7), (r, r * 0.7, r * 0.9), "c7e4d3", 8, 4)
        for i in range(3):
            flat_arc(
                m,
                x,
                impact + 0.04,
                lower + 0.006,
                0.13 + i * 0.04,
                0.072 + 0.056 * i,
                0,
                pi,
                0.018,
                "d6eadb",
            )


def water_path(m, zs, p, detail):
    h, t, l = zs
    cistern(m, h, p, detail)
    runnel(m, [(4.04, 3.77), (4.04, 4.66)], h, p, detail, 24)
    waterfall(m, 4.04, 4.66, h, t, detail)
    runnel(m, [(4.04, 4.66), (4.04, 6.94), (6.1, 6.94), (6.1, 7.965)], t, p, detail, 25)
    waterfall(m, 6.1, 7.965, t, l, detail)
    runnel(m, [(6.1, 7.965), (6.1, 10.66), (-0.78, 10.66)], l, p, detail, 26)


def bridge(m, z):
    m.part = "bridge"
    x, y = 4.04, 5.77
    for xx in [x - 0.49, x + 0.49]:
        m.box(xx - 0.056, y - 0.02, z, xx + 0.056, y + 0.76, z + 0.18, "97785a")
    for i in range(5):
        b = y + i * 0.15
        m.box(
            x - 0.56,
            b,
            z + 0.17,
            x + 0.56,
            b + 0.141,
            z + 0.233,
            "a97153",
            ["d6a078", "dca983", "c9976e"][i % 3],
        )
        for a in [x - 0.46, x + 0.46]:
            plane_tile(m, a, b + 0.067, z + 0.235, 0.022, 0.02, "8b7054")
