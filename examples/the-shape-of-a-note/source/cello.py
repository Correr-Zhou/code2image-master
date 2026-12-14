"""Parametric cello construction, measured from the centre of the lower block."""

import numpy as np
from scipy.interpolate import PchipInterpolator
from engine import Model
from math import pi

# Right half of the plate outline; paired tangent handles preserve the corner points.
OUTLINE = [
    ((0, 0), (11, 0), (21.9, 3.3), (22.2, 15.3)),
    ((22.2, 15.3), (22.7, 22.0), (20.9, 25.1), (16.9, 28.6)),
    ((16.9, 28.6), (15.3, 30.0), (14.6, 30.8), (15.5, 32.8)),
    ((15.5, 32.8), (13.7, 32.0), (11.0, 33.0), (10.95, 39.5)),
    ((10.95, 39.5), (10.9, 44.0), (12.1, 46.2), (14.75, 46.5)),
    ((14.75, 46.5), (13.25, 48.1), (14.25, 50.45), (15.5, 53.0)),
    ((15.5, 53.0), (19.9, 60.6), (16.4, 69.45), (10.7, 72.4)),
    ((10.7, 72.4), (7.2, 74.35), (3.4, 75.4), (0, 75.4)),
]


def bezier(cp, t):
    a, b, c, d = np.asarray(cp)
    t = np.asarray(t)[..., None]
    return (
        (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t**3 * d
    )


def curve(chain, n=32):
    return np.concatenate(
        [bezier(seg, np.linspace(0, 1, n, endpoint=False)) for seg in chain]
        + [np.array([chain[-1][-1]])]
    )


def path3(x, y, z):
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


def mix(a, b, t):
    return a + (b - a) * t


class Cello:
    def __init__(self, rib_depth=11.4, arch=2.85):
        self.m = Model()
        self.rib = rib_depth
        self.arch = arch
        edge = curve(OUTLINE, 60)
        ds = np.linalg.norm(np.diff(edge, axis=0), axis=1)
        self.s = np.r_[0, ds.cumsum()] / ds.sum()
        self.edge = PchipInterpolator(self.s, edge, axis=0)
        # Central axis is strictly ordered even opposite the outward corner hooks.
        self.axis = PchipInterpolator(
            [0, 0.18, 0.38, 0.52, 0.69, 0.85, 1],
            [0.02, 12.2, 28.0, 40.0, 53.0, 65.0, 75.38],
        )

    def plate(self, s, u, back=False):
        s, u = np.broadcast_arrays(s, u)
        w, y = self.edge(s).T if s.ndim == 1 else np.moveaxis(self.edge(s), -1, 0)
        x = w * u
        y = self.axis(s) * (1 - u * u) + y * u * u
        transverse = np.maximum(0, 1 - u * u)
        longitudinal = np.sin(pi * s).clip(0, 1) ** 0.55
        dome = self.arch * transverse**1.5 * longitudinal
        # Shallow scoop just inside the purfling.
        channel = 0.22 * np.exp(-(((abs(u) - 0.88) / 0.095) ** 2)) * longitudinal
        z = (
            self.rib + 0.25 + dome - channel
            if not back
            else -0.3 - 0.82 * dome + 0.6 * channel
        )
        return path3(x, y, z)

    def at(self, x, y):
        # Invert the longitudinal parameter on the local transverse rail.
        x, y = np.broadcast_arrays(x, y)
        lo = np.zeros_like(y, dtype=float) + 0.00001
        hi = 1 - lo
        for _ in range(26):
            s = (lo + hi) * 0.5
            u = np.clip(x / np.maximum(0.001, self.edge(s)[..., 0]), -1, 1)
            yp = self.plate(s, u)[..., 1]
            lo = np.where(yp < y, s, lo)
            hi = np.where(yp < y, hi, s)
        return path3(x, y, self.plate(s, u)[..., 2])

    def ribbon(self, part, y0, y1, width, zcurve, h, role, nrails=5):
        m = self.m
        m.part(part)
        ts = np.linspace(0, 1, 65)

        def surf(t, u):
            return path3(width(t) * u, y0 + (y1 - y0) * t, zcurve(t) - h * u * u)

        grid = surf(ts[:, None], np.linspace(-1, 1, 17)[None, :])
        m.surface(grid)
        for side in (-1, 1):
            rail = surf(ts, side)
            lower = rail - [0, 0, 0.75]
            m.surface(np.stack([rail, lower]))
            m.line(lower, role, 0.95, 0.7)
        m.surface(np.stack([surf(ts, -1) - [0, 0, 0.75], surf(ts, 1) - [0, 0, 0.75]]))
        for u in np.linspace(-1, 1, nrails):
            m.line(
                surf(ts, u),
                role,
                1.1 if abs(u) == 1 else 0.7,
                1.1 if abs(u) == 1 else 0.7,
            )
        for t in np.linspace(0, 1, 9):
            m.line(surf(t, np.linspace(-1, 1, 33)), role, 0.85, 0.8)
        for t in (0.0, 1.0):
            arc = surf(t, np.linspace(-1.0, 1.0, 42))
            bottom = arc.copy()
            bottom[:, 2] = np.min(arc[:, 2]) - 0.73
            m.surface(np.stack([arc, bottom]))
            m.line(arc, role, 1.32)
            m.line(bottom, role, 1.0, 0.87)
            for k in (0, 10, 26, -1):
                m.line([arc[k], bottom[k]], role, 0.78, 0.86)
        return surf

    def cylinder(self, a, b, r, role, width=0.8, rings=3):
        m = self.m
        a, b = np.array(a), np.array(b)
        axis = (b - a) / np.linalg.norm(b - a)
        v = np.cross(axis, [0.15, 0.32, 0.93])
        v /= np.linalg.norm(v)
        w = np.cross(axis, v)
        angle = np.linspace(0, 2 * pi, 25)
        circle = (np.cos(angle)[:, None] * v + np.sin(angle)[:, None] * w) * r
        m.surface(np.array([a + circle, b + circle]))
        for t in np.linspace(0, 1, rings):
            m.line(mix(a, b, t) + circle, role, width)
        for i in range(0, 24, 6):
            m.line([a + circle[i], b + circle[i]], role, width)

    def gears(self):
        m = self.m
        m.part("endpin")
        self.cylinder([0, -1.7, 5.8], [0, 0.3, 5.8], 1.15, "neck", 1.15, 4)
        self.cylinder([0, -13, 5.8], [0, -1.7, 5.8], 0.27, "fitting", 0.82, 2)
        # Neck with its heel returning to the upper block.
        m.part("neck")
        t = np.linspace(0, 1, 75)
        ang = np.linspace(0, np.pi, 49)
        y = 72.0 + 31.65 * t
        board_top = 21.94 - 1.83 * (y - 44.8) / 58.8
        rx = 2.19 - 0.64 * t + 0.64 * np.exp(-((t / 0.10) ** 2))
        shoulder = board_top - 0.78 - 0.64
        thickness = 2.12 + 9.2 * np.exp(-((t / 0.112) ** 2))
        g = path3(
            rx[:, None] * np.cos(ang),
            y[:, None],
            shoulder[:, None] - thickness[:, None] * np.sin(ang),
        )
        m.surface(g)
        m.surface(np.stack([g[:, 0], g[:, -1]]))
        for i in range(0, 49, 6):
            m.line(g[:, i], "neck", 1.12, 0.92)
        for i in [0, 2, 5, 8, 12, 20, 34, 50, 64, 74]:
            m.line(g[i], "neck", 0.84, 0.92)
        self.ribbon(
            "board",
            44.8,
            103.6,
            lambda t: 3.18 - 1.59 * t,
            lambda t: 21.94 - 1.83 * t,
            0.78,
            "fitting",
            7,
        )
        tw = PchipInterpolator(
            [0, 0.16, 0.42, 0.72, 0.96, 1], [0.85, 1.28, 1.55, 2.55, 3.50, 3.45]
        )
        self.tail = self.ribbon(
            "tailpiece", 2.9, 22.0, tw, lambda t: 13.3 + 4.9 * t, 0.52, "fitting", 5
        )
        m.part("tailgut")
        for s in (-1, 1):
            m.line(
                curve(
                    [
                        (
                            (0.65 * s, 3.5, 13.4),
                            (0.67 * s, 0.6, 13.2),
                            (0.84 * s, -1.45, 10.4),
                            (0.7 * s, -1.5, 6.0),
                        )
                    ]
                ),
                "neck",
                1.3,
            )
        # S-curved pegbox cheeks with string channel.
        m.part("pegbox")
        t = np.linspace(0, 1, 31)
        y = 103.6 + 12.6 * t
        z = 19.9 - 6.4 * np.sin(t * pi * 0.71)
        for s in (-1, 1):
            x = s * (1.34 + 0.38 * t)
            g = np.stack(
                [
                    path3(x - 0.22, y, z + 0.7),
                    path3(x + 0.22, y, z + 0.7),
                    path3(x + 0.22, y, z - 2.4),
                    path3(x - 0.22, y, z - 2.4),
                    path3(x - 0.22, y, z + 0.7),
                ],
                axis=1,
            )
            m.surface(g)
            for k in range(4):
                m.line(g[:, k], "neck", 1.15)
        for i in range(4):
            t = 0.16 + i * 0.200
            s = (-1) ** i
            p = np.array([0, 103.6 + 12.6 * t, 19.3 - 6.4 * np.sin(t * pi * 0.71)])
            self.cylinder(
                p + [-s * 1.8, 0, 0], p + [s * 4.0, 0, 0], 0.39, "fitting", 0.75, 3
            )
            a = np.linspace(0, 2 * pi, 33)
            slices = []
            for d, r in [
                (3.7, 0.33),
                (3.91, 0.38),
                (4.02, 0.68),
                (4.35, 0.92),
                (4.74, 1),
                (5.04, 0.90),
                (5.28, 0.65),
                (5.40, 0.28),
                (5.43, 0.07),
            ]:
                slices.append(
                    path3(
                        p[0] + s * d,
                        p[1] + 1.26 * r * np.cos(a),
                        p[2] + 0.83 * r * np.sin(a),
                    )
                )
            g = np.array(slices)
            m.surface(g)
            for k in (0, 2, 4, 6, 8):
                m.line(g[k], "fitting", 0.85, 1)
            for k in range(0, 32, 4):
                m.line(g[:, k], "fitting", 0.88, 1)
