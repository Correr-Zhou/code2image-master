"""Full-resolution deposit, brush and paper primitives. Coordinates are brush units."""

import math
import numpy as np
from PIL import Image, ImageDraw


def noise(size, step, seed):
    w, h = size
    s = max(1, step)
    a = (
        np.random.default_rng(seed)
        .standard_normal((max(3, math.ceil(h / s) + 1), max(3, math.ceil(w / s) + 1)))
        .astype("float32")
    )
    return np.asarray(Image.fromarray(a).resize(size, Image.Resampling.BICUBIC))


def fractal_line(length, gap, seed):
    rng = np.random.default_rng(seed)
    n = math.ceil(length / gap) + 2
    return np.interp(np.arange(length) / gap, np.arange(n), rng.uniform(-1, 1, n))


def profile(points, resolution, seed, amplitude):
    points = np.asarray(points)
    x = (
        np.arange(
            math.floor(points[:, 0].min() * resolution),
            math.ceil(points[:, 0].max() * resolution) + 1,
        )
        / resolution
    )
    y = np.interp(x, points[:, 0], points[:, 1])
    for k, (gap, a) in enumerate([(19, 1.25), (7, 1.05), (2.4, 0.56), (0.94, 0.3)]):
        y += (
            amplitude
            * a
            * fractal_line(len(x), max(1, gap * resolution), seed + 31 * k)
        )
    return x, y


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


class Brush:
    """Polygonal pressure envelope with independent bristle edges. Widths in scene units."""

    def __init__(self, size, scale):
        self.scale = scale
        self.image = Image.new("L", size)
        self.d = ImageDraw.Draw(self.image)

    def polygon(self, pts, value):
        self.d.polygon(
            [tuple(p) for p in np.asarray(pts) * self.scale],
            fill=int(np.clip(value, 0, 255)),
        )

    def ellipse(self, x, y, rx, ry, value):
        s = self.scale
        self.d.ellipse(
            ((x - rx) * s, (y - ry) * s, (x + rx) * s, (y + ry) * s),
            fill=int(np.clip(value, 0, 255)),
        )

    def stroke(self, pts, widths, value):
        a = np.asarray(pts, dtype=float)
        t = np.gradient(a, axis=0)
        lens = np.maximum(0.00001, np.linalg.norm(t, axis=1))
        normal = np.column_stack((-t[:, 1], t[:, 0])) / lens[:, None]
        r = np.array(widths).reshape(-1, 1) * 0.5
        self.polygon(np.vstack((a + normal * r, (a - normal * r)[::-1])), value)

    def field(self):
        return np.asarray(self.image).astype("float32") / 255


def project_ridge(r, camera, world, project):
    def bank(points, base):
        w = []
        for x, y in points:
            z = (
                r["depth"]
                + 11 * math.sin(x * 0.013 + r["seed"])
                + 7 * math.cos(x * 0.033 + r["seed"])
                - base * r["thickness"]
            )
            w.append(world(x, y, z))
        return project(w, camera)

    return bank(r["crest"], 0), bank(r["foot"], 1)
