"""Anatomical loft drawings. All profiles and printed jersey/cap patterns are authored here."""

import math
import numpy as np
from geometry import unit, ik, TAU


def spline(stations, steps):
    """A small interpolating spline through the measured silhouette sections."""
    a = np.asarray(stations, float)
    out = []
    for i in range(len(a) - 1):
        p0, p1, p2, p3 = a[max(0, i - 1)], a[i], a[i + 1], a[min(len(a) - 1, i + 2)]
        for u in np.arange(steps) / steps:
            out.append(
                0.5
                * (
                    2 * p1
                    + (-p0 + p2) * u
                    + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u
                    + (-p0 + 3 * p1 - 3 * p2 + p3) * u**3
                )
            )
    return np.vstack([out, a[-1]])


def sculpt(b, stations, guide, pigment, segments=32, steps=4, shine=9):
    a = spline(stations, steps)
    p = a[:, :3]
    axis = np.gradient(p, axis=0)
    axis /= np.maximum(1e-12, np.linalg.norm(axis, axis=1))[:, None]
    e1 = np.array(guide) - axis * (axis @ guide)[:, None]
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(axis, e1)
    q = np.linspace(0, TAU, segments + 1)
    outward = e1[:, None, :] * np.cos(q)[None, :, None] + e2[:, None, :] * np.sin(q)[None, :, None]
    grid = (
        p[:, None, :]
        + (e1 * np.maximum(0.0008, a[:, 3:4]))[:, None, :] * np.cos(q)[None, :, None]
        + (e2 * np.maximum(0.0008, a[:, 4:5]))[:, None, :] * np.sin(q)[None, :, None]
    )
    n = np.cross(np.gradient(grid, axis=1), np.gradient(grid, axis=0))
    n /= np.maximum(1e-12, np.linalg.norm(n, axis=-1))[:, :, None]
    n *= np.where(np.sum(n * outward, axis=-1) > 0, 1, -1)[:, :, None]
    shade = (
        pigment((np.arange(len(p)) / steps)[:, None], q[None, :]) if callable(pigment) else pigment
    )
    b.surface(grid, n, shade, shine)


def mix(a, b, t):
    return a * (1 - t) + b * t


def pt(p, r1, r2):
    return (*p, r1, r2)


def panels(b):
    n = b.num

    def fitted(seq):
        result = []
        for x, y, z, r, s in seq:
            mix = np.clip((0.08 - x) / 0.25, 0, 1)
            result.append((x + 0.070 * mix, y, z + 0.044 * mix, r, s))
        return result

    dark = [43, 80, 69][n]
    bright = [208, 195, 221][n]

    def chamois(t, q):
        return 39 + 17 * np.maximum(0, np.cos(q + 1.9)) + 3 * np.sin(q)

    sculpt(
        b,
        fitted(
            [
                (-0.385, 0, 1.067, 0.025, 0.047),
                (-0.351, 0, 1.074, 0.109, 0.093),
                (-0.286, 0, 1.080, 0.148, 0.121),
                (-0.206, 0, 1.101, 0.154, 0.121),
                (-0.119, 0, 1.150, 0.142, 0.096),
                (-0.095, 0, 1.16, 0.117, 0.078),
            ]
        ),
        [0, 1, 0],
        chamois,
    )

    def kit(t, q):
        # A broad shoulder yoke with a split pair of pale stripes. Below it, the
        # rib side panels turn away, revealing both the armpit and back contour.
        track = t + 0.29 * np.sin(q + 0.35)
        base = np.where(track > 4.0, bright, dark + 8 * np.sin(q + 0.65))
        base = np.where((track > 3.18) & (track < 3.45), bright - 24, base)
        base = np.where((track > 3.63) & (track < 3.73), bright - 52, base)
        base = np.where((t < 3.3) & (np.cos(q) < -0.78), base + 18, base)
        return base

    sculpt(
        b,
        fitted(
            [
                (-0.241, 0, 1.096, 0.131, 0.110),
                (-0.18, 0, 1.125, 0.148, 0.129),
                (-0.074, 0, 1.165, 0.145, 0.119),
                (0.034, 0, 1.205, 0.163, 0.130),
                (0.124, 0, 1.247, 0.183, 0.139),
                (0.198, 0, 1.266, 0.182, 0.124),
                (0.249, 0, 1.270, 0.149, 0.102),
                (0.274, 0, 1.284, 0.095, 0.074),
            ]
        ),
        [0, 1, 0],
        kit,
        48,
        7,
        14,
    )
    # Collar sits high at the nape and low under the throat.
    sculpt(
        b,
        [
            (0.193, 0, 1.287, 0.072, 0.068),
            (0.247, 0, 1.317, 0.073, 0.071),
            (0.282, 0, 1.331, 0.068, 0.064),
            (0.357, 0, 1.370, 0.058, 0.064),
            (0.402, 0, 1.386, 0.060, 0.060),
        ],
        [0, 1, 0],
        lambda t, q: np.where(t < 1.7, 43, 183 + 6 * np.cos(q)),
    )


def head(b):
    # Jaw and cheek are cross-sections, with the mandible ahead of the throat.
    h = [
        (0.469, 0, 1.299, 0.019, 0.021),
        (0.456, 0, 1.307, 0.045, 0.047),
        (0.429, 0, 1.329, 0.066, 0.071),
        (0.421, 0, 1.355, 0.078, 0.084),
        (0.419, 0, 1.387, 0.083, 0.091),
        (0.413, 0, 1.423, 0.081, 0.088),
        (0.406, 0, 1.46, 0.056, 0.076),
    ]
    sculpt(
        b,
        h,
        [0, 1, 0],
        lambda t, q: 181 - 37 * np.maximum(0, np.sin(q)) * np.maximum(0, 1 - t / 4),
        32,
        4,
    )
    # Nose bridge, nostril, lower lip and the small reflective plane of the glasses.
    sculpt(
        b,
        [
            (0.496, 0, 1.403, 0.016, 0.015),
            (0.505, 0, 1.382, 0.022, 0.014),
            (0.526, 0, 1.355, 0.025, 0.018),
            (0.524, 0, 1.347, 0.025, 0.015),
            (0.506, 0, 1.345, 0.023, 0.013),
        ],
        [0, 1, 0],
        192,
    )
    b.pipe(
        [
            (0.500, -0.033, 1.329),
            (0.508, -0.018, 1.328),
            (0.511, 0.003, 1.327),
            (0.502, 0.029, 1.330),
        ],
        0.0029,
        59,
    )
    for side in [-1, 1]:
        b.blob((0.518, 0.016 * side, 1.347), (0.007, 0.005, 0.003), 59)
        b.blob((0.402, 0.079 * side, 1.374), (0.019, 0.010, 0.026), 167, -0.30)
        b.pipe(
            [(0.41, 0.087 * side, 1.386), (0.400, 0.091 * side, 1.385), (0.393, 0.089 * side, 1.370)],
            0.003,
            111,
        )
        b.pipe(
            [
                (0.355, 0.089 * side, 1.427),
                (0.392, 0.087 * side, 1.371),
                (0.425, 0.07 * side, 1.318),
                (0.455, 0.037 * side, 1.307),
            ],
            0.005,
            39,
        )
        b.pipe(
            [(0.457, 0.085 * side, 1.407), (0.44, 0.084 * side, 1.370), (0.425, 0.07 * side, 1.318)],
            0.004,
            43,
        )
    q = np.linspace(-1.76, 1.76, 43)
    lens = []
    ns = []
    for v in [0, 0.16, 0.83, 1]:
        lens.append(
            np.stack(
                [
                    0.424 + 0.09 * np.cos(q),
                    0.087 * np.sin(q),
                    1.413 - 0.035 * v * (0.65 + 0.35 * np.cos(q)) + 0.007 * np.abs(np.sin(q)),
                ],
                axis=1,
            )
        )
        ns.append(np.stack([np.cos(q), np.sin(q), np.full_like(q, 0.09)], axis=1))
    b.surface(lens, ns, np.array([31, 115, 28, 19])[:, None], 28)
    # Aero shell loft: shallow tail, wide temples and a cutaway at the ear.
    u = np.linspace(-0.995, 0.995, 83)[:, None]
    theta = np.linspace(-1.87, 1.87, 91)[None, :]
    length = np.sqrt(1 - u * u)
    shell_x = 0.395 + 0.166 * u
    y = 0.105 * length * np.sin(theta) * (1 + 0.16 * u)
    z = 1.436 + 0.093 * length * np.cos(theta) + 0.018 * u + 0.013 * length
    vents = np.zeros_like(y, dtype=bool)
    for at in [-1.04, -0.43, 0.43, 1.04]:
        winding = at * (0.89 + 0.19 * (u + 0.2) ** 2)
        cut = ((u + 0.09) / 0.81) ** 2 + ((theta - winding) / 0.110) ** 2
        vents |= cut < 1.0
        z -= np.maximum(0, 1 - cut) * 0.008
    grid = np.stack([np.broadcast_to(shell_x, y.shape), y, z], axis=-1)
    ns = np.cross(np.gradient(grid, axis=0), np.gradient(grid, axis=1))
    ns /= np.maximum(np.linalg.norm(ns, axis=-1), 1e-9)[:, :, None]
    albedo = np.where(
        np.abs(theta) < 0.30 + 0.11 * u, 209 if b.num != 1 else 53, 74 if b.num == 0 else 183
    )
    albedo = np.where((np.abs(theta) > 1.37) & (np.abs(theta) < 1.56), 156, albedo)
    albedo = np.where(vents, 11, albedo)
    b.surface(grid, ns, albedo, 38)
    for side in [-1, 1]:
        b.pipe(
            np.stack(
                [shell_x[:, 0], y[:, 0 if side == -1 else -1], z[:, 0 if side == -1 else -1]], axis=1
            ),
            0.0032,
            28,
        )


def limbs(b, bb):
    hip = np.array([-0.184, 0, 1.108])
    shoulder = np.array([0.205, 0, 1.275])
    for side in [-1, 1]:
        phase = b.phase + (0 if side == -1 else math.pi)
        pedal = bb + np.array([0.168 * math.cos(phase), 0.126 * side, 0.168 * math.sin(phase)])
        ankle = pedal + np.array([-0.113, 0.013 * side, 0.107])
        h = hip + np.array([0, 0.090 * side, 0])
        k = ik(h, ankle, [0.65, 0.24 * side, 0.69], 0.448, 0.444)
        # Thigh sweeps outward into the patella; the calf is fullest below the joint.
        points = [
            pt(h + [-0.039, 0, 0.019], 0.071, 0.084),
            pt(h, 0.093, 0.099),
            pt(mix(h, k, 0.21), 0.099, 0.109),
            pt(mix(h, k, 0.45), 0.088, 0.092),
            pt(mix(h, k, 0.69), 0.069, 0.079),
            pt(mix(h, k, 0.88), 0.057, 0.066),
            pt(k, 0.058, 0.062),
            pt(mix(k, ankle, 0.12), 0.047, 0.050),
            pt(mix(k, ankle, 0.32) + [-0.012, 0, 0], 0.051, 0.057),
            pt(mix(k, ankle, 0.57), 0.038, 0.046),
            pt(mix(k, ankle, 0.82), 0.027, 0.032),
            pt(ankle, 0.025, 0.032),
        ]

        def leg(t, q):
            kit = 43 + 19 * (np.cos(q + 0.2) > 0.35)
            kit = np.where((t > 3.66) & (t < 3.91), 175, kit)
            kit = np.where((t >= 3.91) & (t < 4.10), 30, kit)
            skin = (207 if side == -1 else 153) + 10 * np.cos(q) + 4 * np.sin(t)
            # Light catches the outside of the patella and the shin tapers into the sock.
            skin += 10 * np.exp(-(((t - 6.05) / 0.70) ** 2))
            skin = np.where(t > 9.20, 157, skin)
            skin = np.where((t > 9.32) & (t < 9.55), 71, skin)
            return np.where(t < 4.10, kit, skin)

        sculpt(b, points, [0, 1, 0], leg, 32, 6)

        # The heel rises as the ankle plantar-flexes. These sections turn a
        # clipped shoe from tall, narrow heel to low, asymmetric toe box.
        def shoe_body(t, q):
            top = np.sin(q)
            c = np.where(t < 2.13, 231, 214)
            c = np.where((t > 2.18) & (t < 2.67), 70, c)
            c = np.where((t > 3.02) & (t < 3.31), 79, c)
            c = np.where((t > 4.8) & (top < 0.27), 131, c)
            return np.where(top < -0.36, 28, np.where((top < -0.16) & (top > -0.36), 197, c))

        px, py, pz = pedal
        shoe = [
            (px - 0.171, py, pz + 0.084, 0.018, 0.025),
            (px - 0.148, py, pz + 0.089, 0.034, 0.044),
            (px - 0.111, py, pz + 0.081, 0.043, 0.054),
            (px - 0.065, py, pz + 0.058, 0.045, 0.044),
            (px - 0.011, py, pz + 0.036, 0.051, 0.032),
            (px + 0.059, py + 0.006 * side, pz + 0.028, 0.049, 0.023),
            (px + 0.099, py + 0.010 * side, pz + 0.026, 0.031, 0.018),
            (px + 0.112, py + 0.013 * side, pz + 0.023, 0.008, 0.009),
        ]
        sculpt(b, shoe, [0, 1, 0], shoe_body, 36, 7, 17)
        for off, zz in [(-0.069, 0.090), (-0.033, 0.069)]:
            b.pipe(
                [
                    (px + off - 0.006, py - 0.040, pz + zz - 0.011),
                    (px + off + 0.001, py - 0.016, pz + zz + 0.005),
                    (px + off + 0.010, py + 0.038, pz + zz - 0.014),
                ],
                0.005,
                52,
            )
        # Toe bumper and heel counter catch different bands of reflected light.
        b.pipe(
            [
                (px - 0.157, py + 0.026 * side, pz + 0.095),
                (px - 0.137, py + 0.036 * side, pz + 0.074),
                (px - 0.098, py + 0.043 * side, pz + 0.057),
            ],
            0.0043,
            87,
        )
        # Wrist turns into a gloved palm resting on the curved section of the drop.
        sh = shoulder + [0, 0.137 * side, 0]
        wr = np.array([0.470, 0.193 * side, 0.833])
        e = ik(sh, wr, [-0.05, 0.27 * side, 0.74], 0.288, 0.261)
        pts = [
            pt(sh + [-0.029, -0.022 * side, 0.005], 0.060, 0.066),
            pt(sh, 0.074, 0.077),
            pt(mix(sh, e, 0.17), 0.074, 0.071),
            pt(mix(sh, e, 0.39), 0.065, 0.061),
            pt(mix(sh, e, 0.58), 0.051, 0.052),
            pt(mix(sh, e, 0.78), 0.044, 0.049),
            pt(e, 0.038, 0.041),
            pt(mix(e, wr, 0.20), 0.042, 0.045),
            pt(mix(e, wr, 0.46), 0.036, 0.038),
            pt(mix(e, wr, 0.76), 0.026, 0.030),
            pt(wr, 0.024, 0.027),
            pt(wr + [0.017, 0, -0.015], 0.029, 0.026),
        ]

        def sleeve(t, q):
            fabric = [191, 128, 193][b.num] + 6 * np.cos(q)
            fabric = np.where(t > 3.34, 42, fabric)
            fabric = np.where((t > 3.83) & (t < 4.04), 170, fabric)
            return np.where(t <= 4.18, fabric, np.where(t > 9.70, 35, 158 if side == -1 else 139))

        sculpt(b, pts, [0, 1, 0], sleeve, 30, 6)
        b.blob((0.487, 0.19 * side, 0.817), (0.044, 0.032, 0.030), 39, -0.45, 11)
        for i in range(4):
            fx = 0.466 + i * 0.014
            b.pipe(
                [
                    (fx, 0.206 * side, 0.818),
                    (fx + 0.002, 0.211 * side, 0.798),
                    (fx + 0.006, 0.195 * side, 0.783),
                    (fx + 0.009, 0.182 * side, 0.785),
                ],
                0.0077,
                170 - i * 6,
            )
        b.pipe(
            [
                (0.502, 0.178 * side, 0.831),
                (0.513, 0.168 * side, 0.821),
                (0.515, 0.167 * side, 0.805),
            ],
            0.010,
            170,
        )


def cyclist(b, bb):
    panels(b)
    head(b)
    limbs(b, bb)
