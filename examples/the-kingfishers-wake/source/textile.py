"""Yarn crossing relief for the ground, and a three-ply floss rasterizer."""

import math
import numpy as np
from numba import njit
from PIL import Image


def rgb(color):
    if isinstance(color, str):
        return np.array([int(color[i : i + 2], 16) for i in (1, 3, 5)], float)
    return np.asarray(color, dtype=float)


def linen(width, height, base, seed):
    rng = np.random.default_rng(seed)
    base = rgb(base)

    def terrain(w, h, amp):
        data = np.float32(rng.normal(size=(h, w)))
        return (
            np.asarray(
                Image.fromarray(data).resize((width, height), Image.Resampling.BICUBIC)
            )
            * amp
        )

    broad = terrain(10, 7, 1.45)
    slubs = terrain(163, 11, 0.45) + terrain(16, 137, 0.58)
    x = np.arange(width, dtype=np.float32)[None, :]
    img = np.empty((height, width, 3), np.uint8)
    pitch_x = 4.54 * width / 2560
    pitch_y = 4.93 * width / 2560
    countx = int(width / pitch_x) + 10
    county = int(height / pitch_y) + 10
    warp = rng.normal(0, 1.6, countx)
    weft = rng.normal(0, 1.5, county)
    xnoise = np.interp(
        x.ravel(),
        np.arange(0, width + 24, 24),
        rng.normal(0, 0.125, len(np.arange(0, width + 24, 24))),
    )
    ynoise = np.interp(
        np.arange(height),
        np.arange(0, height + 29, 29),
        rng.normal(0, 0.13, len(np.arange(0, height + 29, 29))),
    )
    for top in range(0, height, 64):
        bot = min(top + 64, height)
        y = np.arange(top, bot, dtype=np.float32)[:, None]
        u = (
            x / pitch_x
            + xnoise
            + 0.18 * np.sin(y / 105 + x / 533)
            + 0.068 * np.sin(y / 32 + x / 121)
            + 2
        )
        v = (
            y / pitch_y
            + ynoise[top:bot, None]
            + 0.2 * np.sin(x / 131 - y / 407)
            + 0.065 * np.sin(x / 28 + y / 83)
            + 2
        )
        ui = np.floor(u).astype(int)
        vi = np.floor(v).astype(int)
        du = u - ui - 0.5
        dv = v - vi - 0.5
        # Alternating raised crossings expose one rounded yarn and recess its neighbor.
        over = (ui + vi) % 2 == 0
        hu = np.maximum(0, 1 - (du / 0.49) ** 2) ** 0.55
        hv = np.maximum(0, 1 - (dv / 0.48) ** 2) ** 0.55
        z1 = (hu * (13 - 5 * du) + warp[ui] + np.cos(v * 1.8 + du * 13) * 0.75) * (
            0.79 + 0.21 * np.cos(dv * np.pi)
        )
        z2 = (hv * (14 - 8 * dv) + weft[vi] + np.cos(u * 2.2 - dv * 16) * 0.9) * (
            0.81 + 0.19 * np.cos(du * np.pi)
        )
        yarn = np.where(over, np.maximum(z1, z2 * 0.65), np.maximum(z2, z1 * 0.65))
        shade = (
            (yarn - 9) * 1.1
            + broad[top:bot]
            + slubs[top:bot]
            + rng.normal(0, 0.75, yarn.shape)
        )
        shade += 2 * np.cos(
            (x / width * 0.9 + y / height * 0.35) * np.pi
        ) + 1.2 * np.sin(x / width * np.pi * 3 + 0.7 * np.sin(y / height * 3))
        img[top:bot] = np.clip(
            base + shade[..., None] * np.array([0.83, 0.98, 1.03]), 0, 255
        )
    return img


@njit
def pass_stitches(canvas, series):
    """Rows: endpoints, normal deflection, diameter, dye RGB, twist phase, lustre."""
    height, width, _ = canvas.shape
    for k in range(len(series)):
        ax, ay, bx, by, bend, diam, red, green, blue, phase, gloss = series[k]
        dx = bx - ax
        dy = by - ay
        length = math.sqrt(dx * dx + dy * dy)
        if length < 0.2:
            continue
        ux = dx / length
        uy = dy / length
        nx = -uy
        ny = ux
        rad = diam * 0.5
        pad = abs(bend) + rad + 2.5
        for py in range(
            max(0, int(min(ay, by) - pad)), min(height, int(max(ay, by) + pad) + 1)
        ):
            for px in range(
                max(0, int(min(ax, bx) - pad)), min(width, int(max(ax, bx) + pad) + 1)
            ):
                rx = px + 0.5 - ax
                ry = py + 0.5 - ay
                s = rx * ux + ry * uy
                if s < -0.55 or s > length + 0.55:
                    continue
                t = max(0.0, min(1.0, s / length))
                arch = 4 * t * (1 - t)
                h = rx * nx + ry * ny - bend * arch
                taper = 0.47 + 0.53 * min(
                    1.0, max(0.0, min(s, length - s) / (rad * 1.3 + 0.1))
                )
                thick = (
                    rad * taper * (1 + 0.053 * math.sin(s / (diam + 0.1) * 3.2 + phase))
                )
                cover = min(1.0, max(0.0, thick + 0.55 - abs(h))) * min(
                    1.0, max(0.0, min(s, length - s) + 0.56)
                )
                if cover <= 0:
                    continue
                q = min(1.0, max(-1.0, h / max(thick, 0.05)))
                nz = math.sqrt(max(0.0, 1 - q * q))
                ndotl = max(0.0, (-0.48 * nx - 0.52 * ny) * q + 0.705 * nz)
                cord = math.cos(s / (diam + 0.1) * 2.65 + q * 4.3 + phase)
                sheen = (0.49 + 0.48 * nz + 0.14 * ndotl) * (0.86 + 0.14 * arch)
                sheen += 0.072 * cord + 0.025 * math.cos(
                    2 * (s / (diam + 0.1) * 2.65 + q * 4.3 + phase)
                )
                spec = (
                    gloss
                    * (ndotl**5)
                    * (0.55 + 0.45 * math.cos(t * 3.7 + phase) * cord)
                )
                for channel, c in enumerate((red, green, blue)):
                    val = min(255.0, max(0.0, c * sheen + spec))
                    canvas[py, px, channel] = int(
                        canvas[py, px, channel] * (1 - cover) + val * cover + 0.5
                    )
