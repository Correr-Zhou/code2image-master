"""World-space design, shallow-water camera and native contours."""

import random, math
from math import sin, cos, pi
import numpy as np

ARTBOARD = (1200, 675)

GLASS = [
    (506, 400),
    (516, 377),
    (540, 354),
    (555, 342),
    (577, 344),
    (615, 359),
    (661, 385),
    (673, 399),
    (663, 423),
    (626, 444),
    (555, 480),
    (536, 476),
    (525, 456),
]
EAST_LEDGE = (
    [
        (642, 427),
        (647, 407),
        (681, 394),
        (690, 367),
        (728, 352),
        (760, 319),
        (801, 311),
        (824, 282),
        (869, 263),
        (914, 222),
        (970, 215),
        (1043, 160),
        (1200, 163),
        (1300, 1010),
        (823, 1020),
        (813, 825),
        (792, 789),
        (788, 744),
        (756, 721),
        (748, 692),
        (724, 662),
        (722, 626),
        (694, 602),
        (696, 564),
        (665, 545),
        (672, 514),
        (641, 495),
        (628, 464),
    ],
    47,
)
POLYP_LEDGE = (
    [
        (-110, 700),
        (21, 638),
        (67, 630),
        (104, 601),
        (165, 606),
        (190, 592),
        (235, 601),
        (264, 595),
        (300, 615),
        (332, 614),
        (351, 636),
        (381, 649),
        (396, 678),
        (392, 705),
        (357, 731),
        (355, 763),
        (310, 785),
        (302, 890),
        (-110, 897),
    ],
    19,
)
POLYPS = [(288, 649, 63, 0.35), (375, 691, 43, 0.6), (221, 699, 39, 0.85), (337, 751, 30, 0.65)]
POLYP_OFFSET = np.array([-52, -52])
BANK_OFFSET = np.array([-108, 61])
SHELLS = [
    (416, 507, 34, -0.7),
    (486, 578, 22, 2.4),
    (409, 586, 14, -0.35),
    (710, 182, 22, 0.5),
    (695, 205, 14, 0.9),
    (120, 506, 17, 2.3),
    (482, 557, 10, 0.4),
]
WEED = [
    (1022, 31, 1.94, 164, 4),
    (1023, 93, 2.68, 124, 3),
    (1124, 76, 1.59, 123, 4),
    (1018, 81, 3.11, 83, 3),
    (-72, 185, 0.30, 90, 3),
    (-113, 213, 0.75, 51, 2),
]


def cam(pts, z, v):
    p = np.asarray(pts, float)
    a, e, s, x, y = v
    a, e = np.radians([a, e])
    dx = p[..., 0] - 500
    dy = p[..., 1] - 400
    # Underwater rays have a smaller angle to the normal (Snell's law).
    scale = np.asarray(z)
    rise = scale * cos(e) + np.maximum(0, 17 - scale) * (
        cos(e) - sin(math.asin(cos(e) / 1.333)) * sin(e) / math.sqrt(1 - (cos(e) / 1.333) ** 2)
    )
    return np.stack(
        [
            ARTBOARD[0] / 2 + x + s * (dx * cos(a) - dy * sin(a)),
            ARTBOARD[1] / 2 + y + s * ((dx * sin(a) + dy * cos(a)) * sin(e) - rise),
        ],
        axis=-1,
    )


def wrack_curves(seeds):
    rr = random.Random(405)
    seg = []

    def branch(x, y, ang, ln, depth, w, phase):
        u = np.linspace(0, 1, 45)
        angle = ang + rr.uniform(-0.78, 0.78) * u + phase * np.sin(2 * pi * u) * 0.16
        step = np.column_stack([np.cos(angle), np.sin(angle)]) * ln / (len(u) - 1)
        p = np.vstack([[x, y], np.array([x, y]) + np.cumsum(step[:-1], 0)])
        n = np.column_stack([-np.sin(angle), np.cos(angle)])
        width = (
            (0.24 + 0.76 * np.sin(u * pi * 0.95) ** 0.8)
            * w
            * (1 + 0.15 * np.sin(15 * u + phase))
        )
        if depth == 0:
            width *= np.sin(pi * (0.01 + 0.985 * u)) ** 0.6
        seg.append((p, n, width, phase, depth))
        if depth:
            for sign in [-1, 1]:
                branch(
                    *p[-1],
                    angle[-1] + sign * rr.uniform(0.22, 0.65),
                    ln * rr.uniform(0.55, 0.78),
                    depth - 1,
                    w * rr.uniform(0.63, 0.81),
                    rr.uniform(-2, 2)
                )

    for x, y, a, l, d in seeds:
        branch(x, y, a, l, d, l * 0.095, rr.uniform(-2, 2))
    return seg


def layout():
    tongue = [
        (-210, 190),
        (-20, 221),
        (41, 215),
        (88, 246),
        (147, 239),
        (190, 264),
        (231, 268),
        (263, 285),
        (309, 281),
        (344, 302),
        (380, 298),
        (416, 321),
        (459, 321),
        (491, 337),
        (526, 333),
        (553, 345),
        (548, 365),
        (535, 383),
        (513, 404),
        (483, 410),
        (454, 430),
        (414, 424),
        (374, 443),
        (328, 427),
        (294, 441),
        (258, 426),
        (221, 434),
        (186, 409),
        (150, 414),
        (118, 389),
        (79, 396),
        (47, 368),
        (6, 367),
        (-52, 340),
        (-178, 343),
    ]
    bank = [
        (-210, -290),
        (408, -170),
        (356, -36),
        (319, 7),
        (279, 24),
        (250, 56),
        (214, 65),
        (181, 89),
        (147, 93),
        (121, 121),
        (88, 122),
        (61, 141),
        (23, 140),
        (-42, 168),
        (-178, 162),
    ]
    shelf, height = POLYP_LEDGE
    rocks = [
        (tongue, 34),
        EAST_LEDGE,
        (np.asarray(shelf) + POLYP_OFFSET, height),
        (np.asarray(bank) + BANK_OFFSET, 26),
    ]
    crowns = [(*([x, y] + POLYP_OFFSET), r, state) for x, y, r, state in POLYPS]
    return rocks, GLASS, WEED, crowns, SHELLS + [(226, 189, 17, 0.2), (259, 201, 11, 1.6)]
