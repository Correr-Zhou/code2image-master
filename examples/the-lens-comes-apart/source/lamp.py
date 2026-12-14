"""Editable hard-surface model and illustrated orthographic plate of a manual signal lamp."""

import argparse, ctypes, json, math, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from font_assets import font_path

ROOT = Path(__file__).resolve().parent
P = json.loads((ROOT / "parameters.json").read_text())
PI = np.pi


def unit(a):
    a = np.array(a, dtype=float)
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)


def basis(axis):
    axis = unit(axis)
    first = unit(np.cross([0, 0, 1] if abs(axis[2]) < 0.9 else [1, 0, 0], axis))
    return axis, first, np.cross(axis, first)


class Model:
    def __init__(self, detail=False, explode=1.0, layout=None):
        self.detail = detail
        self.res = 120 if detail else 56
        self.layout = np.array(layout or P["offsets"], float) * explode
        self.geo = []
        self.part = 1

    def translation(self, part):
        offset = self.layout[part - 1]
        if part in (4, 5):
            offset += 0.026
        return np.array([0, offset, 0]) if part == 1 else np.array([offset, 0, 0])

    def add(self, vertices, normals, material):
        p = np.array(vertices, float).reshape(-1, 3, 3)
        n = np.array(normals, float).reshape(p.shape)
        p += self.translation(self.part)
        self.geo.append((p, n, material, self.part))

    def quad(self, a, b, c, d, na, nb, nc, nd, mat):
        self.add(
            np.stack([a, b, c, a, c, d], axis=-2),
            np.stack([na, nb, nc, na, nc, nd], axis=-2),
            mat,
        )

    def lathe(self, origin, axis, profile, mat, angle=(0, 2 * PI), res=None):
        axis, u, v = basis(axis)
        origin = np.array(origin)
        samples = res or max(4, round(self.res * (angle[1] - angle[0]) / (2 * PI)))
        ts = np.linspace(*angle, samples + 1)
        rad = np.cos(ts[:, None]) * u + np.sin(ts[:, None]) * v
        for (x0, r0), (x1, r1) in zip(profile, profile[1:]):
            normal = unit((x1 - x0) * rad - (r1 - r0) * axis)
            a = origin + x0 * axis + r0 * rad
            b = origin + x1 * axis + r1 * rad
            self.quad(
                a[:-1],
                a[1:],
                b[1:],
                b[:-1],
                normal[:-1],
                normal[1:],
                normal[1:],
                normal[:-1],
                mat,
            )

    def disk(self, o, d, length, r, m, bevel=0.02, res=None):
        b = min(bevel, r * 0.3, length * 0.3)
        self.lathe(
            o,
            d,
            [(0, 0), (0, r - b), (b, r), (length - b, r), (length, r - b), (length, 0)],
            m,
            res=res,
        )

    def beam(self, a, b, r, m):
        a = np.array(a)
        b = np.array(b)
        self.disk(a, b - a, np.linalg.norm(b - a), r, m, r * 0.22, 24)

    def path(self, points, r, m):
        # Swept circular section in each local normal plane.
        a = np.asarray(points)
        dirs = unit(np.gradient(a, axis=0))
        fixed = unit(np.cross(dirs[0], dirs[-1]))
        if np.max(abs(dirs @ fixed)) > 0.8 or np.linalg.norm(fixed) < 0.1:
            fixed = basis(dirs[0])[1]
        vs = unit(np.cross(dirs, fixed))
        us = unit(np.cross(vs, dirs))
        t = np.linspace(0, 2 * PI, 19)
        norm = (
            us[:, None, :] * np.cos(t)[None, :, None]
            + vs[:, None, :] * np.sin(t)[None, :, None]
        )
        p = a[:, None, :] + r * norm
        self.quad(
            p[:-1, :-1],
            p[:-1, 1:],
            p[1:, 1:],
            p[1:, :-1],
            norm[:-1, :-1],
            norm[:-1, 1:],
            norm[1:, 1:],
            norm[1:, :-1],
            m,
        )

    def ring(self, x, inner, outer, depth, mat, axis=(1, 0, 0), origin=(0, 0, 0)):
        b = min(0.025, depth * 0.25, (outer - inner) * 0.2)
        prof = [
            (x, inner + b),
            (x, outer - b),
            (x + b, outer),
            (x + depth - b, outer),
            (x + depth, outer - b),
            (x + depth, inner + b),
            (x + depth - b, inner),
            (x + b, inner),
            (x, inner + b),
        ]
        self.lathe(origin, axis, prof, mat)

    def sector(self, x, r0, r1, thick, a, b, mat):
        axs = np.array([1, 0, 0])
        ang = np.linspace(a, b, max(6, round((b - a) * self.res / (2 * PI))))
        r = np.stack([ang * 0, np.cos(ang), np.sin(ang)], axis=1)
        self.lathe(
            (0, 0, 0),
            axs,
            [(x, r0), (x, r1), (x + thick, r1), (x + thick, r0), (x, r0)],
            mat,
            (a, b),
        )
        for i in [0, -1]:
            q = r[i]
            o = axs * x
            n = unit(np.cross(axs, q)) * (1 if i == -1 else -1)
            self.quad(
                o + r0 * q,
                o + r1 * q,
                o + thick * axs + r1 * q,
                o + thick * axs + r0 * q,
                n,
                n,
                n,
                n,
                mat,
            )

    def mounting(self, x, rad=1.36):
        return [
            (x, rad * math.cos(t), rad * math.sin(t))
            for t in np.radians(P["bolt_angles_degrees"])
        ]

    def perforated_flange(self, x, ri, ro, depth):
        """Radial bands split around actual bores in the lens plate."""
        centers = np.radians(P["bolt_angles_degrees"])
        rc, hr = 1.36, 0.062
        t = list(np.linspace(0, 2 * PI, 181))
        for c in centers:
            half = np.arcsin(hr / rc)
            t.extend(
                np.mod(c + half * np.sin(np.linspace(-PI / 2, PI / 2, 31)), 2 * PI)
            )
        a = np.array(sorted(set(t)))
        rr = np.stack([a * 0, np.cos(a), np.sin(a)], axis=1)
        delta = (a[:, None] - centers + PI) % (2 * PI) - PI
        delta = delta[np.arange(len(a)), np.argmin(abs(delta), axis=1)]
        dist = rc * np.sin(delta)
        width = np.sqrt(np.maximum(0, hr**2 - dist**2))
        mid = np.where(width > 0, rc * np.cos(delta), rc)
        for z, sign in [(x, -1), (x + depth, 1)]:
            o = np.array([z, 0, 0])
            normal = np.tile([sign, 0, 0], (len(a) - 1, 1))
            for low, high in [
                (np.full(len(a), ri), mid - width),
                (mid + width, np.full(len(a), ro)),
            ]:
                A = o + rr * low[:, None]
                B = o + rr * high[:, None]
                self.quad(
                    A[:-1],
                    A[1:],
                    B[1:],
                    B[:-1],
                    normal,
                    normal,
                    normal,
                    normal,
                    "bronze",
                )
        self.lathe(
            (0, 0, 0),
            (1, 0, 0),
            [
                (x, ro - 0.012),
                (x + 0.012, ro),
                (x + depth - 0.012, ro),
                (x + depth, ro - 0.012),
            ],
            "bronze",
        )
        self.lathe((0, 0, 0), (1, 0, 0), [(x + depth, ri), (x, ri)], "teal")
        for o in self.mounting(x):
            self.lathe(
                o, (1, 0, 0), [(depth, hr), (0.025, hr), (0, hr + 0.006)], "dark"
            )

    def crank_hub(self, origin):
        """A bored crank boss with a four-flat broach aligned to the drive spindle."""
        x, y, z = np.asarray(origin)
        ts = np.linspace(0, 2 * PI, 121)
        radial = np.stack([np.cos(ts), ts * 0, np.sin(ts)], axis=1)
        flat = abs(np.cos(ts)) + abs(np.sin(ts))
        rings = [
            (-0.09, 0.149 / flat),
            (-0.09, np.full(len(ts), 0.200)),
            (-0.07, np.full(len(ts), 0.221)),
            (0.088, np.full(len(ts), 0.221)),
            (0.11, np.full(len(ts), 0.196)),
            (0.11, 0.140 / flat),
            (0.086, 0.129 / flat),
            (-0.061, 0.129 / flat),
            (-0.09, 0.149 / flat),
        ]
        for i, ((a, ra), (b, rb)) in enumerate(zip(rings, rings[1:])):
            a0 = radial * ra[:, None] + [x, y + a, z]
            b0 = radial * rb[:, None] + [x, y + b, z]
            face = unit(np.cross(a0[1:] - a0[:-1], b0[:-1] - a0[:-1]))
            self.quad(
                a0[:-1],
                a0[1:],
                b0[1:],
                b0[:-1],
                face,
                face,
                face,
                face,
                "dark" if i == 6 else "bronze",
            )

    def slotted_head(self, o, axis, r, angle=0):
        axis, u, v = basis(axis)
        o = np.asarray(o)
        a = u * np.cos(angle) + v * np.sin(angle)
        b = -u * np.sin(angle) + v * np.cos(angle)
        # The recess is a dark milled channel in the turned screw head.
        q = np.array(
            [
                o + a * r * 0.73 + b * r * 0.105,
                o - a * r * 0.73 + b * r * 0.105,
                o - a * r * 0.73 - b * r * 0.105,
                o + a * r * 0.73 - b * r * 0.105,
            ]
        )
        self.quad(*q, axis, axis, axis, axis, "dark")

    def details(self):
        X = (1, 0, 0)
        Z = (0, 0, 1)
        Y = (0, 1, 0)
        self.part = 2
        # A cast shoulder, rolled ring, slim cooling ribs and articulated bail bosses.
        for x, r in [(-1.49, 1.277), (-1.39, 1.33), (-1.28, 1.372), (-1.17, 1.376)]:
            self.ring(x, r - 0.06, r + 0.034, 0.042, "enamel")
        for ysign in [-1, 1]:
            self.disk((-1.12, 0.98 * ysign, 0.97), (0, ysign, 0), 0.12, 0.16, "teal")
            self.disk(
                (-1.12, 1.092 * ysign, 0.97),
                (0, ysign, 0),
                0.063,
                0.108,
                "brass",
                0.015,
            )
            self.slotted_head(
                (-1.12, 1.156 * ysign, 0.97), (0, ysign, 0), 0.078, 0.57 * ysign
            )
        for j in range(19):
            self.ring(j * 0.0505, 0.118, 0.127, 0.016, "wood", Y, (-1.12, -0.46, 1.95))
        for y in [-0.57, 0.53]:
            self.disk((-1.12, y, 1.95), Y, 0.045, 0.124, "bronze", 0.011)
        # Bolt heads on the heavy foot, a gasket split and raised neck band.
        for t in np.radians([30, 150, 270]):
            q = (-1.02 + 0.70 * np.cos(t), 0.70 * np.sin(t), -2.087)
            self.disk(q, Z, 0.066, 0.085, "bronze", 0.014, 6)
        self.ring(-1.98, 0.54, 0.625, 0.038, "bronze", Z, (-1.02, 0, 0))
        for x, r in [(0.064, 1.442), (0.064, 1.247)]:
            self.ring(x, r - 0.006, r + 0.007, 0.005, "brass")
        # Within the drum a small lamp lies in front of the turned reflector.
        for x, rad in [
            (-0.99, 0.94),
            (-1.07, 0.84),
            (-1.15, 0.73),
            (-1.22, 0.635),
            (-1.29, 0.53),
        ]:
            self.ring(x, rad - 0.018, rad + 0.021, 0.035, "reflector")
        bulb = (-0.68, -0.015, 0.52)
        self.lathe(
            bulb,
            Z,
            [(-0.27, 0), (-0.27, 0.105), (-0.18, 0.115), (-0.13, 0.093)],
            "bronze",
        )
        self.lathe(
            bulb,
            Z,
            [
                (-0.15, 0.084),
                (-0.07, 0.112),
                (0.01, 0.152),
                (0.15, 0.17),
                (0.22, 0.142),
                (0.27, 0.066),
                (0.28, 0),
            ],
            "bulb",
        )
        # A machined drive collar and fine circular tooling marks on the face.
        for r in [0.218, 0.25]:
            self.ring(
                0.067,
                r - 0.006,
                r + 0.006,
                0.007,
                "bronze",
                (0, -1, 0),
                (-1.02, -1.60, 0.07),
            )
        for r in [0.21, 0.242]:
            self.ring(-0.246, r - 0.006, r + 0.006, 0.006, "bronze")
        self.part = 1
        self.disk((-1.57, -2.10, -0.72), (0, -1, 0), 0.075, 0.141, "brass", 0.02)
        self.disk((-1.57, -2.735, -0.72), (0, -1, 0), 0.074, 0.111, "bronze", 0.025)
        for k in range(5):
            self.ring(
                0,
                0.132,
                0.163 - 0.002 * k,
                0.02,
                "red",
                (0, -1, 0),
                (-1.57, -2.36 - 0.057 * k, -0.72),
            )
        self.part = 3
        for r in [0.246, 1.102]:
            self.ring(0.004, r - 0.009, r + 0.009, 0.008, "fixed")
        self.ring(0.064, 0.16, 0.232, 0.024, "steel")
        for t in np.radians([47, 167, 287]):
            for r in [0.29, 0.99]:
                o = (0.006, r * np.cos(t), r * np.sin(t))
                self.disk(o, X, 0.026, 0.035, "bronze", 0.009)
        self.slotted_head((0.121, 0, 0), X, 0.12, 0.75)
        # Rolled edge catching light on each blade near its throat.
        for t in np.radians([24, 144, 264]):
            self.sector(0.001, 0.275, 0.92, 0.012, t + 0.03, t + 0.052, "fixed")
        self.part = 4
        for r in [1.276, 1.428]:
            self.ring(0.222, r - 0.009, r + 0.009, 0.006, "brass")
        self.ring(0.256, 1.113, 1.145, 0.025, "bronze")
        self.part = 5
        for j, o in enumerate(self.mounting(0.22)):
            for k in range(6):
                # Sloped crest winds around the screw shank.
                ts = np.linspace(0, 2 * PI, 39)
                t0 = np.asarray(o)
                q = (
                    np.stack(
                        [
                            -0.29 + 0.040 * k + 0.04 * ts / (2 * PI),
                            0.056 * np.cos(ts),
                            0.056 * np.sin(ts),
                        ],
                        axis=1,
                    )
                    + t0
                )
                self.path(q, 0.010, "steel")
            self.slotted_head(
                np.asarray(o) + [0.111, 0, 0], X, 0.099, [0.6, -0.2, 1.2][j]
            )

    def build(self):
        X = (1, 0, 0)
        Z = (0, 0, 1)
        # Cast barrel, rear cap and bronze datum at the open mouth.
        self.part = 2
        self.lathe(
            (0, 0, 0),
            X,
            [
                (-1.92, 0.12),
                (-1.91, 0.72),
                (-1.79, 1.02),
                (-1.58, 1.23),
                (-1.31, 1.33),
                (-0.95, 1.36),
                (-0.64, 1.34),
                (-0.28, 1.40),
                (-0.16, 1.47),
                (0, 1.47),
                (0.04, 1.42),
                (0.04, 1.23),
                (-0.1, 1.19),
                (-1.45, 1.0),
                (-1.57, 0.22),
            ],
            "enamel",
        )
        self.ring(-0.02, 1.225, 1.465, 0.080, "bronze")
        self.ring(-1.31, 1.28, 1.378, 0.085, "teal")
        # Recessed fixed mask with open sectors, silver reflector and bearing.
        self.lathe(
            (0, 0, 0),
            X,
            [(-1.5, 0), (-1.4, 0.35), (-1.26, 0.63), (-0.94, 0.98), (-0.66, 1.16)],
            "reflector",
        )
        self.ring(-0.35, 0.99, 1.20, 0.06, "dark")
        for a in np.radians([24, 144, 264]):
            self.sector(-0.38, 0.22, 1.03, 0.05, a, a + PI / 3, "fixed")
        self.ring(-0.39, 0.15, 0.28, 0.13, "brass")
        for o in self.mounting(0.061):
            self.disk(o, X, 0.009, 0.083, "dark")
            self.ring(0.006, 0.057, 0.085, 0.012, "bronze", X, o)
        # Open trunnion yoke in a plane across the barrel, deck foot underneath.
        t = np.linspace(PI, 2 * PI, 61)
        pts = np.array([[-1.02, 1.56 * np.cos(k), 1.54 * np.sin(k) - 0.12] for k in t])
        self.path(pts, 0.135, "teal")
        for sign in [-1, 1]:
            y = sign * 1.56
            self.beam((-1.02, y, -0.13), (-1.02, y, 0.11), 0.138, "teal")
            self.disk((-1.02, sign * 1.23, 0.07), (0, sign, 0), 0.32, 0.32, "teal")
            self.disk((-1.02, sign * 1.53, 0.07), (0, sign, 0), 0.14, 0.29, "bronze")
            self.disk(
                (-1.02, sign * 1.65, 0.07), (0, sign, 0), 0.06, 0.175, "dark", 0.017
            )
            if sign < 0:
                self.disk(
                    (-1.02, -1.70, 0.07), (0, -1, 0), 0.25, 0.123, "steel", 0.009, 4
                )
        self.lathe(
            (-1.02, 0, 0),
            Z,
            [
                (-2.19, 0),
                (-2.19, 0.83),
                (-2.14, 0.91),
                (-2.04, 0.86),
                (-1.97, 0.6),
                (-1.91, 0.38),
                (-1.72, 0.32),
                (-1.57, 0.37),
                (-1.55, 0),
            ],
            "teal",
        )
        # Arched carrying bail: raised side straps and straight top handhold.
        h = [
            (-1.12, -1.04, 0.87),
            (-1.12, -1.04, 1.58),
            (-1.12, -0.98, 1.79),
            (-1.12, -0.81, 1.92),
            (-1.12, -0.66, 1.95),
            (-1.12, 0.66, 1.95),
            (-1.12, 0.81, 1.92),
            (-1.12, 0.98, 1.79),
            (-1.12, 1.04, 1.58),
            (-1.12, 1.04, 0.87),
        ]
        self.path(h, 0.080, "brass")
        self.disk((-1.12, -0.56, 1.95), (0, 1, 0), 1.12, 0.12, "wood")
        # Rotor hub with keyed tail. The rod fits the fixed mask and rear bearing.
        self.part = 3
        self.disk((-1.81, 0, 0), X, 1.74, 0.105, "steel")
        self.disk((-2.02, 0, 0), X, 0.22, 0.099, "steel", 0.012, 4)
        self.ring(-0.11, 0.84, 1.145, 0.11, "shutter")
        self.disk((-0.13, 0, 0), X, 0.20, 0.27, "shutter")
        for a in np.radians([24, 144, 264]):
            self.sector(-0.11, 0.19, 0.87, 0.11, a, a + PI / 3, "shutter")
        self.disk((0.07, 0, 0), X, 0.05, 0.17, "bronze")
        # Fresnel lens held at its perimeter by a separate clear-seating lip.
        self.part = 4
        if self.detail:
            self.perforated_flange(0.04, 1.16, 1.459, 0.18)
        else:
            self.ring(0.04, 1.16, 1.459, 0.18, "bronze")
        self.ring(0.17, 1.12, 1.24, 0.09, "teal")
        count = 12 if self.detail else 6
        for i in range(count):
            r0 = i / count * 1.16
            r1 = (i + 1) / count * 1.16
            if self.detail:
                rr = r1 - r0
                ridge = 0.26 + 0.067 * (1 - i / count)
                if i == 0:
                    prof = [
                        (0.342, 0),
                        (0.339, rr * 0.34),
                        (0.327, rr * 0.69),
                        (0.282, r1),
                    ]
                else:
                    prof = [
                        (0.209, r0),
                        (ridge - 0.008, r0 + 0.007),
                        (ridge, r0 + 0.016),
                        (0.209 + 0.66 * (ridge - 0.209), r0 + rr * 0.43),
                        (0.209 + 0.34 * (ridge - 0.209), r0 + rr * 0.71),
                        (0.209, r1),
                    ]
                self.lathe((0, 0, 0), X, prof[::-1], "glass")
            else:
                self.lathe(
                    (0, 0, 0),
                    X,
                    [
                        (0.205, r0),
                        (0.32 - 0.075 * (i / count), r0 + 0.020),
                        (0.205, r1),
                    ],
                    "glass",
                )
        for o in self.mounting(0.22):
            if not self.detail:
                self.disk(o, X, 0.006, 0.081, "dark")
            self.ring(0.005, 0.062, 0.083, 0.012, "brass", X, o)
        # The transverse crank slides onto the square-ended trunnion spindle.
        self.part = 1
        crank_o = (-1.02, -1.93, 0.07)
        heel = (-1.57, -1.93, -0.72)
        self.crank_hub(crank_o)
        start = np.array(crank_o) + unit(np.array(heel) - crank_o) * 0.21
        self.beam(start, heel, 0.100, "bronze")
        self.disk((-1.57, -2.04, -0.72), (0, 1, 0), 0.21, 0.147, "bronze")
        self.lathe(
            (-1.57, -2.01, -0.72),
            (0, -1, 0),
            [
                (0, 0.08),
                (0.13, 0.09),
                (0.17, 0.14),
                (0.23, 0.17),
                (0.69, 0.154),
                (0.77, 0.105),
                (0.79, 0),
            ],
            "red",
        )
        # Matched mounting screws inserted from the forward side.
        self.part = 5
        for o in self.mounting(0.22):
            self.disk(np.array(o) - [0.31, 0, 0], X, 0.32, 0.053, "steel", 0.012)
            self.disk(o, X, 0.11, 0.105, "brass", 0.02)
        if self.detail:
            self.details()
        return self


def camera(view):
    t, e, roll = np.radians(view)
    n = np.array([np.sin(t) * np.cos(e), -np.cos(t) * np.cos(e), np.sin(e)])
    r = np.array([np.cos(t), np.sin(t), 0])
    u = np.cross(n, r)
    rr = r * np.cos(roll) + u * np.sin(roll)
    uu = -r * np.sin(roll) + u * np.cos(roll)
    return np.array([rr, -uu, n])


def shade(norm, pos, name, view, detail):
    col = np.array([int(P["palette"][name][i : i + 2], 16) for i in (0, 2, 4)])
    light = unit([0.28, -0.42, 0.87])
    n = unit(norm)
    v = view
    ndv = np.abs(n @ v)
    diff = np.maximum(0, n @ light)
    hemi = n[..., 2] * 0.5 + 0.5
    refl = 2 * (n @ v)[..., None] * n - v
    spec = np.maximum(0, n @ unit(light + v))
    value = 0.51 + 0.39 * diff + 0.23 * hemi
    c = col * value[..., None]
    band = np.exp(-(((refl[..., 2] - 0.46) / 0.25) ** 2)) * np.clip(
        (refl[..., 0] + 1) * 0.63, 0, 1
    )
    if name in ("brass", "bronze", "steel", "reflector"):
        c *= 0.84
        c += band[..., None] * np.array([47, 47, 40])
        c += spec[..., None] ** 28 * 76
        if detail:
            c += (
                np.exp(-(((refl[..., 0] + 0.37) / 0.13) ** 2))[..., None]
                * np.maximum(0, refl[..., 2])[..., None]
                * 38
            )
    elif name == "glass":
        # Schlick reflectance and dielectric ridge normals govern daylight bands.
        fresnel = 0.042 + 0.958 * (1 - ndv) ** 5
        if detail:
            # Snell transmission at a ridged glass-air interface against the white studio.
            incoming = -v
            ndoti = n @ incoming
            n = np.where((ndoti > 0)[..., None], -n, n)
            ndoti = n @ incoming
            eta = 1 / 1.52
            transdir = (
                eta * incoming
                - (
                    eta * ndoti + np.sqrt(np.maximum(0, 1 - eta**2 * (1 - ndoti**2)))
                )[..., None]
                * n
            )
            sky = 0.5 + 0.5 * transdir[..., 2]
            side = 0.5 + 0.5 * transdir[..., 1]
            refcard = np.exp(-(((refl[..., 0] - 0.14) / 0.20) ** 2)) * np.clip(
                refl[..., 2] + 0.6, 0, 1
            )
            c = (col - np.array([54, 39, 36])) + (sky * 0.63 + side * 0.37)[
                ..., None
            ] * np.array([98, 64, 66])
            c += (
                refcard[..., None] * 48 + band[..., None] * 26 + fresnel[..., None] * 14
            )
            c -= np.exp(-(((refl[..., 2] + 0.27) / 0.31) ** 2))[..., None] * np.array(
                [45, 36, 30]
            )
        else:
            trans = 0.52 + 0.22 * diff + 0.14 * refl[..., 2] + 0.08 * refl[..., 0]
            c = (
                col * (0.52 + 0.58 * trans[..., None])
                + np.array([30, 36, 30]) * trans[..., None]
            )
            c += band[..., None] * 36 + fresnel[..., None] * 27
    else:
        c += (
            band[..., None] * (13 if name in ["enamel", "teal", "red"] else 7)
            + spec[..., None] ** 25 * 32
        )
    if detail and name in ("enamel", "teal", "shutter", "red", "wood"):
        gloss = np.exp(-(((refl[..., 0] - 0.18) / 0.21) ** 2)) * np.clip(
            refl[..., 2] + 0.50, 0, 1
        )
        c += gloss[..., None] * np.array([24, 27, 26])
        if name in ("enamel", "teal"):
            broad = np.exp(-(((refl[..., 2] - 0.33) / 0.34) ** 2)) * np.clip(
                0.52 - 0.44 * refl[..., 0], 0, 1
            )
            c += broad[..., None] * np.array([42, 54, 51])
        if name == "wood":
            grain = np.cos(pos[..., 1] * 155 + np.sin(pos[..., 2] * 42) * 0.7)
            c += grain[..., None] * np.array([4, 3, 2])
    return np.clip(c, 0, 255)


def dashed(draw, a, b, width, color, period):
    a = np.asarray(a)
    b = np.asarray(b)
    d = b - a
    length = np.linalg.norm(d)
    for p in np.arange(0, length, period):
        p0 = a + d * p / length
        p1 = a + d * min(length, p + period * 0.54) / length
        draw.line([tuple(p0), tuple(p1)], fill=color, width=width)


def render(
    output, view=None, width=1280, detail=False, labels=True, layout=None, explode=1.0
):
    scale = 1.5 if detail else 1.0
    w = int(width * scale)
    h = round(w * P["height"] / P["width"])
    view = view or P["view"]
    cam = camera(view)
    model = Model(detail, explode, layout).build()
    ps = np.concatenate([i[0] for i in model.geo])
    pp = ps @ cam.T
    lo = pp[:, :, :2].min(axis=(0, 1))
    hi = pp[:, :, :2].max(axis=(0, 1))
    s = min(w * 0.89 / (hi[0] - lo[0]), h * 0.70 / (hi[1] - lo[1]))
    center = (lo + hi) / 2
    centerpix = np.array([w * 0.50, h * 0.50])

    def project(p):
        return (np.asarray(p) @ cam[:2].T - center) * s + centerpix

    pp[:, :, :2] = (pp[:, :, :2] - center) * s + centerpix
    color = np.concatenate(
        [shade(n, p, name, cam[2], detail) for p, n, name, i in model.geo]
    )
    part = np.concatenate([np.full(len(p), i, np.int32) for p, n, m, i in model.geo])
    depth = np.full((h, w), -1e4, np.float32)
    img = np.full((h, w, 3), 255, np.uint8)
    ids = np.zeros((h, w), np.uint8)
    with tempfile.TemporaryDirectory() as td:
        so = Path(td) / "raster.so"
        subprocess.run(
            [
                "cc",
                "-O3",
                "-shared",
                "-fPIC",
                str(ROOT / "raster.c"),
                "-lm",
                "-o",
                str(so),
            ],
            check=True,
        )
        native = ctypes.CDLL(str(so)).raster
        buffers = (
            pp.astype(np.float32),
            color.astype(np.float32),
            part,
            depth,
            img,
            ids,
        )
        native(w, h, len(pp), *(ctypes.c_void_p(a.ctypes.data) for a in buffers))
        if detail:
            # Project every surface into a studio-key shadow map. Reconstruct only
            # visible receiver points and sample the blocker depth there.
            sun = unit([0.28, -0.42, 0.87])
            bx = unit(np.cross([0, 0, 1], sun))
            by = unit(np.cross(sun, bx))
            light_cam = np.array([bx, by, sun])
            shadow_tri = ps @ light_cam.T
            l0 = shadow_tri[:, :, :2].min(axis=(0, 1))
            l1 = shadow_tri[:, :, :2].max(axis=(0, 1))
            ss = 136.0
            border = 5.0
            sw, sh = np.ceil((l1 - l0) * ss + border * 2).astype(int)
            shadow_tri[:, :, :2] = (shadow_tri[:, :, :2] - l0) * ss + border
            light_depth = np.full((sh, sw), -1e4, np.float32)
            light_rgb = np.empty((sh, sw, 3), np.uint8)
            lid = np.zeros((sh, sw), np.uint8)
            buf = (
                shadow_tri.astype(np.float32),
                buffers[1],
                part,
                light_depth,
                light_rgb,
                lid,
            )
            native(
                int(sw),
                int(sh),
                len(pp),
                *(ctypes.c_void_p(a.ctypes.data) for a in buf)
            )
            yy, xx = np.nonzero(ids)
            for start in range(0, len(yy), 140000):
                y = yy[start : start + 140000]
                x = xx[start : start + 140000]
                uv = (np.stack([x + 0.5, y + 0.5], axis=1) - centerpix) / s + center
                xyz = np.column_stack([uv, depth[y, x]]) @ cam
                light_pos = xyz @ light_cam.T
                px = np.rint((light_pos[:, :2] - l0) * ss + border).astype(int)
                blocked = np.zeros(len(y))
                for ox, oy in [
                    (0, 0),
                    (0, 2),
                    (0, -2),
                    (2, 0),
                    (-2, 0),
                    (2, 2),
                    (-2, -2),
                ]:
                    blocked += (
                        light_depth[
                            np.clip(px[:, 1] + oy, 0, sh - 1),
                            np.clip(px[:, 0] + ox, 0, sw - 1),
                        ]
                        > light_pos[:, 2] + 0.033
                    )
                c = img[y, x].astype(float)
                amount = (blocked / 7 * 0.26)[:, None]
                img[y, x] = np.clip(
                    c * (1 - amount) + np.array([7, 14, 18]) * amount, 0, 255
                )
    # Fine contour at silhouettes; plate ground remains solid white.
    raw = Image.fromarray(img)
    guide = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(guide)
    u = w / 1280.0

    def guide_line(a, b, minor=False):
        dashed(
            d,
            project(a),
            project(b),
            max(1, round(u * (0.85 if minor else 1.12))),
            (150, 160, 151) if minor else (101, 133, 124),
            u * (7 if minor else 10),
        )

    O = model.layout
    guide_line((-1.02, -1.93 + O[0], 0.07), (-1.02, -1.70, 0.07))
    guide_line((-0.39, 0, 0), (O[3] + 0.22, 0, 0))
    for j, (_, y, z) in enumerate(model.mounting(0)):
        guide_line((0.04, y, z), (O[4] + 0.22, y, z), True)
    guide.paste(raw, mask=Image.fromarray((ids != 0).astype("uint8") * 255))
    occup = Image.fromarray((ids != 0).astype("uint8") * 255)
    if detail:
        contour = np.asarray(occup, dtype=np.int16) - np.asarray(
            occup.filter(ImageFilter.MinFilter(3)), dtype=np.int16
        )
        guide.paste(
            Image.new("RGB", (w, h), (29, 51, 50)),
            mask=Image.fromarray((contour * 0.42).astype("uint8")),
        )
    if detail:
        # The main insertion datum lies in front of the open mouth but behind
        # solid parts. Depth-test each dash so the guide emerges from the bore.
        def depth_datum(a, b):
            a = np.asarray(a, float)
            b = np.asarray(b, float)
            p0 = project(a)
            p1 = project(b)
            length = np.linalg.norm(p1 - p0)
            steps = max(2, round(length * 1.5))
            wave = np.linspace(0, 1, steps)
            pix = p0 + (p1 - p0) * wave[:, None]
            z = (a @ cam[2]) + (b - a) @ cam[2] * wave
            ix = np.clip(np.rint(pix[:, 0]).astype(int), 0, w - 1)
            iy = np.clip(np.rint(pix[:, 1]).astype(int), 0, h - 1)
            vis = (
                (z > depth[iy, ix] + 0.014)
                & (ids[iy, ix] != 0)
                & ((wave * length) % (u * 10) < u * 5.4)
            )
            dd = ImageDraw.Draw(guide)
            run = None
            for j, v in enumerate(vis):
                if v and run is None:
                    run = j
                if run is not None and (not v or j + 1 == steps):
                    dd.line(
                        [tuple(pix[run]), tuple(pix[max(j - 1, run)])],
                        fill=(144, 163, 150),
                        width=max(1, round(0.9 * u)),
                    )
                    run = None

        depth_datum((-0.27, 0, 0), (O[2] - 2.02, 0, 0))
    if labels:
        d = ImageDraw.Draw(guide)
        font = ImageFont.truetype(str(font_path("DejaVuSans.ttf")), round(14.2 * u))
        places = [
            (-1.57, -2.53, -0.72),
            (-0.90, -1.22, 0.46),
            (-0.03, -0.22, -1.10),
            (0.272, 0.57, 0.81),
            (0.31, model.mounting(0)[-1][1], model.mounting(0)[-1][2]),
        ]
        sides = ["bottom", "top", "bottom", "top", "bottom"]
        for j, p in enumerate(places):
            ax, ay = project(np.asarray(p) + model.translation(j + 1))
            top = sides[j] == "top"
            ty = (0.11 if top else 0.885) * h
            dx = [-0.025, -0.048, 0.018, 0.035, 0.01][j] * w
            tx = np.clip(ax + dx, 0.065 * w, 0.93 * w)
            line_end = ty + (18 * u if top else -8 * u)
            bend = ay + (-1 if top else 1) * min(abs(line_end - ay) * 0.38, 24 * u)
            d.line(
                [(ax, ay), (tx, bend), (tx, line_end)],
                fill=(112, 130, 125),
                width=max(1, round(0.85 * u)),
            )
            rad = 1.8 * u
            d.ellipse((ax - rad, ay - rad, ax + rad, ay + rad), fill=(68, 92, 84))
            d.text((tx, ty), P["labels"][j], font=font, fill=(43, 65, 62), anchor="mt")
    if scale != 1:
        guide = guide.resize(
            (width, round(width * P["height"] / P["width"])), Image.Resampling.LANCZOS
        )
    guide.save(output)
    bb = []
    for j in range(1, 6):
        ys, xs = np.nonzero(ids == j)
        if len(xs) == 0:
            bb.append([0, 0, 0, 0])
            continue
        bb.append(
            [
                round(xs.min() / w, 3),
                round(ys.min() / h, 3),
                round(xs.max() / w, 3),
                round(ys.max() / h, 3),
            ]
        )
    return {
        "width": width,
        "part_boxes_xyxy_frame_fraction": bb,
        "lens_face_foreshortening": round(float(cam[2, 0]), 3),
        "subject_frame_area": round(float(np.mean(ids > 0)), 4),
        "frame_shutter_box_gap_fraction": round(bb[2][0] - bb[1][2], 3),
        "shutter_lens_box_gap_fraction": round(bb[3][0] - bb[2][2], 3),
        "lens_screws_box_gap_fraction": round(bb[4][0] - bb[3][2], 3),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", default="lamp.png")
    parser.add_argument("--study", action="store_true")
    parser.add_argument("--width", type=int, default=P["width"])
    parser.add_argument("--view", nargs=3, type=float)
    parser.add_argument("--offsets", nargs=5, type=float)
    parser.add_argument("--no-labels", action="store_true")
    parser.add_argument("--assembled", action="store_true")
    args = parser.parse_args()
    print(
        json.dumps(
            render(
                args.output,
                args.view,
                args.width,
                not args.study,
                not args.no_labels,
                args.offsets,
                0.0 if args.assembled else 1.0,
            )
        )
    )
