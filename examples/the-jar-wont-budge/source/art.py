"""The Jar Won't Budge • Original puppet and miniature kitchen geometry."""

from model import *
import details

GRAY = "88898a"
LIGHT = "a4a39c"
DARK = "333036"
PAW = "454046"
CREAM = "efe2c7"
MUZZLE = "d9cbb1"
JX, JY = 0.99, 0.52
HEAD = np.array([-0.11, 0.10, 2.67])
HEAD_R = rot(-0.305, 0.205, -0.24)
FEET = [(-1.40, 0.32), (-0.16, -0.19)]


def head_surface(a, v):
    a, v = np.broadcast_arrays(a, v)
    cv = np.cos(v)
    sv = np.sin(v)
    x = np.sin(a) * cv * (1.0 - 0.18 * sv + 0.10 * np.exp(-(((sv + 0.23) / 0.32) ** 2)))
    y = np.cos(a) * cv * (0.626 - 0.045 * sv)
    return np.stack([x, y, sv * 0.79], axis=-1)


def head_point(side, a, v, d=0):
    a = side * a
    p = head_surface(a, v)
    n = unit(np.cross(head_surface(a + 0.001, v) - p, head_surface(a, v + 0.001) - p)) * -1
    return p + n * d


def facial_disc(m, side, scale, offset, color):
    # Appliqué is pressed onto the curved cheek, with an irregular tapered outside edge.
    nr = 10
    na = 52
    theta = np.arange(na) * 2 * pi / na
    r = np.linspace(0.001, 1, nr)[:, None]
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    a = 0.73 + scale * (0.655 * x + 0.05 * y)
    v = 0.015 + scale * (0.338 * y - 0.155 * x - 0.07 * x * x + 0.045 * np.cos(theta * 3) * r**2)
    p = head_point(side, a, v)
    delta = head_point(side, a, v, 1) - p
    p += delta * (offset + 0.033 * (1 - r**2))[..., None]
    m.grid(p, color)


def make_head(m):
    m.frame(HEAD, HEAD_R)
    n = 72 if m.detail else 44
    a, v = np.meshgrid(
        np.arange(n) * 2 * pi / n, np.linspace(-pi / 2 + 0.0001, pi / 2 - 0.0001, n // 2 + 1)
    )
    p = head_surface(a, v)
    if m.detail:
        p = p * (1 + 0.008 * np.sin(a * 5 + v * 4)[..., None] * np.cos(v)[..., None] ** 2)
    m.grid(p, GRAY)
    for side in (-1, 1):
        # Triangular ear with rolled rim and recessed terracotta cup.
        ear = np.array([side * 0.61, -0.018, 0.54])
        er = rot(0.04, side * 0.43, -side * 0.10)
        th = np.arange(48) * 2 * pi / 48
        outline = np.stack(
            [0.292 * np.cos(th) * (1 - 0.53 * np.sin(th)), np.zeros_like(th), 0.407 * np.sin(th)], -1
        )
        rings = []
        for r, y in [
            (0.002, -0.14),
            (0.68, -0.12),
            (0.94, -0.048),
            (1, 0.042),
            (0.94, 0.114),
            (0.77, 0.13),
            (0.68, 0.067),
            (0.42, 0.044),
            (0.001, 0.043),
        ]:
            ring = outline * r
            ring[:, 1] = y
            rings.append(ring @ er.T + ear)
        E = np.array(rings)
        rows = np.array(
            [rgb(c) for c in [GRAY, GRAY, GRAY, CREAM, CREAM, "68605c", "a17570", "a17570"]]
        )[:, None, :]
        m.grid(E, rows)
        facial_disc(m, side, 1.10, 0.017, CREAM)
        facial_disc(m, side, 0.95, 0.042, DARK)
        pos = head_point(side, 0.52, 0.114, 0.051)
        orient = (0.02, side * 0.13, -side * 0.40)
        m.blob(pos, (0.185, 0.105, 0.168), "e6d7b7", orient)
        iris = pos + np.array([0.038, 0.074, -0.061])
        m.blob(iris, (0.102, 0.064, 0.108), "61412e", orient, mat=4)
        m.blob(iris + [0.013, 0.038, -0.012], (0.068, 0.045, 0.082), "211e21", orient, mat=4)
        m.blob(iris + [-0.008, 0.077, 0.030], (0.024, 0.014, 0.024), "fff3d4", mat=4, n=20)
        pts = []
        for a1, v1, rad in [
            (0.20, 0.22, 0.016),
            (0.33, 0.237, 0.060),
            (0.53, 0.318, 0.072),
            (0.74, 0.37, 0.055),
            (0.91, 0.332, 0.008),
        ]:
            xyz = head_point(side, a1, v1, 0.094)
            pts.append([*xyz, rad, rad * 0.83])
        m.sweep(pts, "5f5b59")
    # Lower jaw, mouth line and asymmetrical muzzle pads.
    m.blob((0.014, 0.505, -0.358), (0.376, 0.215, 0.20), "cdbba1", (0.04, 0.05, 0))
    m.blob((0.025, 0.651, -0.315), (0.31, 0.104, 0.120), "493735", (0.06, -0.06, 0))
    for s in (-1, 1):
        m.blob((s * 0.17, 0.57, -0.225), (0.304, 0.27, 0.219), MUZZLE, (0.13, s * 0.13, -s * 0.2))
    m.blob(
        (0.006, 0.794, -0.135),
        (0.182, 0.14, 0.119),
        "302c30",
        (0.10, 0, 0),
        lambda p: p
        * (
            np.stack(
                [0.94 + 0.27 * p[..., 2], np.ones_like(p[..., 2]), np.ones_like(p[..., 2])], axis=-1
            )
        ),
        mat=8,
    )
    m.frame()


def make_body(m):
    # Hip volume overlaps the two bent shanks, and tilts away from the grip.
    m.blob(
        (-0.77, -0.00, 1.265),
        (0.78, 0.54, 1.025),
        GRAY,
        (0.05, 0.50, -0.13),
        lambda p: p
        * np.stack([1 - 0.24 * p[..., 2], 1 - 0.14 * p[..., 2], np.ones_like(p[..., 2])], -1),
    )
    m.blob((-0.695, 0.31, 1.30), (0.603, 0.28, 0.779), "b8b4a7", (-0.13, 0.49, -0.11))
    for i, (x, y) in enumerate(FEET):
        s = (-1, 1)[i]
        m.sweep(
            [
                (x - s * 0.25, y - 0.1, 1.13, 0.05),
                (x - s * 0.10, y - 0.09, 0.79, 0.315),
                (x + s * 0.045, y + 0.015, 0.56, 0.266),
                (x, y, 0.28, 0.173),
                (x, y, 0.155, 0.16),
            ],
            GRAY,
        )
        # Flatten and widen plasticine where it bears on the board.
        m.blob(
            (x, y + 0.104, 0.17),
            (0.287, 0.37, 0.22),
            PAW,
            (0, 0, -s * 0.31),
            lambda p: np.stack(
                [p[..., 0] * (1 - 0.16 * p[..., 2]), p[..., 1], np.maximum(p[..., 2], -0.765)], -1
            ),
        )

    def band(t, a):
        v = t * 7.1 + 0.09 * np.sin(a + 0.4) + 0.06 * np.sin(a * 3 + 5 * t)
        mask = (np.mod(v, 2) < 1) * (t < 0.91)
        return np.where(mask[..., None], rgb("a5a096"), rgb("48444a"))

    m.sweep(
        [
            (-1.05, -0.35, 0.82, 0.053),
            (-1.42, -0.39, 0.82, 0.27),
            (-1.83, -0.32, 0.78, 0.31),
            (-2.22, -0.17, 0.86, 0.32),
            (-2.53, -0.08, 1.10, 0.30),
            (-2.67, 0.045, 1.43, 0.195),
            (-2.68, 0.07, 1.64, 0.074),
            (-2.65, 0.06, 1.71, 0.004),
        ],
        GRAY,
        band=band,
        subs=24 if m.detail else 10,
    )
    # Neck scarf wraps over the turning shoulder.
    m.blob((-0.368, 0.02, 2.034), (0.562, 0.448, 0.184), COLORS["neckerchief"], (0.09, 0.17, -0.13))


def jar(m):
    m.frame((JX, JY, 0))
    m.lathe(
        (0, 0, 0),
        [
            (0.012, 0.01),
            (0.012, 0.533),
            (0.026, 0.602),
            (0.063, 0.646),
            (0.12, 0.657),
            (0.25, 0.65),
            (1.19, 0.65),
            (1.27, 0.644),
            (1.32, 0.623),
            (1.395, 0.55),
            (1.415, 0.535),
            (1.5, 0.534),
            (1.5, 0.02),
        ],
        "922c3e",
        3,
    )
    m.lathe(
        (0, 0, 0),
        [
            (1.465, 0.002),
            (1.465, 0.581),
            (1.48, 0.604),
            (1.52, 0.611),
            (1.605, 0.605),
            (1.634, 0.59),
            (1.65, 0.55),
            (1.646, 0.001),
        ],
        "c29a4b",
        6,
    )
    m.frame()


def arms(m):
    # Far arm pushes round the lid while the near arm pulls against the jar wall.
    m.sweep(
        [
            (-0.46, -0.12, 1.72, 0.08),
            (-0.14, -0.03, 1.665, 0.233),
            (0.38, -0.095, 1.56, 0.199),
            (0.80, -0.20, 1.62, 0.161),
            (1.135, -0.125, 1.84, 0.186),
            (1.251, 0.065, 1.832, 0.169),
            (1.274, 0.335, 1.703, 0.125),
        ],
        GRAY,
    )
    m.sweep(
        [
            (-0.86, 0.16, 1.76, 0.07),
            (-0.973, 0.335, 1.63, 0.248),
            (-1.043, 0.53, 1.38, 0.224),
            (-1.04, 0.69, 1.13, 0.205),
            (-0.86, 0.752, 1.012, 0.186),
            (-0.44, 0.758, 0.967, 0.178),
            (-0.16, 0.755, 0.946, 0.146),
            (-0.06, 0.747, 0.943, 0.130),
        ],
        GRAY,
    )
    m.sweep(
        [
            (-0.17, 0.755, 0.949, 0.132),
            (-0.024, 0.751, 0.948, 0.139),
            (0.115, 0.713, 0.944, 0.162),
            (0.255, 0.648, 0.940, 0.174),
            (0.338, 0.575, 0.957, 0.129),
            (0.356, 0.515, 0.968, 0.069),
        ],
        PAW,
    )
    # Lower paw clamps the near quarter of the cylindrical wall; its fingers
    # spiral out of view around the far side. A raised thumb crosses the near wall.
    for i, (z, endpoint) in enumerate([(0.778, 2.502), (0.875, 2.321), (0.976, 2.414)]):
        # Each finger is formed in the jar's own cylindrical coordinates.
        # Flatten the inside of the pad on the near wall, then roll its visible
        # edge over the contact. Different wrap lengths keep the tips distinct.
        sections = smooth_path(
            [
                [3.54, 0.650, z - 0.039, 0.027, 0.045],
                [3.28, 0.665, z + 0.004, 0.069, 0.066],
                [3.06, 0.673, z + 0.018, 0.072, 0.071],
                [2.86, 0.682, z + 0.019, 0.07, 0.062],
                [endpoint + 0.17, 0.680, z + 0.031 - i * 0.009, 0.064, 0.061],
                [endpoint + 0.055, 0.679, z + 0.018 - i * 0.009, 0.060, 0.055],
                [endpoint, 0.675, z + 0.007 - i * 0.009, 0.043, 0.041],
                [endpoint - 0.032, 0.672, z + 0.002 - i * 0.009, 0.002, 0.003],
            ],
            6,
        )
        u = np.arange(36) * 2 * pi / 36
        angle, radius, height, depth, wide = [x[:, None] for x in sections.T]
        rr = np.maximum(0.651, radius + depth * np.cos(u))
        points = np.stack(
            np.broadcast_arrays(
                JX + rr * np.cos(angle), JY + rr * np.sin(angle), height + wide * np.sin(u)
            ),
            axis=-1,
        )
        m.grid(points, PAW)
    m.sweep(
        [
            (0.172, 0.718, 1.014, 0.080),
            (0.309, 0.749, 1.090, 0.096),
            (0.401, 0.818, 1.169, 0.082),
            (0.461, 0.886, 1.174, 0.069),
            (0.491, 0.935, 1.134, 0.058),
            (0.491, 0.943, 1.085, 0.006),
        ],
        PAW,
    )
    m.blob((1.29, 0.455, 1.677), (0.218, 0.204, 0.104), PAW, (0.12, 0.13, -0.24))
    # A radial fan of digits shortens as it stretches around the cap.
    for i, a in enumerate([0.43, 0.69, 0.94, 1.19]):
        ca, sa = cos(a), sin(a)
        coords = []
        for r, h, rr in [
            (0.27, 1.691, 0.07),
            (0.43, 1.698, 0.079),
            (0.55, 1.677, 0.075),
            (0.60, 1.618, 0.069),
            (0.613, 1.532 + 0.009 * i, 0.050),
            (0.593, 1.506 + 0.010 * i, 0.006),
        ]:
            coords.append([JX + r * ca, JY + r * sa, h, rr, rr * 0.80])
        m.sweep(coords, PAW)
    m.sweep(
        [
            (1.20, 0.43, 1.69, 0.065),
            (1.15, 0.35, 1.711, 0.082),
            (1.03, 0.32, 1.686, 0.066),
            (0.96, 0.328, 1.661, 0.012),
        ],
        PAW,
    )


def setting(m):
    m.box((0, -0.2, -0.20), (24, 9, 0.4), "b8885f")
    m.box((0, -4.0, 3.0), (25, 0.18, 9), "557d76", 7)
    m.box((0, -3.65, 2.56), (22, 0.65, 0.165), "785644")
    for x, z, r in [(-3.9, 2.67, 0.4), (-3.02, 2.67, 0.32), (2.65, 2.67, 0.30), (3.5, 2.67, 0.42)]:
        m.lathe(
            (x, -3.64, z - 0.027),
            [
                (0, 0.001),
                (0, 0.82 * r),
                (0.04, r),
                (0.38, r),
                (0.51, 0.93 * r),
                (0.56, 0.78 * r),
                (0.58, 0.76 * r),
                (0.59, 0.62 * r),
            ],
            "aa9e83",
            5,
        )
    m.lathe(
        (3.47, -1.74, 0),
        [
            (0, 0.02),
            (0, 0.373),
            (0.06, 0.42),
            (0.74, 0.445),
            (0.80, 0.475),
            (0.84, 0.47),
            (0.86, 0.407),
            (0.16, 0.34),
        ],
        "9eafa2",
        5,
    )
    for x, y, z, ang in [(3.30, -1.78, 1.67, -0.27), (3.68, -1.85, 1.8, 0.20)]:
        m.sweep(
            [(3.48, y, 0.27, 0.045), (x - 0.10 * ang, y, 1.10, 0.035), (x, y, z, 0.048)], "b18a60", 2
        )
        m.blob((x, y, z), (0.14, 0.07, 0.224), "be946b", (0, ang, 0), mat=2)


def build(detail=False):
    m = Model(detail)
    (details.kitchen if detail else setting)(m)
    make_body(m)
    make_head(m)
    arms(m)
    if detail:
        import sys

        assembly = sys.modules[__name__]
        details.head_finish(m, assembly)
        details.body_finish(m, assembly)
        details.vessel(m, assembly)
    else:
        jar(m)
    return m
