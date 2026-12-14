"""Native 320 x 180 indexed pixel art with a small inverse-depth surface painter."""

import json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

PARAM = json.loads((Path(__file__).parent / "parameters.json").read_text())
W, H = PARAM["logical_dimensions"]
COL = PARAM["palette"]
names = list(COL)
idx = {k: i for i, k in enumerate(names)}


def v(p):
    return np.asarray(p, dtype=float)


def unit(p):
    return p / np.linalg.norm(p)


def mul(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


class Canvas:
    def __init__(self, cam):
        self.pos = v(cam["eye"])
        self.look = v(cam["look"])
        self.f = cam.get("f", 265)
        self.forward = unit(self.look - self.pos)
        self.right = unit(np.cross(self.forward, [0, 1, 0]))
        self.up = np.cross(self.right, self.forward)
        self.inner = np.zeros((H, W), np.uint8)
        self.depth = np.zeros((H, W))
        self.grid = np.mgrid[:H, :W]

    def proj(self, p):
        d = v(p) - self.pos
        z = d @ self.forward
        return np.array(
            [
                W / 2 + (d @ self.right) * self.f / z,
                H / 2 - (d @ self.up) * self.f / z,
                1 / z,
            ]
        )

    def poly(self, p, c, bias=0):
        pts = [self.proj(q) for q in p]
        if min(q[2] for q in pts) <= 0:
            return
        coords = np.array(pts)
        x0 = max(0, math.floor(min(coords[:, 0])))
        x1 = min(W, math.ceil(max(coords[:, 0])) + 1)
        y0 = max(0, math.floor(min(coords[:, 1])))
        y1 = min(H, math.ceil(max(coords[:, 1])) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        mask = Image.new("1", (x1 - x0, y1 - y0))
        dr = ImageDraw.Draw(mask)
        dr.polygon([(round(x - x0), round(y - y0)) for x, y, _ in pts], fill=1)
        mat = np.column_stack((coords[:, 0], coords[:, 1], np.ones(len(p))))
        coef = np.linalg.lstsq(mat, coords[:, 2], rcond=None)[0]
        yy, xx = self.grid[:, y0:y1, x0:x1]
        idep = coef[0] * xx + coef[1] * yy + coef[2] + bias
        sub = self.depth[y0:y1, x0:x1]
        ok = np.asarray(mask) & (idep >= sub - 0.000005)
        sub[ok] = idep[ok]
        self.inner[y0:y1, x0:x1][ok] = idx[c]

    def line(self, p, c, width=1, bias=0.00006):
        for a, b in zip(p, p[1:]):
            A = self.proj(a)
            B = self.proj(b)
            if min(A[2], B[2]) <= 0:
                continue
            n = int(max(abs(A[0] - B[0]), abs(A[1] - B[1]))) + 1
            if n > 4000:
                continue
            vals = np.linspace(A, B, n + 1)
            x = np.rint(vals[:, 0]).astype(int)
            y = np.rint(vals[:, 1]).astype(int)
            for off in range(width):
                dx = off - width // 2 if abs(B[1] - A[1]) > abs(B[0] - A[0]) else 0
                dy = (
                    (off - width // 2)
                    if dx == 0 and abs(B[1] - A[1]) <= abs(B[0] - A[0])
                    else 0
                )
                X = x + dx
                Y = y + dy
                ok = (X >= 0) & (Y >= 0) & (X < W) & (Y < H)
                X = X[ok]
                Y = Y[ok]
                Z = vals[:, 2][ok] + bias
                vis = Z >= self.depth[Y, X] - 0.000005
                self.inner[Y[vis], X[vis]] = idx[c]
                self.depth[Y[vis], X[vis]] = Z[vis]

    def box(self, x0, x1, y0, y1, z0, z1, cols):
        roof, near, end = cols
        self.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], near)
        for x in [x0, x1]:
            self.poly([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], end)
        self.poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], roof)

    def result(self):
        pal = [int(COL[n][i : i + 2], 16) for n in names for i in [1, 3, 5]]
        im = Image.fromarray(self.inner, "P")
        im.putpalette(pal + [0] * (768 - len(pal)))
        return im.convert("RGB")
