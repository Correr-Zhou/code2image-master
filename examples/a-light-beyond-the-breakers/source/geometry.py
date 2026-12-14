"""Author-drawn construction in metres and normalized picture space."""

import numpy as np
from PIL import ImageDraw


def unit(v):
    return v / np.linalg.norm(v)


class Camera:
    def __init__(self, spec):
        eye, target, self.focal = spec
        self.eye = np.array(eye)
        self.forward = unit(np.array(target) - self.eye)
        self.right = unit(np.cross([0, 1, 0], self.forward))
        self.up = np.cross(self.forward, self.right)

    def project(self, xyz):
        v = np.array(xyz) - self.eye
        k = self.focal / np.maximum(v @ self.forward, 0.25)
        return np.stack(
            [0.5 + k * (v @ self.right), (0.5 * 9 / 16) - k * (v @ self.up)], axis=-1
        )


def bayer(n=8):
    a = np.array([[0]])
    while len(a) < n:
        a = np.block([[4 * a, 4 * a + 2], [4 * a + 3, 4 * a + 1]])
    return (a + 0.5) / a.size


def poly(img, pts, val, W):
    ImageDraw.Draw(img).polygon(
        [tuple(p) for p in np.rint(np.array(pts) * W).astype(int)], fill=int(val)
    )


def line(img, pts, val, W, width=1):
    ImageDraw.Draw(img).line(
        [tuple(p) for p in np.rint(np.array(pts) * W).astype(int)],
        fill=int(val),
        width=width,
    )


def ridge3(x, s):
    z, c, h, span, phase = s
    d = (x - c) / span
    pocket = np.exp(-np.where(d < 0, (d * 0.63) ** 2, (d * 1.65) ** 2))
    small = (
        0.20 * np.sin(0.44 * x + phase)
        + 0.10 * np.sin(1.3 * x - phase)
        + 0.05 * np.sin(2.7 * x + 0.4)
    )
    y = (
        0.28
        + (h - 0.28) * pocket
        + 0.30 * np.sin(x * 0.25 + phase)
        + small * (0.4 + 0.6 * pocket)
    )
    dep = z + 0.14 * x + 0.75 * np.sin(x * 0.15 + phase) - 0.34 * y
    return y, dep


def cubic(start, segments, steps=32):
    points = [np.array(start)]
    t = np.linspace(0, 1, steps)[:, None]
    for seg in segments:
        p = points[-1]
        a, b, c = np.array(seg).reshape(3, 2)
        points.extend(
            (1 - t) ** 3 * p
            + 3 * (1 - t) ** 2 * t * a
            + 3 * (1 - t) * t**2 * b
            + t**3 * c
        )
    return np.array(points)


def breaker(cam, s, W):
    z, c, h, sp, phase = s
    x = np.linspace(-51, c, 420)
    y, d = ridge3(x, s)
    p0 = np.column_stack((x, y, d))
    # A short jet leaves the crest in the wind; its lip follows a gravity arc.
    start = p0[-1]
    t = np.linspace(0, 0.53, 72)
    jet = start + np.column_stack((5.3 * t, 1.2 * t - 4.905 * t * t, -1.8 * t))
    toe = jet[-1]
    inner = cubic(
        toe[:2],
        [
            [
                toe[0] - 0.30,
                toe[1] + 0.37,
                c + 0.80,
                start[1] + 0.12,
                c + 0.58,
                start[1] - 0.58,
            ],
            [c + 0.26, start[1] - 1.65, c + 2.4, start[1] - 2.5, c + 3.9, 1.6],
            [c + 4.7, 0.99, c + 6, 0.68, c + 7.1, 0.64],
        ],
    )
    innerd = np.linspace(toe[2], z + 1.0, len(inner))
    p1 = np.column_stack((inner, innerd))
    x2 = np.linspace(c + 7.1, 52, 330)
    y2, d2 = ridge3(x2, s)
    y2 += (0.64 - y2[0]) * np.exp(-(x2 - x2[0]) * 0.7)
    d2 += (z + 1.0 - d2[0]) * np.exp(-(x2 - x2[0]) * 0.7)
    p2 = np.column_stack((x2, y2, d2))
    return p0, jet, p1, p2
