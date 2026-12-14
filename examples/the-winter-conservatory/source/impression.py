"""A seeded paper grain and slight plate tone, applied after the vector bite."""

import numpy as np
from PIL import Image, PngImagePlugin
from geometry import cfg


def impress(filename):
    image = Image.open(filename).convert("RGB")
    W, H = image.size
    rng = np.random.default_rng(cfg["seed"])

    def surface(w, h):
        im = Image.fromarray(np.clip(rng.normal(126, 37, (h, w)), 0, 255).astype("uint8")).resize(
            (W, H), Image.Resampling.BICUBIC
        )
        return (np.asarray(im, dtype=np.float32) - 126) / 37.0

    fibres = surface(W // 7, H // 2)
    grain = rng.normal(0, 1.0, (H, W)).astype(np.float32)
    mottling = surface(70, 48) * 0.60 + surface(18, 10) * 0.43
    xx = np.arange(W)[None, :] / 1.6
    yy = np.arange(H)[:, None] / 1.6
    bbox = (xx >= 40) & (xx <= 1560) & (yy >= 31) & (yy <= 828)
    dist = np.minimum(np.minimum(xx - 40, 1560 - xx), np.minimum(yy - 31, 828 - yy))
    arr = np.asarray(image, dtype=np.float32)
    dark = (238 - arr[:, :, 1]).clip(0, 215) / 215
    texture = (0.88 * grain + 0.62 * fibres + 0.70 * mottling) * cfg["paper_grain"]
    # Ink skips small flecks at the grain's peaks; edge holds a little more tone.
    texture += dark * (grain.clip(0.62, 3) - 0.62) * 8.5
    texture -= bbox * np.exp(-np.maximum(dist, 0) / 5.0) * (3.2 + 2.1 * mottling)
    pixels = np.clip(arr + texture[:, :, None], 0, 255).astype("uint8")
    meta = PngImagePlugin.PngInfo()
    meta.add_text("Title", cfg["title"])
    Image.fromarray(pixels, "RGB").save(filename, pnginfo=meta, compress_level=6)
