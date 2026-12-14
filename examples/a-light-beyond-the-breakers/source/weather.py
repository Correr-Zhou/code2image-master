"""Optical depth through a projected beam and separate wind-driven squall."""

import numpy as np
from PIL import Image
from geometry import unit, line, bayer


def texture(rng, w, h, nx, ny):
    grid = rng.integers(0, 256, (ny, nx), dtype=np.uint8)
    return (
        np.asarray(
            Image.fromarray(grid).resize((w, h), Image.Resampling.BICUBIC),
            dtype=np.float32,
        )
        / 255
    )


def atmosphere(cam, lamp, aim, W, settings, rng):
    H = W * 9 // 16
    Y, X = np.indices((H, W), dtype=np.float32) / W
    lp = cam.project(lamp)
    basis = cam.project(lamp + aim * 23) - lp
    basis[1] += 0.10 * abs(basis[0])
    cr = cam.project(lamp + aim * 23 + [0, 3.1, 0]) - cam.project(lamp + aim * 23)
    aperture = settings['beam_spread'] * np.linalg.norm(cr) / np.linalg.norm(basis)
    dx = X - lp[0]
    dy = Y - lp[1]
    v = unit(basis)
    t = dx * v[0] + dy * v[1]
    signed = -dx * v[1] + dy * v[0]
    radius = 0.0035 + np.maximum(t, 0) * aperture
    broad = texture(rng, W, H, 12, 8)
    middle = texture(rng, W, H, 40, 22)
    fine = texture(rng, W, H, 130, 71)
    n = 0.57 * broad + 0.29 * middle + 0.14 * fine
    # Inclined rainfall passes through the cone; chord length controls scattering.
    phase = (
        X + 0.62 * Y + 0.013 * np.sin(8 * Y + 5 * X) + 0.005 * np.sin(21 * Y + 8 * X)
    )
    gust = (
        0.44
        + 0.25 * np.sin(35 * phase + 4 * broad)
        + 0.16 * np.cos(91 * phase + 2 * middle)
        + 0.1 * np.cos(224 * phase)
    )
    gust = np.clip(gust + 0.22 * n, 0.08, 1.1)
    ratio = np.abs(signed) / (radius * (0.985 + 0.03 * broad))
    chord = np.sqrt(np.maximum(1 - ratio**2, 0))
    optical = (0.5 + 1.15 * gust) * chord * np.exp(-0.66 * np.maximum(t, 0))
    beam = (1 - np.exp(-optical * 1.55)) * (t > 0)
    # Below dark scud, a lower illuminated cloud bank gathers around the lens.
    bank = (
        0.16
        + 0.035 * np.sin(7 * X - 0.4)
        + 0.035 * np.sin(14 * X + 2.8)
        + 0.071 * (broad - 0.5)
    )
    edge = np.clip((Y - bank) * 13 + 0.32, 0, 1)
    base = 0.004 + 0.043 * n**2 + edge * (0.035 + 0.11 * n**2 + 0.026 * gust)
    smudges = (
        np.exp(-(((Y - bank - 0.008) / (0.023 + 0.012 * middle)) ** 2))
        * (0.025 + 0.105 * gust)
        * n
    )
    glow = np.exp(-np.sqrt((dx / 0.061) ** 2 + (dy / 0.042) ** 2) * 2.6)
    light = base + smudges + 0.86 * beam * (0.48 + 0.55 * gust) + 0.45 * glow
    im = Image.fromarray(np.uint8(np.clip(light, 0, 1) * 255))
    # Rain streaks become visible at different distances in and beside the beam.
    for j in range(int(4800 * settings['rain_amount'])):
        x, y = rng.uniform(-0.01, 1.04), rng.uniform(-0.02, 0.45)
        xi, yi = int(x * W), int(y * W)
        if not 0 <= xi < W or not 0 <= yi < H:
            continue
        lum = light[yi, xi]
        gain = rng.uniform(0.15, 0.95)
        le = (0.0015 + rng.exponential(0.0032)) * (0.6 + gain)
        if rng.random() < 0.07:
            le *= 2.6
        value = min(254, 255 * lum + (12 + 110 * lum) * gain + rng.uniform(0, 24))
        line(im, [(x, y), (x - le * 0.57, y + le)], value, W)
    return im


def binary(im, settings):
    data = np.asarray(im, dtype=float) / 255
    y, x = np.indices(data.shape)
    # A phase-locked ordered screen retains ink and paper in its extreme cells.
    # The seven-pixel clustered cell produces grains in the illuminated mist.
    dispersed = bayer()
    gy, gx = np.indices((7, 7))
    u = (gx + 2 * gy) % 7 - 3
    v = (2 * gx - gy) % 7 - 3
    cost = u * u + v * v + 0.001 * (gx + 7 * gy)
    order = np.argsort(np.argsort(cost.ravel()))
    clustered = (order.reshape(7, 7) + 0.5) / 49
    # As the two period grids are coprime, rank-remap the combined thresholds
    # in one tile so the fraction of paper is proportional to local illumination.
    sy, sx = np.indices((56, 56))
    tile = 0.76 * dispersed[sy % 8, sx % 8] + 0.24 * clustered[sy % 7, sx % 7]
    rank = np.argsort(np.argsort(tile.ravel(), kind='stable'), kind='stable').reshape(
        tile.shape
    )
    threshold = (rank[y % 56, x % 56] + 0.5) / (56 * 56)
    bit = (data > threshold).astype('uint8')
    image = Image.fromarray(bit, mode='P')
    image.putpalette(settings['ink'] + settings['paper'])
    return image
