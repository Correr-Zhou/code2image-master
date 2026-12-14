from geometry import *
from random import Random


def broadleaf(m, p, ang, length, width, rise, color):
    p = np.asarray(p)
    d = V(cos(ang), sin(ang), 0)
    s = V(-sin(ang), cos(ang), 0)
    u = V(0, 0, 1)
    tip = p + d * length + u * rise
    mid = p + d * length * 0.55 + u * (rise * 0.66 + length * 0.17)
    m.face([p, mid + s * width, tip, mid + u * width * 0.38], color)
    m.face(
        [p, mid + u * width * 0.38, tip, mid - s * width], mix(color, "ffdfa1", 0.14)
    )


def planted_beds(m, h, t, l, p, detail):
    groups = [
        (0.32, 0.35, 1.45, 3.94, h, "orchard"),
        (1.79, 0.35, 4.95, 1.29, h, "salvia"),
        (5.9, -1.28, 11.68, -0.17, t, "trellis"),
        (10.88, 0.24, 11.68, 4.96, t, "tomato"),
        (8.36, 5.95, 11.6, 7.41, t, "flowers"),
        (-2.55, 8.04, 0.01, 9.20, l, "chard"),
        (0.64, 8.07, 1.8, 9.85, l, "harvest"),
    ]
    rng = Random(p["seed"])
    for x, y, X, Y, z, k in groups:
        m.part = "beds"
        m.box(x, y, z, X, Y, z + 0.31, "b87954")
        m.box(x + 0.07, y + 0.07, z + 0.304, X - 0.07, Y - 0.07, z + 0.32, "705540")
        if detail:
            plant_group(m, x, y, X, Y, z, k, rng, p)
        else:
            for a in np.arange(x + 0.33, X - 0.1, 0.55):
                for b in np.arange(y + 0.3, Y - 0.12, 0.53):
                    for angle in seq(7):
                        broadleaf(
                            m,
                            (a, b, z + 0.323),
                            angle,
                            0.25,
                            0.07,
                            rng.uniform(0.24, 0.42),
                            "56885f",
                        )
    x, y, X, Y = -2.62, 9.57, -0.6, 11.18
    m.part = "wet bed"
    m.box(x, y, l, X, Y, l + 0.083, "745c45")
    for a, b, A, B in [
        (x, y, X, y + 0.1),
        (x, Y - 0.1, X, Y),
        (x, y, x + 0.1, Y),
        (X - 0.1, y, X, 10.4),
        (X - 0.1, 10.92, X, Y),
    ]:
        m.box(a, b, l, A, B, l + 0.22, "b77958")
    water_edge = [
        (-0.52, 10.43),
        (-1.12, 10.43),
        (-1.31, 10.37),
        (-1.60, 10.16),
        (-1.77, 10.20),
        (-2.08, 10.27),
        (-2.22, 10.36),
        (-2.36, 10.48),
        (-2.46, 10.75),
        (-2.40, 10.88),
        (-2.06, 10.92),
        (-1.77, 11.01),
        (-1.49, 10.99),
        (-1.23, 10.93),
        (-1.08, 10.891),
        (-0.52, 10.891),
    ]
    # Fan from a point within the wetted area, preserving the inlet concavities.
    o = (-1.61, 10.63, l + 0.105)
    for a, b in zip(water_edge, water_edge[1:] + water_edge[:1]):
        m.face([o, (*a, l + 0.105), (*b, l + 0.105)], p["colors"]["water"])
    if detail:
        wet = Random(112)
        for i in range(9):
            a = wet.uniform(-2.43, -1.10)
            b = wet.uniform(9.78, 10.20)
            for j in range(5):
                phi = wet.random() * pi * 2
                leaf(
                    m,
                    (a, b, l + 0.094),
                    phi,
                    wet.uniform(0.14, 0.28),
                    wet.uniform(0.039, 0.064),
                    wet.uniform(0.28, 0.62),
                    "679069" if j % 2 else "8ba563",
                    "point",
                    j % 2 == 0,
                )
            if i in (0, 3, 7):
                tip = V(a - 0.016, b + 0.018, l + 0.66 + wet.uniform(0.0, 0.13))
                pipe(m, [(a, b, l + 0.088), tip], [0.012, 0.009], "76925f", 7)
                blossom(m, tip, 0.092, "b6a1bd", "d2ab55", 5, -0.43)
        for a, b, rr in [
            (-1.19, 10.66, 0.22),
            (-1.67, 10.66, 0.30),
            (-2.21, 10.62, 0.14),
        ]:
            flat_arc(
                m, a, b, l + 0.11, rr * 0.62, rr, pi * 0.46, pi * 1.43, 0.015, "b2d9c4"
            )
        harvest_basket(m, 2.34, 9.97, l)
    else:
        for i in range(12):
            a = rng.uniform(-2.44, -0.91)
            b = rng.uniform(9.75, 10.24)
            for angle in seq(6):
                broadleaf(m, (a, b, l + 0.12), angle, 0.24, 0.075, 0.36, "71985d")


def workcourt(m, z, detail):
    m.part = "potting bench"
    x, y = 7.8, 1.0
    for a in [x + 0.12, x + 2.22]:
        for b in [y + 0.12, y + 0.82]:
            m.box(a - 0.053, b - 0.053, z, a + 0.053, b + 0.053, z + 0.9, "976e4e")
    for i in range(5):
        m.box(
            x,
            y + i * 0.194,
            z + 0.89,
            x + 2.35,
            y + i * 0.194 + 0.183,
            z + 0.982,
            "c69067",
        )
    for a, b, r in [(8.13, 1.43, 0.13), (8.51, 1.72, 0.15), (9.38, 1.29, 0.13)]:
        pot(m, a, b, z + 0.984, r, 0.24, "a0b6a0" if detail and a == 8.51 else "c78058")
        if detail and a == 8.51:
            m.lathe(
                a,
                b,
                z + 0.984,
                [(0.19, r + 0.003, r + 0.003), (0.22, r + 0.003, r + 0.003)],
                "ded3a8",
                24,
                False,
            )
        for ang in seq(5):
            broadleaf(m, (a, b, z + 1.20), ang, 0.128, 0.039, 0.17, "779656")

    if detail:
        finish_court(m, z)


def leaf(m, p, a, length, w, rise, col, shape="point", vein=False, curl=0):
    """Two folded lobes, with a curved spine and a purpose-specific margin."""
    p = np.asarray(p)
    d = V(cos(a), sin(a), 0)
    s = V(-sin(a), cos(a), 0)
    U = V(0, 0, 1)
    count = 9 if shape in ("chard", "tomato") else 6
    left = []
    right = []
    mid = []
    for j in range(count + 1):
        t = j / count
        st = sin(pi * t)
        breadth = w * st ** (0.61 if shape in ("citrus", "chard", "round") else 0.92)
        if shape == "chard":
            breadth *= 0.86 + 0.20 * cos(t * 7 * pi + 0.3)
        if shape == "tomato":
            breadth *= 1.1 if j % 2 else 0.67
        center = (
            p + d * length * t + U * (rise * t + 0.20 * length * st) + s * curl * t * t
        )
        ridge = U * (w * 0.37 * st)
        left.append(
            center
            + s * breadth
            - U * (0.023 * sin(t * 6 * pi) if shape == "chard" else 0.0)
        )
        right.append(
            center
            - s * breadth * 0.93
            + U * (0.018 * sin(t * 5 * pi + 0.4) if shape == "chard" else 0.0)
        )
        mid.append(center + ridge)
    for j in range(count):
        m.face([left[j], left[j + 1], mid[j + 1], mid[j]], col)
        m.face([mid[j], mid[j + 1], right[j + 1], right[j]], mix(col, "f6dc96", 0.135))
    if vein:
        for j in range(1, count - 1):
            u = w * 0.065 * (1 - j / count)
            m.face(
                [
                    mid[j] - u * s + 0.002 * U,
                    mid[j + 1] + 0.002 * U,
                    mid[j + 1] + s * u + 0.002 * U,
                    mid[j] + s * u + 0.002 * U,
                ],
                mix(col, "e8d699", 0.58),
            )
    return mid[-1]


def blossom(m, p, r, col, centre="d2a14c", n=7, tilt=0.35):
    # A shallow tilted corolla with broad overlapping spatulate petals.
    p = np.asarray(p)
    ex = V(1, 0, 0)
    ey = V(0, cos(tilt), sin(tilt))
    up = np.cross(ex, ey)
    for a in seq(n):
        d = ex * cos(a) + ey * sin(a)
        s = -ex * sin(a) + ey * cos(a)
        ring = [
            p + (d * (dr * r) + s * (dx * r) + up * (hz * r))
            for dr, dx, hz in [
                (0.13, -0.08, 0),
                (0.54, -0.25, 0.09),
                (0.87, -0.23, 0.21),
                (1.02, -0.05, 0.18),
                (0.95, 0.165, 0.20),
                (0.57, 0.24, 0.11),
                (0.16, 0.08, 0),
            ]
        ]
        m.face(ring, col)
    m.ball(p + 0.022 * up, (r * 0.22, r * 0.22, r * 0.135), centre, 8, 5)


def rosette(m, x, y, z, size, rng, kind):
    c0 = (
        rng.choice(["628b65", "598978", "6e9a76"])
        if kind == "harvest"
        else rng.choice(["4b835e", "587d62", "698a5c"])
    )
    if kind == "harvest" and rng.random() < 0.2:
        c0 = "806779"
    count = 12 if kind == "harvest" else 8
    for i in range(count):
        t = i / count
        ang = i * 2.4 + rng.uniform(-0.20, 0.20)
        ll = size * (0.43 - 0.25 * t) * rng.uniform(0.88, 1.14)
        rh = size * (0.22 + 0.17 * t) * rng.uniform(0.85, 1.14)
        root = V(x, y, z) + V(cos(ang), sin(ang), 0) * 0.045
        if kind == "chard":
            start = root + V(0.105 * cos(ang), 0.105 * sin(ang), 0.12 + 0.045 * t)
            pipe(
                m,
                [root, start],
                [0.026, 0.019],
                rng.choice(["c1746c", "b85c59", "efba7d"]),
                6,
            )
            ll *= 0.84
            rh *= 1.42
            wid = ll * 0.39
        else:
            start = root
            wid = ll * 0.54
        col = mix(c0, "bdd59a", t * 0.43 + rng.uniform(0, 0.085))
        leaf(
            m,
            start,
            ang,
            ll,
            wid,
            rh,
            col,
            "chard" if kind == "chard" else "round",
            i % 2 == 0,
            rng.uniform(-0.06, 0.06),
        )
    if kind == "harvest":
        m.ball(
            (x, y, z + size * 0.33),
            (size * 0.109, size * 0.103, size * 0.086),
            mix(c0, "c5d999", 0.48),
            12,
            6,
        )


def salvia(m, x, y, z, h, rng):
    base = V(x, y, z)
    greens = ["72916c", "799773", "577f64", "628d67"]
    for i in range(7):
        a = rng.random() * 2 * pi
        leaf(
            m,
            base,
            a,
            rng.uniform(0.14, 0.31),
            0.057,
            rng.uniform(0.11, 0.32),
            rng.choice(greens),
            "point",
        )
    for i in range(3):
        tip = base + V(
            rng.uniform(-0.12, 0.12),
            rng.uniform(-0.14, 0.14),
            h * rng.uniform(0.82, 1.08),
        )
        pipe(
            m,
            [base, (base + tip) / 2 + V(0.03, 0, 0), tip],
            [0.013, 0.012, 0.006],
            "728b5d",
            6,
        )
        color = rng.choice(["9384a4", "b29bb2", "8987ab"])
        for k in range(5):
            pos = base + (tip - base) * (0.63 + 0.078 * k)
            m.ball(pos, (0.047 - k * 0.005, 0.044 - k * 0.004, 0.039), color, 7, 4)


def citrus(m, x, y, z, rng):
    brown = "80674b"
    base = V(x, y, z)
    trunk = [
        base,
        base + V(0.03, 0.06, 0.49),
        base + V(-0.07, 0.10, 1.03),
        base + V(-0.04, 0.16, 1.46),
        base + V(-0.24, 0.22, 1.99),
    ]
    pipe(m, trunk, [0.122, 0.109, 0.091, 0.074, 0.034], brown, 13)
    crowns = []
    # Branches stretch across the parapet, with separate, unequal outer masses.
    for i, (dx, dy, hh) in enumerate(
        [
            (-0.66, 0.56, 1.79),
            (0.28, 0.76, 1.97),
            (-0.61, -0.46, 2.12),
            (0.40, -0.61, 2.30),
            (-0.18, 0.16, 2.64),
            (0.47, 0.21, 2.35),
            (-0.52, 0.30, 2.40),
        ]
    ):
        t = base + V(dx, dy, hh)
        begin = trunk[2 + i % 3]
        el = begin * 0.43 + t * 0.57 - V(0, 0, 0.20)
        pipe(m, [begin, el, t], [0.065, 0.049, 0.021], brown, 8)
        crowns.append((t, 0.49 if i < 5 else 0.37))
        if i % 2 == 0:
            side = t + V(-0.27, 0.21, -0.13)
            pipe(m, [el, side], [0.032, 0.012], brown, 8)
            crowns.append((side, 0.31))
    for idx, (ctr, r) in enumerate(crowns):
        col = rng.choice(["436f53", "4c8056", "557e4e", "578a53"])
        # A broken-sided interior mass binds the individual glossy leaves together.
        rings = []
        for level, (off, rad) in enumerate(
            [(-0.48, 0.21), (-0.30, 0.76), (0, 1), (0.33, 0.82), (0.55, 0.22)]
        ):
            rings.append(
                [
                    ctr
                    + V(
                        rad * r * cos(a) * (1 + 0.12 * sin(3 * a + idx)),
                        rad * r * sin(a) * (1 + 0.12 * cos(5 * a + idx)),
                        off * r + 0.03 * sin(3 * a + level),
                    )
                    for a in seq(11)
                ]
            )
        m.loft(
            rings,
            lambda i, j: mix(col, "98ab63", 0.05 * (i + 1) + 0.07 * ((j + idx) % 3)),
        )
        m.face(rings[-1], mix(col, "d6cf82", 0.21))
        for j in range(34):
            a = rng.random() * 2 * pi
            rad = r * sqrt(rng.random())
            yy = rng.uniform(-0.15, 0.24)
            q = ctr + V(rad * cos(a), rad * sin(a), r * 0.27 * (1 - rad / r) + yy)
            angle = a + rng.uniform(-0.8, 0.8)
            leaf(
                m,
                q,
                angle,
                rng.uniform(0.15, 0.28),
                rng.uniform(0.055, 0.096),
                rng.uniform(-0.16, 0.10),
                rng.choice(
                    ["487a50", "6e985e", "70954e", "588858", "8ba963", "517d54"]
                ),
                "citrus",
                j % 6 == 0,
            )
        for j in range(2 if idx % 3 else 3):
            a = rng.uniform(-0.6, 2.62)
            q = ctr + V(
                cos(a) * r * 0.91,
                sin(a) * r * 0.91,
                -r * 0.26 + rng.uniform(-0.08, 0.13),
            )
            rr = rng.uniform(0.080, 0.113)
            pipe(m, [q + V(0, 0, 0.12), q], [0.012, 0.012], "64774c", 6)
            m.ball(
                q,
                (rr, rr, rr * 0.97),
                rng.choice(["df9843", "e9ac4e", "e5a349"]),
                14,
                8,
            )


def vine_trellis(m, x, y, X, Y, z, rng):
    cane = "887b53"
    width = (X - x - 0.42) / 4
    yy = (y + Y) / 2
    for i in range(5):
        xx = x + 0.21 + i * width
        pipe(m, [(xx, yy, z), (xx, yy, z + 1.43)], [0.034, 0.026], cane, 9)
        pipe(m, [(xx, yy - 0.36, z), (xx, yy, z + 0.77)], [0.023, 0.018], cane, 7)
    for i in range(4):
        xx = x + 0.21 + (i + 0.5) * width
        r = width * 0.5
        arch = [
            V(xx + r * cos(a), yy, z + 1.41 + 0.79 * sin(a))
            for a in np.linspace(0, pi, 28)
        ]
        pipe(m, arch, 0.033, cane, 8)
    for h in [0.58, 1.14]:
        pipe(m, [(x + 0.19, yy, z + h), (X - 0.19, yy, z + h)], 0.017, "8f956e", 7)
    # Climbing beans form alternating dense columns and open arcs.
    for i in range(9):
        xx = x + 0.28 + i * (X - x - 0.62) / 8
        hh = rng.uniform(1.21, 2.02) if i % 3 != 1 else rng.uniform(0.58, 1.06)
        nodes = [
            V(
                xx + 0.12 * sin(t * 8 + i) + 0.16 * t,
                yy + 0.095 * cos(t * 6 + i),
                z + t * hh,
            )
            for t in np.linspace(0, 1, 14)
        ]
        pipe(m, nodes, [0.036 * (1 - j / 19) for j in range(14)], "608251", 6)
        for j in range(2, 14):
            q = nodes[j]
            s = (-1) ** j
            d = rng.uniform(0.14, 0.26)
            end = q + V(s * d, 0.10 * sin(j), rng.uniform(0.0, 0.09))
            pipe(m, [q, end], [0.019, 0.009], "628a51", 6)
            for aa in [0, 2.28, 4.62]:
                leaf(
                    m,
                    end,
                    aa + j * 0.83,
                    rng.uniform(0.16, 0.29),
                    rng.uniform(0.077, 0.12),
                    rng.uniform(-0.07, 0.15),
                    rng.choice(["437953", "5e8d50", "80a361", "99b360", "678d4e"]),
                    "round",
                    j % 4 == 0,
                )
            if j % 4 == 0 and i % 2 == 0:
                for k in range(2):
                    tip = end + V(k * 0.04, 0.025, -0.25 + k * 0.06)
                    pipe(
                        m,
                        [end, tip * 0.5 + end * 0.5 + V(0.02, 0.03, 0), tip],
                        [0.019, 0.029, 0.006],
                        "8ea85d",
                        6,
                    )
            if j % 5 == 2:
                for k in range(3):
                    m.ball(
                        end
                        + V(
                            rng.uniform(-0.049, 0.047),
                            rng.uniform(-0.03, 0.04),
                            k * 0.041,
                        ),
                        (0.045, 0.035, 0.043),
                        "dc8a69",
                        7,
                        5,
                    )


def tomato(m, x, y, z, h, rng):
    base = V(x, y, z)
    stake = base + V(0.07, -0.08, 0)
    pipe(m, [stake, stake + V(0.07, 0.025, h + 0.12)], [0.022, 0.016], "b18c5a", 7)
    nodes = [
        base,
        base + V(0.03, 0.045, h * 0.29),
        base + V(-0.039, 0.0, h * 0.55),
        base + V(0.084, -0.03, h * 0.77),
        base + V(0.058, -0.021, h * 0.94),
    ]
    pipe(m, nodes, [0.036, 0.032, 0.026, 0.018, 0.009], "4e815b", 8)
    for i in range(11):
        t = 0.21 + i * 0.068
        a = i * 2.399 + 1.2
        root = base + V(0.034, 0, h * t)
        L = 0.34 * (1 - t * 0.61)
        end = root + V(L * cos(a), L * sin(a), 0.046 - 0.1 * (i % 3 == 0))
        pipe(m, [root, end], [0.016, 0.009], "557e4d", 6)
        for j in range(3):
            pt = root + (end - root) * (0.46 + j * 0.24)
            leaf(
                m,
                pt,
                a + (j % 2 - 0.5) * 1.38,
                0.17 + 0.04 * (1 - t),
                0.073,
                0.041 + rng.uniform(-0.08, 0.048),
                rng.choice(["447b54", "578952", "698d57", "4c8460"]),
                "tomato",
            )
        if i in (1, 4, 7):
            for j in range(3):
                q = end + V(
                    rng.uniform(-0.07, 0.07),
                    rng.uniform(-0.06, 0.06),
                    -0.061 - rng.random() * 0.05,
                )
                r = rng.uniform(0.063, 0.085)
                pipe(m, [end, q], [0.013, 0.01], "5d7849", 6)
                m.ball(
                    q,
                    (r, r, r * 0.93),
                    rng.choice(["ce603e", "d8754d", "e18b4a"]),
                    12,
                    7,
                )
                for a1 in seq(4):
                    broadleaf(
                        m, q + V(0, 0, r * 0.94), a1, 0.052, 0.017, -0.019, "52784a"
                    )


def flower_stand(m, x, y, z, rng, i):
    for j in range(3):
        a = rng.random() * 2 * pi
        h = rng.uniform(0.48, 0.94)
        base = V(x, y, z)
        end = base + V(0.15 * cos(a), 0.16 * sin(a), h)
        mid = (base + end) / 2 + V(0.041, -0.02, 0)
        pipe(m, [base, mid, end], [0.019, 0.016, 0.009], "61865a", 7)
        for k in range(3):
            ang = a + k * 2.4
            pos = base + (end - base) * (0.18 + 0.18 * k)
            leaf(
                m, pos, ang, 0.19, 0.055, 0.13, "618c5e" if k % 2 else "77985b", "point"
            )
        if i % 4 == 0:
            blossom(m, end, 0.105, "e6d9b2", "b69245", 8, 0.37)
        elif i % 3 == 0:
            blossom(m, end, 0.126, "e2a34d", "916e45", 9, -0.58)
        else:
            blossom(
                m,
                end,
                0.133,
                rng.choice(["dd805b", "cb6a55", "e19a70"]),
                "685447",
                6,
                -0.61,
            )


def plant_group(m, x, y, X, Y, z, kind, rng, p):
    soil = z + 0.327
    # Bed corners, plank joint, top rim and nail heads are consistent across all crops.
    for a, b, A, B in [
        (x, y, X, y + 0.067),
        (x, Y - 0.067, X, Y),
        (x, y, x + 0.067, Y),
        (X - 0.067, y, X, Y),
    ]:
        m.box(
            a - 0.012,
            b - 0.012,
            z + 0.303,
            A + 0.012,
            B + 0.012,
            z + 0.355,
            "a26548",
            "d09a6b",
        )
    for a, b, A, B in [(x, Y, X, Y + 0.007), (X, y, X + 0.008, Y)]:
        m.box(a, b, z + 0.145, A, B, z + 0.156, "985c45")
    for a in np.linspace(x + 0.065, X - 0.065, max(2, round((X - x) / 1.25) + 1)):
        m.box(a - 0.034, Y - 0.02, z + 0.007, a + 0.034, Y + 0.028, z + 0.307, "b88059")
        m.ball((a, Y + 0.03, z + 0.224), (0.012, 0.007, 0.012), "775a45", 7, 5)
    m.part = kind
    if kind == "orchard":
        citrus(m, x + 0.53, y + 1.83, soil, rng)
        for b in np.arange(y + 0.21, Y - 0.12, 0.36):
            for j in range(6):
                leaf(
                    m,
                    (x + rng.uniform(0.17, 0.96), b, soil),
                    j,
                    0.19,
                    0.047,
                    rng.uniform(0.11, 0.21),
                    "7a9c6a",
                )
    elif kind == "salvia":
        for a in np.arange(x + 0.22, X - 0.13, 0.33):
            for b in [y + 0.27, Y - 0.24]:
                salvia(m, a, b, soil, rng.uniform(0.48, 0.72), rng)
    elif kind == "trellis":
        vine_trellis(m, x, y, X, Y, soil, rng)
    elif kind == "tomato":
        for b in np.linspace(y + 0.34, Y - 0.35, 6):
            tomato(
                m,
                (x + X) * 0.5 + rng.uniform(-0.09, 0.06),
                b,
                soil,
                rng.uniform(1.02, 1.52),
                rng,
            )
    elif kind == "flowers":
        for i, a in enumerate(np.linspace(x + 0.23, X - 0.22, 9)):
            for j, b in enumerate(np.linspace(y + 0.23, Y - 0.20, 3)):
                flower_stand(
                    m,
                    a + rng.uniform(-0.09, 0.07),
                    b + rng.uniform(-0.08, 0.09),
                    soil,
                    rng,
                    i + j,
                )
    elif kind in ("chard", "harvest"):
        for a in np.arange(x + 0.3, X - 0.12, 0.57):
            for b in np.arange(y + 0.29, Y - 0.09, 0.53):
                if kind == "harvest" and a > 1.3 and 9.2 < b < 9.6:
                    rosette(m, a - 0.07, b - 0.03, soil, 0.72, rng, kind)
                    # A single detached outer leaf arcs from the dark center into the hand.
                    origin = V(a - 0.027, b - 0.085, soil + 0.098)
                    hand = V(1.710, 9.285, z + 0.78)
                    delta = hand - origin
                    angle = math.atan2(delta[1], delta[0])
                    tip = leaf(
                        m,
                        origin,
                        angle,
                        math.hypot(*delta[:2]) + 0.064,
                        0.094,
                        delta[2] + 0.069,
                        "a8c58b",
                        "chard",
                        True,
                    )
                    pipe(
                        m,
                        [origin, origin * 0.43 + tip * 0.57 + V(0, 0, 0.045), tip],
                        [0.019, 0.012, 0.004],
                        "c5cd9d",
                        8,
                    )
                else:
                    rosette(m, a, b, soil, rng.uniform(0.85, 1.12), rng, kind)


def finish_court(m, z):
    m.part = "potting bench"
    m.box(7.94, 1.10, z + 0.28, 9.98, 1.86, z + 0.34, "ae825a")
    m.box(7.89, 1.025, z + 0.737, 10.05, 1.09, z + 0.877, "aa7e58")
    for i in range(3):
        for j in range(2):
            pot(
                m,
                8.21 + 0.30 * i,
                1.50 + 0.19 * j,
                z + 0.345,
                0.132,
                0.22 + i * 0.025,
                "c18360",
                False,
            )
    # Low open seed tray and a trowel with blade on the wood.
    m.box(9.07, 1.49, z + 0.983, 9.91, 1.87, z + 1.052, "9d7859")
    for x in np.linspace(9.16, 9.8, 6):
        for y in [1.58, 1.76]:
            m.lathe(
                x, y, z + 1.049, [(0, 0.042, 0.042), (0.05, 0.056, 0.056)], "905d45", 8
            )
            broadleaf(m, (x, y, z + 1.099), x * 2 + y, 0.062, 0.018, 0.066, "8fa665")
    m.rod((7.92, 1.15, z + 1.002), (8.27, 1.09, z + 1.002), 0.023, 0.028, "b2764e", 9)
    m.face(
        [
            (8.24, 1.07, z + 1.004),
            (8.36, 0.997, z + 1.004),
            (8.52, 1.03, z + 1.004),
            (8.38, 1.13, z + 1.004),
            (8.26, 1.11, z + 1.004),
        ],
        "758981",
    )
    # Slatted timber harvest crate with a handful of terracotta pots beside the bench.
    x, y = 7.69, 0.12
    m.box(x, y, z, x + 0.83, y + 0.59, z + 0.055, "a78359")
    for a in [x + 0.035, x + 0.793]:
        for b in [y + 0.033, y + 0.556]:
            m.box(a - 0.030, b - 0.032, z, a + 0.030, b + 0.032, z + 0.42, "946c4e")
    for k in range(3):
        h = z + 0.075 + k * 0.123
        for b in [y, y + 0.56]:
            m.box(x, b, h, x + 0.83, b + 0.037, h + 0.084, "bd976d")
        for a in [x, x + 0.79]:
            m.box(a, y, h, a + 0.04, y + 0.59, h + 0.084, "bf986c")
    for i in range(3):
        pot(m, x + 0.21 + i * 0.208, y + 0.30, z + 0.06, 0.125, 0.32, "bb7955", False)


def harvest_basket(m, x, y, z):
    m.part = "harvest basket"
    m.lathe(
        x,
        y,
        z,
        [
            (0, 0.22, 0.152),
            (0.067, 0.247, 0.167),
            (0.24, 0.301, 0.208),
            (0.258, 0.301, 0.208),
            (0.258, 0.28, 0.188),
            (0.102, 0.241, 0.151),
        ],
        "b18b61",
        32,
        False,
    )
    for h in [0.055, 0.113, 0.171, 0.239]:
        rr = 0.226 + h * 0.318
        ry = 0.155 + h * 0.218
        m.lathe(
            x,
            y,
            z,
            [(h, rr, ry), (h + 0.019, rr + 0.003, ry + 0.003)],
            "d3b184",
            32,
            False,
        )
    for a in seq(17):
        pipe(
            m,
            [
                (x + 0.241 * cos(a), y + 0.164 * sin(a), z + 0.039),
                (x + 0.298 * cos(a), y + 0.206 * sin(a), z + 0.247),
            ],
            0.008,
            "c7a375",
            6,
        )
    arch = [
        (x + 0.286 * cos(t), y, z + 0.24 + 0.296 * sin(t))
        for t in np.linspace(0, pi, 18)
    ]
    pipe(m, arch, 0.019, "aa8256", 8)
    for i in range(4):
        p = (x + (i - 1.5) * 0.064, y - 0.01, z + 0.17)
        for a in seq(5):
            leaf(
                m,
                p,
                a + i * 0.86,
                0.091,
                0.041,
                0.106,
                "8d9f65" if i % 2 else "73a06f",
                "round",
            )
