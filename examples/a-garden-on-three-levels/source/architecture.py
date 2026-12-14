from geometry import *
from random import Random


def architecture(m, roofs, b, p, detail):
    m.part = "architecture"
    c = p["colors"]
    for x, y, X, Y, z in roofs:
        m.box(x, y, b, X, Y, z - 0.22, c["stucco"])
        m.box(x - 0.04, y - 0.04, z - 0.22, X + 0.04, Y + 0.04, z - 0.145, "be8a6f")
        m.box(
            x - 0.08,
            y - 0.08,
            z - 0.145,
            X + 0.08,
            Y + 0.08,
            z,
            c["coping"],
            c["sandstone"],
        )
    if detail:
        finish_buildings(m, roofs, b, p)


def stairs(m, x, y, h, l, detail):
    m.part = "stairs"
    N = 8
    run = 2.05
    w = 1.45
    for i in range(N):
        z = h + (l - h) * (i + 1) / (N + 1)
        a = y + run * i / N
        A = y + run * (i + 1) / N
        m.box(x, a, l, x + w, A, z, "ddac8b", "f3dbb5")
        if detail:
            m.box(
                x - 0.025,
                A - 0.10,
                z - 0.041,
                x + w + 0.025,
                A + 0.027,
                z + 0.006,
                "deb895",
                "fae7c4",
            )

    if detail:
        # One slender rail follows each stair, its lower end set back from the landing.
        for i in [0, 4, 7]:
            a = y + (i + 0.42) * run / N
            z = h + (l - h) * (i + 1) / (N + 1)
            m.lathe(
                x + 0.07,
                a,
                z,
                [
                    (0, 0.058, 0.058),
                    (0.04, 0.058, 0.058),
                    (0.06, 0.032, 0.032),
                    (0.64, 0.032, 0.032),
                ],
                "47665e",
                10,
            )
        a = V(x + 0.07, y + 0.42 * run / N, h + (l - h) / 9 + 0.65)
        b = V(x + 0.07, y + 7.42 * run / N, h + (l - h) * 8 / 9 + 0.65)
        pipe(m, [a + V(0, -0.11, 0), a, b, b + V(0, 0.13, 0)], 0.035, "4c7065", 10)
        for i in range(N):
            front = y + (i + 1) * run / N + 0.0015
            zz = h + (l - h) * (i + 1) / (N + 1) - 0.118
            for j in range(5):
                a = x + 0.18 + j * 0.266
                m.face(
                    [
                        (a - 0.056, front, zz),
                        (a, front, zz + 0.036),
                        (a + 0.056, front, zz),
                        (a, front, zz - 0.036),
                    ],
                    "b88467",
                )


def window(m, axis, fixed, cx, bottom, w, height, rng, style="glass"):
    """Concentric arched reveals, a divided sash or shutter, and stone sill."""

    def q(u, v, out=0):
        return (
            (cx + u, fixed + out, bottom + v)
            if axis == "y"
            else (fixed + out, cx + u, bottom + v)
        )

    def archtop(rad, spring, d):
        return [
            q(rad * cos(t), spring + rad * sin(t), d) for t in np.linspace(0, pi, 23)
        ]

    def panel(rad, spring, y0, d, col):
        m.face([q(-rad, y0, d), q(rad, y0, d)] + archtop(rad, spring, d), col)

    r = w * 0.5
    spring = height - r
    panel(r + 0.098, spring, -0.04, 0.012, "c99778")
    panel(r + 0.066, spring, -0.018, 0.023, "f1cf9e")
    panel(r, spring, 0, 0.031, "735e53")
    panel(r - 0.045, spring, 0.047, 0.045, "3e5b5b")
    recess = "507373" if style == "glass" else "547d74"
    panel(r - 0.083, spring - 0.016, 0.081, 0.048, recess)
    # Narrow reflected stripe in each pane, slate shade above the shutter.
    if style == "glass":
        for k in (-1, 1):
            a = k * r * 0.44
            dx = 0.052
            m.face(
                [
                    q(a - dx, 0.18, 0.052),
                    q(a + dx, 0.18, 0.052),
                    q(a + dx, spring - 0.10, 0.052),
                    q(a - dx, spring - 0.17, 0.052),
                ],
                "71918a",
            )
        m.face(
            [
                q(-0.027, 0.06, 0.067),
                q(0.027, 0.06, 0.067),
                q(0.027, height - 0.086, 0.067),
                q(-0.027, height - 0.086, 0.067),
            ],
            "b4a07c",
        )
        for h in [height * 0.39, spring]:
            m.face(
                [
                    q(-r + 0.059, h - 0.022, 0.067),
                    q(r - 0.059, h - 0.022, 0.067),
                    q(r - 0.059, h + 0.022, 0.067),
                    q(-r + 0.059, h + 0.022, 0.067),
                ],
                "b6a486",
            )
        for a in [0.22 * pi, 0.5 * pi, 0.78 * pi]:
            p0 = q(0, spring, 0.068)
            p1 = q((r - 0.063) * cos(a), spring + (r - 0.063) * sin(a), 0.068)
            pipe(m, [p0, p1], 0.012, "cbb796", 6)
    else:
        for k in [-1, 1]:
            x1 = -r + 0.065 if k < 0 else 0.017
            x2 = -0.017 if k < 0 else r - 0.065
            m.face(
                [
                    q(x1, 0.045, 0.064),
                    q(x2, 0.045, 0.064),
                    q(x2, spring - 0.033, 0.064),
                    q(x1, spring - 0.033, 0.064),
                ],
                "65867c",
            )
            for h in np.arange(0.125, spring - 0.07, 0.105):
                m.face(
                    [
                        q(x1 + 0.023, h, 0.072),
                        q(x2 - 0.016, h, 0.072),
                        q(x2 - 0.016, h + 0.038, 0.072),
                        q(x1 + 0.023, h + 0.038, 0.072),
                    ],
                    "426a65",
                )
            for yy in [0.069, spring - 0.096]:
                m.face(
                    [
                        q(x1, yy, 0.078),
                        q(x2, yy, 0.078),
                        q(x2, yy + 0.041, 0.078),
                        q(x1, yy + 0.041, 0.078),
                    ],
                    "8b9d87",
                )
    # The light seam and three keystones belong to the masonry plane.
    for a in [0.21 * pi, 0.50 * pi, 0.79 * pi]:
        ar = 0.045 if a != 0.5 * pi else 0.072
        m.face(
            [
                q(R * cos(t), spring + R * sin(t), 0.035)
                for R, t in [
                    (r + 0.007, a - ar),
                    (r + 0.109, a - ar * 0.84),
                    (r + 0.109, a + ar * 0.84),
                    (r + 0.007, a + ar),
                ]
            ],
            "efd1aa",
        )
    if axis == "y":
        m.box(
            cx - r - 0.11,
            fixed - 0.014,
            bottom - 0.09,
            cx + r + 0.11,
            fixed + 0.135,
            bottom + 0.022,
            "c49a79",
            "efcf9e",
        )
    else:
        m.box(
            fixed - 0.014,
            cx - r - 0.11,
            bottom - 0.09,
            fixed + 0.135,
            cx + r + 0.11,
            bottom + 0.022,
            "bc947a",
            "edcba0",
        )


def railing(m, a, b, z, height=0.43, step=1.1, iron="476860"):
    a, b = np.array(a), np.array(b)
    ds = np.linalg.norm(b - a)
    n = max(1, round(ds / step))
    for t in np.linspace(0, 1, n + 1):
        p = a + (b - a) * t
        m.rod((*p, z), (*p, z + height + 0.034), 0.025, 0.022, iron, 8)
        if t in (0, 1):
            m.ball((*p, z + height + 0.036), (0.047, 0.047, 0.045), "677f6e", 10, 6)
    for h, r in [(height, 0.027), (0.22, 0.016)]:
        m.rod((*a, z + h), (*b, z + h), r, r, iron, 8)


def finish_buildings(m, roofs, base, p):
    rng = Random(p["seed"] + 37)
    C = p["colors"]
    h, t, l = roofs[0][-1], roofs[1][-1], roofs[-1][-1]
    # Limestone flags with staggered joints and sparse tiny inclusions. Keep corridors quiet.
    for x, y, X, Y, z in roofs:
        row = 0
        for b in np.arange(y, Y, 0.75):
            bb = min(b + 0.75, Y)
            a = x - (0.59 if row % 2 else 0)
            while a < X:
                aa = min(a + 1.25, X)
                left = max(a, x)
                if aa - left > 0.035:
                    col = mix(
                        C["sandstone"],
                        rng.choice(["d7ae8c", "ffecd0", "cfac8c"]),
                        rng.uniform(0.045, 0.18),
                    )
                    plane_tile(
                        m,
                        left + 0.009,
                        b + 0.01,
                        z + 0.0025,
                        aa - left - 0.018,
                        bb - b - 0.02,
                        col,
                    )
                    # Short wedge of mortar, one of several tile corners.
                    if rng.random() < 0.52:
                        m.face(
                            [
                                (aa - 0.03, b + 0.027, z + 0.004),
                                (aa - rng.uniform(0.12, 0.40), b + 0.023, z + 0.004),
                                (aa - 0.04, b + 0.034, z + 0.004),
                            ],
                            "d9bc99",
                        )
                a += 1.25
            row += 1
    # Building skirts and painted trim below the roofline.
    for idx, (x, y, X, Y, z) in enumerate(roofs):
        m.box(
            x - 0.014,
            y - 0.012,
            base + 0.02,
            X + 0.013,
            Y + 0.016,
            base + 0.16,
            "c39275",
        )
        m.box(
            x - 0.039, y - 0.037, z - 0.355, X + 0.038, Y + 0.037, z - 0.302, "d2a082"
        )
        m.box(
            x - 0.058, y - 0.052, z - 0.298, X + 0.052, Y + 0.052, z - 0.253, "ecd2ab"
        )
    # Low parapets protect the outer edges and leave the cross-terrace falls exposed.
    for x, y, X, Y, z, H in [
        (-3, 7.81, -2.85, 11.49, l, 0.29),
        (-3, 11.32, 7.5, 11.51, l, 0.23),
        (7.31, 7.8, 7.5, 11.47, l, 0.22),
        (0.0, 0, 0.2, 4.5, h, 0.36),
        (0.0, 0, 5.50, 0.19, h, 0.48),
        (5.51, -1.65, 12, -1.46, t, 0.46),
        (11.83, -1.65, 12, 7.79, t, 0.28),
        (7.54, 7.61, 12, 7.8, t, 0.27),
        (0.0, 4.53, 0.16, 7.8, t, 0.35),
    ]:
        m.box(x, y, z, X, Y, z + H, "d7aa86", "e7c99e")
        m.box(
            x - 0.027,
            y - 0.025,
            z + H - 0.047,
            X + 0.027,
            Y + 0.023,
            z + H + 0.018,
            "c99171",
            "f2ce9e",
        )
    railing(m, (0.09, 0.13), (0.09, 3.95), h + 0.38, 0.49)
    railing(m, (0.14, 0.10), (5.32, 0.10), h + 0.49, 0.49)
    railing(m, (11.9, -1.39), (11.9, 4.35), t + 0.296, 0.52)
    railing(m, (7.40, 8.05), (7.40, 11.30), l + 0.24, 0.43)
    # Window groups make the inhabited roof section read all the way to the street.
    for i, xx in enumerate([-0.98, 0.70, 2.38, 4.98, 6.47]):
        window(
            m,
            "y",
            11.5,
            xx,
            base + 0.30,
            0.70,
            0.83,
            rng,
            "shutter" if i % 3 else "glass",
        )
    for i, yy in enumerate([-0.61, 1.02, 2.75, 5.0, 6.64]):
        window(
            m,
            "x",
            12,
            yy,
            base + 0.49,
            0.91,
            1.68,
            rng,
            "shutter" if i in (1, 3) else "glass",
        )
    for xx in [8.39, 10.12, 11.27]:
        window(
            m,
            "y",
            7.8,
            xx,
            base + 0.42,
            0.78,
            1.54,
            rng,
            "glass" if xx < 9 else "shutter",
        )
    for yy in [8.67, 10.47]:
        window(m, "x", 7.5, yy, base + 0.31, 0.62, 0.8, rng, "shutter")
    # A ventilated wall under the tank and several lower roof scuppers.
    for axis, fixed, xx, zz in [
        ("x", 5.5, 1.4, t + 0.34),
        ("x", 5.5, 2.34, t + 0.34),
        ("y", 4.5, 3.16, t + 0.42),
        ("y", 7.8, 1.17, l + 0.38),
        ("y", 7.8, 2.18, l + 0.38),
    ]:
        for k in range(3):
            a = xx + (k - 1) * 0.132
            if axis == "x":
                m.box(
                    fixed, a - 0.04, zz, fixed + 0.012, a + 0.04, zz + 0.255, "936f60"
                )
            else:
                m.box(
                    a - 0.04, fixed, zz, a + 0.04, fixed + 0.012, zz + 0.235, "9e7967"
                )
    # Sparse hand-set brick patches and plaster repairs, drawn in their wall planes.
    for axis, fixed, spans, top in [
        ("x", 12, [(-1.5, 7.7)], t),
        ("y", 11.5, [(-2.9, 7.4)], l),
        ("y", 7.8, [(7.6, 11.8)], t),
        ("x", 5.5, [(0.4, 4.3)], h),
    ]:
        for start, end in spans:
            for i in range(int((end - start) * 1.65)):
                a = rng.uniform(start, end - 0.34)
                v = top - rng.uniform(0.44, 0.78)
                w = rng.uniform(0.12, 0.39)
                col = rng.choice(["d19c80", "ecc09b", "dba788"])

                def pnt(u, h):
                    return (
                        (fixed + 0.0047, u, h)
                        if axis == "x"
                        else (u, fixed + 0.0047, h)
                    )

                m.face(
                    [
                        pnt(a, v),
                        pnt(a + w, v),
                        pnt(a + w + 0.012, v + 0.069),
                        pnt(a + 0.023, v + 0.077),
                    ],
                    col,
                )
    # Rainwater leader is cranked around the cornice with two iron brackets.
    for xx in [7.76, 11.81]:
        pipe(
            m,
            [
                (xx, 7.86, t - 0.13),
                (xx, 7.96, t - 0.24),
                (xx, 7.89, t - 0.43),
                (xx, 7.89, base + 0.31),
                (xx, 7.99, base + 0.20),
            ],
            0.056,
            "8d8870",
            12,
        )
        for z0 in [base + 0.52, t - 0.59]:
            pipe(m, [(xx, 7.89, z0), (xx, 7.89, z0 + 0.036)], 0.064, "67716a", 12)
