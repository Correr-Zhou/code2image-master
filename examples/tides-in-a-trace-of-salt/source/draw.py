"""Render the original digital silverpoint drawing 盐迹上的潮汐."""

import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import argparse
import json
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, PngImagePlugin
from geometry import Scene
from quill import chamber_strokes
from rendering import scene_maps
from objects import formal_geometry
from silverpoint import paper_ground, surface_tone, bench_tone, tide_marks, cap, gauss


def mark_line(layer, pts, level, width, closed=False):
    p = np.round(np.asarray(pts) * 16).astype(np.int32).reshape((-1, 1, 2))
    cv2.polylines(
        layer, [p], closed, float(level), max(1, round(width)), cv2.LINE_AA, shift=4
    )


def scattered_marks(scene, w, h, world, ids, seed):
    """Broken, drawn salt facets, work scratches and tiny flaws in the deckle."""
    rng = np.random.default_rng(seed + 7031)
    marks = np.zeros((h, w), np.float32)
    allowed = np.zeros((h, w), bool)
    allowed[ids < 0] = True
    chart = next(i for i, p in enumerate(scene.parts) if p.kind == "chart")
    allowed[ids == chart] = True
    cam = scene.camera
    for k in range(1100):
        if k < 670:
            a = rng.uniform(-np.pi, np.pi)
            e = (
                1
                + 0.081 * np.sin(3 * a)
                + 0.045 * np.sin(7 * a)
                + 0.022 * np.sin(11 * a)
                + 0.011 * np.sin(29 * a)
            )
            rr = rng.normal(e, 0.090 if k < 250 else 0.029)
            local = np.array([0.80 * rr * np.cos(a), 0.40 * rr * np.sin(a)])
            ca, sa = np.cos(-0.29), np.sin(-0.29)
            x = 0.48 + ca * local[0] - sa * local[1]
            y = -2.40 + sa * local[0] + ca * local[1]
        else:
            x = rng.normal(-0.21, 1.44)
            y = rng.normal(-1.46, 0.72)
        site = np.array([x, y, 0.0])
        site[2] = scene.sheet_z(site) + 0.001
        px, py, _ = cam.project(site, w, h)
        if px < 3 or px > w - 6 or py < 4 or py > h - 7:
            continue
        radius = (0.0005 + rng.random() ** 4 * 0.0105) * w / cam.width
        level = rng.uniform(0.028, 0.15)
        t = rng.uniform(-1.3, 1.3)
        d = radius * np.array([np.cos(t), np.sin(t)])
        n = 0.63 * radius * np.array([-np.sin(t), np.cos(t)])
        p = np.array([px, py])
        if radius > 0.7:
            mark_line(
                marks,
                [p - n - d, p - n + d, p + n + d, p + n - d],
                level,
                max(0.55, w / 4300),
            )
            mark_line(marks, [p - n - d, p - n + d], -0.035, 0.5)
            if radius > 2:
                mark_line(
                    marks,
                    [p + n + d, p + n * 1.9 + d * 0.65, p + n * 1.9 - d * 0.8],
                    level * 0.6,
                    0.6,
                )
        else:
            marks[int(py), int(px)] = level
    # Used wood carries sparse angled scratches, in groups around the brush.
    for k in range(176):
        x, y = rng.uniform(-4.0, 4), rng.uniform(-3.1, 3.5)
        if k < 88:
            x, y = rng.normal(-2.35, 0.49), rng.normal(-0.9, 0.58)
        t = rng.normal(-0.05, 0.32)
        length = 0.035 + 0.65 * rng.random() ** 3
        f = np.linspace(0, 1, 9)
        pts = np.stack(
            [
                x + np.cos(t) * length * f,
                y + np.sin(t) * length * f + 0.003 * np.sin(np.pi * f),
                np.zeros(9),
            ],
            axis=-1,
        )
        xy = cam.project(pts, w, h)[:, :2]
        if np.any(np.max(xy, axis=0) < 0):
            continue
        xx = int(np.clip(xy[3, 0], 0, w - 1))
        yy = int(np.clip(xy[3, 1], 0, h - 1))
        if ids[yy, xx] == -1:
            mark_line(marks, xy, rng.uniform(0.02, 0.105), 0.60 * w / 2500)
    marks *= allowed
    return marks


def pigment(cfg):
    scene = formal_geometry(Scene(cfg))
    w = cfg["width"]
    h = round(w / scene.camera.ratio)
    ids, f, world, shadow = scene_maps(scene, w, h)
    xx, yy = world[..., 0], world[..., 1]
    ground, tooth = paper_ground(h, w, cfg["seed"])
    tone = np.empty((h, w), "f")
    # Tile the table treatment so that a full print can be rendered on a laptop.
    for y in range(0, h, 168):
        sl = np.s_[y : y + 168]
        tone[sl] = bench_tone(xx[sl], yy[sl], shadow[sl])
    for i, p in enumerate(scene.parts):
        m = ids == i
        if not m.any():
            continue
        u, v, b, face = f[m].T
        tone[m] = surface_tone(p, u, v, b, face, shadow[m], xx[m], yy[m])
    tone += chamber_strokes(scene, ids, f, shadow, cfg["seed"])
    chart = next(i for i, p in enumerate(scene.parts) if p.kind == "chart")
    for y in range(0, h, 144):
        sl = np.s_[y : y + 144]
        tone[sl] += tide_marks(xx[sl], yy[sl]) * ((ids[sl] == -1) | (ids[sl] == chart))
    # Put the edge on the object with selective pressure. The bright crown
    # only catches a fragment; darker edge turns accumulate several fine runs.
    sy, sx = np.mgrid[:h, :w].astype("f")
    sx /= w
    sy /= w
    edge = (
        cv2.morphologyEx(ids.astype("f"), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
        > 0
    )
    dist = cv2.distanceTransform(np.uint8(~edge), cv2.DIST_L2, 3)
    rhythm = (
        0.66 + 0.22 * np.sin(sx * 48 + sy * 38) + 0.12 * np.sin(sx * 467 - sy * 219)
    )
    edge_weight = (0.104 + 0.11 * cap((tone - 0.12) * 1.64)) * rhythm
    tone += edge_weight * gauss((dist + 0.34) / max(0.5, w / 2700))
    # The secondary searching contour is placed only in quiet exterior passages.
    labels = np.array(
        [p.kind in ("shell", "rim", "flank") for p in scene.parts] + [False]
    )
    silhouette = labels[ids]
    outside = cv2.distanceTransform(np.uint8(~silhouette), cv2.DIST_L2, 5)
    echo = gauss(
        (outside - (0.0021 + 0.00075 * np.sin(sx * 84 + sy * 39)) * w) / (w * 0.00027)
    )
    tone += (
        0.075
        * echo
        * (~silhouette)
        * cap(0.22 + 0.77 * np.sin(53 * sx + 31 * sy))
        * (ids != -1)
    )
    tone += scattered_marks(scene, w, h, world, ids, cfg["seed"])
    # A common tooth breaks the sharpest deposits; pigment hue evolves very
    # slightly from cool fresh silver to warm tarnish with repeated strokes.
    rng = np.random.default_rng(cfg["seed"] + 284)
    tone *= 0.97 + 0.126 * tooth + 0.055 * rng.standard_normal((h, w), dtype=np.float32)
    value = np.clip(ground + tone * cfg["mark_strength"], -0.028, 1.03)
    paper = np.asarray(cfg["ground"], dtype="f")
    ink = np.asarray(cfg["silver"], dtype="f")
    rgb = paper + (ink - paper) * value[..., None]
    rgb[..., 0] += 1.6 * cap(value) * np.sin(4 * xx + 2 * yy)
    return Image.fromarray(np.uint8(np.clip(rgb + 0.5, 0, 255)))


def main():
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument(
        "--parameters", type=Path, default=Path(__file__).with_name("parameters.json")
    )
    cmd.add_argument("--width", type=int, help="override output width in pixels")
    cmd.add_argument("--output", type=Path, default=Path("final.png"))
    args = cmd.parse_args()
    config = json.loads(args.parameters.read_text(encoding="utf-8"))
    if args.width is not None:
        config["width"] = args.width
    if not 600 <= config["width"] <= 4400:
        cmd.error("width must be between 600 and 4400 pixels")
    if not 0.35 <= config["mark_strength"] <= 1.6:
        cmd.error("mark_strength must be between 0.35 and 1.6")
    result = pigment(config)
    info = PngImagePlugin.PngInfo()
    info.add_itxt("Title", "盐迹上的潮汐")
    info.add_itxt(
        "Description",
        "Original computational silverpoint drawing. Natural-history conservation table.",
    )
    result.save(args.output, pnginfo=info, dpi=(300, 300), compress_level=6)
    print(f"{args.output} ({result.width} × {result.height})")


if __name__ == "__main__":
    main()
