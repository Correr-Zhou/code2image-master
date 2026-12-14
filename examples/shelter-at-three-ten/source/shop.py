"""Joinery of the closed shop, sewn canopy, and the objects that stay outdoors."""

import numpy as np
from geometry import rotation, unit, tube, arc_points


def roll_shutter(s, m):
    s.group = "roller shutter"
    s.box((-0.87, -0.04, 1.3), (3.30, 0.156, 2.6), m["dark"])
    for i, z in enumerate(np.arange(0.15, 2.6, 0.085)):
        # Interlocking slats: rolled knuckle, flat apron, folded lower flange.
        profile = np.array(
            [
                [0.043, z],
                [0.058, z + 0.004],
                [0.060, z + 0.013],
                [0.054, z + 0.018],
                [0.052, z + 0.064],
                [0.046, z + 0.077],
                [0.041, z + 0.085],
            ]
        )
        side = np.array(
            [np.c_[np.full(len(profile), x), profile] for x in [-2.494, 0.752]]
        )
        dz = np.gradient(profile, axis=0)
        n = unit(np.c_[np.zeros(len(profile)), dz[:, 1], -dz[:, 0]])
        s.grid(side, np.broadcast_to(n, side.shape), m["slat"])
    for x in [-2.54, 0.80]:
        s.rounded((x, 0.064, 1.31), (0.083, 0.13, 2.62), m["rail"], 0.012, 0.005)
        s.box((x, 0.137, 1.31), (0.025, 0.015, 2.61), m["metal"])
        for z in [0.22, 0.83, 1.48, 2.17]:
            s.spin((x, 0.15, z), [0, 1, 0], [(0, 0.010), (0.004, 0.009)], m["brass"], 8)
    s.rounded((-0.87, 0.075, 0.108), (3.29, 0.10, 0.119), m["rail"], 0.021, 0.016)
    for x in [-1.91, 0.41]:
        s.box((x, 0.124, 0.151), (0.183, 0.02, 0.084), m["dark"])
        tube(
            s,
            [
                (x - 0.064, 0.134, 0.156),
                (x - 0.057, 0.158, 0.168),
                (x + 0.057, 0.158, 0.168),
                (x + 0.064, 0.134, 0.156),
            ],
            0.008,
            m["metal"],
        )
    x = -1.36
    s.rounded((x, 0.128, 0.12), (0.076, 0.022, 0.137), m["metal"], 0.01, 0.006)
    tube(
        s,
        arc_points(
            [
                (x - 0.020, 0.156, 0.104),
                (x - 0.020, 0.156, 0.172),
                (x + 0.02, 0.156, 0.172),
                (x + 0.02, 0.156, 0.104),
            ]
        ),
        0.005,
        m["alloy"],
    )
    s.rounded((x, 0.155, 0.089), (0.071, 0.040, 0.065), m["brass"], 0.012, 0.009)


def door(s, m):
    s.group = "shop entrance"
    x = 1.68
    s.box((x, -0.018, 1.28), (1.10, 0.192, 2.56), m["rail"])
    s.rounded((x, 0.086, 1.49), (0.916, 0.031, 1.77), m["dark"], 0.015, 0.006)
    s.box((x, 0.104, 1.49), (0.877, 0.012, 1.73), m["glass"])
    s.rounded((x, 0.095, 0.348), (0.924, 0.040, 0.481), m["metal"], 0.021, 0.007)
    s.rounded((x, 0.116, 0.351), (0.837, 0.015, 0.386), m["door"], 0.016, 0.005)
    s.box((x, 0.124, 0.111), (0.878, 0.012, 0.093), m["metal"])
    for xx in [1.16, 2.21]:
        s.box((xx, 0.099, 1.26), (0.046, 0.072, 2.52), m["dark"])
    for z in [0.191, 1.11, 2.26]:
        s.rod((2.14, 0.139, z), (2.14, 0.139, z + 0.083), 0.014, m["brass"])
    # Set the pull off the face of the door so it casts a small, continuous shadow.
    s.rounded((1.323, 0.138, 1.03), (0.085, 0.018, 0.405), m["metal"], 0.018, 0.007)
    tube(
        s,
        arc_points(
            [
                (1.323, 0.151, 0.906),
                (1.316, 0.245, 0.903),
                (1.301, 0.234, 0.922),
                (1.300, 0.232, 0.971),
            ],
            12,
        ),
        0.019,
        m["brass"],
    )
    s.rod((1.30, 0.232, 0.971), (1.30, 0.232, 1.115), 0.019, m["brass"])
    tube(
        s,
        arc_points(
            [
                (1.30, 0.232, 1.115),
                (1.30, 0.234, 1.158),
                (1.307, 0.241, 1.168),
                (1.323, 0.15, 1.17),
            ],
            12,
        ),
        0.019,
        m["brass"],
    )
    s.spin(
        (1.323, 0.153, 0.841), [0, 1, 0], [(0, 0.028), (0.008, 0.026)], m["brass"], 32
    )
    s.box((1.323, 0.163, 0.839), (0.004, 0.004, 0.017), m["dark"])
    s.rounded((1.68, 0.16, 0.023), (1.10, 0.42, 0.046), m["skirt"], 0.018, 0.009)


def canopy(s, cfg, m):
    s.group = "awning"
    xmin, xmax = -3.13, 1.76
    lip = cfg["lip"]
    backz, frontz = 2.92, 2.28
    for i in range(9):
        a = xmin + (xmax - xmin) * i / 9
        b = xmin + (xmax - xmin) * (i + 1) / 9
        for u0, u1, cloth in [
            (0, 0.052, "selvedge"),
            (0.052, 0.072, "binding"),
            (0.072, 0.114, "selvedge"),
            (0.114, 0.977, "canvas"),
            (0.977, 1, "selvedge"),
        ]:
            u = np.linspace(u0, u1, max(3, int(27 * (u1 - u0))))
            x = a + (b - a) * u
            sag = 0.028 * np.sin(np.pi * u) ** 0.75
            ts = np.linspace(0, 1, 6)
            roof = np.array(
                [
                    np.c_[
                        x,
                        np.full(len(x), t * lip),
                        (1 - t) * backz
                        + t * frontz
                        - sag * (0.42 + 0.58 * t)
                        - 0.028 * np.sin(np.pi * t),
                    ]
                    for t in ts
                ]
            )
            normals = unit(
                np.cross(np.gradient(roof, axis=1), np.gradient(roof, axis=0))
            )
            s.grid(roof, normals, m[cloth])
            bottom = frontz - 0.127 - 0.087 * np.sin(np.pi * u) ** 0.74
            bow = 0.014 * np.sin(2 * np.pi * u + 0.3 * i)
            pan = np.array(
                [
                    roof[-1],
                    np.c_[x, lip + 0.025 + bow, bottom + 0.046],
                    np.c_[x, lip + 0.022 + bow, bottom + 0.014],
                    np.c_[x, lip + 0.021 + bow, bottom + 0.005],
                    np.c_[x, lip + 0.017 + bow, bottom],
                ]
            )
            n = unit(np.cross(np.gradient(pan, axis=1), np.gradient(pan, axis=0)))
            s.grid(pan[:3], n[:3], m[cloth])
            s.grid(pan[2:4], n[2:4], m["binding"])
            s.grid(pan[3:], n[3:], m["hem"])
        seam = arc_points(
            [
                (a, 0.0, backz + 0.003),
                (a, 0.4, backz - 0.17),
                (a, 1.25, frontz + 0.14),
                (a, lip, frontz + 0.002),
            ]
        )
        tube(s, seam, 0.0027, m["hem"], 6)
    # Stretched gable, boxed front roller, articulated stays and attachment cleats.
    for side, x in enumerate([xmin, xmax]):
        s.face([(x, 0, backz), (x, lip, frontz), (x, 0, frontz - 0.12)], m["canvas"])
        s.rod((x, 0, frontz - 0.12), (x, lip, frontz), 0.011, m["hem"])
        xx = x + 0.075 * (1 - 2 * side)
        for z in [1.81, 2.82]:
            s.rounded((xx, 0.012, z), (0.13, 0.076, 0.18), m["rail"], 0.015, 0.008)
        elbow = (xx, lip * 0.53, 1.989)
        s.rod((xx, 0.043, 1.815), elbow, 0.029, m["metal"])
        s.rod(elbow, (xx, lip - 0.05, 2.225), 0.023, m["metal"])
        s.spin(elbow, [1, 0, 0], [(-0.047, 0.043), (0.047, 0.043)], m["rail"], 26)
        s.rod((xx, 0.045, 2.82), (xx, lip - 0.055, 2.247), 0.026, m["rail"])
    s.rod((xmin, lip - 0.059, 2.202), (xmax, lip - 0.059, 2.202), 0.024, m["rail"])


def lamp(s, m):
    s.group = "bulkhead lamp"
    x, z = 0.984, 1.50
    # A flanged oval casting, opal diffuser, bronze protective hoops and conduit.
    for y, width, height, depth, mat in [
        (0.026, 0.264, 0.398, 0.106, "rail"),
        (0.084, 0.229, 0.356, 0.030, "brass"),
        (0.102, 0.209, 0.337, 0.033, "dark"),
        (0.132, 0.182, 0.309, 0.073, "opal"),
    ]:
        with s.transform((x, y, z), rotation([1, 0, 0], -90)):
            s.rounded(
                (0, 0, 0),
                (width, height, depth),
                m[mat],
                width * 0.46,
                depth * 0.455,
                10,
            )
    for h, half in [(-0.073, 0.083), (0.050, 0.09)]:
        tube(
            s,
            arc_points(
                [
                    (x - half, 0.107, z + h),
                    (x - half, 0.184, z + h),
                    (x + half, 0.184, z + h),
                    (x + half, 0.107, z + h),
                ]
            ),
            0.0055,
            m["brass"],
            9,
        )
    for xx in [-0.099, 0.099]:
        s.spin(
            (x + xx, 0.10, z),
            [0, 1, 0],
            [(-0.002, 0.012), (0.005, 0.012)],
            m["metal"],
            12,
        )
    tube(
        s, [(x, -0.038, 2.91), (x, -0.038, 1.71), (x, 0.012, 1.684)], 0.012, m["metal"]
    )
    for zc in [1.94, 2.36, 2.76]:
        s.box((x, -0.036, zc), (0.052, 0.035, 0.020), m["rail"])


def pipe_and_planter(s, m):
    s.group = "downspout"
    x = -3.07
    s.rod((x, 0.048, 0.35), (x, 0.048, 3.26), 0.068, m["pipe"], 44)
    tube(
        s,
        arc_points(
            [
                (x, 0.048, 0.38),
                (x, 0.048, 0.169),
                (x + 0.07, 0.173, 0.138),
                (x + 0.12, 0.212, 0.118),
            ]
        ),
        0.068,
        m["pipe"],
        18,
    )
    for z in [0.55, 1.27, 2.04, 2.72]:
        s.spin(
            (x, 0.048, z),
            [0, 0, 1],
            [(-0.025, 0.068), (-0.022, 0.080), (0.019, 0.080), (0.026, 0.068)],
            m["metal"],
            36,
        )
        s.box((x, -0.025, z), (0.21, 0.056, 0.035), m["rail"])
    s.group = "shop planter"
    x, y = -2.774, 0.36
    clay = s.material("a2795e", 0.82, kind=2)
    lip = s.material("b18a6b", 0.72, kind=2)
    soil = s.material("332e26", 0.96, kind=2)
    s.spin(
        (x, y, 0.0),
        [0, 0, 1],
        [(0.002, 0.13), (0.009, 0.159), (0.035, 0.168), (0.047, 0.157)],
        lip,
        49,
    )
    s.spin(
        (x, y, 0.0),
        [0, 0, 1],
        [
            (0.038, 0.115),
            (0.05, 0.126),
            (0.26, 0.162),
            (0.27, 0.174),
            (0.303, 0.174),
            (0.309, 0.166),
            (0.3095, 0.15),
            (0.277, 0.146),
        ],
        clay,
        49,
    )
    s.spin((x, y, 0.28), [0, 0, 1], [(0, 0.144), (0.003, 0.146)], soil, 42)
    greens = [
        s.material(h, 0.60, kind=4) for h in ["527762", "74917b", "426854", "849d72"]
    ]
    rng = np.random.default_rng(781)
    # A cast-iron plant. Bent midribs carry folded blades, narrow at stem and tip.
    for i in range(17):
        a = i * 2.4 + rng.uniform(-0.25, 0.25)
        rad = np.array([np.cos(a), np.sin(a), 0])
        across = np.array([-rad[1], rad[0], 0])
        r = rng.uniform(0.115, 0.29)
        h = rng.uniform(0.23, 0.47)
        root = np.array([x, y, 0.276]) + rad * rng.uniform(0.02, 0.095)
        blade = arc_points(
            [
                root,
                root + rad * 0.018 + [0, 0, h * 0.51],
                root + rad * (r * 0.60) + [0, 0, h * 1.3],
                root + rad * r + [0, 0, h * 0.77],
            ],
            22,
        )
        tube(s, blade[:12], 0.0025, greens[i % 4], 6)
        t = np.linspace(0, 1, len(blade))
        width = 0.03 * (np.sin(np.pi * t) ** 0.85) * np.minimum(1, t * 3)
        p = np.stack(
            [
                blade - across * width[:, None],
                blade + np.c_[t * 0, t * 0, 0.008 * np.sin(np.pi * t)],
                blade + across * width[:, None],
            ],
            axis=1,
        )
        n = unit(np.cross(np.gradient(p, axis=1), np.gradient(p, axis=0)))
        s.grid(p, n, greens[i % 4])
