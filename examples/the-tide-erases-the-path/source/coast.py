"""Editable shoreline, walking line, contact patches, and pinhole camera (metres)."""

import numpy as np
from scipy.interpolate import CubicSpline


class Camera:
    def __init__(self, settings, slope):
        self.slope = slope
        eye, target, fov = settings
        self.eye = np.array(eye)
        forward = np.array(target) - self.eye
        self.forward = forward / np.linalg.norm(forward)
        right = np.cross(self.forward, [0, 0, 1])
        self.right = right / np.linalg.norm(right)
        self.up = np.cross(self.right, self.forward)
        self.tan = np.tan(np.radians(fov) / 2)

    def project(self, x, y, z=None):
        if z is None:
            z = -self.slope * y
        p = np.stack(np.broadcast_arrays(x, y, z), axis=-1) - self.eye
        d = p @ self.forward
        return np.stack(
            [
                0.5 + 0.5 * (p @ self.right) / (d * self.tan),
                0.5 - 8 / 9 * (p @ self.up) / (d * self.tan),
            ],
            axis=-1,
        )

    def plane(self, u, v):
        # Analytic camera-ray intersection with the inclined reference plane.
        a = (u - 0.5) * 2 * self.tan
        b = (0.5 - v) * 1.125 * self.tan
        dr = [self.forward[i] + a * self.right[i] + b * self.up[i] for i in range(3)]
        t = -(self.eye[2] + self.slope * self.eye[1]) / (dr[2] + self.slope * dr[1])
        return self.eye[0] + t * dr[0], self.eye[1] + t * dr[1]


def steps(anchors, stride=0.44, length=0.27, spread=0.087):
    p = np.array(anchors)
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    walk = CubicSpline(t, p)
    param = np.linspace(0, t[-1], 1200)
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(walk(param), axis=0), axis=1))]
    result = []
    distance = 0.08
    rng = np.random.default_rng(71342)
    for i in range(80):
        if distance >= arc[-1]:
            break
        tt = np.interp(distance, arc, param)
        d = walk(tt, 1)
        d /= np.linalg.norm(d)
        side = 1 if i % 2 else -1
        q = walk(tt) + side * (spread + rng.uniform(-0.012, 0.015)) * np.array(
            [d[1], -d[0]]
        )
        angle = (
            np.arctan2(d[0], d[1])
            + side * rng.uniform(0.05, 0.15)
            + rng.normal(0, 0.028)
        )
        result.append((q[0], q[1], angle, side, length * rng.uniform(0.95, 1.04), i))
        distance += stride * rng.uniform(0.90, 1.10)
    return result


# Coordinates in foot lengths. Positive local transverse coordinate is the outer edge.
SOLE = [
    (-0.015, -0.52),
    (-0.113, -0.477),
    (-0.129, -0.365),
    (-0.09, -0.225),
    (-0.034, -0.105),
    (-0.044, -0.018),
    (-0.133, 0.085),
    (-0.183, 0.151),
    (-0.181, 0.236),
    (-0.125, 0.291),
    (-0.035, 0.284),
    (0.08, 0.246),
    (0.15, 0.183),
    (0.174, 0.088),
    (0.147, -0.056),
    (0.105, -0.187),
    (0.111, -0.318),
    (0.114, -0.426),
    (0.059, -0.501),
]
TOES = [
    (-0.139, 0.407, 0.076, 0.092, -0.12),
    (-0.016, 0.407, 0.045, 0.068, -0.12),
    (0.067, 0.365, 0.04, 0.055, -0.10),
    (0.129, 0.307, 0.035, 0.049, -0.08),
    (0.173, 0.241, 0.033, 0.040, -0.25),
]


def closed_curve(knots, n=100):
    pts = np.vstack((knots, knots[0]))
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    return CubicSpline(t, pts, bc_type="periodic")(
        np.linspace(0, t[-1], n, endpoint=False)
    )


def shapes(index):
    rng = np.random.default_rng(1801 + index * 73)
    base = np.array(SOLE) + rng.normal(0, 0.0095, (len(SOLE), 2))
    polys = [closed_curve(base)]
    a = np.linspace(0, 2 * np.pi, 34)
    for x, y, rx, ry, tilt in TOES:
        x += rng.uniform(-0.012, 0.012)
        y += rng.uniform(-0.02, 0.02)
        rx *= rng.uniform(0.89, 1.07)
        ry *= rng.uniform(0.85, 1.07)
        dx = rx * np.cos(a) * (1 + 0.06 * np.sin(3 * a + index))
        dy = ry * np.sin(a)
        polys.append(np.array([x + dx + tilt * dy, y + dy]).T)
    return polys


def into_world(points, step):
    x, y, a, side, length, _ = step
    t = points[:, 0] * length * side
    s = points[:, 1] * length
    return x + t * np.cos(a) + s * np.sin(a), y - t * np.sin(a) + s * np.cos(a)
