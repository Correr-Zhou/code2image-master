"""Editable drawing coordinates. World x points right, y down, and z toward the viewer."""

from math import sin, cos, pi, radians, hypot, exp


def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def unit(v):
    n = hypot(*v)
    return tuple(x / n for x in v)


def cubic(a, b, c, d, t):
    return mix(mix(mix(a, b, t), mix(b, c, t), t), mix(mix(b, c, t), mix(c, d, t), t), t)


def curve(nodes, t):
    n = (len(nodes) - 1) // 3
    f = max(0, min(t, 1)) * n
    i = min(n - 1, int(f))
    return cubic(*nodes[3 * i : 3 * i + 4], f - i)


def sample(f, a=0, b=1, n=60):
    return [f(a + (b - a) * i / n) for i in range(n + 1)]


def smooth(points):
    out = [points[0]]
    for i, (a, b) in enumerate(zip(points, points[1:])):
        p = points[max(0, i - 1)]
        q = points[min(i + 2, len(points) - 1)]
        out.extend(
            [
                add(a, tuple(x / 6 for x in sub(b, p))),
                sub(b, tuple(x / 6 for x in sub(q, a))),
                b,
            ]
        )
    return out


# Dorsal and ventral body contours from lips to caudal peduncle.
upper = [
    (214, 343),
    (211, 333),
    (250, 331),
    (302, 284),
    (352, 237),
    (408, 217),
    (465, 215),
    (536, 210),
    (579, 222),
    (635, 246),
    (690, 269),
    (738, 287),
    (785, 281),
    (850, 277),
    (882, 231),
    (903, 205),
]
lower = [
    (216, 351),
    (225, 361),
    (244, 352),
    (299, 411),
    (351, 458),
    (418, 479),
    (464, 473),
    (530, 468),
    (585, 446),
    (638, 422),
    (699, 397),
    (759, 350),
    (800, 327),
    (862, 296),
    (891, 245),
    (925, 220),
]


def flank(u, v):
    return mix(curve(upper, u), curve(lower, u), v)


def cheek(v):
    return 0.246 + 0.055 * sin(pi * v) - 0.031 * v


def body_depth(x, y):
    return (
        45
        + 34 * exp(-(((x - 415) / 270) ** 2) - ((y - 345) / 145) ** 2)
        + 22 * sin((x - 225) / 680 * pi * 1.4)
    )


# Each lobe has a pair of longitudinal rails. Fin roots overlap the opaque body.
lobes = {
    "upper-tail": (
        [
            (889, 234),
            (914, 197),
            (900, 166),
            (888, 141),
            (872, 110),
            (846, 89),
            (837, 67),
        ],
        [
            (925, 231),
            (957, 200),
            (956, 166),
            (936, 135),
            (904, 99),
            (866, 77),
            (837, 67),
        ],
    ),
    "lower-tail": (
        [
            (895, 223),
            (935, 190),
            (964, 159),
            (1008, 150),
            (1054, 140),
            (1084, 129),
            (1107, 110),
        ],
        [
            (917, 237),
            (955, 241),
            (999, 215),
            (1025, 185),
            (1051, 159),
            (1093, 137),
            (1107, 110),
        ],
    ),
    "pectoral": (
        [
            (344, 369),
            (375, 368),
            (400, 398),
            (425, 421),
            (452, 447),
            (477, 457),
            (499, 458),
        ],
        [
            (345, 384),
            (361, 438),
            (392, 471),
            (424, 474),
            (453, 480),
            (482, 469),
            (499, 458),
        ],
    ),
    "pelvic": (
        [(474, 450), (508, 459), (548, 508), (590, 512)],
        [(465, 459), (485, 508), (535, 535), (590, 512)],
    ),
    "anal": (
        [(646, 407), (668, 412), (697, 425), (729, 412)],
        [(636, 419), (666, 451), (704, 439), (729, 412)],
    ),
}


def lobe(k, u, v):
    a, b = lobes[k]
    return mix(curve(a, u), curve(b, u), v)


dorsal_outer = smooth(
    [
        (390, 236),
        (423, 213),
        (451, 177),
        (491, 133),
        (527, 106),
        (522, 128),
        (543, 146),
        (565, 135),
        (561, 152),
        (581, 164),
        (605, 151),
        (601, 166),
        (625, 179),
        (649, 165),
        (644, 182),
        (660, 190),
        (681, 174),
        (675, 192),
        (660, 229),
        (646, 263),
    ]
)
dorsal_root = [(390, 242), (444, 220), (558, 228), (646, 263)]


def dorsal(u, v):
    return mix(curve(dorsal_root, u), curve(dorsal_outer, u), v)


flow = [
    (-165, 73),
    (68, 76),
    (68, 206),
    (153, 262),
    (204, 300),
    (180, 389),
    (219, 451),
    (245, 503),
    (344, 562),
    (448, 585),
    (558, 625),
    (721, 655),
    (835, 606),
    (941, 567),
    (999, 459),
    (1066, 361),
    (1133, 266),
    (1222, 251),
    (1341, 257),
]


def current(t, d=0):
    p = curve(flow, t)
    dx, dy = unit(sub(curve(flow, min(1, t + 0.0003)), curve(flow, max(0, t - 0.0003))))
    return (p[0] - dy * d, p[1] + dx * d)


school = [
    (0.332, 18, 43),
    (0.340, -13, 45),
    (0.368, 22, 49),
    (0.387, -28, 66),
    (0.431, -9, 79),
    (0.451, 29, 49),
    (0.477, -10, 73),
    (0.536, 2, 94),
    (0.543, 44, 61),
    (0.579, -27, 77),
    (0.612, 17, 67),
    (0.652, -12, 86),
    (0.675, 26, 69),
    (0.714, -13, 77),
    (0.746, 16, 61),
    (0.756, -25, 51),
    (0.810, -3, 66),
    (0.842, 15, 48),
    (0.892, -2, 43),
]


def camera(p, z, settings):
    x, y = p
    x -= 640
    y -= 360
    a, b, c = map(radians, (settings["yaw"], settings["elevation"], settings["roll"]))
    xp = x * cos(a) - z * sin(a)
    zp = x * sin(a) + z * cos(a)
    yp = y * cos(b) - zp * sin(b)
    ox, oy = settings["offset"]
    s = settings["zoom"]
    return (
        640 + ox + s * (xp * cos(c) - yp * sin(c)),
        360 + oy + s * (xp * sin(c) + yp * cos(c)),
    )
