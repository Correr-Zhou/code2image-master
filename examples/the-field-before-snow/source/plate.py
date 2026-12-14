"""Stone grain, pressure fields, and native drawing operations."""

import math
import numpy as np
from PIL import Image, ImageDraw


def blend(a, b, t):
    return tuple(max(0, min(255, round(c + (e - c) * t))) for c, e in zip(a, b))


def field_noise(size, grid, seed):
    rng = np.random.default_rng(seed)
    vals = rng.normal(0, 0.68, (max(2, grid[1]), max(2, grid[0]))).astype("float32")
    return np.asarray(Image.fromarray(vals).resize(size, Image.Resampling.BICUBIC)).copy()


def smooth_step(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def points(p):
    return [tuple(x) for x in p]


class Plate:
    def __init__(self, w, h):
        self.size = (w, h)
        self.scale = w / 1200
        self.im = Image.new("RGB", self.size)
        self.pen = ImageDraw.Draw(self.im)

    def load(self, arr):
        self.im = Image.fromarray(np.uint8(np.clip(arr, 0, 255)), "RGB")
        self.pen = ImageDraw.Draw(self.im)

    def poly(self, p, c):
        self.pen.polygon(points(np.asarray(p) * self.scale), fill=tuple(c))

    def line(self, p, c, width):
        self.pen.line(
            points(np.asarray(p) * self.scale),
            fill=tuple(c),
            width=max(1, round(width * self.scale)),
            joint="curve",
        )

    def dot(self, x, y, r, c):
        s = self.scale
        self.pen.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=tuple(c))

    def brush(self, p, widths, c):
        p = np.asarray(p)
        dt = np.gradient(p, axis=0)
        length = np.maximum(1e-8, (dt**2).sum(axis=1) ** 0.5)
        n = np.column_stack((-dt[:, 1], dt[:, 0])) / length[:, None]
        radius = (
            np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(widths)), widths)[:, None]
            * 0.5
        )
        self.poly(np.concatenate((p + n * radius, (p - n * radius)[::-1])), c)
