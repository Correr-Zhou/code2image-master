"""Small native mesh vocabulary. All sizes and vertices are in metres."""

from contextlib import contextmanager
import math
import struct
import numpy as np


def unit(x):
    v = np.array(x, dtype=float)
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-14)


def linear(hexcolor):
    t = np.array(list(bytes.fromhex(hexcolor))) / 255
    return np.where(t <= 0.04045, t / 12.92, ((t + 0.055) / 1.055) ** 2.4)


def rotation(axis, angle):
    x, y, z = unit(axis)
    a = math.radians(angle)
    c = math.cos(a)
    s = math.sin(a)
    d = 1 - c
    return np.array(
        [
            [c + x * x * d, x * y * d - z * s, x * z * d + y * s],
            [y * x * d + z * s, c + y * y * d, y * z * d - x * s],
            [z * x * d - y * s, z * y * d + x * s, c + z * z * d],
        ]
    )


class Scene:
    def __init__(self):
        self.materials = []
        self.meshes = []
        self.lights = []
        self.R = np.eye(3)
        self.T = np.zeros(3)
        self.group = "facade"

    def material(self, color, rough=0.6, metal=0, refl=0, emit=0, kind=0):
        self.materials.append([*linear(color), rough, metal, refl, emit, kind])
        return len(self.materials) - 1

    @contextmanager
    def transform(self, origin=(0, 0, 0), rot=None):
        r, t = self.R, self.T
        self.T = r @ origin + t
        self.R = r @ (np.eye(3) if rot is None else rot)
        try:
            yield
        finally:
            self.R, self.T = r, t

    def triangles(self, v, n, m):
        v = np.asarray(v) @ self.R.T + self.T
        n = np.asarray(n) @ self.R.T
        a = np.zeros(
            len(v),
            dtype=[
                ("vert", "<f4", (3, 3)),
                ("normal", "<f4", (3, 3)),
                ("material", "<i4"),
            ],
        )
        a["vert"] = v
        a["normal"] = n
        a["material"] = m
        self.meshes.append((self.group, a))

    def grid(self, points, normals, m):
        p, n = np.array(points), np.array(normals)

        def gather(t):
            return np.stack(
                (
                    t[:-1, :-1],
                    t[:-1, 1:],
                    t[1:, 1:],
                    t[:-1, :-1],
                    t[1:, 1:],
                    t[1:, :-1],
                ),
                axis=2,
            ).reshape(-1, 3, 3)

        self.triangles(gather(p), gather(n), m)

    def face(self, v, m):
        v = np.asarray(v)
        n = unit(np.cross(v[1] - v[0], v[2] - v[0]))
        vv = np.array([[v[0], v[i], v[i + 1]] for i in range(1, len(v) - 1)])
        self.triangles(vv, np.broadcast_to(n, vv.shape), m)

    def box(self, c, d, m):
        p = (
            np.array(c)
            + np.array(
                [
                    [i, j, k]
                    for i in [-0.5, 0.5]
                    for j in [-0.5, 0.5]
                    for k in [-0.5, 0.5]
                ]
            )
            * d
        )
        for a, b, f, g in [
            (0, 1, 3, 2),
            (4, 6, 7, 5),
            (0, 4, 5, 1),
            (2, 3, 7, 6),
            (0, 2, 6, 4),
            (1, 5, 7, 3),
        ]:
            self.face(p[[a, b, f, g]], m)

    def loft(self, c, rings, m, segments=7):
        """Join a stack of filleted footprint sections, preserving smooth corner normals."""
        # Rounded rectangle sections (z, full length, full width, in-plane corner radius).
        phi = np.concatenate(
            [
                np.linspace(i * np.pi / 2, (i + 1) * np.pi / 2, segments + 1)
                for i in range(4)
            ]
        )
        radial = np.array([np.cos(phi), np.sin(phi)]).T
        signs = np.repeat([[1, 1], [-1, 1], [-1, -1], [1, -1]], segments + 1, axis=0)
        pp = []
        for z, x, y, r in rings:
            r = min(r, x * 0.4999, y * 0.4999)
            xy = signs * ([x / 2 - r, y / 2 - r]) + r * radial
            pp.append(np.c_[xy, np.full(len(xy), z)])
        v = np.array(pp)
        delta = np.gradient(v, axis=0)
        dz = delta[:, :, :2]
        nn = unit(
            np.concatenate(
                [
                    np.broadcast_to(radial, (len(rings), *radial.shape))
                    * delta[:, :, 2:3],
                    -np.sum(dz * radial, axis=-1, keepdims=True),
                ],
                axis=-1,
            )
        )
        self.grid(
            np.concatenate([v, v[:, :1]], axis=1) + c,
            np.concatenate([nn, nn[:, :1]], axis=1),
            m,
        )
        self.face((v[0] + c)[::-1], m)
        self.face(v[-1] + c, m)

    def rounded(self, c, d, m, r=0.04, edge=None, seg=5):
        x, y, z = d
        e = min(edge if edge is not None else r, r, z * 0.49, x * 0.45, y * 0.45)
        rings = []
        for sign, angles in [
            (-1, np.linspace(0, np.pi / 2, 4)),
            (1, np.linspace(np.pi / 2, 0, 4)),
        ]:
            for a in angles:
                inset = e * (1 - np.sin(a))
                h = sign * (z / 2 - e + e * np.cos(a))
                rings.append((h, x - 2 * inset, y - 2 * inset, max(0.0001, r - inset)))
        self.loft(c, rings, m, seg)

    def spin(self, c, axis, profile, m, seg=48):
        """Revolve an ordered axial distance/radius profile around an arbitrary axis."""
        n = unit(axis)
        a = unit(np.cross(n, [0, 0, 1] if abs(n[2]) < 0.9 else [0, 1, 0]))
        b = np.cross(n, a)
        t = np.linspace(0, 2 * np.pi, seg + 1)
        rad = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b
        pro = np.array(profile)
        der = np.gradient(pro, axis=0)
        p = []
        nn = []
        for (z, r), (dz, dr) in zip(pro, der):
            p.append(c + n * z + rad * r)
            nn.append(unit(rad * dz - n * dr))
        self.grid(p, nn, m)
        if pro[0, 1] > 0.00001:
            self.face(p[0][:-1][::-1], m)
        if pro[-1, 1] > 0.00001:
            self.face(p[-1][:-1], m)

    def rod(self, a, b, r, m, seg=12):
        a, b = np.array(a), np.array(b)
        self.spin(
            (a + b) / 2,
            unit(b - a),
            [(-np.linalg.norm(b - a) / 2, r), (np.linalg.norm(b - a) / 2, r)],
            m,
            seg,
        )

    def orb(self, c, rad, m, seg=24):
        t = np.linspace(0, np.pi, 13)
        p = np.linspace(0, 2 * np.pi, seg + 1)
        xx = np.sin(t)[:, None] * np.cos(p)
        yy = np.sin(t)[:, None] * np.sin(p)
        zz = np.broadcast_to(np.cos(t)[:, None], xx.shape)
        sphere = np.stack([xx, yy, zz], axis=-1)
        self.grid(sphere * rad + c, unit(sphere / np.array(rad)), m)

    def write(self, path, camera, lip, exposure, seed):
        eye, aim, fov = camera
        with open(path, "wb") as f:
            f.write(
                struct.pack(
                    "<9fi3i",
                    *eye,
                    *aim,
                    fov,
                    lip,
                    exposure,
                    seed,
                    len(self.materials),
                    len(self.lights),
                    sum(len(mesh) for _, mesh in self.meshes)
                )
            )
            f.write(np.array(self.materials, "<f4").tobytes())
            f.write(np.array(self.lights, "<f4").tobytes())
            for _, mesh in self.meshes:
                f.write(mesh.tobytes())


def tube(scene, points, radius, material, sides=10):
    """Sweep a circular seam, cable or pipe along its centreline."""
    points = np.asarray(points, dtype=float)
    tangents = unit(np.gradient(points, axis=0))
    ref = np.eye(3)[np.argmin(np.max(np.abs(tangents), axis=0))]
    u = unit(np.cross(tangents, ref))
    v = np.cross(tangents, u)
    theta = np.linspace(0, 2 * np.pi, sides + 1)
    normals = (
        u[:, None, :] * np.cos(theta)[None, :, None]
        + v[:, None, :] * np.sin(theta)[None, :, None]
    )
    scene.grid(points[:, None, :] + normals * radius, normals, material)


def arc_points(control, steps=18):
    """Cubic Bézier centreline, including its two attachment points."""
    a, b, c, d = np.asarray(control)
    t = np.linspace(0, 1, steps)[:, None]
    return (
        (1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c + t**3 * d
    )
