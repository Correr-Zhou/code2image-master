"""Render the leaded window from the editable cartoon and transmitted glass parameters."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from geometry import glass_cartoon

HERE = Path(__file__).resolve().parent


def noise_map(rng, size, wavelength):
    """Smooth artisan-scale thickness variation in normalized drawing units."""
    w, h = size
    unit = w / 1000
    n = max(3, int(w / (wavelength * unit)))
    m = max(3, int(h / (wavelength * unit)))
    values = np.clip(rng.normal(128, 52, (m, n)), 0, 255).astype("uint8")
    return np.asarray(Image.fromarray(values).resize((w, h), Image.Resampling.BICUBIC))


def material(window, light, params):
    ids = np.asarray(window.ids)
    ww, hh = window.size
    rng = np.random.default_rng(params["seed"])
    original = np.array(window.groups) != "far_taper"
    region = np.where(original, np.asarray(window.groups), "far")
    groups = list(dict.fromkeys(region))
    group_idx = np.array([groups.index(n) for n in region])
    extra_rng = np.random.default_rng(params["seed"] + 247)

    def pane_variation(low, high):
        values = np.empty(len(region))
        values[original] = rng.uniform(low, high, original.sum())
        values[~original] = extra_rng.uniform(low, high, (~original).sum())
        return values

    shade = pane_variation(-1, 1)
    base = np.asarray(window.colors, dtype="float32")
    # Transmitted daylight brings out dense cobalt, viridian, rose and amber.
    neutral = base @ np.array([0.23, 0.64, 0.13])
    base = neutral[:, None] + (base - neutral[:, None]) * 1.28
    for name, tint in {
        "route": [0.77, 1.00, 1.055],
        "sky": [0.99, 0.97, 1.055],
        "near": [0.76, 1.035, 1.06],
        "far": [0.83, 1.015, 1.05],
        "hull": [1.08, 0.87, 0.91],
    }.items():
        base[region == name] *= np.asarray(tint)
    warm = region == "sky"
    base[warm, 0] += shade[warm] * 10

    def idmask(name, gl):
        return gl == groups.index(name)

    # Broad nonperiodic clouds and finely pebbled transmission remain piece-specific.
    cloud = noise_map(rng, window.size, 60)
    distort = noise_map(rng, window.size, 19)
    fine = noise_map(rng, window.size, 2.8)
    phase = pane_variation(-np.pi, np.pi).astype("float32")
    angles = pane_variation(-0.36, 0.36)
    angles[region == "sky"] += 0.16
    angles[region == "route"] -= 0.20
    angles[region == "sail"] -= 0.99
    xx = (np.arange(ww, dtype="float32") + 0.5)[None, :] / window.k
    out = np.empty((hh, ww, 3), dtype="uint8")
    for top in range(0, hh, 100):
        sl = slice(top, min(hh, top + 100))
        pp = ids[sl]
        gl = group_idx[pp]
        yy = (np.arange(sl.start, sl.stop, dtype="float32") + 0.5)[:, None] / window.k
        c = (cloud[sl].astype("float32") - 127) / 64
        d = (distort[sl].astype("float32") - 127) / 65
        q = (fine[sl].astype("float32") - 127) / 70
        near = idmask("near", gl)
        far = idmask("far", gl)
        sky = idmask("sky", gl)
        ph = phase[pp]
        # Flow follows the two sweeps, the blown sky sheets and the vertical sail panels.
        a = (
            angles[pp]
            + near * (-0.12 - 0.63 * np.exp(-(((xx - 690) / 180) ** 2)))
            + far * (0.48 * np.sin((xx - 100) * 0.012))
        )
        a += sky * (0.21 + 0.16 * np.sin(xx * 0.006 + ph))
        ca = np.cos(a)
        sa = np.sin(a)
        u = xx * ca + yy * sa
        v = -xx * sa + yy * ca
        v += (
            12 * np.sin(0.018 * u + ph)
            + 6 * np.sin(0.041 * u + ph * 0.37)
            + 5.5 * d
            + 11 * c
        )
        tide = np.sin(0.079 * v + ph + 1.05 * np.sin(u * 0.018 + ph))
        turn = np.sin(0.125 * v + 0.7 * np.sin(0.035 * u + ph) + 1.5 * ph)
        hair = (0.5 + 0.5 * np.sin(v * 0.45 + 1.8 * np.sin(0.13 * v) + 0.3 * q)) ** 9
        streak = (0.5 + 0.5 * np.sin(0.15 * v + 1.15 * np.sin(0.034 * u + ph))) ** 6
        clouded = (
            0.19 * c + 0.15 * tide + 0.09 * turn + 0.025 * q + 0.024 * (hair - 0.23)
        )
        opacity = (0.15 + (0.15 * near + 0.15 * far + 0.09 * idmask("sail", gl))) * (
            streak - 0.29
        )
        # In a sheet under uniform daylight, thickness changes optical path length.
        # The drawn halo adds a warmer lit region centered on the actual harbor lens.
        glass = np.clip((base[pp] + 1) / 256, 0.015, 0.984)
        thickness = np.clip(
            1 - params["glass_variation"] * (clouded + opacity), 0.53, 1.55
        )
        col = 254 * np.power(glass, thickness[..., None])
        hue_change = 5 * tide + 4 * turn + 3 * c
        col[:, :, 0] += hue_change * (sky + 0.34 * near + 0.32 * far)
        col[:, :, 1] += 2 * tide + 2.5 * streak
        # Slight amber radiance distributed through the rose panes surrounding the lamp.
        halo = np.exp(-(((xx - light[0]) / 140) ** 2 + ((yy - light[1]) / 105) ** 2))
        col[:, :, 0] += 5.8 * halo * sky
        col[:, :, 1] += 3.8 * halo * sky
        col += rng.normal(0, 0.70, col.shape[:2])[..., None]
        out[sl] = np.clip(col, 0, 255).astype("uint8")
    return Image.fromarray(out), fine


def lead(window, glass, fine, params):
    ids = np.asarray(window.ids)
    edge = np.zeros(ids.shape, np.uint8)
    edge[:, 1:] |= ids[:, 1:] != ids[:, :-1]
    edge[1:] |= ids[1:] != ids[:-1]
    seam = Image.fromarray(255 * edge)
    # One raised came for every visible adjoining pair, including overlapping silhouettes.
    k = window.k
    radius = max(1, round((params["came_width"] * k - 1) * 0.5))
    profile = seam.filter(ImageFilter.MaxFilter(2 * radius + 1)).filter(
        ImageFilter.GaussianBlur(0.35 * k)
    )
    shadow = profile.filter(ImageFilter.GaussianBlur(k * 1.2))
    color = np.asarray(glass).astype(np.float32)
    fade = np.asarray(shadow)[..., None] / 255
    color *= 1 - 0.40 * fade
    mask = np.asarray(profile, dtype=np.float32) / 255
    high = np.clip(np.roll(mask, -max(1, round(k * 0.48)), axis=0) - mask * 0.72, 0, 1)
    edge_light = np.clip(
        np.roll(mask, -max(1, round(k * 0.43)), axis=1) - mask * 0.83, 0, 1
    )
    rough = (fine.astype("float32") - 128) / 17
    # A narrow soft glint on the rounded oxidized lead; its middle stays light-opaque.
    patina = 15 + 39 * high + 21 * edge_light + rough
    opaque = np.stack([patina * 0.91 + 3, patina + 2, patina * 1.07 + 4], axis=-1)
    color = color * (1 - mask[..., None]) + opaque * mask[..., None]
    return Image.fromarray(np.clip(color, 0, 255).astype("uint8"))


def render(params, output):
    w, lp = glass_cartoon(params, params["width"])
    glass, fine = material(w, lp, params)
    # Painted lines use thinner vitreous enamel on the sailcloth, rig, and rippled water.
    pen = ImageDraw.Draw(glass)
    for pts, color, size in w.marks:
        pen.line(
            [tuple(v * w.k) for v in pts],
            fill=color,
            width=max(1, round(size * w.k)),
            joint="curve",
        )
    im = lead(w, glass, fine, params)
    if im.size != (params["width"], params["height"]):
        raise ValueError("The full window must preserve its 16:9 cartoon.")
    im.save(output, optimize=False, compress_level=6)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="final.png")
    parser.add_argument("--parameters", type=Path, default=HERE / "parameters.json")
    args = parser.parse_args()
    render(json.loads(args.parameters.read_text()), args.output)
