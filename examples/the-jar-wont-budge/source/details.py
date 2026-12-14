"""Surface modelling, kitchen joinery and the materials of the preserves."""

from model import *
from numpy.random import default_rng


def ridge(m, pts, color, mat=1):
    m.sweep(pts, color, mat, sides=12, subs=4)


def head_finish(m, A):
    m.frame(A.HEAD, A.HEAD_R)
    # Pinched, laid-over cheek tips interrupt the oval silhouette.
    for side in (-1, 1):

        def pp(a, v, h=0):
            return A.head_point(side, a, v, h)

        for a, v, l, w in [(1.28, -0.38, 0.115, 0.115), (1.4, -0.25, 0.107, 0.089)]:
            p = pp(a, v)
            q = p + np.array([side * l, 0.009, -0.085])
            ridge(
                m,
                [
                    [*pp(a - 0.30, v + 0.07, -0.04), 0.09, 0.077],
                    [*pp(a - 0.10, v + 0.025, -0.03), w, w * 0.81],
                    [*p, w * 0.84, w * 0.56],
                    [*(q * 0.59 + p * 0.41), 0.058, 0.034],
                    [*q, 0.004, 0.004],
                ],
                "9c9793",
            )
        # Whisker follicles are impressed into each side of the muzzle.
        for i, (x, y, z) in enumerate(
            [
                (0.294, 0.787, -0.203),
                (0.36, 0.760, -0.21),
                (0.324, 0.785, -0.262),
                (0.391, 0.742, -0.253),
            ]
        ):
            m.blob((side * x, y, z), (0.019, 0.012, 0.016), "86796e", mat=1, n=16)
        for j, (x, y, z, end) in enumerate(
            [(0.335, 0.775, -0.218, 1.05), (0.365, 0.749, -0.252, 1.16), (0.36, 0.75, -0.28, 1.01)]
        ):
            off = 0.06 - j * 0.068
            ridge(
                m,
                [
                    (side * x, y, z, 0.010),
                    (side * 0.52, y + 0.028, z + 0.015 + off * 0.40, 0.010),
                    (side * 0.78, y + 0.067, z + 0.02 + off, 0.008),
                    (side * end, y + 0.054, z - 0.005 + off * 1.70, 0.002),
                ],
                "655a55",
                8,
            )
        # Short pressed lines near the brow furrow, a contrasting downward gaze.
        for j in range(2):
            pts = []
            for a, v, r in [
                (0.13, 0.326, 0.002),
                (0.22, 0.398, 0.012),
                (0.35, 0.441, 0.014),
                (0.445, 0.450, 0.002),
            ]:
                pts.append([*pp(a + j * 0.064, v + j * 0.069, 0.010), r, r * 0.69])
            ridge(m, pts, "7e7a77")
        m.mark(
            pp(1.04, -0.075, 0.069),
            np.array([side * 0.55, -0.79, 0.19]),
            np.array([0.03, 0.1, 1]),
            0.19,
            0.124,
            0.118,
        )
        m.mark(
            pp(0.32, 0.55, 0.008),
            np.array([0.96, -side * 0.17, 0.17]),
            np.array([0, -0.41, 0.92]),
            0.158,
            0.113,
            0.138,
        )
        # Lower outer edge with visible squeezed seam at the jaw.
        for j in range(2):
            pts = []
            for u, r in [(0, 0.003), (0.29, 0.013), (0.68, 0.015), (1, 0.001)]:
                pts.append([*pp(0.79 + u * 0.39, -0.41 - j * 0.061 + 0.10 * u, 0.012), r, r * 0.5])
            ridge(m, pts, "928c83")
    # Nose dimples and two tiny cream incisors above the pulled-down lip.
    for s in (-1, 1):
        m.blob(
            (s * 0.096, 0.909, -0.114), (0.035, 0.009, 0.017), "29252a", (0.04, s * 0.2, s * 0.45), n=20
        )
    m.blob((0.067, 0.746, -0.348), (0.052, 0.023, 0.046), "ecddbb", (0.03, -0.11, 0), n=24)
    # A pair of narrow, kneaded forelock tucks, very close to the surface.
    for j in range(2):
        a = -0.40 + j * 0.30
        pts = []
        for u, r in [(0, 0.007), (0.24, 0.032), (0.61, 0.041), (1, 0.003)]:
            p = A.head_point(1, a + u * 0.26, 1.08 + 0.33 * u, -0.015 + 0.008 * np.sin(u * pi))
            pts.append([*p, r, r * 0.50])
        ridge(m, pts, "8e8988")
    m.frame()


def body_finish(m, A):
    # A folded square of neckerchief, with a rolled bound edge and a double knot.
    scarf = A.COLORS["neckerchief"]
    m.frame((-0.38, 0.036, 2.012), rot(0.025, 0.19, -0.10))
    theta = np.linspace(0, 2 * pi, 101)[:-1]
    t = np.linspace(0, 1, 14)[:, None]
    centered = np.angle(np.exp(1j * (theta - 1.76)))
    drop = 0.067 + 0.375 * np.exp(-((centered / 0.67) ** 2))
    rad = 0.535 - 0.047 * t + 0.116 * t * np.exp(-((centered / 0.76) ** 2))
    z = 0.078 - t * drop + 0.017 * np.cos(3 * theta + 0.7)
    P = np.stack(
        np.broadcast_arrays(
            rad * np.cos(theta), (0.440 + 0.023 * t + 0.036 * np.cos(4 * theta) * t) * np.sin(theta), z
        ),
        -1,
    )
    m.grid(P, scarf)
    seam = [[*p, 0.013, 0.009] for p in P[-1, 12:47:3]]
    ridge(m, seam, "d3764d")
    for a0, t0 in [
        (1.05, 0.46),
        (1.40, 0.79),
        (1.60, 0.39),
        (1.92, 0.70),
        (2.16, 0.29),
        (2.52, 0.59),
        (2.87, 0.36),
    ]:
        row = int(t0 * 13)
        col = round(a0 / (2 * pi) * 100)
        p = P[row, col]
        m.blob(p + [0.002, 0.009, 0], (0.021, 0.010, 0.017), "e6b984", angles=(0.02, 0.2, 0), n=16)
    m.blob((-0.472, 0.18, -0.012), (0.145, 0.123, 0.114), "ac452f", (0.14, 0.24, -0.18))
    for pts in [
        [
            (-0.47, 0.16, 0.005, 0.062, 0.074),
            (-0.61, 0.20, 0.004, 0.087, 0.058),
            (-0.72, 0.217, -0.071, 0.072, 0.044),
            (-0.78, 0.212, -0.153, 0.008, 0.015),
        ],
        [
            (-0.50, 0.16, -0.02, 0.060, 0.072),
            (-0.56, 0.19, -0.108, 0.083, 0.067),
            (-0.57, 0.22, -0.20, 0.061, 0.054),
            (-0.64, 0.236, -0.265, 0.004, 0.014),
        ],
    ]:
        m.sweep(pts, scarf)
    m.frame()
    for i, (x, y) in enumerate(A.FEET):
        sg = (-1, 1)[i]
        for j in range(3):
            dx = (j - 1) * 0.125
            py = y + 0.335 + 0.038 * (1 - abs(j - 1))
            m.blob(
                (x + dx + sg * 0.035, py, 0.103),
                (0.106, 0.173 - 0.012 * abs(j - 1), 0.114),
                "474148",
                (0, 0, sg * -0.14 - (j - 1) * 0.09),
                lambda p: np.stack([p[..., 0], p[..., 1], np.maximum(-0.875, p[..., 2])], -1),
                n=28,
            )
            m.blob(
                (x + dx + sg * 0.032, py + 0.110, 0.139),
                (0.037, 0.054, 0.019),
                "6d6261",
                (-0.4, 0, -0.09 * (j - 1)),
                n=16,
            )
        m.mark(
            (x - 0.072, y + 0.393, 0.245),
            np.array([0.97, -0.18, 0.02]),
            np.array([0, 0.54, -0.84]),
            0.144,
            0.099,
            0.166,
        )
    # Impressed ridges are localised to handled shoulders, elbow, hip and wrist.
    for p, u, v, w, h in [
        ((-1.137, 0.52, 1.51), (0.72, 0.67, -0.15), (0.25, -0.12, 0.95), 0.31, 0.19),
        ((-1.04, 0.853, 1.13), (0.91, 0.14, -0.38), (0.31, 0.06, 0.95), 0.235, 0.145),
        ((-0.64, 0.921, 0.994), (0.97, 0.12, 0.19), (-0.12, 0.26, 0.96), 0.213, 0.156),
        ((-0.046, 0.861, 0.983), (0.94, 0.13, 0.23), (-0.15, 0.21, 0.95), 0.153, 0.108),
        ((0.34, 0.792, 1.13), (0.80, 0.48, 0.32), (-0.40, -0.05, 0.92), 0.136, 0.108),
        ((1.331, 0.608, 1.748), (0.99, -0.06, -0.1), (-0.10, 0.88, -0.46), 0.18, 0.104),
        ((0.97, -0.065, 1.928), (0.94, 0.32, 0.04), (-0.15, 0.48, 0.86), 0.185, 0.134),
        ((-1.34, 0.34, 0.77), (0.63, 0.76, 0.12), (-0.12, 0.10, 0.99), 0.255, 0.151),
        ((-0.70, 0.583, 1.35), (0.97, 0.02, -0.24), (0.23, -0.22, 0.95), 0.095, 0.066),
        ((-2.21, 0.107, 0.945), (0.88, -0.11, 0.46), (-0.42, -0.18, 0.86), 0.22, 0.16),
    ]:
        m.mark(p, np.array(u), np.array(v), w, h, 0.126)
    # Tangent planes follow the pinching motion across two cap knuckles and
    # shortened finger pads. The relief fades away at the edge of the transfer.
    for a, z in [(0.66, 1.617), (1.16, 1.66)]:
        m.mark(
            (A.JX + 0.643 * cos(a), A.JY + 0.643 * sin(a), z),
            np.array([-sin(a), cos(a), 0.12]),
            np.array([0, -0.18, 1]),
            0.085,
            0.067,
            0.17,
        )
    for a, z in [(2.58, 0.8), (2.48, 0.888), (2.58, 0.988)]:
        m.mark(
            (A.JX + 0.726 * cos(a), A.JY + 0.726 * sin(a), z),
            np.array([-sin(a), cos(a), 0.15]),
            np.array([0.04, -0.10, 0.99]),
            0.085,
            0.051,
            0.195,
        )
    # A crease pinched into the near elbow, and compressed material at the wrist.
    for j in range(2):
        ridge(
            m,
            [
                (-0.972 + j * 0.015, 0.858, 1.260 + j * 0.06, 0.004),
                (-0.942, 0.863, 1.220 + j * 0.058, 0.014),
                (-0.897, 0.854, 1.190 + j * 0.052, 0.011),
                (-0.862, 0.835, 1.177 + j * 0.05, 0.002),
            ],
            "767173",
        )
    for j in range(2):
        ridge(
            m,
            [
                (-0.089 - j * 0.052, 0.855, 0.879, 0.002),
                (-0.098 - j * 0.052, 0.876, 0.936, 0.012),
                (-0.115 - j * 0.052, 0.864, 1.006, 0.012),
                (-0.132 - j * 0.052, 0.827, 1.041, 0.002),
            ],
            "524b50",
        )
    # Pressure wrinkles on the load-bearing thigh and heel.
    for j in range(2):
        ridge(
            m,
            [
                (-1.61, 0.423, 0.547 + j * 0.058, 0.003),
                (-1.573, 0.478, 0.50 + j * 0.057, 0.014),
                (-1.503, 0.531, 0.473 + j * 0.05, 0.013),
                (-1.438, 0.542, 0.458 + j * 0.055, 0.003),
            ],
            "777274",
        )
    # Nail shields inset on distal pads. Top fingertips remain visibly flared at the rim.
    for i, a in enumerate([0.43, 0.69, 0.94, 1.19]):
        rr = 0.631
        px = A.JX + rr * cos(a)
        py = A.JY + rr * sin(a)
        z = 1.571 + i * 0.009
        m.blob((px, py, z), (0.051, 0.019, 0.036), "756967", (-0.14, -0.08, a - pi / 2), mat=8, n=22)
    m.blob((0.469, 0.945, 1.134), (0.039, 0.015, 0.043), "756967", (-0.19, -0.4, 0.53), n=20)


def vessel(m, A):
    # Thick rounded flint-glass shell, with a smaller solid preserve, visible meniscus
    # and a level air gap. The renderer traces a refracted secondary ray across the wall.
    m.frame((A.JX, A.JY, 0))
    profile = [
        (0.009, 0.001),
        (0.009, 0.49),
        (0.014, 0.557),
        (0.027, 0.60),
        (0.052, 0.63),
        (0.087, 0.650),
        (0.13, 0.657),
        (0.172, 0.654),
        (0.23, 0.65),
        (1.19, 0.65),
        (1.245, 0.647),
        (1.286, 0.637),
        (1.316, 0.619),
        (1.381, 0.555),
        (1.401, 0.535),
        (1.428, 0.531),
        (1.441, 0.545),
        (1.46, 0.546),
        (1.47, 0.527),
        (1.508, 0.529),
        (1.508, 0.001),
    ]
    m.lathe((0, 0, 0), profile, "cadbd2", 11, segs=120)
    m.lathe(
        (0, 0, 0),
        [
            (0.078, 0.007),
            (0.078, 0.537),
            (0.093, 0.589),
            (0.12, 0.619),
            (0.18, 0.628),
            (0.236, 0.628),
            (1.184, 0.628),
            (1.234, 0.624),
            (1.278, 0.616),
            (1.287, 0.60),
            (1.275, 0.575),
            (1.274, 0.001),
        ],
        A.COLORS["preserve"],
        3,
        segs=112,
    )
    # Broken fruit suspended near the surface, in variations of the preserve colour.
    rng = default_rng(611)
    for i in range(94):
        a = rng.uniform(-pi, pi)
        z = rng.uniform(0.15, 1.26)
        r = rng.uniform(0.582, 0.612)
        w = rng.uniform(0.02, 0.066)
        h = rng.uniform(0.018, 0.081)
        col = rng.choice(["9b2f42", "a9374d", "771e35", "6e2137", "b8434b"])
        m.blob(
            (r * cos(a), r * sin(a), z),
            (w, 0.025, h),
            col,
            (rng.uniform(-0.35, 0.35), rng.uniform(-0.8, 0.8), a - pi / 2),
            mat=3,
            n=14,
        )
    # Preserve maker's small scalloped paper seal: a pair of sour cherries, entirely pictorial.
    lab_a = 1.54

    def surface(x, z, rad=0.656):
        a = lab_a - x / 0.65
        return np.stack(np.broadcast_arrays(rad * np.cos(a), rad * np.sin(a), z), axis=-1)

    def badge(s, rad, color):
        th = np.arange(100) * 2 * pi / 100
        rho = np.linspace(0.0001, 1, 10)[:, None]
        wave = 1 + 0.028 * np.cos(th * 14)
        m.grid(
            surface(
                s * 0.210 * rho * np.cos(th) * wave, 0.612 + s * 0.225 * rho * np.sin(th) * wave, rad
            ),
            color,
            7,
        )

    badge(1, 0.6575, "e1bd89")
    badge(0.958, 0.659, "b58959")
    badge(0.909, 0.661, "eacc9d")

    def ink(pts, col):
        ridge(m, [[*surface(x, z, 0.664), r, r] for x, z, r in pts], col, 7)

    ink(
        [(-0.068, 0.596, 0.007), (-0.02, 0.655, 0.008), (0.024, 0.725, 0.008), (0.032, 0.765, 0.005)],
        "6d7755",
    )
    ink(
        [(0.075, 0.568, 0.006), (0.093, 0.618, 0.008), (0.074, 0.682, 0.008), (0.032, 0.741, 0.006)],
        "65734e",
    )
    for x, z, w, h, ang, col in [
        (-0.069, 0.567, 0.066, 0.064, 0.1, "9a4143"),
        (0.071, 0.548, 0.061, 0.059, -0.20, "a54a49"),
        (-0.005, 0.716, 0.035, 0.058, -0.8, "718056"),
    ]:
        P = surface(x, z, 0.665)
        m.blob(P, (w, 0.010, h), col, (0, ang, -0.02), mat=7, n=28)
    for x, z in [(-0.088, 0.584), (0.05, 0.567)]:
        ink(
            [
                (x - 0.009, z - 0.007, 0.002),
                (x - 0.005, z + 0.002, 0.006),
                (x + 0.002, z + 0.008, 0.003),
            ],
            "d68872",
        )
    # Fluted screw lid with a rolled underlip and stamped shallow top dish.
    cap = A.COLORS["lid"]
    m.lathe(
        (0, 0, 0),
        [(1.471, 0.004), (1.472, 0.569), (1.481, 0.598), (1.489, 0.606), (1.50, 0.603), (1.508, 0.594)],
        "91703c",
        6,
        segs=128,
    )
    m.lathe(
        (0, 0, 0),
        [(1.493, 0.583), (1.507, 0.601), (1.526, 0.61), (1.59, 0.61), (1.607, 0.603), (1.617, 0.593)],
        cap,
        6,
        segs=420,
        flute=(84, 0.006),
    )
    m.lathe(
        (0, 0, 0),
        [
            (1.603, 0.604),
            (1.616, 0.604),
            (1.63, 0.594),
            (1.64, 0.579),
            (1.642, 0.544),
            (1.637, 0.523),
            (1.629, 0.508),
            (1.631, 0.486),
            (1.639, 0.471),
            (1.64, 0.44),
            (1.633, 0.418),
            (1.632, 0.01),
            (1.632, 0.001),
        ],
        "ba955a",
        6,
        segs=144,
    )
    m.frame()


def kitchen(m):
    rng = default_rng(41)
    # Long boards laid against one another, fine irregular end joints, shallow wear.
    for j in range(14):
        y = -4.65 + j * 0.65
        tone = ["a97555", "b1815d", "b5845e", "ab7956", "b78660"][j % 5]
        m.box((0, y, -0.119), (22, 0.647, 0.238), tone, 2)
    m.box((0, -4.16, 3), (24, 0.22, 10), "737f72", 7)
    # Glazed tiles gently differ at their rounded lips. The broad central wall stays quiet.
    tiles = ["63867d", "6c8a80", "6a8981", "66877e", "6c8d83", "6e8c80"]
    for row in range(9):
        for col in range(-7, 8):
            x = col * 1.21 + (row % 2) * 0.605
            z = 0.29 + 0.612 * row
            m.box((x, -4.02 + rng.uniform(-0.006, 0.006), z), (1.196, 0.095, 0.60), rng.choice(tiles), 5)
    m.box((0, -3.70, 2.62), (22, 0.72, 0.152), "75513b")
    m.box((0, -3.385, 2.65), (22, 0.065, 0.121), "906848")
    # Groups of ceramic pantry jars with lids and foot rings.
    for k, (x, z, r, h, col) in enumerate(
        [
            (-4.25, 2.70, 0.42, 0.60, "b29d78"),
            (-3.36, 2.70, 0.35, 0.54, "b3aa87"),
            (-2.68, 2.70, 0.26, 0.37, "809689"),
            (2.41, 2.70, 0.298, 0.42, "bfa887"),
            (3.16, 2.70, 0.36, 0.68, "bfa986"),
            (4.06, 2.70, 0.39, 0.49, "92a396"),
        ]
    ):
        c = (x, -3.62, z)
        m.lathe(
            c,
            [
                (0, 0.001),
                (0, 0.78 * r),
                (0.035, 0.85 * r),
                (0.07, 0.88 * r),
                (0.11, 0.99 * r),
                (0.8 * h, r),
                (h * 0.91, 0.98 * r),
                (h, 0.8 * r),
                (h + 0.022, 0.78 * r),
            ],
            col,
            5,
        )
        m.lathe(
            c,
            [
                (h, 0.75 * r),
                (h + 0.012, 0.87 * r),
                (h + 0.045, 0.88 * r),
                (h + 0.065, 0.80 * r),
                (h + 0.09, 0.43 * r),
                (h + 0.1, 0.01),
            ],
            "876549",
            2,
        )
        m.blob((x, -3.62, z + h + 0.112), (0.068, 0.067, 0.045), "966f4e", mat=2, n=20)
        for hz in [0.105, 0.145]:
            m.lathe(c, [(hz, r * 0.96), (hz + 0.015, r * 0.993)], "67847b", 5, segs=50)
    # Crock with an interior, lip, blue-green dipped foot and a turned handle.
    cx, cy = 3.43, -1.74
    m.lathe(
        (cx, cy, 0),
        [
            (0.006, 0.01),
            (0.006, 0.308),
            (0.025, 0.343),
            (0.064, 0.357),
            (0.087, 0.381),
            (0.63, 0.411),
            (0.74, 0.403),
            (0.78, 0.412),
            (0.8, 0.439),
            (0.841, 0.436),
            (0.863, 0.412),
            (0.861, 0.376),
            (0.83, 0.364),
            (0.13, 0.329),
            (0.112, 0.001),
        ],
        "b4ae95",
        5,
    )
    m.lathe(
        (cx, cy, 0),
        [(0.021, 0.329), (0.04, 0.354), (0.069, 0.362), (0.086, 0.383), (0.198, 0.388)],
        "587c75",
        5,
    )
    for z in [0.674, 0.712]:
        m.lathe((cx, cy, 0), [(z, 0.410), (z + 0.014, 0.410), (z + 0.017, 0.406)], "597e76", 5)
    # Each utensil has its own head and stem geometry.
    for X, Y, Z, theta, w in [(3.14, -1.74, 1.56, -0.37, 0.158), (3.62, -1.89, 1.80, 0.18, 0.142)]:
        m.sweep(
            [(cx, -1.75, 0.19, 0.051), ((cx + X) / 2, Y, 0.98, 0.036), (X, Y, Z - 0.15, 0.050)],
            "ae8052",
            2,
        )
        m.frame((X, Y, Z), rot(0.14, theta, 0.10))
        th = np.arange(40) * 2 * pi / 40
        rr = np.array([0.001, 0.61, 0.88, 1, 0.97, 0.77, 0.51, 0.01])[:, None]
        depth = np.array([-0.084, -0.067, -0.04, 0, 0.027, 0.020, -0.018, -0.05])[:, None]
        m.grid(
            np.stack(
                np.broadcast_arrays(
                    rr * w * np.cos(th) * (1 + 0.20 * np.sin(th)), depth, 0.226 * rr * np.sin(th)
                ),
                -1,
            ),
            "b98c60",
            2,
        )
        m.frame()
    # Little balloon whisk with dark turned handle, visibly open wire loops.
    m.frame((3.46, -1.62, 1.40), rot(0.12, -0.16, -0.30))
    m.lathe(
        (0, 0, 0),
        [
            (-0.98, 0.001),
            (-0.965, 0.052),
            (-0.56, 0.054),
            (-0.506, 0.036),
            (-0.30, 0.027),
            (-0.288, 0.020),
        ],
        "805b41",
        2,
        segs=24,
    )
    for j in range(5):
        a = j * pi / 5
        P = []
        for u in np.linspace(0, 1, 16):
            r = 0.126 * sin(pi * u) ** 0.72
            P.append(
                [
                    r * cos(a) * cos(pi * u),
                    r * sin(a) * cos(pi * u),
                    -0.30 + 0.57 * sin(pi * u) ** 1.33,
                    0.010,
                ]
            )
        # continuous loop, two sides meeting at the low ferrule
        ridge(m, P, "9f9e90", 6)
    m.frame()
    # Low, folded flour-sack towel and a small dish of unpitted cherries on the left.
    xc, yc = -3.66, -1.10
    for fold in range(3):
        x, y = np.meshgrid(np.linspace(-0.75, 0.75, 39), np.linspace(-0.44, 0.44, 49))
        X = x + xc + 0.047 * np.sin(6 * y + fold) + fold * 0.015
        Y = y + yc + fold * 0.022
        Z = (
            0.026
            + fold * 0.041
            + 0.018 * np.cos(7 * x + 2 * y)
            + 0.014 * np.sin(14 * y + fold) * np.exp(-(((x + 0.6) / 0.29) ** 2))
        )
        C = np.empty((48, 38, 3))
        C[:] = rgb("d2c7ad")
        for k in range(38):
            if k in (3, 5, 6, 30, 32, 33):
                C[:, k] = rgb("6f8d8a")
        m.grid(np.stack([X, Y, Z], -1), C, 9, False)
    m.lathe(
        (xc, yc, 0.115),
        [
            (0, 0.01),
            (0, 0.23),
            (0.025, 0.25),
            (0.042, 0.28),
            (0.078, 0.362),
            (0.161, 0.47),
            (0.19, 0.482),
            (0.21, 0.48),
            (0.215, 0.445),
            (0.174, 0.429),
            (0.076, 0.28),
            (0.06, 0.02),
        ],
        "c1b797",
        5,
    )
    for k, (dx, dy, h) in enumerate(
        [(-0.19, -0.05, 0.34), (0.07, 0.12, 0.33), (0.213, -0.104, 0.333), (-0.026, -0.17, 0.382)]
    ):
        xx, yy = xc + dx, yc + dy
        m.blob(
            (xx, yy, h),
            (0.164, 0.155, 0.148),
            ["8e3542", "a94746", "742d3b", "aa4844"][k],
            (0.08, 0.12 * k, 0),
            mat=3,
            n=32,
        )
        ridge(
            m,
            [
                (xx, yy, h + 0.126, 0.016),
                (xx + 0.026, yy, h + 0.19, 0.011),
                (xx + 0.085, yy - 0.035, h + 0.312, 0.008),
                (xx + 0.099, yy - 0.025, h + 0.35, 0.007),
            ],
            "6f6745",
            2,
        )
