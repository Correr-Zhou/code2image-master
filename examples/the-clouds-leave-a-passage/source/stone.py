"""Laid washes, split rock faces, side-brush wrinkles and localized capillary joins."""

import random
import numpy as np
from PIL import Image
from outcrops import broken_washes
from ink import Brush, noise, smooth


def diffusion(pigment, wet, scale):
    # Concentration gradients move mobile pigment across the shared, rewetted field.
    # The exchange is conservative inside the wet domain. Dry reserves block transfer.
    size = (
        max(2, round(pigment.shape[1] / scale * 0.65)),
        max(2, round(pigment.shape[0] / scale * 0.65)),
    )

    def small(a):
        return np.array(
            Image.fromarray(a.astype("float32")).resize(size, Image.Resampling.BILINEAR)
        )

    c = small(pigment)
    w = small(wet)
    dx = 0.225 * np.minimum(w[:, :-1], w[:, 1:])
    dy = 0.165 * np.minimum(w[:-1], w[1:])
    for i in range(35):
        x = dx * (c[:, :-1] - c[:, 1:])
        y = dy * (c[:-1] - c[1:])
        c[:, :-1] -= x
        c[:, 1:] += x
        c[:-1] -= y
        c[1:] += y
    return np.asarray(
        Image.fromarray(c).resize(pigment.shape[::-1], Image.Resampling.BICUBIC)
    )


def rock_paint(r, size, s, xx, yy, tx, ty, bx, by, n, gran, cloud_depth):
    seed = r["seed"]
    rng = random.Random(seed + 1007)
    near = r["depth"] < 170
    left = r["name"] in ("near teeth", "left spur")
    crest = np.interp(xx[0], tx, ty).astype("float32")
    foot = np.interp(xx[0], bx, by).astype("float32")
    depth = np.maximum(5, foot - crest)
    dy = yy - crest
    t = dy / depth
    large = noise(size, 57 * s, seed + 1)
    mid = noise(size, 18 * s, seed + 4)
    fine = noise(size, 4 * s, seed + 12)
    ink = r["ink"] * (1.24 if left else 1.055)
    ground = broken_washes(size, s, r, xx, yy, tx, ty, n, large, mid, fine)
    if r["name"] == "last peaks":
        ground = 0.63 + 0.14 * large + 0.07 * mid
    if r["name"] == "high range":
        ground *= 0.91 + 0.12 * large
    # Mist has a varying physical thickness between the viewing plane and rock.
    # It passes close over the centre and withdraws from the near projecting toes.
    margin = np.minimum(xx - tx[0], tx[-1] - xx)
    if near:
        bottom_free = (r["name"] == "near teeth") | (r["name"] == "left spur")
        taper = (foot - yy) / (21 if bottom_free else 46) + 0.30 * large + 0.13 * mid
        rim = smooth(taper)
        flank = smooth((margin + 0.95 * mid) / (7 if near else 18))
        fog = 0.025 + (0.24 if bottom_free else 0.52) * smooth((t - 0.26) / 0.72)
    else:
        flank = smooth((margin + mid * 3) / 61)
        taper = (1 - t) * 1.9 + 0.21 * large + 0.10 * mid
        rim = smooth(taper)
        fog = 0.12 + 1.6 * smooth((t - 0.12) / 0.91)
    atmospheric = np.exp(-np.maximum(0, fog) * cloud_depth).astype("float32")
    # In the nearer valley a wet tongue of cloud passes THROUGH the shoulder,
    # leaving the crown and its second appearance visible on the dry side.
    if r["name"] == "trail bluff":
        wind = 372 + 0.038 * (xx - 760) + 8 * np.sin(xx * 0.016) + large * 3.4
        fogband = 0.52 * np.exp(-(((yy - wind) / 22) ** 2)) * smooth((xx - 734) / 145)
        atmospheric *= 1 - fogband
    edge = smooth((dy + 0.33 * fine + 1.5) * s / 1.8)
    coverage = edge * flank * rim
    fill = ink * np.clip(ground, 0.04, 1.2)
    # A concentrated deposit catches against the crest unevenly.
    edgeink = np.exp(-np.abs(dy) / (1.1 if near else 2.4))
    fill += ink * 0.17 * edgeink * np.clip(0.63 + 0.59 * mid, 0, 1)
    dots = Brush(size, s)
    # Moss dots gather on particular exposed crests in runs, with long gaps between.
    if near:
        cx = max(tx[0], -25) + rng.uniform(5, 27)
        while cx < min(1235, tx[-1] - 1):
            count = rng.randrange(6, 32)
            spread = rng.uniform(3, 15)
            for _ in range(count):
                x = rng.gauss(cx, spread * 0.53)
                y = np.interp(x, tx, ty) + abs(rng.gauss(0.6, 2.3))
                rad = rng.uniform(0.42, 2.15) * (1.08 if left else 0.71)
                dots.ellipse(
                    x,
                    y,
                    rad * rng.uniform(0.7, 1.7),
                    rad * rng.uniform(0.29, 0.84),
                    rng.randrange(38, 193),
                )
            cx += rng.uniform(27, 77)
    dry = np.clip(0.74 + 0.20 * mid + 0.17 * fine + 0.23 * n, 0.03, 1)
    fill += ink * 0.37 * dots.field() * dry
    fill *= 1 + gran * (0.018 * n + 0.018 * fine)
    fill = np.clip(fill, 0, 0.98)
    alpha = coverage * atmospheric
    deposit = fill * alpha
    wet = (
        smooth(0.71 + 0.48 * large - 0.28 * mid)
        * smooth((margin + 7) / 12)
        * smooth((dy + 10) / 15)
    )
    wet *= np.clip(0.24 + 0.65 * t + 0.25 * mid, 0.03, 1)
    settled = diffusion(deposit, wet, s)
    moved = np.clip(wet * (0.79 if near else 0.95), 0, 1)
    dep = deposit * (1 - moved) + settled * moved
    # Faint settling rim within selected damp faces.
    dep += (
        0.038
        * ink
        * np.exp(-(((taper - 0.47) / 0.106) ** 2))
        * smooth(large * 1.4)
        * edge
        * flank
    )
    return dep, np.clip(alpha, 0, 1)
