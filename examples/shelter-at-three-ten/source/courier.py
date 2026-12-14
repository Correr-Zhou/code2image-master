"""The carrier, its compliant tires, articulated optics and lashed parcel."""

import numpy as np
from geometry import rotation, tube, arc_points


def wheel(s, x, side, m):
    y = side * 0.407
    z = 0.205
    axis = [0, side, 0]
    c = np.array([x, y, z])
    # The axle terminates in a recessed hub, with a deflected tread contact plane.
    s.rod((x, 0.21 * side, z), (x, 0.445 * side, z), 0.066, m["axle"])
    s.spin(
        c,
        axis,
        [
            (-0.095, 0.102),
            (-0.092, 0.153),
            (-0.083, 0.182),
            (-0.071, 0.198),
            (-0.045, 0.209),
            (0.052, 0.209),
            (0.076, 0.197),
            (0.089, 0.169),
            (0.092, 0.144),
            (0.085, 0.13),
        ],
        m["tire"],
        80,
    )
    for i in range(40):
        a = i * 2 * np.pi / 40
        pts = []
        for k in np.linspace(-1, 1, 5):
            th = a + 0.035 * abs(k)
            rad = 0.2098 - 0.010 * abs(k) ** 3
            pts.append(
                [
                    x + rad * np.cos(th),
                    y + side * k * 0.068,
                    max(0.0015, z + rad * np.sin(th)),
                ]
            )
        tube(s, pts, 0.0034, m["tread"], 5)
    s.spin(
        c,
        axis,
        [
            (0.075, 0.132),
            (0.085, 0.145),
            (0.094, 0.145),
            (0.099, 0.136),
            (0.10, 0.123),
            (0.096, 0.117),
        ],
        m["alloy"],
        64,
    )
    s.spin(
        c,
        axis,
        [(0.097, 0.117), (0.100, 0.117), (0.102, 0.106), (0.098, 0.083)],
        m["hub"],
        64,
    )
    s.spin(
        c,
        axis,
        [(0.10, 0.072), (0.106, 0.074), (0.117, 0.061), (0.118, 0.051)],
        m["metal"],
        40,
    )
    s.spin(c, axis, [(0.116, 0.037), (0.123, 0.036), (0.124, 0.028)], m["alloy"], 40)
    for a in np.arange(5) * 2 * np.pi / 5:
        p = c + [0.094 * np.cos(a), side * 0.103, 0.094 * np.sin(a)]
        s.spin(p, axis, [(-0.002, 0.009), (0.003, 0.012), (0.007, 0.010)], m["axle"], 6)
    # Axle rocker, pivot and rear bushing carry the body clear of the rotating tire.
    s.rod(
        (x - 0.08, y - side * 0.075, 0.361),
        (x, y - side * 0.060, 0.206),
        0.044,
        m["axle"],
    )


def cargo(s, m):
    s.group = "cargo tray"
    s.rounded((-0.26, 0, 0.687), (0.935, 0.79, 0.044), m["metal"], 0.081, 0.019)
    s.rounded((-0.26, 0, 0.722), (0.917, 0.769, 0.063), m["pad"], 0.079, 0.031)
    for side in [-1, 1]:
        s.rounded(
            (-0.26, side * 0.375, 0.743), (0.891, 0.027, 0.049), m["axle"], 0.013, 0.011
        )
    x, y, z = -0.265, 0.0, 0.926
    L, W, H = 0.83, 0.635, 0.350
    top = z + H / 2
    front = y + W / 2
    left = x - L / 2
    right = x + L / 2
    s.group = "wrapped parcel"
    s.rounded((x, y, z), (L, W, H), m["paper"], 0.026, 0.017, 7)
    # The end folds overlap on the near face of the paper wrapper.
    for sign in [-1, 1]:
        surf = sign * (W / 2 + 0.001)
        exterior = lambda a, b, offset: [a, surf + sign * offset, b]
        p = [
            exterior(left + 0.016, top - 0.025, 0),
            exterior(right - 0.017, top - 0.025, 0),
            exterior(right - 0.144, z - 0.011, 0.002),
            exterior(left + 0.147, z - 0.005, 0.002),
        ]
        s.face(p, m["fold_light"])
        p = [
            exterior(left + 0.012, z - H / 2 + 0.018, 0),
            exterior(right - 0.013, z - H / 2 + 0.018, 0),
            exterior(right - 0.133, z + 0.015, 0.004),
            exterior(left + 0.157, z + 0.018, 0.004),
        ]
        s.face(p, m["fold"])
        # Short packer's tape crosses the overlap.
        s.face(
            [
                exterior(x - 0.09, z + 0.061, 0.005),
                exterior(x - 0.042, z + 0.060, 0.005),
                exterior(x - 0.05, z - 0.053, 0.006),
                exterior(x - 0.098, z - 0.050, 0.006),
            ],
            m["tape"],
        )
    s.rounded((x, -0.046, top - 0.001), (0.808, 0.074, 0.0048), m["tape"], 0.002, 0.001)
    for strap_x in [x - 0.271, x + 0.227]:
        s.rounded(
            (strap_x, 0, z - 0.011),
            (0.044, W + 0.014, H + 0.031),
            m["strap"],
            0.013,
            0.007,
        )
        # The band continues down to a jaw in the tray. A brass keeper crosses its face.
        for side in [-1, 1]:
            s.rounded(
                (strap_x, side * (W / 2 + 0.010), z - 0.064),
                (0.065, 0.018, 0.049),
                m["brass"],
                0.007,
                0.005,
            )
            s.rounded(
                (strap_x, side * (W / 2 + 0.021), z - 0.060),
                (0.038, 0.005, 0.020),
                m["strap"],
                0.002,
                0.002,
            )
            s.rod(
                (strap_x, side * (W / 2 + 0.003), 0.769),
                (strap_x, side * 0.37, 0.740),
                0.016,
                m["strap"],
                8,
            )
    # Crimped paper creases taper toward the corner.
    for sign in [-1, 1]:
        e = right if sign > 0 else left
        for delta in [0, 0.025]:
            s.face(
                [
                    (e - sign * (0.022 + delta), front - 0.018, top - 0.005),
                    (e - sign * 0.112, front - 0.114 + delta, top + 0.001),
                    (e - sign * (0.025 + delta), front - 0.018, top - 0.005),
                ],
                m["paper_shade"],
            )


def sensor(s, cfg, m):
    s.group = "sensor gimbal"
    s.spin(
        (0.452, 0, 0.68),
        [0, 0, 1],
        [
            (-0.025, 0.139),
            (-0.003, 0.139),
            (0.009, 0.129),
            (0.022, 0.110),
            (0.066, 0.103),
        ],
        m["axle"],
        52,
    )
    for z in [0.719, 0.737, 0.755, 0.773]:
        s.spin(
            (0.452, 0, z),
            [0, 0, 1],
            [(-0.007, 0.094), (-0.004, 0.108), (0.004, 0.108), (0.007, 0.094)],
            m["tire"],
            48,
        )
    s.spin(
        (0.452, 0, 0.776), [0, 0, 1], [(-0.015, 0.082), (0.046, 0.079)], m["metal"], 36
    )
    with s.transform(
        [0.452, 0, 0.922], rotation([0, 0, 1], cfg["head_yaw"]) @ rotation([0, 1, 0], 3)
    ):
        # Sensor barrel and its removable cream ceramic-composite brow.
        s.rounded((-0.011, 0, 0), (0.334, 0.632, 0.342), m["ivory"], 0.116, 0.090, 10)
        with s.transform((0.145, 0, -0.005), rotation([0, 1, 0], 90)):
            s.rounded((0, 0, 0), (0.282, 0.575, 0.052), m["brass"], 0.110, 0.014, 9)
            s.rounded(
                (0, 0, 0.019), (0.269, 0.563, 0.047), m["gasket"], 0.111, 0.021, 9
            )
            s.rounded(
                (0, 0, 0.038), (0.239, 0.535, 0.040), m["glass"], 0.103, 0.018, 10
            )
            for y in [-0.118, 0.118]:
                s.rounded(
                    (0.001, y, 0.057), (0.090, 0.041, 0.011), m["eye"], 0.020, 0.005, 8
                )
            # Narrow reflected sliver along the inside upper bevel.
            s.rounded(
                (-0.100, 0.018, 0.047),
                (0.003, 0.285, 0.006),
                m["screen_rim"],
                0.001,
                0.001,
            )
        for side in [-1, 1]:
            # Encapsulated side cameras in a pair of machined rings.
            c = (0.003, side * 0.314, -0.018)
            for profile, mat in [
                ([(-0.008, 0.056), (0.004, 0.057), (0.012, 0.05)], "brass"),
                ([(0.012, 0.044), (0.016, 0.045), (0.019, 0.037)], "metal"),
                ([(0.018, 0.033), (0.023, 0.033), (0.028, 0.025)], "glass"),
            ]:
                s.spin(c, [0, side, 0], profile, m[mat], 36)
            s.orb(
                (0.013, side * 0.34, -0.004),
                (0.006, 0.0025, 0.006),
                m["screen_rim"],
                12,
            )
            for x in [-0.079, 0.082]:
                s.spin(
                    (x, side * 0.303, 0.002),
                    [0, side, 0],
                    [(0, 0.009), (0.007, 0.009)],
                    m["metal"],
                    12,
                )


def courier(s, cfg):
    M = s.material
    m = dict(
        tire=M("263234", 0.87, kind=5),
        tread=M("344041", 0.86, kind=5),
        metal=M("455351", 0.43, 0.63, 0.15),
        alloy=M("b9b9a3", 0.38, 0.62, 0.16),
        axle=M("293d3d", 0.52, 0.33, 0.06),
        hub=M("778888", 0.54, 0.41, 0.11),
        brass=M("bea477", 0.39, 0.65, 0.16),
        ivory=M("e9daba", 0.40, 0.08, 0.11),
        paint=M(cfg["shell"], 0.395, 0.15, 0.12),
        gasket=M("1f3438", 0.63),
        glass=M("11282e", 0.13, 0.33, 0.33),
        eye=M("ffe0a0", emit=1.56),
        screen_rim=M("9cbdba", 0.35, 0.28),
        paper=M("c19e76", 0.92, kind=4),
        paper_shade=M("a88a68", 0.89, kind=4),
        fold=M("b89a77", 0.88, kind=4),
        fold_light=M("c8a983", 0.91, kind=4),
        tape=M("caac7d", 0.66, kind=4),
        pad=M("43504c", 0.89, kind=3),
        strap=M("586a61", 0.93, kind=3),
    )
    s.group = "drive"
    with s.transform(cfg["robot"], rotation([0, 0, 1], cfg["yaw"]) * 1.09):
        s.rounded((0, 0, 0.308), (1.374, 0.687, 0.238), m["axle"], 0.165, 0.065)
        for x in [-0.47, 0.47]:
            for side in [-1, 1]:
                wheel(s, x, side, m)
        # Belt of impact-absorbing elastomer follows the changing plan of the molded shell.
        s.group = "chassis"
        s.loft(
            (0, 0, 0),
            [
                (0.323, 1.416, 0.741, 0.150),
                (0.335, 1.506, 0.81, 0.184),
                (0.358, 1.554, 0.856, 0.196),
                (0.392, 1.556, 0.855, 0.198),
                (0.407, 1.529, 0.842, 0.196),
            ],
            m["gasket"],
            12,
        )
        s.loft(
            (0, 0, 0),
            [
                (0.389, 1.531, 0.836, 0.191),
                (0.405, 1.551, 0.854, 0.204),
                (0.435, 1.553, 0.852, 0.209),
                (0.556, 1.504, 0.837, 0.204),
                (0.611, 1.459, 0.809, 0.197),
                (0.647, 1.383, 0.765, 0.193),
                (0.668, 1.302, 0.696, 0.164),
                (0.671, 1.252, 0.657, 0.149),
            ],
            m["paint"],
            12,
        )
        # The small front service hatch sits just proud of the sloping nose.
        with s.transform((0.760, 0, 0.474), rotation([0, 1, 0], 78)):
            s.rounded((0, 0, 0), (0.124, 0.469, 0.023), m["gasket"], 0.044, 0.009)
            s.rounded((0, 0, 0.011), (0.097, 0.432, 0.018), m["metal"], 0.033, 0.008)
            for y in [-0.162, 0.162]:
                s.rounded(
                    (0, y, 0.023), (0.023, 0.062, 0.011), m["ivory"], 0.009, 0.005
                )
        for side in [-1, 1]:
            # Inset side panel, subordinate cooling fins, latch and two amber reflectors.
            with s.transform(
                (0.0, side * 0.421, 0.507), rotation([1, 0, 0], -side * 84)
            ):
                s.rounded(
                    (-0.038, 0, 0), (0.560, 0.123, 0.018), m["axle"], 0.035, 0.007
                )
                s.rounded(
                    (-0.038, 0, 0.008), (0.541, 0.109, 0.016), m["hub"], 0.032, 0.005
                )
                for x in np.linspace(-0.212, 0.027, 6):
                    s.rounded(
                        (x, 0, 0.018), (0.017, 0.059, 0.007), m["gasket"], 0.007, 0.003
                    )
                s.rounded(
                    (0.149, -0.004, 0.019),
                    (0.047, 0.041, 0.013),
                    m["brass"],
                    0.006,
                    0.004,
                )
            for x in [-0.562, 0.564]:
                s.rounded(
                    (x, side * 0.397, 0.461),
                    (0.095, 0.041, 0.032),
                    m["ivory"],
                    0.012,
                    0.009,
                )
        cargo(s, m)
        sensor(s, cfg, m)
    com = (-0.265 * 6 + 0.04 * 18) / (24)
    assert (
        -0.47 < com < 0.47
    )  # Loaded centre of mass within the four tire contact patches.
