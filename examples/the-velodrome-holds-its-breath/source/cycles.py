"""Pose, machine and contact geometry in a leaned bicycle coordinate frame.
X points along travel, Y across the machine toward the outside, Z up its centre plane."""

import math
import numpy as np
from geometry import unit, TAU
from anatomy import cyclist
from math import sin, cos, sqrt, atan, pi

R_IN = 17.0
BANK = math.radians(33)


def height(r):
    return max(0, r - R_IN) * math.tan(BANK)


def vec(x, y, z):
    return np.array([x, y, z], float)


class Bicycle:
    def __init__(self, mesh, angle, radius, speed, phase, number, formal=False):
        radial = vec(sin(angle), cos(angle), 0)
        forward = vec(cos(angle), -sin(angle), 0)
        lean = atan(speed * speed / (9.81 * radius))
        up = vec(0, 0, cos(lean)) - radial * sin(lean)
        side = radial * cos(lean) + vec(0, 0, sin(lean))
        self.axes = np.stack([forward, side, up])
        self.origin = radial * radius + vec(0, 0, height(sqrt(radius**2 + 0.5**2)))
        self.mesh = mesh
        self.start = len(mesh.vertices)
        self.fstart = len(mesh.faces)
        self.kind = 10 + number
        self.angle = angle
        self.radius = radius
        self.num = number
        self.phase = math.radians(phase)

    def world(self, p):
        return np.asarray(p) @ self.axes + self.origin

    def surface(self, grid, norms, albedo, shine=0):
        points = self.world(grid)
        n = np.asarray(norms) @ self.axes
        light = np.tensordot(n, self.mesh.light, axes=1)
        g = (
            albedo * (0.44 + 0.55 * np.maximum(0, light) ** 0.72)
            + shine * np.maximum(0, light) ** 8
            + 5 * np.maximum(0, -n[:, :, 2])
        )
        self.mesh.grid(points, g, self.kind)

    def loft(self, stations, main, albedo, segments=18, shine=0):
        """Station origin and two radii, in a transported body frame."""
        pts = np.asarray([s[:3] for s in stations])
        ang = np.linspace(0, TAU, segments + 1)
        rings = []
        norms = []
        for i, (p, s) in enumerate(zip(pts, stations)):
            along = unit(pts[min(len(pts) - 1, i + 1)] - pts[max(0, i - 1)])
            e1 = unit(np.asarray(main) - along * np.dot(main, along))
            e2 = unit(np.cross(along, e1))
            r1, r2 = s[3:5]
            ring = p + np.outer(np.cos(ang) * r1, e1) + np.outer(np.sin(ang) * r2, e2)
            # Geometric normals account for taper along a muscle, shell or tube.
            normals = np.outer(np.cos(ang) / max(0.001, r1), e1) + np.outer(
                np.sin(ang) / max(0.001, r2), e2
            )
            normals /= np.linalg.norm(normals, axis=1)[:, None]
            rings.append(ring)
            norms.append(normals)
        self.surface(rings, norms, albedo, shine)

    def blob(self, p, r, albedo, pitch=0, shine=0):
        x, y, z = p
        a, b, c = r
        lons = np.linspace(0, TAU, 21)
        lats = np.linspace(-pi / 2, pi / 2, 13)
        u, v = np.meshgrid(lons, lats)
        basis = np.stack([np.cos(v) * np.cos(u), np.cos(v) * np.sin(u), np.sin(v)], axis=-1)
        rot = np.array([[cos(pitch), 0, sin(pitch)], [0, 1, 0], [-sin(pitch), 0, cos(pitch)]])
        g = (basis * np.array([a, b, c])) @ rot + p
        ns = basis / np.array([a, b, c])
        ns /= np.linalg.norm(ns, axis=-1, keepdims=True)
        self.surface(g, ns @ rot, albedo, shine)

    def pipe(self, pts, rad, albedo, shape=1, shine=0):
        p = np.asarray(pts)
        self.loft(
            [(*v, rad, rad * shape) for v in p],
            [0, 1, 0] if abs(unit(p[-1] - p[0])[1]) < 0.90 else [1, 0, 0],
            albedo,
            10,
            shine,
        )

    def hoop(self, x, r, thick, width, clr):
        a = np.linspace(0, TAU, 91)
        rings = []
        ns = []
        for q in np.linspace(0, TAU, 11):
            rr = r + thick * cos(q)
            rings.append(
                np.stack(
                    [x + rr * np.cos(a), np.full_like(a, width * sin(q)), 0.335 + rr * np.sin(a)],
                    axis=1,
                )
            )
            ns.append(
                np.stack([cos(q) * np.cos(a), np.full_like(a, sin(q)), cos(q) * np.sin(a)], axis=1)
            )
        self.surface(rings, ns, clr, 15)

    def wheel(self, x, rear):
        self.hoop(x, 0.323, 0.012, 0.012, 13)
        self.hoop(x, 0.295, 0.019, 0.014, 42 if self.num == 0 else 62)
        self.hoop(x, 0.315, 0.0024, 0.0145, 187)
        self.hoop(x, 0.277, 0.0021, 0.011, 124)
        if rear:
            a = np.linspace(0, TAU, 91)
            for sign in [-1, 1]:
                radii = [0.002, 0.063, 0.264, 0.285, 0.303]
                rings = []
                ns = []
                for r in radii:
                    y = sign * (0.029 - 0.018 * r / 0.3)
                    rings.append(
                        np.stack(
                            [x + r * np.cos(a), np.full_like(a, y), 0.335 + r * np.sin(a)], axis=1
                        )
                    )
                    ns.append(
                        np.stack(
                            [0.16 * np.cos(a), np.full_like(a, sign * 0.987), 0.16 * np.sin(a)],
                            axis=1,
                        )
                    )
                # Woven carbon facets catch different amounts of the roof light.
                spoke_angle = a[None, :] - 0.9 * radii[-1]
                tone = 66 + 13 * np.cos(spoke_angle - 0.55) + 9 * np.sin(3 * spoke_angle + 0.6)
                tone -= 12 * (np.sin(spoke_angle * 6) > 0.95)
                self.surface(rings, ns, tone, 21)
                for phi in [1.17, 1.34, 1.47]:
                    q = np.linspace(phi, phi + 0.64, 23)
                    ri = 0.259 if phi == 1.17 else (0.246 if phi == 1.34 else 0.236)
                    g = []
                    for rr in [ri, ri + 0.005]:
                        yy = sign * (0.0302 - 0.018 * rr / 0.30)
                        g.append(
                            np.stack(
                                [x + rr * np.cos(q), np.full_like(q, yy), 0.335 + rr * np.sin(q)],
                                axis=1,
                            )
                        )
                    self.mesh.grid(self.world(g), 185, self.kind)
        else:
            for i in range(5):
                a = TAU * i / 5 + self.phase * 0.19
                for sign in [-1, 1]:
                    s = np.array(
                        [
                            [0.025, -0.66],
                            [0.074, -0.42],
                            [0.284, -0.20],
                            [0.289, -0.01],
                            [0.15, -0.17],
                            [0.045, 0.41],
                        ]
                    )
                    pts = [(x + r * cos(a + q), 0.009 * sign, 0.335 + r * sin(a + q)) for r, q in s]
                    self.mesh.add(
                        self.world(pts),
                        [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5]],
                        [73, 52, 42, 99, 105, 89],
                        self.kind,
                    )
        self.blob((x, 0, 0.335), (0.041, 0.067, 0.041), 89, shine=62)
        for sy in [-1, 1]:
            self.blob((x, 0.071 * sy, 0.335), (0.017, 0.010, 0.017), 166, shine=50)

    def draw(self):
        self.wheel(-0.565, True)
        self.wheel(0.5, False)
        bb = vec(-0.09, 0, 0.313)
        ss = vec(-0.27, 0, 0.892)
        head = vec(0.307, 0, 0.842)
        low = vec(0.36, 0, 0.706)
        for a, b, r, c, s in [
            (bb, ss, 0.033, 172, 1.23),
            (bb, low, 0.038, 186, 1.5),
            (ss, head, 0.028, 205, 1.04),
            (head, low, 0.033, 120, 1),
            (ss, (-0.236, 0, 1.050), 0.024, 55, 1),
            (head, (0.328, 0, 0.898), 0.019, 69, 1),
        ]:
            self.pipe([a, b], r, c, s)
        for sy in [-1, 1]:
            self.pipe([bb, (-0.565, sy * 0.062, 0.335)], 0.014, 86)
            self.pipe([(-0.26, 0, 0.861), (-0.565, sy * 0.062, 0.335)], 0.0125, 108)
            self.pipe([low, (0.399, sy * 0.052, 0.588), (0.50, sy * 0.06, 0.335)], 0.020, 100, 1.22)
        self.loft(
            [
                (-0.324, 0, 1.053, 0.042, 0.014),
                (-0.286, 0, 1.052, 0.067, 0.022),
                (-0.224, 0, 1.043, 0.072, 0.019),
                (-0.163, 0, 1.046, 0.041, 0.016),
                (-0.084, 0, 1.052, 0.017, 0.012),
            ],
            [0, 1, 0],
            34,
        )
        for side in [-1, 1]:
            self.pipe(
                [
                    (-0.275, side * 0.04, 1.028),
                    (-0.235, side * 0.035, 1.000),
                    (-0.116, side * 0.025, 1.037),
                ],
                0.004,
                173,
            )
        # Swept bands on the down tube, a crown race and the stem's clamp face.
        for t, l, col in [(0.37, 0.047, 54), (0.438, 0.020, 67), (0.515, 0.021, 126)]:
            a1 = bb * (1 - t) + low * t
            a2 = bb * (1 - t - l) + low * (t + l)
            self.pipe([a1, a2], 0.0387, col, 1.5)
        self.blob((0.313, 0, 0.851), (0.034, 0.035, 0.012), 214, shine=14)
        self.pipe([(0.32, 0, 0.887), (0.43, 0, 0.903)], 0.02, 50)
        self.pipe([(0.43, -0.17, 0.903), (0.43, 0.17, 0.903)], 0.014, 87)
        for side in [-1, 1]:
            path = [
                (0.43, 0.175 * side, 0.903),
                (0.49, 0.18 * side, 0.911),
                (0.54, 0.183 * side, 0.891),
                (0.55, 0.19 * side, 0.85),
                (0.529, 0.19 * side, 0.805),
                (0.468, 0.19 * side, 0.790),
                (0.432, 0.19 * side, 0.789),
            ]
            self.pipe(path, 0.015, 44)
        # A taut track transmission with parallel top and return runs.
        for dz in [-1, 1]:
            self.pipe(
                [(-0.565, -0.058, 0.335 + dz * 0.030), (bb[0], -0.058, bb[2] + dz * 0.092)],
                0.0046,
                35,
            )
        self.blob((-0.565, -0.06, 0.335), (0.033, 0.007, 0.033), 107)
        self.blob((bb[0], -0.049, bb[2]), (0.098, 0.009, 0.098), 154, shine=30)
        self.blob((bb[0], -0.060, bb[2]), (0.075, 0.005, 0.075), 43)
        for a in np.arange(5) * TAU / 5:
            self.pipe(
                [
                    bb + vec(0.018 * cos(a), -0.064, 0.018 * sin(a)),
                    bb + vec(0.075 * cos(a + 0.18), -0.064, 0.075 * sin(a + 0.18)),
                ],
                0.009,
                162,
            )
            self.blob(
                bb + vec(0.074 * cos(a + 0.18), -0.068, 0.074 * sin(a + 0.18)),
                (0.008, 0.005, 0.008),
                202,
            )
        for side in [-1, 1]:
            phase = self.phase + (0 if side == -1 else pi)
            pedal = bb + vec(0.168 * cos(phase), 0.126 * side, 0.168 * sin(phase))
            mount = pedal - vec(0, 0.047 * side, 0)
            self.pipe([bb + vec(0, 0.065 * side, 0), mount], 0.018, 140, 1.14)
            self.pipe([mount, pedal], 0.011, 96)
            self.blob(mount, (0.024, 0.012, 0.022), 125, shine=35)
            self.pipe([pedal + vec(0, 0.040, 0), pedal - vec(0, 0.026, 0)], 0.015, 57)
            self.blob(pedal + vec(-0.026, 0.012 * side, -0.004), (0.066, 0.053, 0.014), 52)
            self.pipe(
                [pedal + vec(-0.076, 0.045 * side, 0.001), pedal + vec(0.016, 0.050 * side, 0.001)],
                0.007,
                165,
            )
        cyclist(self, bb)
        self.shadow()
        for x in [-0.565, 0.5]:
            # The small umbra passes under the tire along its rolling direction.
            # The larger projected shadow can stay light up to this concentrated contact.
            q = np.linspace(0, TAU, 48)
            rows = []
            tones = []
            for scale, gray in [(1.0, 190), (0.71, 157), (0.40, 83), (0.16, 28), (0.001, 20)]:
                local = np.stack(
                    [
                        x - 0.025 + 0.115 * scale * np.cos(q),
                        0.014 + 0.042 * scale * np.sin(q),
                        np.zeros_like(q),
                    ],
                    axis=1,
                )
                pts = self.world(local)
                pts[:, 2] = (np.hypot(pts[:, 0], pts[:, 1]) - R_IN) * math.tan(BANK) + 0.006
                rows.append(pts)
                tones.append(np.full_like(q, gray))
            self.mesh.grid(rows, tones, 3)

    def shadow(self):
        m = self.mesh
        # Ray intersection with the local tangent of the banking. A millimetre lift
        # prevents self-intersection; contact geometry shares this same receiver.
        verts = np.asarray(m.vertices[self.start :])
        faces = np.asarray(m.faces[self.fstart :]) - self.start
        normal = unit([-sin(self.angle) * math.tan(BANK), -cos(self.angle) * math.tan(BANK), 1])
        ray = -m.light
        d = ((self.origin - verts) @ normal) / (ray @ normal)
        hit = verts + d[:, None] * ray
        rr = np.hypot(hit[:, 0], hit[:, 1])
        hit[:, 2] = np.maximum(0, rr - R_IN) * math.tan(BANK) + 0.0024
        altitude = np.maximum(0, (verts - self.origin) @ normal)
        # At the tires the occlusion is narrow and deep; the shoulders cast a
        # much paler, more distant shadow through the diffuse overhead light.
        m.add(hit, faces, 179 + 14 * np.minimum(1, altitude / 0.65), 3)
