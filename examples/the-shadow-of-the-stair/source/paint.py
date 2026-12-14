"""Paper, loaded washes, flexible nib and local wet-pigment exchange.
The drawing plane is 1280 by 720. All painted paths use these units.
"""

import math
import random
import numpy as np
import cv2
from PIL import Image
from PIL.PngImagePlugin import PngInfo


def color(c):
    if isinstance(c, str):
        return np.array(tuple(bytes.fromhex(c.strip("#"))), np.float32)
    return np.array(c, np.float32)


def tint(a, b, f):
    return color(a) * (1 - f) + color(b) * f


def unit(a):
    n = np.linalg.norm(a)
    return a / max(n, 1.0e-7)


def smooth(points, closed=True, sub=6):
    p = np.asarray(points, float)
    n = len(p)
    out = []
    if n <= 2:
        return p
    for i in range(n if closed else n - 1):
        a = p[(i - 1) % n] if i or closed else p[i]
        b = p[i]
        c = p[(i + 1) % n]
        d = p[(i + 2) % n] if closed or i + 2 < n else c
        t = np.arange(sub)[:, None] / sub
        out.extend(
            0.5
            * (
                (2 * b)
                + (-a + c) * t
                + (2 * a - 5 * b + 4 * c - d) * t * t
                + (-a + 3 * b - 3 * c + d) * t**3
            )
        )
    if not closed:
        out.append(p[-1])
    return np.array(out)


def ellipse(p, rx, ry, angle=0, n=36):
    t = np.arange(n) * 2 * math.pi / n
    u = np.array([np.cos(t) * rx, np.sin(t) * ry])
    sn, cs = math.sin(angle), math.cos(angle)
    return np.array(p) + (np.array([[cs, -sn], [sn, cs]]) @ u).T


def resample(points, step, closed):
    p = np.array(points, dtype=float)
    if closed:
        p = np.vstack([p, p[0]])
    out = []
    for a, b in zip(p, p[1:]):
        n = max(1, min(2000, math.ceil(np.linalg.norm(b - a) / step)))
        out.extend(a + (b - a) * np.arange(n)[:, None] / n)
    if not closed:
        out.append(p[-1])
    return np.array(out)


class Paper:
    def __init__(self, w, seed):
        self.w = w
        self.h = w * 9 // 16
        self.s = w / 1280
        self.rng = random.Random(seed)
        self.gen = np.random.default_rng(seed)
        self.seed = seed
        self.nibseed = 0
        cv2.setNumThreads(1)

        def field(grid):
            a = self.gen.normal(0, 1, (max(3, round(grid * 9 / 16)), grid)).astype("f")
            return cv2.resize(a, (self.w, self.h), interpolation=cv2.INTER_CUBIC)

        self.large = field(6) * 0.55 + field(14) * 0.36 + field(34) * 0.22
        self.tooth = (
            field(98) * 0.36 + field(244) * 0.34 + field(510) * 0.25 + field(970) * 0.19
        )
        self.grain = self.gen.normal(0, 0.97, (self.h, self.w)).astype("f")
        self.img = np.clip(
            color("f7eed9")
            + (self.large * 2 + self.tooth * 1.7 + self.grain * 1.4)[:, :, None],
            0,
            255,
        ).astype("uint8")

    def rough(self, p, amount=0.38, closed=True, step=5):
        p = resample(p, step, closed)
        if len(p) < 2:
            return p
        t = np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0)
        n = np.stack([-t[:, 1], t[:, 0]], axis=1) / np.maximum(
            np.linalg.norm(t, axis=1)[:, None], 0.001
        )
        k = self.gen.uniform(0, 9)
        dis = (
            0.44 * np.sin(k + p[:, 0] * 0.22 + p[:, 1] * 0.35)
            + 0.42 * np.sin(-k + p[:, 0] * 0.067 - p[:, 1] * 0.113)
            + self.gen.normal(0, 0.36, len(p))
        ) * amount
        if not closed:
            dis[[0, -1]] = 0
        return p + dis[:, None] * n

    def mask(self, points, pad=2):
        p = np.asarray(points, dtype=float) * self.s
        x0 = max(0, int(p[:, 0].min()) - pad)
        y0 = max(0, int(p[:, 1].min()) - pad)
        x1 = min(self.w, math.ceil(p[:, 0].max()) + pad + 1)
        y1 = min(self.h, math.ceil(p[:, 1].max()) + pad + 1)
        if x1 <= x0 or y1 <= y0:
            return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        cv2.fillPoly(m, [np.int32((p - [x0, y0]) * 16)], 255, cv2.LINE_AA, 4)
        return (slice(y0, y1), slice(x0, x1)), m

    def wash(self, points, c, opacity=1, rough=0.42, variation=1, edge=0.22):
        p = self.rough(points, rough) if rough else np.asarray(points, float)
        reg = self.mask(p)
        if reg is None:
            return
        sl, m = reg
        a = (m.astype("f") * (opacity / 255))[:, :, None]
        tone = (
            self.large[sl] * 3.4 + self.tooth[sl] * 3.6 + self.grain[sl] * 1.3
        ) * variation
        if edge and min(m.shape) > 4:
            blur = cv2.GaussianBlur(m, (0, 0), max(0.55, self.s * 1.5))
            tone -= np.maximum(0, m.astype("f") - blur) * (0.24 * edge)
        c = color(c)[None, None, :] + tone[:, :, None]
        old = self.img[sl]
        old[:] = np.clip(old * (1 - a) + a * c, 0, 255)

    def glaze(self, points, c, opacity=0.18, rough=1.0):
        self.wash(points, c, opacity, rough, 1.8, 0.75)

    def dab(self, p, rx, ry, c, angle=0, opacity=1):
        self.wash(ellipse(p, rx, ry, angle, 14), c, opacity, 0, 1, 0.15)

    def ink(self, points, c="484638", w=1, opacity=1, wob=0.30, taper=0.82):
        p = self.rough(points, wob, False, max(1.5, min(8, w * 2.2 + 2)))
        if len(p) < 2 or len(p) > 22000:
            return
        t = np.gradient(p, axis=0)
        n = np.stack([-t[:, 1], t[:, 0]], axis=1) / np.maximum(
            np.linalg.norm(t, axis=1)[:, None], 0.001
        )
        q = np.linspace(0, 1, len(p))
        phase = self.rng.random() * 6.28
        width = (
            (0.89 + 0.13 * np.sin(q * 13 + phase) + 0.076 * np.sin(q * 49 - phase))
            * w
            * 0.5
        )
        width *= 1 - taper * (
            1 - np.minimum(1, np.minimum(q * 9 + 0.08, (1 - q) * 7 + 0.15))
        )
        boundary = np.vstack([p + n * width[:, None], (p - n * width[:, None])[::-1]])
        self.wash(boundary, c, opacity, 0, 0.38, 0)

    def brush(self, p, c, opacity=0.22, rough=1, edge=0.7):
        self.wash(smooth(p), c, opacity, rough, 1.45, edge)

    def wet(self, axis, knots, colors, depths, width, wetness=0.8):
        """Rewet a previously deposited pigment and add the second while the front is active.
        Water permits conservation-based flux between adjacent cells only in their common damp area.
        The two pigments keep their own concentration throughout the exchange."""
        gh, gw = 240, 426
        yy, xx = np.mgrid[0:gh, 0:gw].astype("f")
        xx *= 1280 / gw
        yy *= 720 / gh
        c = np.interp(xx[0], np.asarray(knots)[:, 0], np.asarray(knots)[:, 1])[None, :]
        br = cv2.resize(self.large, (gw, gh))
        micro = cv2.resize(self.tooth, (gw, gh))
        dist = yy - c + br * 10 + micro * 3
        outer = np.clip(
            1 - abs(dist) / (width * (0.97 + 0.20 * np.sin(xx * 0.026)) + 0.1), 0, 1
        )
        moist = outer**0.65 * wetness
        paint = np.stack(
            [
                np.exp(-(((dist + width * 0.32) / (width * 0.29)) ** 2))
                * outer
                * depths[0],
                np.exp(-(((dist - width * 0.21) / (width * 0.24)) ** 2))
                * outer
                * depths[1],
            ],
            axis=2,
        ).astype("f")
        paint *= np.clip(
            1 + br[:, :, None] * 0.26 + micro[:, :, None] * 0.38, 0.22, 1.8
        )
        for _ in range(42):
            delta = np.zeros_like(paint)
            for k in (0, 1):
                a, b = (
                    (np.s_[1:, :], np.s_[:-1, :])
                    if k == 0
                    else (np.s_[:, 1:], np.s_[:, :-1])
                )
                flux = (
                    0.19
                    * np.minimum(moist[a], moist[b])[:, :, None]
                    * (paint[a] - paint[b])
                )
                delta[a] -= flux
                delta[b] += flux
            paint += delta
        for k, col in enumerate(colors):
            alpha = cv2.resize(
                paint[:, :, k], (self.w, self.h), interpolation=cv2.INTER_CUBIC
            )
            alpha = np.clip(alpha * (1 + 0.21 * self.tooth), 0, 0.85)[:, :, None]
            self.img[:] = np.clip(self.img * (1 - alpha) + color(col) * alpha, 0, 255)

    def save(self, path, title):
        info = PngInfo()
        info.add_text("Title", title)
        Image.fromarray(self.img).save(path, pnginfo=info)
