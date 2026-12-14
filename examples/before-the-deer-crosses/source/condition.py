"""Seeded pigment, binder abrasion and exposed earthen support at three spatial scales."""

from PIL import Image
import numpy as np
from fissures import cracks


def condition(image, parameters):
    width, height = image.size
    rng = np.random.default_rng(parameters["seed"])

    def field(x_count, y_count=None):
        ny = max(2, y_count if y_count else round(x_count * height / width))
        a = rng.standard_normal((ny, x_count)).astype("float32")
        src = Image.fromarray(a)
        return np.asarray(src.resize((width, height), Image.Resampling.BICUBIC))

    def clamp(a):
        return np.clip(a, 0, 1)

    x = np.linspace(0, 1, width, dtype=np.float32)[None, :]
    y = np.linspace(0, 1, height, dtype=np.float32)[:, None]
    m = np.asarray(image.convert("RGB"), dtype=np.uint8)
    # Uneven brush boundaries follow the geometry. They retain a broad shape at final scale.
    ys, xs = np.indices((height, width), dtype=np.int32)
    scale = width / 960
    sx = np.clip(
        xs + np.rint((0.38 * field(185) + 0.21 * field(509)) * scale).astype(np.int32),
        0,
        width - 1,
    )
    sy = np.clip(
        ys + np.rint((0.33 * field(195) + 0.19 * field(491)) * scale).astype(np.int32),
        0,
        height - 1,
    )
    m = m[sy, sx]
    red = m.astype(np.float32)
    del sx, sy, xs, ys
    oxide = m[:, :, 0] > m[:, :, 1] * 1.30
    light = (m[:, :, 0] > 180) & (m[:, :, 1] > 140) & (m[:, :, 0] > m[:, :, 2])
    water = m[:, :, 1] > m[:, :, 0] * 1.08
    broad = field(10)
    mid = field(54)
    granule = field(205)
    pith = field(719)
    silt = field(108, 340)
    sand = rng.standard_normal((height, width), dtype=np.float32)
    # A few flaking basins on the upper right, lower left and at the broken edges.
    weather = np.full((height, width), 0.04, np.float32)
    for cx, cy, rx, ry, amount in parameters["lossBasins"]:
        weather += amount * np.exp(-(((x - cx) / rx) ** 2) - ((y - cy) / ry) ** 2)
    # Patchy mineral passages of varying binder saturation; faint directional wall trowel.
    raking = field(21, 86)
    grit = (
        6.1 * sand + 4.3 * pith + 3.8 * granule + 3.5 * mid + 4.5 * broad + 1.8 * raking
    )
    stain = clamp((0.07 - 0.28 * broad - 0.23 * mid - 0.095 * granule) * 0.85)
    dust = clamp((0.14 + 0.40 * broad + 0.21 * mid + 0.12 * granule)) * 0.31
    grains = (
        clamp((0.36 * pith + 0.20 * granule + 0.14 * silt + 0.23 * sand - 0.29)) * oxide
    )
    quiet = np.exp(-(((x - 0.56) / 0.29) ** 2) - ((y - 0.25) / 0.36) ** 2) * oxide
    grit *= 1 - 0.18 * quiet
    dust *= 1 - 0.33 * quiet
    red[..., 0] += grit + 3.5 * mid - 4 * water
    red[..., 1] += grit * 0.89 + 1.5 * mid
    red[..., 2] += grit * 0.72
    red += (np.array([67, 55, 53], np.float32) - red) * (
        stain * (0.28 * oxide + 0.12 * water + 0.07 * light)
    )[..., None]
    red += (np.array([187, 142, 109], np.float32) - red) * (
        dust * (0.83 * oxide + 0.65 * water + 0.20 * light)
    )[..., None]
    red += (np.array([194, 148, 109], np.float32) - red) * (grains * 0.23)[..., None]
    # Binder change retains the old contour; chips take it away and reveal a common support.
    patch = 0.39 * mid + 0.58 * granule + 0.51 * pith + 0.21 * sand
    oxidized = (
        clamp((patch - 0.80 + weather * 0.62) * 1.8)
        * clamp(0.14 + weather)
        * parameters["abrasion"]
    )
    red += (np.array([118, 99, 81], np.float32) - red) * (
        oxidized * (0.48 * water + 0.23 * oxide + 0.12 * light)
    )[..., None]
    chip = (
        clamp((patch + 1.32 * weather - 1.88 - 0.31 * quiet) * 5.1)
        * parameters["abrasion"]
    )
    under = np.array([186, 158, 129], np.float32) + (
        (grit * 0.85 + 10 * mid + 7 * granule)[..., None]
    ) * np.array([1, 0.91, 0.71], np.float32)
    red += (under - red) * chip[..., None]
    fissure = (
        np.asarray(cracks(width, height, parameters["seed"]), dtype=np.float32) / 255
    )
    red += (np.array([72, 59, 53], np.float32) - red) * (
        fissure * (0.68 + 0.25 * clamp(0.5 + mid * 0.3))
    )[..., None]
    return Image.fromarray(np.clip(red, 0, 255).astype(np.uint8), "RGB")
