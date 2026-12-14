"""Orthographic shadow-map sampler. All lights and receivers share the drawing's world coordinates."""

import math
import numpy as np


def sunfield(scene, direction, grid=1540, low=-17.0, high=35.0):
    slide_x, slide_y = direction[0] / direction[2], direction[1] / direction[2]
    gain = grid / (high - low)
    zmap = np.full((grid, grid), -100.0, np.float32)
    for pts, _, _ in scene.faces:
        x = (pts[:, 0] - slide_x * pts[:, 2] - low) * gain
        y = (pts[:, 1] - slide_y * pts[:, 2] - low) * gain
        z = pts[:, 2]
        for k in range(1, len(pts) - 1):
            pi = (0, k, k + 1)
            xa, xb, xc = x[list(pi)]
            ya, yb, yc = y[list(pi)]
            za, zb, zc = z[list(pi)]
            xl = max(0, math.floor(min(xa, xb, xc)))
            xr = min(grid - 1, math.ceil(max(xa, xb, xc)))
            yl = max(0, math.floor(min(ya, yb, yc)))
            yr = min(grid - 1, math.ceil(max(ya, yb, yc)))
            den = (xb - xa) * (yc - ya) - (xc - xa) * (yb - ya)
            if xr < xl or yr < yl or abs(den) < 1.0e-8:
                continue
            xx = np.arange(xl, xr + 1)[None, :] + 0.5 - xa
            yy = np.arange(yl, yr + 1)[:, None] + 0.5 - ya
            u = (xx * (yc - ya) - yy * (xc - xa)) / den
            v = ((xb - xa) * yy - (yb - ya) * xx) / den
            zz = za + u * (zb - za) + v * (zc - za)
            dep = zmap[yl : yr + 1, xl : xr + 1]
            mask = (u >= 0) & (v >= 0) & (u + v <= 1) & (zz > dep)
            dep[mask] = zz[mask]
    return zmap, low, gain, slide_x, slide_y


def grade(scene, cam, width, buf, depth, lights, params):
    zmap, low, sg, lx, ly = sunfield(scene, params["sun_direction"])
    size = len(zmap)
    height = len(buf)
    a, e = np.radians(cam[:2])
    xaxis = np.array([np.cos(a), -np.sin(a), 0])
    yaxis = np.array([np.sin(a) * np.sin(e), np.cos(a) * np.sin(e), -np.cos(e)])
    zaxis = np.cross(xaxis, yaxis)
    scale = width * 0.0394 * cam[2]
    center = (7.35, 6.7, 1.90)
    xx = (np.arange(width, dtype=np.float32) + 0.5 - width * 0.46) / scale
    rng = np.random.default_rng(params["seed"])
    for first in range(0, height, 48):
        last = min(height, first + 48)
        zz = depth[first:last]
        valid = np.isfinite(zz)
        zz = np.where(valid, zz, 0)
        yy = (
            np.arange(first, last, dtype=np.float32)[:, None]
            + 0.5
            - width * (0.290 + cam[3])
        ) / (scale * 0.54)
        x, y, z = [
            center[j] + xx * xaxis[j] + yy * yaxis[j] + zz * zaxis[j] for j in range(3)
        ]
        ix = ((x - lx * z - low) * sg).astype(np.int32)
        iy = ((y - ly * z - low) * sg).astype(np.int32)
        inmap = (ix >= 1) & (ix < size - 2) & (iy >= 1) & (iy < size - 2) & valid
        ix = ix.clip(1, size - 3)
        iy = iy.clip(1, size - 3)
        occ = np.zeros_like(zz)
        for ox, oy in [(0, 0), (-1, 0), (1, 0), (0, 1), (0, -1)]:
            occ += ((zmap[iy + oy, ix + ox] - z) > 0.105) * 0.2
        occ *= inmap
        block = buf[first:last].astype(np.float32)
        # Colored fill light is retained where the sun is blocked.
        block *= 1 - occ[:, :, None] * np.array([0.29, 0.265, 0.20], np.float32)
        illum = np.zeros_like(zz)
        for pos, power, radius in lights:
            delta = (
                (x - pos[0]) ** 2 + (y - pos[1]) ** 2 + ((z - pos[2]) * 0.82) ** 2
            ) / (radius * radius)
            illum += power * np.exp(-delta)
        block += illum[:, :, None] * np.array([27.0, 16.0, 5.0], np.float32)
        # Ink and uncoated paper: fine stochastic tooth plus slow spatial impression.
        tooth = rng.normal(0, 1.8, (last - first, width)).astype(np.float32)
        broad = (np.sin(x * 2.4 + np.sin(y * 0.84)) + np.sin(y * 3.8 + z * 1.2)) * 0.58
        block += (tooth + broad)[:, :, None]
        buf[first:last] = np.uint8(np.clip(block, 0, 255))
