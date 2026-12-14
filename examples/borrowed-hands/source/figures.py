"""The two conservators, reconstructed around the supported bone and the solved joints."""

from drawing import *


def patch(g, points, col, line=None, material="cloth", angle=-51, depth=21, width=0.8):
    g.shape(points, col, line, width, True, material, angle, depth)


def line(g, points, col, width=0.9):
    g.stroke(points, col, width)


def turn(g, chain, t_values, widths):
    """A bent limb's two continuous contours. Width stations are in scene units."""
    q = g.view(chain)
    root, joint, end = q
    pre, post = unit(joint - root), unit(end - joint)
    center = []
    normals = []
    for t in t_values:
        if t <= 1:
            p = root + (joint - root) * t
        else:
            p = joint + (end - joint) * (t - 1)
        u = unit(
            pre * (1 - np.clip((t - 0.83) / 0.34, 0, 1))
            + post * np.clip((t - 0.83) / 0.34, 0, 1)
        )
        center.append(p)
        normals.append(V(-u[1], u[0]))
    c, n = np.array(center), np.array(normals)
    widths = np.asarray(widths) * 1.12
    return np.concatenate(
        (c + n * widths[:, 0, None], (c - n * widths[:, 1, None])[::-1])
    )


def section(g, chain, t):
    p = g.view(chain)
    a, b = (p[0], p[1]) if t <= 1 else (p[1], p[2])
    if t > 1:
        t -= 1
    u = unit(b - a)
    return a + (b - a) * t, V(-u[1], u[0]), u


def crease(g, chain, t, side, drift, ink):
    c, n, u = section(g, chain, t)
    start = c + n * side
    mid = c + n * side * 0.58 + u * drift * 0.48
    end = c - n * side * 0.38 + u * drift
    g.shape(
        [start, mid + u * 1.2, end, mid - u * 0.98],
        ink + 7,
        None,
        curve=True,
        mat="cloth",
        angle=68,
        depth=5,
    )
    line(g, [start, mid, end], ink, 0.65)
    line(g, [start + u * 1.1, mid + u * 2.1, end + u * 0.45], ink + 30, 0.6)


def hand_world(g, anchor, side="wait", idx=0):
    x, y, z = anchor
    d = 1 if side == "bear" else -1

    def P(pts):
        return g.plane([(x + d * a, y + b) for a, b in pts], z + 1)

    def S(pts, c, edge=None):
        patch(g, P(pts), c, edge, "skin", -39, 15, 0.55)

    def L(pts, c, w=0.65):
        line(g, P(pts), c, w)

    if side == "bear":
        S(
            [
                (-5, -4),
                (0, -6),
                (5, -8),
                (8, -14),
                (13, -19),
                (15, -20),
                (16, -18),
                (13, -12),
                (11, -6),
                (16, -8),
                (22, -12),
                (24, -12),
                (23, -5),
                (17, 1),
                (8, 5),
                (2, 5),
                (-4, 3),
            ],
            (191, 209)[idx],
            98,
        )
        L([(-2, 2), (4, 1), (8, -2), (11, -7)], 142)
    else:
        # The radial thumb and the pads of four separately bent, supinated fingers.
        tilt = (-0.03, 0.18)[idx]

        def bent(pts):
            return [(a, b - tilt * a) for a, b in pts]

        def digit(pts, w, col):
            Q = P(bent(pts))
            g.shape(ribbon(Q, w), col, 102, 0.45, False, "skin", -30, 9)

        S(
            bent(
                [
                    (-4, -5),
                    (2, -6),
                    (6, -9),
                    (7, -14),
                    (10, -19),
                    (13, -20),
                    (14, -18),
                    (12, -13),
                    (11, -8),
                    (16, -8),
                    (20, -9),
                    (23, -8),
                    (22, -4),
                    (17, -1),
                    (8, 4),
                    (2, 5),
                    (-4, 3),
                ]
            ),
            199 + idx * 13,
            98,
        )
        for k in [3, 2, 1, 0]:
            extent = [25, 29, 27, 23][k]
            lift = [-11, -13, -12, -9][k] + (2 if idx == 0 else 0)
            digit(
                [
                    (11 + k * 0.6, -3 + k * 0.55),
                    (17, -5 + k * 0.25),
                    (extent - 5, lift + 4),
                    (extent - 1, lift + 1),
                    (extent, lift - 2),
                ],
                [2.5, 2.1, 1.68, 1.35, 0.65],
                (209 if idx else 193) - k * 3,
            )
        L(bent([(0, 0), (5, -1), (9, -4), (13, -5)]), 152)
        L(bent([(7, 2), (12, 0), (15, -2)]), 161, 0.45)


def gripping_fingers(g):
    for idx, anchor in enumerate([(661, 468, -4), (600, 448, 54)]):
        x, y, z = anchor
        val = 198 + idx * 13
        # Uneven contact arcs around two different cross sections.
        # Fingertips at the proximal end flatten toward the viewer; the slimmer
        # far end allows a deeper curl of the middle and index fingers.
        specs = (
            [
                (0, 3.4, 8.2, 1.3),
                (3.6, 3.8, 10.4, 0.4),
                (7.4, 3.5, 10.0, -0.6),
                (11.0, 2.65, 7.7, -0.8),
            ]
            if idx
            else [
                (-0.6, 3.2, 7.5, 1.1),
                (2.7, 3.55, 10.7, 0.2),
                (6.6, 3.67, 12.1, -0.35),
                (10.3, 2.9, 9.5, -1.1),
            ]
        )
        g.ln(
            [(x + 1, y + 0.6), (x + 6, y - 2.9), (x + 13, y - 5.6), (x + 19, y - 9.1)],
            z + 4,
            67,
            1.8,
        )
        for k, (dx, bw, h, dy) in enumerate(specs):
            ax = x + dx + 1.7
            by = y + dy
            pts = [
                (ax, by + 2),
                (ax + bw * 0.63, by + 2.6),
                (ax + bw + 1, by + 0.8),
                (ax + bw + 2.1, by - 2.7),
                (ax + bw + 2.2, by - h * 0.66),
                (ax + bw + 3.0, by - h + 0.8),
                (ax + bw + 2.5, by - h - 0.65),
                (ax + bw + 0.9, by - h - 1.0),
                (ax + bw - 0.15, by - h + 0.2),
                (ax + bw - 1.2, by - h * 0.63),
                (ax + 1.55, by - 2.0),
            ]
            g.poly(pts, z + 5, val - 1.4 * k, 97, 0.60, mat="skin", angle=74, depth=13)
            g.ln([(ax + 2.3, by - 3.2), (ax + bw + 1.3, by - 2.65)], z + 6, 146, 0.45)
            g.ln(
                [(ax + bw + 0.5, by - h + 1.3), (ax + bw + 1.9, by - h + 1.9)],
                z + 6,
                174,
                0.36,
            )


def limb_arm(g, ch, idx, giver):
    r, j, t = ch
    base = (176 if giver else 140) + (9 if idx else -15)
    # Bare forearm tapers continuously into the wrist.
    ts = [0.85, 0.97, 1.10, 1.26, 1.52, 1.78, 1.92, 2.04]
    patch(
        g,
        turn(
            g,
            ch,
            ts,
            [
                (9, 8),
                (10, 9),
                (10.4, 9.9),
                (9.9, 10.6),
                (8.1, 8.4),
                (5.4, 5.9),
                (4.6, 4.3),
                (4.1, 4.4),
            ],
        ),
        191 + idx * 12,
        104,
        "skin",
        36,
        21,
    )
    hand_world(g, t, "bear" if giver else "wait", idx)
    ts = [-0.105, 0.025, 0.24, 0.48, 0.69, 0.85, 0.97, 1.04, 1.15, 1.21]
    widths = [
        (7, 8),
        (15, 15),
        (17, 15),
        (14.4, 15),
        (14.7, 12.5),
        (12, 13.6),
        (12.8, 12.5),
        (11.5, 11.8),
        (12.2, 12.3),
        (10.3, 10.2),
    ]
    patch(
        g,
        turn(g, ch, ts, widths),
        base,
        102 if giver else 79,
        "cloth",
        52 if giver else 73,
        25,
    )
    # Rolled sleeves have an elliptical edge across the arm, not a cut across the elbow.
    patch(
        g,
        turn(
            g,
            ch,
            [1.07, 1.12, 1.20, 1.27],
            [(11.9, 11.7), (12.6, 12.3), (12, 12), (10.8, 10.2)],
        ),
        base + 15,
        106,
        "cloth",
        22,
        16,
        0.7,
    )
    if g.formal:
        for s, d, k in [
            (0.24, 10, 3),
            (0.66, -10, -5),
            (0.82, 10, 5),
            (0.94, 9, 4),
            (1.16, 8, 1),
        ]:
            crease(g, ch, s, d, k, base - 40)
        c, n, u = section(g, ch, 1.33)
        b, m, h = section(g, ch, 1.91)
        line(g, [c + n * 6, c + (b - c) * 0.43 + n * 3, b + m * 2], 155 + idx * 11, 0.7)


def shoe(g, end, giver, near):
    x, y, z = end
    d = 1 if giver else -1

    def P(pts):
        return g.plane([(x + d * a, y + b) for a, b in pts], z + 2)

    patch(
        g,
        P(
            [
                (-10, -7),
                (-4, -9),
                (7, -7),
                (9, -3),
                (13, 0),
                (21, 2),
                (25, 5),
                (25, 8),
                (21, 10),
                (4, 11),
                (-11, 10),
                (-12, 5),
            ]
        ),
        83 + near * 9,
        61,
        "shoe",
        12,
        18,
    )
    patch(
        g,
        P(
            [
                (-12, 7),
                (0, 8),
                (10, 8.5),
                (25, 6),
                (25, 9),
                (21, 11),
                (3, 12),
                (-11, 11),
            ]
        ),
        66,
        62,
        "shoe",
        0,
        8,
    )
    if g.formal:
        for i in range(3):
            line(
                g,
                P([(4 + i * 2, -4 + i * 1.25), (10 + i * 2, -3 + i)]),
                164 - i * 4,
                0.8,
            )
        line(g, P([(13, 2), (17, 4), (19, 7)]), 117, 0.7)


def leg(g, ch, near, giver):
    col = (117 if giver else 119) + near * 13
    ts = [
        -0.08,
        0.12,
        0.32,
        0.59,
        0.78,
        0.95,
        1.04,
        1.19,
        1.36,
        1.60,
        1.78,
        1.88,
        1.96,
        2.03,
    ]
    widths = [
        (18, 20),
        (20, 20),
        (18, 18),
        (16, 17),
        (15.3, 14),
        (14, 14.5),
        (14.2, 12.8),
        (12.5, 14),
        (13.3, 13.7),
        (10.3, 12),
        (9.3, 10.3),
        (10.7, 10.9),
        (9.7, 11),
        (9.9, 10),
    ]
    patch(g, turn(g, ch, ts, widths), col, 79, "cloth", 74, 27)
    if g.formal:
        for t, d, dr in [
            (0.21, -14, 15),
            (0.74, 14, 7),
            (0.89, -13, -6),
            (1.05, 11, 4),
            (1.19, -12, 7),
            (1.77, 9, 5),
            (1.89, -9, 3),
            (1.95, 8, 3),
        ]:
            crease(g, ch, t, d, dr, col - 32)
        p1, n, u = section(g, ch, 0.19)
        p2, m, v = section(g, ch, 0.87)
        line(g, [p1 + n * 13, (p1 + p2) * 0.5 + n * 12, p2 + m * 11], col - 16, 0.7)
    shoe(g, ch[2], giver, near)


def portrait(g, x, y, z, d, tilt, older):
    def P(pts):
        return g.plane(
            [
                (
                    x + d * (a * cos(tilt) - b * sin(tilt)),
                    y + a * sin(tilt) + b * cos(tilt),
                )
                for a, b in pts
            ],
            z,
        )

    def S(pts, c, linecol=None, mat="skin", angle=-42, depth=19):
        patch(g, P(pts), c, linecol, mat, angle, depth, 0.63)

    def L(pts, c, w=0.7):
        line(g, P(pts), c, w)

    if older:
        S(
            [(-20, -12), (-27, -12), (-33, -6), (-31, 2), (-27, 5), (-19, 6), (-16, 3)],
            101,
            78,
            "hair",
            -23,
        )
    S(
        [
            (-19, -13),
            (-14, -23),
            (1, -26),
            (12, -20),
            (16, -14),
            (17, -9),
            (18, -6),
            (16.6, -3),
            (18, 0),
            (23, 5),
            (23.5, 6.8),
            (21.2, 8.2),
            (18.7, 8.2),
            (18, 10.5),
            (19, 11.9),
            (17.7, 13.1),
            (18.1, 14.4),
            (16, 15.2),
            (16, 18),
            (14.5, 20.2),
            (10, 21),
            (3, 19.8),
            (-3, 17),
            (-14, 9),
            (-19, 1),
        ],
        203,
        100,
    )
    # Trapezoidal cheek plane and the bony lower orbital rim.
    S(
        [
            (-13, -5),
            (-2, -10),
            (8, -7),
            (9, -2),
            (6, 4),
            (1, 8),
            (-1, 14),
            (-7, 12),
            (-14, 5),
        ],
        184,
        None,
    )
    S(
        [(7, -7), (14, -7), (17, -4), (14, -2), (10, -2), (7, 0), (6, -2)],
        163,
        None,
        depth=9,
    )
    hair = 104 if older else 59
    h = [
        (-15, 13),
        (-23, 1),
        (-25, -9),
        (-22, -20),
        (-16, -26),
        (-5, -28),
        (3, -27),
        (11, -23),
        (16, -17),
        (16, -12),
        (11, -13),
        (7, -16),
        (4, -12),
        (-2, -10),
        (-7, -4),
        (-9, 5),
        (-13, 4),
    ]
    if not older:
        h[3:9] = [
            (-24, -17),
            (-20, -24),
            (-15, -26),
            (-12, -29),
            (-6, -28),
            (-1, -30),
            (4, -28),
            (9, -27),
            (14, -22),
            (18, -20),
            (18, -15),
        ]
    S(h, hair, 77, "hair", -58, 24)
    S([(-13, 1), (-12, -3), (-8, -4), (-5, -2), (-5, 2), (-8, 7), (-11, 7)], 193, 121)
    if g.formal:
        L([(-11, 3), (-11, 0), (-8, -1), (-7, 1), (-10, 3), (-9, 5)], 132, 0.7)
        L([(7, -5), (10, -6), (14, -5.9), (16, -5)], 85, 1.25)
        L([(8, -2.6), (11, -2.2), (14, -2.7), (15.8, -3.1)], 83, 0.8)
        L([(12.9, -2.5), (13.4, -1.5)], 58, 1.15)
        L([(15, -1), (16.3, 1.5), (18.4, 4.5)], 153, 0.6)
        L([(18, 7.7), (19.2, 6.8), (21, 7)], 101, 0.65)
        L([(14, 12.1), (16.4, 12.5), (18.6, 12)], 96, 0.8)
        L([(10, 17.4), (13.5, 17), (15, 16.2)], 151, 0.55)
        L([(-1, 14), (4, 17), (9, 18.4)], 169, 0.55)
        if older:
            for i in range(3):
                L(
                    [
                        (5 + i * 0.45, -12 - i * 1.8),
                        (10, -11 - i * 1.6),
                        (13.8, -10 - i * 1.4),
                    ],
                    162,
                    0.45,
                )
            L([(15, 7.8), (13.2, 9.6), (12.9, 12.6)], 147, 0.63)
            L([(5, 0), (8, 1.1), (11, 1.4)], 145, 0.55)
        for i in range(19 if older else 29):
            t = i / (18 if older else 28)
            if older:
                pts = [
                    (10 - 23 * t, -21 - 4 * sin(pi * t)),
                    (3 - 22 * t, -19 + 3 * t),
                    (-8 - 13 * t, -11 + 7 * t),
                    (-17 - 3 * t, -2 + 8 * t),
                ]
            else:
                pts = [
                    (13 - 29 * t, -20 - 4 * sin(pi * t)),
                    (12 - 30 * t, -22 + 4 * t),
                    (7 - 29 * t, -17 + 5 * t),
                    (4 - 26 * t, -15 + 8 * t),
                ]
            L(pts, hair + (26 if i % 3 else -17), 0.55)


def torso(g, giver):
    z = 32 if giver else 38

    def S(p, c, e=None, mat="cloth", ang=56, dep=24):
        g.poly(p, z, c, e, 0.8, mat=mat, angle=ang, depth=dep)

    def L(p, c, w=0.9):
        g.ln(p, z + 1, c, w)

    if giver:
        # Yoke follows the pitched shoulder. The shirt hangs over a trouser waistband.
        S(
            [
                (485, 514),
                (490, 491),
                (499, 474),
                (511, 453),
                (519, 437),
                (529, 420),
                (541, 410),
                (554, 405),
                (568, 405),
                (575, 415),
                (576, 429),
                (566, 452),
                (553, 472),
                (546, 490),
                (538, 507),
                (539, 521),
                (529, 525),
                (508, 524),
                (494, 522),
            ],
            167,
            95,
        )
        S(
            [
                (487, 507),
                (503, 511),
                (521, 512),
                (540, 508),
                (539, 517),
                (519, 522),
                (501, 521),
                (486, 517),
            ],
            88,
            76,
            "shoe",
            7,
            13,
        )
        S(
            [
                (543, 412),
                (550, 399),
                (554, 385),
                (570, 389),
                (584, 396),
                (575, 406),
                (569, 417),
                (558, 424),
            ],
            183,
            117,
            "skin",
        )
        S(
            [(539, 410), (548, 401), (553, 404), (561, 415), (555, 425), (548, 421)],
            208,
            103,
        )
        S([(562, 415), (573, 404), (579, 406), (574, 416), (566, 423)], 182, 99)
        if g.formal:
            L([(562, 423), (553, 445), (545, 462), (538, 485), (531, 506)], 108, 1.15)
            for x, y in [(558, 433), (549, 452), (541, 472), (534, 494)]:
                L([(x, y), (x + 0.7, y + 1.1)], 84, 1.3)
            for p in [
                [(499, 482), (509, 481), (522, 474)],
                [(494, 498), (505, 495), (520, 486)],
                [(491, 503), (510, 503), (523, 497)],
                [(531, 430), (539, 433), (548, 432)],
            ]:
                L(p, 130, 0.85)
            S([(498, 510), (502, 511), (500, 521), (496, 521)], 146, 110)
    else:
        S(
            [
                (714, 678),
                (717, 659),
                (717, 635),
                (718, 609),
                (715, 582),
                (715, 560),
                (723, 546),
                (737, 540),
                (749, 543),
                (759, 552),
                (767, 568),
                (768, 592),
                (773, 621),
                (777, 642),
                (784, 663),
                (785, 678),
                (769, 685),
                (746, 682),
                (733, 685),
            ],
            106,
            70,
            ang=69,
        )
        S(
            [
                (728, 550),
                (725, 534),
                (715, 525),
                (709, 514),
                (726, 508),
                (739, 514),
                (739, 526),
                (746, 543),
                (748, 551),
            ],
            172,
            98,
            "skin",
        )
        S(
            [
                (719, 547),
                (726, 536),
                (737, 540),
                (747, 545),
                (752, 552),
                (737, 557),
                (725, 555),
            ],
            162,
            94,
        )
        S([(720, 550), (724, 551), (729, 557), (726, 574), (719, 580)], 144, 95)
        if g.formal:
            L([(728, 556), (726, 583), (725, 607), (725, 641), (723, 675)], 76, 1.2)
            S(
                [(742, 615), (767, 612), (769, 639), (759, 648), (746, 645)],
                112,
                80,
                ang=61,
            )
            L([(744, 620), (754, 620), (768, 617)], 164, 0.8)
            for p in [
                [(741, 562), (750, 564), (761, 573)],
                [(735, 595), (753, 603), (768, 605)],
                [(738, 604), (752, 610), (765, 608)],
                [(721, 667), (738, 659), (750, 656)],
                [(764, 656), (771, 660), (778, 663)],
                [(721, 677), (744, 676), (760, 677), (780, 671)],
            ]:
                L(p, 79, 0.9)
            for x, y in [(727, 573), (726, 596), (725, 619), (724, 648)]:
                L([(x, y), (x + 0.5, y + 1)], 177, 1.7)


def figure(g, who):
    giver = who == "giver"
    hip, r, legs, arms = pose(g, who)
    for i, ch in enumerate(legs):
        leg(g, ch, i, giver)
    limb_arm(g, arms[0], 0, giver)
    torso(g, giver)
    if giver:
        portrait(g, 568, 374, 38, 1, 0.31, True)
    else:
        portrait(g, 720, 509, 42, -1, -0.43, False)
    limb_arm(g, arms[1], 1, giver)
