"""A small raster pencil case. One isotropic scale for paper and pigment."""

import math
import numpy as np
import cv2
from PIL import Image
from scene import ARTBOARD


def rgb(value):
    if isinstance(value, str):
        return np.array([int(value.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)], float)
    return np.asarray(value, float)


def ink(value):
    return tuple(int(x) for x in np.clip(value, 0, 255))


def blend(a, b, t):
    return rgb(a) * (1 - t) + rgb(b) * t


def smooth(points, closed=True, steps=7, tension=0.37):
    p = np.asarray(points, dtype=float)
    q = np.vstack([p[-1] if closed else p[0], p, p[:2] if closed else [p[-1], p[-1]]])
    u = (np.arange(steps) / steps)[:, None]
    spl = []
    for i in range(len(p) if closed else len(p) - 1):
        a, b, c, d = q[i : i + 4]
        spl.append(
            (2 * u**3 - 3 * u * u + 1) * b
            + (3 * u * u - 2 * u**3) * c
            + (u**3 - 2 * u * u + u) * tension * (c - a)
            + (u**3 - u * u) * tension * (d - b)
        )
    if not closed:
        spl.append(p[-1:])
    return np.concatenate(spl)


def oval(x, y, rx, ry, ang=0, n=44):
    t = np.arange(n) * 2 * np.pi / n
    dx, dy = rx * np.cos(t), ry * np.sin(t)
    return np.stack(
        [x + dx * np.cos(ang) - dy * np.sin(ang), y + dx * np.sin(ang) + dy * np.cos(ang)], 1
    )


def noise_field(width, height, grain, rng):
    small = rng.normal(
        0, 0.73, (max(3, round(ARTBOARD[1] / grain)), max(3, round(ARTBOARD[0] / grain)))
    ).astype("float32")
    return cv2.resize(small, (width, height), interpolation=cv2.INTER_CUBIC)


class Pencil:
    def __init__(self, width, seed, pressure):
        self.s = width / ARTBOARD[0]
        self.width = width
        self.height = round(ARTBOARD[1] * self.s)
        self.im = np.zeros((self.height, width, 3), np.uint8)
        self.pressure = pressure
        self.rng = np.random.default_rng(seed)
        self.y, self.x = np.mgrid[0 : self.height, 0 : self.width].astype("float32") / self.s
        self.broad = noise_field(width, self.height, 104, self.rng)
        self.mid = noise_field(width, self.height, 24, self.rng)
        self.small = noise_field(width, self.height, 6, self.rng)

    def coords(self, p):
        return np.rint(np.asarray(p) * self.s * 16).astype("int32")

    def fill(self, p, c):
        cv2.fillPoly(self.im, [self.coords(p)], ink(rgb(c)), lineType=cv2.LINE_AA, shift=4)

    def line(self, p, c, w=0.8, closed=False):
        cv2.polylines(
            self.im,
            [self.coords(p)],
            closed,
            ink(rgb(c)),
            max(1, round(self.s * w)),
            cv2.LINE_AA,
            shift=4,
        )

    def mask(self, p):
        m = np.zeros(self.im.shape[:2], np.uint8)
        cv2.fillPoly(m, [self.coords(p)], 255, lineType=cv2.LINE_AA, shift=4)
        return m

    def color(self, x, y):
        return self.im[
            min(self.height - 1, max(0, round(y * self.s))),
            min(self.width - 1, max(0, round(x * self.s))),
        ].astype(float)

    def ellipse(self, x, y, rx, ry, col, angle=0):
        self.fill(oval(x, y, rx, ry, angle), col)

    def put(self, field, mask=None):
        field = np.uint8(np.clip(field, 0, 255))
        if mask is None:
            self.im = field
        else:
            np.copyto(self.im, field, where=mask[:, :, None] > 127)

    def strokes(self, mask, count, angle, length, pigments, seed, scatter=0.18, group=(4, 14)):
        """Short parallel runs. Pressure and broken tips vary within the runs."""
        r = np.random.default_rng(seed)
        ys, xs = np.where(mask[::5, ::5] > 160)
        if len(xs) == 0:
            return
        picks = r.integers(0, len(xs), count)
        for k in picks:
            x = xs[k] * 5 / self.s
            y = ys[k] * 5 / self.s
            a = (angle(x, y) if callable(angle) else angle) + r.normal(0, scatter)
            u, v = math.cos(a), math.sin(a)
            nx, ny = -v, u
            n = int(r.integers(*group))
            span = r.uniform(0.65, 2.3)
            L = r.uniform(*length)
            tar = rgb(pigments[r.integers(len(pigments))])
            strength = r.uniform(0.12, 0.47) * self.pressure
            for j in range(n):
                pos = (j - n * 0.5) * span
                off = r.normal(0, L * 0.15)
                px = x + nx * pos + u * off
                py = y + ny * pos + v * off
                ix = int(px * self.s)
                iy = int(py * self.s)
                if not (0 <= ix < self.width and 0 <= iy < self.height and mask[iy, ix] > 160):
                    continue
                ll = L * r.uniform(0.45, 1.18)
                bow = r.normal(0.1, 0.35)
                qx = px + u * ll
                qy = py + v * ll
                jx = int(qx * self.s)
                jy = int(qy * self.s)
                if not (0 <= jx < self.width and 0 <= jy < self.height and mask[jy, jx] > 160):
                    continue
                c = blend(self.color(px, py), tar, strength * r.uniform(0.6, 1.18))
                self.line(
                    [
                        (px, py),
                        ((px + qx) * 0.5 + nx * bow, (py + qy) * 0.5 + ny * bow),
                        (qx, qy),
                    ],
                    c,
                    r.uniform(0.35, 0.82),
                )

    def tooth(self, seed):
        r = np.random.default_rng(seed)
        h, w = self.im.shape[:2]
        coarse = noise_field(w, h, 1.65, r)
        pores = r.normal(0, 1, (h, w)).astype("float32")
        raised = np.maximum(0, 0.40 * coarse + 0.70 * pores - 0.44)
        color = self.im.astype("float32")
        lum = color.mean(2)
        paper = np.array([240, 230, 203], "float32")
        lift = (raised * (0.075 + 0.105 * lum / 255) * self.pressure)[:, :, None]
        color += lift * (paper - color)
        color += (pores * 0.92 + coarse * 2.25)[:, :, None] * self.pressure
        self.im = np.uint8(np.clip(color, 0, 255))

    def save(self, path):
        Image.fromarray(self.im).save(path, dpi=(300, 300))
