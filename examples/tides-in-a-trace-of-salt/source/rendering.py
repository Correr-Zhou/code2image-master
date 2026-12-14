"""Orthographic visibility and the light guide shared by the drawing."""

import numpy as np
import cv2
from geometry import Camera, unit, raster_mesh


def scene_maps(scene, w, h):
    depth = np.full((h, w), -50, dtype=np.float32)
    ids = np.full((h, w), -1, dtype=np.int16)
    field = np.zeros((h, w, 4), np.float32)
    cam = scene.camera
    light = scene.light
    for i, p in enumerate(scene.parts):
        v = p.xyz
        normals = unit(np.cross(np.gradient(v, axis=0), np.gradient(v, axis=1)))
        face = normals @ cam.eye
        normals *= np.where(face >= 0, 1, -1)[..., None]
        bright = normals @ light
        attrs = np.concatenate(
            [p.uv, bright[..., None], np.abs(face)[..., None]], axis=-1
        )
        raster_mesh(cam.project(v, w, h), attrs, i, depth, ids, field)
    # The table is a continuous receiving plane. Reconstruct each visible point
    # in that same world before looking it up in the light's depth buffer.
    yy, xx = np.mgrid[:h, :w].astype(np.float32)
    xs = (xx + 0.5 - w * 0.5) * (cam.width / w)
    ys = (h * 0.5 - yy - 0.5) * (cam.height / h)
    base = (
        cam.target.astype("f")
        + xs[..., None] * cam.right.astype("f")
        + ys[..., None] * cam.up.astype("f")
    )
    ground = -base[..., 2] / cam.eye[2]
    none = (ids < 0) | (depth < ground - 0.007)
    depth[none] = ground[none]
    ids[none] = -1
    world = base + depth[..., None] * cam.eye.astype("f")
    # Area-light approximation. Sampling a disk in a directional shadow map
    # opens the raised penumbrae while keeping submillimetre contacts sharp.
    az = np.degrees(np.arctan2(light[0], -light[1]))
    el = np.degrees(np.arcsin(light[2]))
    lc = Camera(az, el, 11.0, (0, 0, 0.6), 1.0)
    res = 1450
    ld = np.full((res, res), -50, "f")
    li = np.full((res, res), -1, np.int16)
    la = np.empty((res, res, 0), "f")
    for i, p in enumerate(scene.parts):
        raster_mesh(lc.project(p.xyz, res, res), p.uv[:, :, :0], i, ld, li, la)
    lp = lc.project(world, res, res)
    lx, ly, lz = lp[..., 0], lp[..., 1], lp[..., 2]
    ix = np.clip(lx.astype(int), 0, res - 1)
    iy = np.clip(ly.astype(int), 0, res - 1)
    delta = np.maximum(0, ld[iy, ix] - lz)
    delta = cv2.GaussianBlur(delta.astype("f"), (0, 0), w / 350.0)
    radius = (0.005 + 0.083 * np.minimum(2.8, delta)) * res / lc.width
    shadow = np.zeros((h, w), "f")
    for k in range(26):
        a = k * 2.399963
        r = np.sqrt((k + 0.5) / (26))
        px = np.clip((lx + np.cos(a) * r * radius).astype(int), 0, res - 1)
        py = np.clip((ly + np.sin(a) * r * radius).astype(int), 0, res - 1)
        shadow += ld[py, px] - lz > 0.021
    shadow /= 26
    return ids, field, world, shadow
