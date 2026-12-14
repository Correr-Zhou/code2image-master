"""CPU rendering and lens defocus. The scene and renderer reside beside this module."""

import os
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent


def render(model, output, view, width, height, quality, detail, work, light, pressure):
    target = (width, height)
    if detail:
        width, height = round(width * 1.25), round(height * 1.25)
    work = Path(work)
    mesh = work / "scene.bin"
    executable = work / "trace"
    model.save(mesh)
    subprocess.run(
        ["g++", "-O3", "-fopenmp", "-std=c++17", str(HERE / "render.cpp"), "-o", str(executable)],
        check=True,
    )
    camera, aim, span = view
    prefix = work / "picture"
    environment = os.environ.copy()
    environment.setdefault("OMP_NUM_THREADS", str(min(48, os.cpu_count() or 1)))
    arguments = [
        executable,
        mesh,
        prefix,
        width,
        height,
        quality,
        int(detail),
        *camera,
        *aim,
        span,
        *light,
        pressure,
    ]
    subprocess.run([str(value) for value in arguments], check=True, env=environment)
    image = Image.frombytes("RGB", (width, height), prefix.with_suffix(".rgb").read_bytes())
    if detail:
        depth = np.fromfile(prefix.with_suffix(".z"), dtype="<f4").reshape(height, width)
        # Focus passes through the raccoon's chest, including the working paws.
        focal = np.linalg.norm(np.array(camera) - np.array(aim)) - 0.30
        blur = np.clip((depth - focal - 0.77) / 2.1, 0, 1)
        image = Image.composite(
            image.filter(ImageFilter.GaussianBlur(width * 0.0042)),
            image,
            Image.fromarray(np.uint8(blur * 255)),
        )
    if image.size != target:
        image = image.resize(target, Image.Resampling.LANCZOS)
    image.save(output)
