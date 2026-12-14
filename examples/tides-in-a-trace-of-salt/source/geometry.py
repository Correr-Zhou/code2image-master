"""Parametric construction. Distances use one common tabletop unit."""

from dataclasses import dataclass, field
import numpy as np
from scipy.interpolate import CubicSpline
from numba import njit

TAU = 2 * np.pi


def grid(nu, nv):
    return np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij")


def vec(x, y, z):
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


def unit(v):
    return v / np.maximum(1e-10, np.linalg.norm(v, axis=-1, keepdims=True))


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


@dataclass
class Patch:
    xyz: np.ndarray
    uv: np.ndarray
    kind: str
    data: dict = field(default_factory=dict)


def patch(xyz, u, v, kind, **data):
    return Patch(xyz, np.stack([u, v], axis=-1), kind, data)


class Camera:
    def __init__(self, az, el, width, target=(0, 0, 0.78), ratio=1.46):
        a, e = np.radians([az, el])
        self.right = np.array([np.cos(a), np.sin(a), 0])
        self.up = np.array([-np.sin(a) * np.sin(e), np.cos(a) * np.sin(e), np.cos(e)])
        self.eye = unit(np.cross(self.right, self.up))
        self.target = np.array(target)
        self.width = width
        self.height = width / ratio
        self.ratio = ratio

    def project(self, pts, w, h):
        p = pts - self.target
        return np.stack(
            [
                w * (0.5 + (p @ self.right) / self.width),
                h * (0.5 - (p @ self.up) / self.height),
                p @ self.eye,
            ],
            axis=-1,
        )


class Shell:
    def __init__(self, tilt=42, end=-1.35, growth=0.19, size=2.24, x=-0.80, y=-0.21):
        a = np.radians(tilt)
        self.e1 = np.array([1.0, 0, 0])
        self.e2 = np.array([0.0, np.cos(a), np.sin(a)])
        self.n = np.cross(self.e1, self.e2)
        self.origin = np.array([x, y, 0.0])
        self.end = end
        self.g = growth
        self.size = size
        self.ratio = np.exp(-TAU * growth)
        # Consecutive septa start at the protoconch and widen through the whorls.
        b = [-18.75]
        while b[-1] < -1.83:
            t = b[-1]
            b.append(
                t
                + 0.245
                + 0.093 * (t + 18.75) / 18.75
                + 0.024 * np.sin(t * 2.3)
                + 0.017 * np.cos(t * 4.1)
            )
        self.bounds = np.array(b + [0.0])
        self.count = len(b)
        self.last = self.count - 1
        self.origin[2] = (
            -min(
                self.surface(i, *grid(18, 19))[..., 2].min() for i in range(self.count)
            )
            + 0.013
        )

    def radius(self, t):
        return (
            self.size
            * np.exp(self.g * t)
            * (1 + 0.013 * np.sin(2.2 * t + 0.2) + 0.006 * np.sin(4.1 * t))
        )

    def spike(self, t, loc, w):
        return np.maximum(0, 1 - np.abs(t - loc) / w)

    def broken(self, t):
        # Three lost splinters on the adult lip, one forked break at the shoulder.
        return (
            0.115 * self.spike(t, -0.68, 0.09)
            + 0.036 * self.spike(t, -0.55, 0.042)
            + self.spike(t, -1.89, 0.096) * 0.098
            + self.spike(t, -1.76, 0.048) * 0.052
            + self.spike(t, -0.13, 0.047) * 0.049
            + self.spike(t, -0.24, 0.025) * 0.02
        )

    def coord(self, i, u, v, depth=True):
        q0, q1 = self.bounds[i : i + 2]
        q = q0 + (q1 - q0) * u
        # The septal trace sweeps sharply back at its umbilical attachment.
        bend = (
            0.34 * np.sin(np.pi * v) ** 1.3
            - 0.50 * (1 - v) ** 2.5
            + 0.035 * np.sin(TAU * v) * np.sin(1.7 * q)
        )
        # The mature free lip is a shallow scallop, with the root remaining attached.
        bend += smoothstep((q + 1.5) / 1.5) * (0.26 * np.sin(np.pi * v) - 0.07 * v)
        t = q + bend
        radius = self.radius(t)
        ri = self.radius(t - TAU)
        radial = ri + (radius - ri) * v
        radial -= radius * (
            self.broken(t) * v**4 + self.broken(t - TAU) * (1 - v) ** 4 * self.ratio
        )
        ang = self.end - t
        sx, sy = radial * np.cos(ang), radial * np.sin(ang)
        # Both shoulders have nearly planar, very narrow cut edges.
        w = np.clip((u - 0.010) / 0.981, 0, 1)
        if i == self.last:
            wu = 1 - np.exp(-w * 13)
            bowl = 0.88 * np.maximum(0, np.sin(np.pi * v)) ** 0.69 * wu
            bowl *= 0.84 + 0.16 * np.cos(u * np.pi)
            bowl *= 0.72 - 0.53 * smoothstep((u - 0.59) / 0.41)
        else:
            bowl = (
                np.maximum(0, np.sin(np.pi * w)) ** 0.77
                * np.maximum(0, np.sin(np.pi * v)) ** 0.68
            )
            bowl *= 0.38 + 0.068 * np.sin(i * 0.9) + 0.11 * (1 - v)
        d = -(radius - ri) * bowl
        return sx, sy, d if depth else np.zeros_like(d)

    def surface(self, i, u, v):
        x, y, d = self.coord(i, u, v)
        return (
            self.origin
            + x[..., None] * self.e1
            + y[..., None] * self.e2
            + d[..., None] * self.n
        )

    def patches(self):
        out = []
        for i in range(self.count):
            fine = self.radius(self.bounds[i + 1]) / self.size
            nu = 23 + int(fine * 30)
            if i == self.last:
                nu = 166
            u, v = grid(nu, 73)
            out.append(
                patch(
                    self.surface(i, u, v),
                    u,
                    v,
                    "shell",
                    i=i,
                    last=i == self.last,
                    span=self.bounds[i + 1] - self.bounds[i],
                    r=self.radius(self.bounds[i + 1]),
                    q=self.bounds[i],
                )
            )
        # Narrow broken cut wall along the spiral. Local thickness scales with age.
        u, v = grid(2100, 4)
        t = self.bounds[0] - 0.02 + (0 - self.bounds[0] + 0.02) * u
        r = self.radius(t) * (1 - self.broken(t))
        a = self.end - t
        thick = (0.0018 + 0.0105 * r) * (1 + 0.14 * np.sin(t * 63))
        radial = r + v * thick
        xyz = (
            self.origin
            + (radial * np.cos(a))[..., None] * self.e1
            + (radial * np.sin(a))[..., None] * self.e2
            + (0.002 - 0.008 * v)[..., None] * self.n
        )
        out.append(patch(xyz, u, v, "rim", start=self.bounds[0]))
        # A small rounded outer return shows the shell has thickness behind the saw cut.
        radial = r + thick * (1 + 0.04 * v) - 0.10 * r * v**2
        xyz = (
            self.origin
            + (radial * np.cos(a))[..., None] * self.e1
            + (radial * np.sin(a))[..., None] * self.e2
            + (-0.008 - (0.17 * r) * v)[..., None] * self.n
        )
        out.append(patch(xyz, u, v, "flank", start=self.bounds[0]))
        return out


class Scene:
    def __init__(self, config):
        cfg = config
        self.shell = Shell(**cfg.get("shell", {}))
        self.parts = self.shell.patches()
        self.light = unit(np.array(cfg.get("light", [-0.65, -0.74, 1.7])))
        self.camera = Camera(**cfg["camera"])
        self.brush = cfg.get("brush", {})
        self.set_roll(cfg.get("roll", {}))
        self.open_sheet()
        self.folded_wrack()

    def set_roll(self, cfg):
        deg = cfg.get("angle", -12)
        a = np.radians(deg)
        self.axis = np.array([np.cos(a), np.sin(a), 0.0])
        self.side = np.array([-np.sin(a), np.cos(a), 0.0])
        self.roll_r = r = cfg.get("radius", 0.48)
        self.length = cfg.get("length", 4.5)
        self.roll_x = cfg.get("x", 0.58)
        points = np.concatenate([p.xyz.reshape(-1, 3) for p in self.parts])
        dz = points[:, 2] - r
        dx = (points[:, 0] - self.roll_x) * self.axis[0] + points[:, 1] * self.axis[1]
        ok = (np.abs(dz) < r) & (np.abs(dx) < self.length / 2)
        depth = points[ok] @ self.side
        tangent = (depth + np.sqrt(np.maximum(0, r * r - dz[ok] ** 2))).max()
        self.roll_o = (
            self.axis * self.roll_x + tangent * self.side + np.array([0.0, 0.0, r])
        )
        self.page_length = cfg.get("page", 2.45)

    def open_sheet(self):
        u, v = grid(153, 83)
        r = self.roll_r
        xx = (u - 0.5) * self.length + 0.015 * np.sin(31 * v + 1.4) * np.abs(
            u - 0.5
        ) ** 3 * 8
        deckle = (
            0.014 * np.sin(19 * u)
            + 0.009 * np.sin(89 * u + 0.3)
            + 0.006 * np.sin(312 * u)
        ) * v**4
        yy = -self.page_length * v + deckle
        zz = (
            0.009
            + 0.022 * v**3
            + 0.042 * (np.sin(2 * u * np.pi + 2.6 * v) * 0.5 + 0.5) ** 3 * v**2
            + 0.065 * (np.exp(-(((u - 0.045) / 0.085) ** 2))) * v**6
        )
        p = (
            self.roll_o
            + xx[..., None] * self.axis
            + yy[..., None] * self.side
            + (zz - r)[..., None] * np.array([0, 0, 1.0])
        )
        self.parts.append(patch(p, u, v, "chart"))

    def sheet_z(self, p):
        a = (p - self.roll_o) @ self.axis / self.length + 0.5
        b = -(p - self.roll_o) @ self.side / self.page_length
        z = (
            0.009
            + 0.022 * b**3
            + 0.042 * (np.sin(2 * a * np.pi + 2.6 * b) * 0.5 + 0.5) ** 3 * b**2
            + 0.065 * np.exp(-(((a - 0.045) / 0.085) ** 2)) * b**6
        )
        return np.where((a >= 0) & (a <= 1) & (b >= 0) & (b <= 1), z, 0.0)

    def folded_wrack(self):
        s = self.shell
        idx = s.last

        def at(u, v, depth):
            x, y, d = s.coord(idx, np.array(u), np.array(v))
            return s.origin + x * s.e1 + y * s.e2 + depth * s.n

        # Root ends beneath the near septum. A small lift at the fracture takes
        # the ribbon over the cut, then its flexible blades flatten on the chart.
        lip = at(1 - 0.68 / abs(s.bounds[-2]), 1, 0.010)
        a = lip + np.array([0.14, -0.14, -0.15])
        b = lip + np.array([0.12, -0.44, -0.45])
        b[2] = max(0.135, b[2])
        c = b + [0.28, -0.36, 0]
        c[2] = 0.105
        controls = np.array(
            [
                at(-0.017, 0.43, -0.040),
                at(0.07, 0.43, -0.066),
                at(0.18, 0.61, -0.095),
                at(0.29, 0.64, -0.080),
                at(0.40, 0.68, -0.07),
                at(0.51, 0.82, -0.067),
                lip,
                a,
                b,
                c,
                c + [-0.24, -0.25, -0.045],
                c + [-0.70, -0.20, -0.08],
                c + [-1.16, -0.36, -0.04],
                c + [-1.56, -0.18, -0.085],
                c + [-1.96, -0.24, -0.076],
            ]
        )
        # Arclength knots avoid artificial accelerations at short contact arcs.
        knots = np.r_[0, np.cumsum(np.linalg.norm(np.diff(controls, axis=0), axis=1))]
        self.alga_path = CubicSpline(knots / knots[-1], controls, bc_type="natural")
        parts = ribbon(self.alga_path, 0, 0.090)
        # Interrupted intervals and unequal fork angles of one dried thallus.
        specs = [
            (0.20, 0.24, 0.11, 0.12, 0.084),
            (0.302, -0.12, -0.12, 0.22, 0.077),
            (0.435, 0.30, 0.06, -0.17, 0.097),
            (0.53, 0.40, -0.22, -0.04, 0.130),
            (0.64, 0.28, -0.31, 0.018, 0.087),
            (0.735, -0.30, 0.33, 0.08, 0.159),
            (0.785, -0.41, -0.26, 0.046, 0.122),
            (0.88, -0.34, 0.24, 0.035, 0.132),
        ]
        for j, (t, dx, dy, dz, width) in enumerate(specs):
            base = self.alga_path(t)
            delta = np.array([dx, dy, dz])
            bend = np.array([-dy, dx, 0.1]) * 0.34 * (-1) ** j
            path = CubicSpline(
                [0, 0.30, 0.68, 1.0],
                np.array(
                    [
                        base,
                        base + delta * 0.33 + bend * 0.2,
                        base + delta * 0.65 + bend,
                        base + delta,
                    ]
                ),
                bc_type="natural",
            )
            parts += ribbon(path, j + 1, width)
            if j in (0, 2, 3, 5, 6, 7):
                root = path(0.49)
                fork = np.array(
                    [dx * 0.59 - dy * 0.54, dy * 0.56 + dx * 0.52, dz * 0.38]
                )
                path2 = CubicSpline(
                    [0, 0.46, 1.0],
                    np.array(
                        [root, root + fork * 0.46 + [0.026, 0.018, 0.025], root + fork]
                    ),
                    bc_type="natural",
                )
                parts += ribbon(path2, j + 11, width * 0.74)
        for p in parts:
            floor = self.sheet_z(p.xyz) + 0.007
            p.xyz[..., 2] = np.maximum(
                p.xyz[..., 2], floor + 0.003 * np.sin(p.uv[..., 1] * np.pi)
            )
        u, v = grid(511, 13)
        c = self.alga_path(u)
        tangent = unit(self.alga_path(u, 1))
        lateral = unit(np.cross(tangent, [0, 0, 1]))
        normal = unit(np.cross(lateral, tangent))
        rad = 0.010 + 0.007 * np.sin(np.pi * u) ** 0.55 + 0.002 * np.sin(21 * u)
        core = c + rad[..., None] * (
            np.cos(TAU * v)[..., None] * lateral + np.sin(TAU * v)[..., None] * normal
        )
        core[..., 2] = np.maximum(
            core[..., 2], self.sheet_z(core) + 0.009 + 0.003 * np.sin(TAU * v)
        )
        parts.append(patch(core, u, v, "stipe", j=0))
        self.parts += parts


def ribbon(curve, j, width):
    u, v = grid(141, 19)
    center = curve(u)
    tangent = unit(curve(u, 1))
    h = unit(np.cross(tangent, [0, 0, 1]))
    n = unit(np.cross(h, tangent))
    twist = 0.34 + 0.74 * np.sin(9 * u + 0.8 * j) + 0.68 * np.sin(16 * u + 1.9 * j)
    if j >= 3:
        twist = 0.19 + 0.45 * np.sin(9 * u + 0.65 * j) + 0.41 * np.sin(14 * u + 1.9 * j)
    if j == 0:
        twist = 1.5 * np.sin(13 * u + 0.3) + 0.4
    cross = np.cos(twist)[..., None] * h + np.sin(twist)[..., None] * n
    l = (
        (np.sin(np.pi * u) ** 0.58 * (0.85 + 0.15 * np.sin(9 * u + j)) + 0.06)
        if j
        else 0.26 + 0.74 * np.sin(np.pi * u) ** 0.4
    )
    w = (
        width
        * l
        * (1 + 0.065 * np.sin(38 * u + 2 * j) + 0.052 * np.sin(53 * u + 0.4 * j))
    )
    d = (2 * v - 1) * w * 0.5
    p = (
        center
        + cross * d[..., None]
        + n
        * (w * (0.17 * np.sin(np.pi * v) - 0.11 * np.sin(TAU * v + 9 * u)))[..., None]
    )
    p[..., 2] = np.maximum(0.022, p[..., 2])
    return [patch(p, u, v, "wrack", j=j)]


@njit(cache=False)
def raster_mesh(coords, attrs, idx, depth, ids, values):
    h, w = ids.shape
    n, m, _ = coords.shape
    for i in range(n - 1):
        for j in range(m - 1):
            for tri in range(2):
                ia, ja = i, j
                ib, jb = (i + 1, j) if tri == 0 else (i + 1, j + 1)
                ic, jc = (i + 1, j + 1) if tri == 0 else (i, j + 1)
                ax, ay, az = coords[ia, ja]
                bx, by, bz = coords[ib, jb]
                cx, cy, cz = coords[ic, jc]
                area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
                if abs(area) < 1e-8:
                    continue
                for y in range(
                    max(0, int(np.ceil(min(ay, by, cy) - 0.5))),
                    min(h, int(np.floor(max(ay, by, cy) - 0.5)) + 1),
                ):
                    for x in range(
                        max(0, int(np.ceil(min(ax, bx, cx) - 0.5))),
                        min(w, int(np.floor(max(ax, bx, cx) - 0.5)) + 1),
                    ):
                        ex = x + 0.5 - ax
                        ey = y + 0.5 - ay
                        s = (ex * (cy - ay) - ey * (cx - ax)) / area
                        t = ((bx - ax) * ey - (by - ay) * ex) / area
                        if s >= 0 and t >= 0 and s + t <= 1:
                            z = az + s * (bz - az) + t * (cz - az)
                            if z >= depth[y, x]:
                                depth[y, x] = z
                                ids[y, x] = idx
                                for k in range(attrs.shape[2]):
                                    a = attrs[ia, ja, k]
                                    values[y, x, k] = (
                                        a
                                        + s * (attrs[ib, jb, k] - a)
                                        + t * (attrs[ic, jc, k] - a)
                                    )
