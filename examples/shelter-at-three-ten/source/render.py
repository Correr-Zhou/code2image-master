"""Build the original mesh scene and render it with the bundled triangle renderer."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageFilter, PngImagePlugin

from scene import build

HERE = Path(__file__).resolve().parent


def finish(pixels):
    # Restrained lens diffusion around bright glass, at a constant angular scale.
    height, width = pixels.shape[:2]
    src = pixels.astype(np.float32) / 255
    luma = src @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    highlights = src * np.clip((luma - 0.61) / 0.34, 0, 1)[:, :, None]
    glow = Image.fromarray(np.uint8(np.clip(highlights * 255, 0, 255)))
    small = (
        np.asarray(
            glow.filter(ImageFilter.GaussianBlur(max(1, width * 0.0043)))
        ).astype(np.float32)
        / 255
    )
    broad = (
        np.asarray(glow.filter(ImageFilter.GaussianBlur(max(1, width * 0.021)))).astype(
            np.float32
        )
        / 255
    )
    x = np.linspace(-1, 1, width, dtype=np.float32)[None, :]
    y = np.linspace(-1, 1, height, dtype=np.float32)[:, None]
    falloff = 1 - 0.10 * np.minimum(1, (x * x * 0.72 + y * y * 0.43) ** 1.7)
    result = (src + 0.14 * small + 0.24 * broad) * (falloff[:, :, None])
    return np.uint8(np.clip(result * 255 + 0.5, 0, 255))


def render():
    p = argparse.ArgumentParser()
    p.add_argument("output", nargs="?", default="final.png")
    p.add_argument("--parameters", type=Path, default=HERE / "parameters.json")
    p.add_argument("--width", type=int)
    p.add_argument("--samples", type=int)
    p.add_argument("--light-samples", type=int)
    args = p.parse_args()
    cfg = json.loads(args.parameters.read_text())
    w = args.width or cfg["width"]
    h = round(w * cfg["height"] / cfg["width"])
    scene = build(cfg)
    with tempfile.TemporaryDirectory(prefix="shelter-frame-") as tmp:
        temp = Path(tmp)
        exe = temp / "trace"
        mesh = temp / "mesh.bin"
        rgb = temp / "render.ppm"
        subprocess.run(
            [
                "g++",
                "-O3",
                "-std=c++17",
                "-fopenmp",
                str(HERE / "trace.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        scene.write(mesh, cfg["camera"], cfg["lip"], cfg["exposure"], cfg["seed"])
        env = dict(os.environ)
        env["OMP_NUM_THREADS"] = os.environ.get("SHELTER_THREADS", "24")
        subprocess.run(
            [
                str(exe),
                str(mesh),
                str(rgb),
                str(w),
                str(h),
                str(args.samples or cfg["samples"]),
                str(args.light_samples or cfg["light_samples"]),
            ],
            check=True,
            env=env,
        )
        im = finish(np.array(Image.open(rgb)))
    tags = PngImagePlugin.PngInfo()
    tags.add_text("Title", cfg["title"])
    Image.fromarray(im).save(args.output, pnginfo=tags, compress_level=6)


if __name__ == "__main__":
    render()
