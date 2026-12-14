"""Camera and sun visibility for the painted receiver shapes."""

import ctypes, subprocess, tempfile, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from scene import Camera, V, unit

BASE = Path(__file__).resolve().parent


def native(stem):
    """Build an immutable, content-addressed library outside the source tree."""
    src = BASE / (stem + ".cpp")
    key = hashlib.sha256(src.read_bytes()).hexdigest()[:20]
    dest = Path(tempfile.gettempdir()) / ("windfall-" + stem + "-" + key + ".so")
    if not dest.exists():
        with tempfile.TemporaryDirectory(dir=dest.parent) as temporary:
            library = Path(temporary) / (stem + ".so")
            subprocess.run(
                [
                    "c++",
                    "-std=c++17",
                    "-O2",
                    "-shared",
                    "-fPIC",
                    str(src),
                    "-o",
                    str(library),
                ],
                check=True,
            )
            library.replace(dest)
    return ctypes.CDLL(str(dest))


def raster(p, w, h, perspective=False):
    p = np.ascontiguousarray(p, np.float32)
    dep = np.full((h, w), 1e6, np.float32)
    ids = np.full((h, w), -1, np.int32)
    wt = np.zeros((h, w, 2), np.float32)
    native("raster").draw(
        w,
        h,
        len(p),
        int(perspective),
        *[ctypes.c_void_p(a.ctypes.data) for a in (p, dep, ids, wt)]
    )
    return dep, ids, wt


def sunmap(s):
    sun = unit(s.p["light"])
    right = unit(np.cross(sun, [0, 0, 1]))
    up = unit(np.cross(right, sun))
    mat = np.array([right, up, -sun]).T.astype(np.float32)
    scale = 90
    bias = np.array([720, 720, 50])
    p = (s.tri @ mat) * [scale, scale, 1] + bias
    d, _, _ = raster(p, 1440, 1440)
    return d, mat, scale, bias


def render(s, cp, w, h, sm=None, fields=False):
    cam = Camera(cp, w, h)
    d, ids, b = raster(cam.project(s.tri), w, h, True)
    ids = np.maximum(0, ids)
    u, v = b[:, :, 0, None], b[:, :, 1, None]

    def interp(dat):
        return dat[ids, 0] * (1 - u - v) + dat[ids, 1] * u + dat[ids, 2] * v

    pos = interp(s.tri)
    n = interp(s.norm)
    n /= np.maximum(0.0001, np.linalg.norm(n, axis=2, keepdims=True))
    sun = unit(s.p["light"])
    dmap, mat, scale, bias = sm if sm is not None else sunmap(s)
    a = pos @ mat
    sx = (a[:, :, 0] * scale + bias[0]).astype("i")
    sy = (a[:, :, 1] * scale + bias[1]).astype("i")
    sz = a[:, :, 2] + bias[2]
    shade = np.zeros((h, w), np.float32)
    for dx, dy in [(0, 0), (1, 0), (0, 1), (-1, -1)]:
        shade += sz < dmap[(sy + dy).clip(0, 1439), (sx + dx).clip(0, 1439)] + 0.027
    shade *= 0.25
    tag = s.tags[ids]
    kinds = sorted({o["kind"] for o in s.objects})
    kind = np.array([kinds.index(o["kind"]) for o in s.objects])[tag]
    dot = (n @ sun.astype("f")).clip(0, 1)
    dot = np.where(
        (kind == kinds.index("wood")) | (kind == kinds.index("paper")),
        np.abs(n @ sun.astype("f")),
        dot,
    )
    base = s.cols[ids].copy()
    lit = (dot * shade)[:, :, None]
    # Cooler ambient underpainting; warm, raking light on exposed planes.
    col = base * (V([0.49, 0.51, 0.59]) + lit * V([0.69, 0.61, 0.47])) + V([4, 3, 6])
    fruit = kind == kinds.index("fruit")
    paper = kind == kinds.index("paper")
    if fruit.any():
        q = (
            n[:, :, 0] * 0.55
            - n[:, :, 2] * 0.70
            + n[:, :, 1] * 0.35
            + 0.22 * np.sin(pos[:, :, 1] * 12 + pos[:, :, 0] * 13)
            + 0.12 * np.sin(pos[:, :, 2] * 28)
        ).clip(0, 1)
        col[fruit] += q[fruit, None] * V([-33, -40, 5])
    col[paper] += V([13, 11, 10])
    res = Image.fromarray(col.clip(0, 255).astype("uint8"))
    return (
        (
            res,
            dict(
                pos=pos,
                n=n,
                uv=interp(s.uv),
                tag=tag,
                kind=kind,
                kinds=kinds,
                shade=shade,
                lit=lit[:, :, 0],
                cam=cam,
            ),
        )
        if fields
        else res
    )
