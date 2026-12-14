"""Editable common geometry. Co-ordinates in metres, +Z up, yard extends to +Y."""

import numpy as np
from math import sin, cos, pi
from numba import njit


def norm(v):
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)


class Camera:
    def __init__(self, eye, target, lens):
        self.eye = np.array(eye, float)
        self.forward = norm(np.array(target) - self.eye)
        self.right = norm(np.cross(self.forward, [0, 0, 1]))
        self.up = np.cross(self.right, self.forward)
        self.lens = lens

    def project(self, points, w, h):
        p = points - self.eye
        z = p @ self.forward
        return np.stack(
            (
                w / 2 + w * self.lens * (p @ self.right) / z,
                h / 2 - w * self.lens * (p @ self.up) / z,
                z,
            ),
            axis=-1,
        )


@njit
def raster(projection, w, h):
    depth = np.full((h, w), 1.0e5, np.float32)
    ids = np.full((h, w), -1, np.int32)
    for i, t in enumerate(projection):
        if t[:, 2].min() < 0.06:
            continue
        x0, y0, z0 = t[0]
        x1, y1, z1 = t[1]
        x2, y2, z2 = t[2]
        den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(den) < 1e-9:
            continue
        for yy in range(
            max(0, int(np.floor(t[:, 1].min()))), min(h, int(t[:, 1].max()) + 1)
        ):
            for xx in range(
                max(0, int(np.floor(t[:, 0].min()))), min(w, int(t[:, 0].max()) + 1)
            ):
                x = xx + 0.5
                y = yy + 0.5
                a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / den
                b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / den
                c = 1 - a - b
                if a >= -1.0e-8 and b >= -1.0e-8 and c >= -1.0e-8:
                    z = 1 / (a / z0 + b / z1 + c / z2)
                    if z < depth[yy, xx]:
                        depth[yy, xx] = z
                        ids[yy, xx] = i
    return depth, ids


# Material groups. Bronze waist, hollow, lip, raised mouldings, water,
# wood lengthwise, sleepers, cut ends, hardware, clay, iron, windows, roof.
(
    BODY,
    INSIDE,
    LIP,
    MOULD,
    WATER,
    RAIL,
    SLEEP,
    END,
    IRON,
    BRICK,
    RUST,
    GLASS,
    ROOF,
    GROUND,
    RECESS,
    STONE,
    AGED,
    GLINT,
    DOOR,
    SAND,
    BOLT,
    CAST,
    SILL,
) = range(1, 24)


class Yard:
    def __init__(self, detailed=False, params=None):
        self.faces = []
        self.material = []
        self.detailed = detailed
        self.cfg = params or {}
        self.tilt = np.radians(self.cfg.get("bell_tilt_deg", 24))
        c, s = cos(self.tilt), sin(self.tilt)
        self.rot = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
        self.rot = self.rot @ np.diag(
            [1.0, 1.0, self.cfg.get("profile_height_scale", 0.88)]
        )
        self.origin = np.array([0.0, 0.0, 0.87])
        self.water_height = self.cfg.get("water_level_m", 1.64)
        self.outer = np.array(
            [
                (0, 0.08),
                (0.07, 0.43),
                (0.12, 0.51),
                (0.17, 0.54),
                (0.205, 0.54),
                (0.225, 0.565),
                (0.25, 0.55),
                (0.29, 0.58),
                (0.38, 0.615),
                (0.53, 0.64),
                (0.77, 0.68),
                (1.0, 0.735),
                (1.2, 0.8),
                (1.39, 0.90),
                (1.54, 1.01),
                (1.69, 1.16),
                (1.80, 1.30),
                (1.89, 1.45),
                (1.98, 1.58),
                (2.035, 1.64),
                (2.075, 1.648),
                (2.101, 1.62),
            ]
        )
        self.inner = np.array(
            [
                (2.101, 1.62),
                (2.10, 1.57),
                (2.077, 1.53),
                (2.0, 1.45),
                (1.90, 1.34),
                (1.81, 1.23),
                (1.65, 1.06),
                (1.45, 0.893),
                (1.25, 0.77),
                (1.03, 0.68),
                (0.81, 0.626),
                (0.55, 0.573),
                (0.35, 0.531),
                (0.255, 0.46),
                (0.235, 0.36),
                (0.231, 0),
            ]
        )
        # Full shoulder rounds over into the waist with a short stepped crown.
        self.outer[:, 1] += np.interp(
            self.outer[:, 0],
            [0, 0.08, 0.17, 0.4, 0.8, 1.35, 2.1],
            [0, 0.09, 0.17, 0.16, 0.085, 0.018, 0],
        )
        self.inner[:, 1] += np.interp(
            self.inner[:, 0], [0, 0.25, 0.55, 1.3, 2.1], [0, 0.06, 0.085, 0.02, 0]
        )
        self.bell()
        self.cradle()
        self.yard()
        self.tris = np.array(self.faces, dtype=float)
        self.tags = np.array(self.material, dtype=int)
        self.normals = norm(
            np.cross(
                self.tris[:, 1] - self.tris[:, 0], self.tris[:, 2] - self.tris[:, 0]
            )
        )

    def world(self, p):
        return np.array(p) @ self.rot.T + self.origin

    def tri(self, p, q, r, mat):
        self.faces.append([p, q, r])
        self.material.append(mat)

    def quad(self, p, q, r, s, mat):
        self.tri(p, q, r, mat)
        self.tri(p, r, s, mat)

    def box(self, x, y, z, dx, dy, dz, mat, end=None, turn=False):
        a = np.array([x, y, z])
        b = a + [dx, 0, 0]
        c = b + [0, dy, 0]
        d = a + [0, dy, 0]
        v = np.array([0, 0, dz])
        self.quad(a + v, b + v, c + v, d + v, mat)
        for i, (p, q) in enumerate(((a, b), (b, c), (c, d), (d, a))):
            self.quad(p, q, q + v, p + v, (end or mat) if (i % 2 == 0) == turn else mat)

    def tube(self, start, stop, r, mat, sides=12, r1=None):
        start = np.array(start, float)
        stop = np.array(stop, float)
        ax = norm(stop - start)
        u = norm(np.cross(ax, [1, 0, 0] if abs(ax[0]) < 0.75 else [0, 1, 0]))
        v = np.cross(ax, u)
        ring = np.array(
            [
                u * cos(2 * pi * i / sides) + v * sin(2 * pi * i / sides)
                for i in range(sides)
            ]
        )
        lower = start + ring * r
        upper = stop + ring * (r if r1 is None else r1)
        for i in range(sides):
            j = (i + 1) % sides
            self.quad(lower[i], lower[j], upper[j], upper[i], mat)
            self.tri(stop, upper[i], upper[j], mat)

    def ring(self, z, r, angle):
        # Lost pieces on the strike face are shallow, irregular and local.
        wav = 0.005 * np.sin(5 * angle + 0.3) + 0.0027 * np.sin(23 * angle)
        nick = np.zeros_like(angle)
        for where, width, depth in [
            (4.85, 0.037, 0.022),
            (3.53, 0.052, 0.034),
            (1.94, 0.055, 0.023),
            (5.70, 0.031, 0.028),
            (0.34, 0.066, 0.022),
        ]:
            off = np.angle(np.exp(1j * (angle - where)))
            nick += depth * np.exp(-((off / width) ** 2))
        edge = np.clip((z - 1.90) / 0.18, 0, 1)
        radius = r * (1 + 0.0015 * np.sin(3 * angle)) + (wav - nick) * edge
        return self.world(
            np.stack(
                [
                    radius * np.cos(angle),
                    radius * np.sin(angle),
                    np.broadcast_to(z, angle.shape) - nick * edge * 0.65,
                ],
                axis=-1,
            )
        )

    def lathe(self, profile, mat, angles):
        rings = [self.ring(z, r, angles) for z, r in profile]
        for k, (a, b) in enumerate(zip(rings, rings[1:])):
            for i in range(len(a) - 1):
                self.quad(
                    a[i], a[i + 1], b[i + 1], b[i], mat(k) if callable(mat) else mat
                )

    def bell(self):
        ang = np.linspace(0, 2 * pi, 257 if self.detailed else 97)
        self.lathe(self.outer, lambda k: LIP if k >= 18 else BODY, ang)
        self.lathe(self.inner, lambda k: LIP if k < 2 else INSIDE, ang)
        for z, rise in [
            (0.32, 0.021),
            (0.37, 0.012),
            (1.58, 0.019),
            (1.632, 0.013),
            (1.86, 0.019),
        ]:
            r = np.interp(z, self.outer[:, 0], self.outer[:, 1])
            self.lathe(
                [
                    (
                        z - 0.016,
                        np.interp(z - 0.016, self.outer[:, 0], self.outer[:, 1]),
                    ),
                    (z, r + rise),
                    (
                        z + 0.013,
                        np.interp(z + 0.013, self.outer[:, 0], self.outer[:, 1]),
                    ),
                ],
                MOULD,
                ang,
            )
        # Intersection of the wetted cavity with a level plane. Clip each
        # inner face at the waterline then project its wetted area to that plane.
        face_count = len(self.faces)
        water = self.water_height
        for tri, mat in zip(self.faces[:face_count], self.material[:face_count]):
            if mat != INSIDE:
                continue
            pts = []
            for a, b in zip(tri, [tri[1], tri[2], tri[0]]):
                if a[2] <= water:
                    pts.append(a)
                if (a[2] < water) != (b[2] < water):
                    pts.append(a + (b - a) * (water - a[2]) / (b[2] - a[2]))
            pts = [[p[0], p[1], water] for p in pts]
            for j in range(1, len(pts) - 1):
                self.tri(pts[0], pts[j], pts[j + 1], WATER)
        # Crown loops bent from square-edged cast sections.
        for yc in [-0.205, 0.205]:
            ph = np.linspace(0, 2 * pi, 35)
            for i in range(34):

                def loop(a, r, y):
                    return self.world(
                        [0.33 * np.cos(a) * r, y, -0.13 + 0.255 * np.sin(a) * r]
                    )

                for k in range(4):
                    rc = [
                        (0.70, yc - 0.082),
                        (1.08, yc - 0.082),
                        (1.08, yc + 0.082),
                        (0.70, yc + 0.082),
                    ]
                    a, y = rc[k]
                    b, v = rc[(k + 1) % 4]
                    self.quad(
                        loop(ph[i], a, y),
                        loop(ph[i + 1], a, y),
                        loop(ph[i + 1], b, v),
                        loop(ph[i], b, v),
                        BODY,
                    )

    def wedge(self, x0, x1, y0, y1, z0, zleft, zright):
        a = [x0, y0, zleft]
        b = [x1, y0, zright]
        c = [x1, y1, zright]
        d = [x0, y1, zleft]
        self.quad(a, b, c, d, RAIL)
        for p, q, k in [(a, b, RAIL), (b, c, END), (c, d, RAIL), (d, a, END)]:
            self.quad([*p[:2], z0], [*q[:2], z0], q, p, k)

    def cradle(self):
        # Closely fitted bearing cheeks. Compute the lowest outer surface at
        # each stock station and at its inner y face, then cut the cheek to it.
        for x in [-1.45, 0.45]:
            self.box(x, -1.40, 0.035, 0.48, 2.8, 0.27, SLEEP, END, True)
        for side in [-1, 1]:
            ys = sorted([side * 0.55, side * 0.93])
            low = 0.305
            zs = np.linspace(0.08, 2.10, 650)
            rs = np.interp(zs, self.outer[:, 0], self.outer[:, 1])
            keep = rs > 0.55
            rs = rs[keep]
            zs = zs[keep]
            xx = np.sqrt(rs**2 - 0.55**2)
            surf = self.world(
                np.c_[np.r_[xx, -xx], np.full(len(xx) * 2, 0.55), np.r_[zs, zs]]
            )
            xs = np.linspace(-2.45, 1.52, 103)
            top = []
            for x in xs:
                near = abs(surf[:, 0] - x) < 0.038
                y = min(1.13, surf[near, 2].min() + 0.012) if np.any(near) else 1.13
                # Leave crown and shoulder depth visible between the stock ends.
                top.append(min(0.775, y))
            for i in range(len(xs) - 1):
                x, u = xs[i : i + 2]
                z, v = top[i : i + 2]
                a, b = ys
                self.quad([x, a, z], [u, a, v], [u, b, v], [x, b, z], RAIL)
                self.quad([x, a, low], [u, a, low], [u, a, v], [x, a, z], RAIL)
                self.quad([u, b, low], [x, b, low], [x, b, z], [u, b, v], RAIL)
            for i in [0, -1]:
                x = xs[i]
                a, b = ys
                z = top[i]
                self.quad([x, a, low], [x, b, low], [x, b, z], [x, a, z], END)
            # A pair of separate tapered blocks rises from this rail. Each upper
            # face is scribed to the bronze at the stock's inboard edge.
            for left, right in [(-1.38, -0.56), (0.31, 1.06)]:
                xx = np.linspace(left, right, 16)

                def seat(q):
                    ii = abs(surf[:, 0] - q) < 0.044
                    return (
                        max(0.782, min(1.23, surf[ii, 2].min() + 0.02))
                        if np.any(ii)
                        else 1.23
                    )

                for a, b in zip(xx, xx[1:]):
                    self.wedge(
                        a, b, ys[0] - 0.025, ys[1] + 0.025, 0.768, seat(a), seat(b)
                    )

    def yard(self):
        # Tiled subfaces keep near-plane clipping out of the ground projection.
        for x in range(-34, 40, 2):
            for y in range(-12, 48, 2):
                self.quad(
                    [x, y, 0], [x + 2, y, 0], [x + 2, y + 2, 0], [x, y + 2, 0], GROUND
                )
        # Casting shed behind the empty apron. Its wall runs into the right return.
        for x, w, high in [(-5, 6, 3.45), (1, 9, 3.9), (10, 10, 3.5)]:
            self.box(x, 8.8, 0, w, 4, high, BRICK)
            self.quad(
                [x - 0.1, 8.53, high],
                [x + w + 0.1, 8.53, high],
                [x + w + 0.1, 10.7, high + 0.92],
                [x - 0.1, 10.7, high + 0.92],
                ROOF,
            )
            self.box(x - 0.08, 8.52, high - 0.11, w + 0.16, 0.23, 0.10, RUST)
            for k in range(round(w / 2.1)):
                cx = x + 0.7 + k * 2.05
                self.box(cx, 8.73, 0.89, 1.26, 0.08, 1.48, RECESS)
                for j in range(3):
                    for m in range(2):
                        self.box(
                            cx + 0.045 + j * 0.405,
                            8.717,
                            0.94 + m * 0.71,
                            0.35,
                            0.016,
                            0.63,
                            GLASS,
                        )
        self.box(-3.05, 8.66, 0, 2.15, 0.13, 2.78, RECESS)
        for x, h in [(-4.1, 5.13), (5.2, 6.34), (6.6, 5.13)]:
            self.box(x, 11, 0, 0.48, 0.58, h, BRICK)
            self.box(x - 0.045, 10.96, h - 0.18, 0.57, 0.66, 0.16, RUST)
        # Lower roofs beyond the open western end of the casting house.
        for x, y, w, h in [(-22, 20, 10, 2.9), (-13, 20, 5, 2.2), (-7.8, 22, 9, 2.5)]:
            self.box(x, y, 0, w, 3, h, BRICK)
            self.quad(
                [x - 0.2, y - 0.2, h],
                [x + w + 0.2, y - 0.2, h],
                [x + w + 0.2, y + 1.6, h + 0.63],
                [x - 0.2, y + 1.6, h + 0.63],
                ROOF,
            )
        for x, y, h in [(-11.7, 21.4, 5.6), (-15.0, 22.5, 6.4)]:
            self.box(x, y, 0, 0.38, 0.48, h, BRICK)
        if self.detailed:
            self.foundry_details()

    def flask(self, x, y, w, d, levels):
        # Foundry moulding boxes, nested on short bearers, with open sand bed,
        # flange lips, paired lifting ears, guide pins and a slight askew top.
        self.box(x + 0.08, y + 0.10, 0.01, 0.16, d - 0.2, 0.09, SLEEP)
        self.box(x + w - 0.27, y + 0.10, 0.01, 0.16, d - 0.2, 0.09, SLEEP)
        for k in range(levels):
            a = x + (k % 2) * 0.044
            b = y + (k % 3) * 0.032
            z = 0.1 + k * 0.173
            hh = 0.157
            for zz, wall, t, mat in [
                (z, 0.078, hh, RUST),
                (z + hh, 0.105, 0.031, IRON),
            ]:
                self.box(a, b, zz, w, wall, t, mat)
                self.box(a, b + d - wall, zz, w, wall, t, mat)
                self.box(a, b + wall, zz, wall, d - 2 * wall, t, mat)
                self.box(a + w - wall, b + wall, zz, wall, d - 2 * wall, t, mat)
            self.box(a + 0.08, b + 0.08, z + 0.013, w - 0.16, d - 0.16, 0.035, SAND)
            for f in [0.18, 0.82]:
                self.box(a + w * f, b - 0.093, z + 0.064, 0.18, 0.105, 0.043, IRON)
        self.tube(
            [x + w - 0.12, y + 0.10, 0.1],
            [x + w - 0.12, y + 0.10, 0.16 + levels * 0.173],
            0.020,
            IRON,
        )

    def foundry_details(self):
        self.flask(-4.37, 2.7, 1.46, 0.94, 3)
        self.flask(1.29, 4.70, 1.68, 1.09, 2)
        self.flask(3.09, 4.95, 1.29, 1.04, 1)
        # An ajar iron-plated sliding door; a glimpse of the passage inside.
        self.box(-3.12, 8.58, -0.025, 0.48, 0.06, 2.73, DOOR)
        self.box(-3.15, 8.52, 2.765, 2.47, 0.08, 0.08, IRON)
        self.box(-0.99, 8.55, -0.012, 0.11, 0.09, 2.79, BRICK)
        self.box(-2.18, 8.62, 0.31, 0.38, 0.03, 0.55, DOOR)
        self.box(-1.58, 8.62, 0.47, 0.40, 0.03, 0.09, RUST)
        self.box(-3.08, 8.55, 0.68, 0.4, 0.045, 0.075, IRON)
        # Brick piers, stone sills and lintels, a downpipe and sawtooth ventilators.
        for a, w, high in [(-5.0, 6, 3.45), (1.0, 9, 3.9), (10.0, 10, 3.5)]:
            for i in range(round(w / 2.1)):
                x = a + 0.7 + i * 2.05
                if -3.1 < x < -0.95:
                    continue
                self.box(x - 0.071, 8.64, 0.82, 1.40, 0.16, 0.085, SILL)
                self.box(x - 0.06, 8.685, 2.37, 1.38, 0.11, 0.13, BRICK)
            for x in [a + 0.07, a + w - 0.21]:
                self.box(x, 8.63, 0, 0.14, 0.17, high - 0.13, BRICK)
            self.box(a, 8.72, 0.03, w, 0.10, 0.21, SILL)
        for x in [-4.86, 0.86, 7.29]:
            self.tube([x, 8.505, 0.12], [x, 8.505, 3.39], 0.044, IRON)
        for a, w, z in [(-3.9, 2.0, 3.77), (2.18, 3.55, 4.22)]:
            self.box(a, 9.22, z, w, 0.54, 0.21, RECESS)
            self.quad(
                [a - 0.12, 9.1, z + 0.23],
                [a + w + 0.12, 9.1, z + 0.23],
                [a + w + 0.12, 9.57, z + 0.48],
                [a - 0.12, 9.57, z + 0.48],
                ROOF,
            )
        # Distant roof and stack rhythms across the end of the yard.
        for x, y, w, high in [
            (-35, 38, 9, 3.6),
            (-28, 32.2, 6.9, 2.9),
            (-21.2, 32, 8.4, 3.6),
            (-43, 36, 7, 4.3),
        ]:
            self.box(x, y, 0, w, 2.5, high, BRICK)
            self.quad(
                [x, y - 0.14, high],
                [x + w, y - 0.14, high],
                [x + w, y + 1.4, high + 0.71],
                [x, y + 1.4, high + 0.71],
                ROOF,
            )
        for x, y, h in [(-28.8, 36.0, 5.6), (-17.6, 31.0, 5.0)]:
            self.tube([x, y, 0], [x, y, h], 0.42, BRICK, r1=0.27)
            self.tube([x, y, h - 0.13], [x, y, h], 0.32, RUST)
        # Parallel slab-level grooves and foundry plates disappear under standing water.
        # Hand-forged dogs and spikes stay locked to the rail tops.
        for side in [-1, 1]:
            for x in [-2.21, 1.27]:
                self.tube(
                    [x, 0.733 * side, 0.768], [x, 0.733 * side, 0.803], 0.042, BOLT, 7
                )
        # A few shop irons lean together at the door jamb.
        for i in range(4):
            self.tube(
                [-0.66 + i * 0.098, 8.32, 0.015],
                [-0.55 + i * 0.068, 8.66, 1.02 + i * 0.14],
                0.022,
                IRON,
                7,
            )


def guides(scene, cam, w, h):
    dep, idx = raster(cam.project(scene.tris, w, h), w, h)
    yy, xx = np.mgrid[:h, :w]
    direction = (
        cam.forward
        + ((xx + 0.5 - w / 2) / (w * cam.lens))[..., None] * cam.right
        - ((yy + 0.5 - h / 2) / (w * cam.lens))[..., None] * cam.up
    )
    pos = cam.eye + direction * dep[..., None]
    tag = scene.tags[idx]
    tag[idx < 0] = 0
    # Continue the ground to the distant roofline even beyond the meshed apron.
    missing = (idx < 0) & (direction[..., 2] < -0.0001)
    pd = -cam.eye[2] / np.minimum(-0.00001, direction[..., 2])
    pos[missing] = cam.eye + direction[missing] * pd[missing, None]
    tag[missing] = GROUND
    n = scene.normals[idx].copy()
    n[missing] = [0.0, 0.0, 1.0]
    n *= np.where(np.sum(n * direction, axis=-1) > 0, -1, 1)[..., None]
    return pos, n, tag, norm(direction)
