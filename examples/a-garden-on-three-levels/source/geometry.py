"""Native faceted drawing primitives and a small orthographic print renderer."""

import ctypes, hashlib, json, math, os, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo
from math import sin, cos, pi, sqrt

V = lambda *args: np.array(args, dtype=float)


def unit(a):
    return a / max(np.linalg.norm(a), 1e-12)


def rgb(c):
    return tuple(bytes.fromhex(c.lstrip("#"))) if isinstance(c, str) else tuple(c)


def mix(a, b, t):
    return tuple((1 - t) * np.array(rgb(a)) + t * np.array(rgb(b)))


def seq(n):
    return [2 * pi * j / n for j in range(n)]


class Mesh:
    def __init__(self):
        self.tris = []
        self.cols = []
        self.parts = []
        self.part = "ground"

    def face(self, points, c):
        for k in range(1, len(points) - 1):
            self.tris.append([points[0], points[k], points[k + 1]])
            self.cols.append(rgb(c))
            self.parts.append(self.part)

    def box(self, x, y, z, X, Y, Z, c, top=None):
        lo = [(x, y, z), (X, y, z), (X, Y, z), (x, Y, z)]
        hi = [(a, b, Z) for a, b, _ in lo]
        self.face(hi, top or c)
        for i in range(4):
            j = (i + 1) % 4
            self.face([lo[i], lo[j], hi[j], hi[i]], c)

    def loft(self, rings, c):
        n = len(rings[0])
        for j, (a, b) in enumerate(zip(rings, rings[1:])):
            for i in range(n):
                k = (i + 1) % n
                self.face([a[i], a[k], b[k], b[i]], c(j, i) if callable(c) else c)

    def lathe(self, x, y, z, levels, c, n=36, cap=True):
        rings = [
            [(x + rx * cos(a), y + ry * sin(a), z + h) for a in seq(n)]
            for h, rx, ry in levels
        ]
        self.loft(rings, c)
        if cap:
            self.face(rings[-1], c(len(levels) - 1, 0) if callable(c) else c)
        return rings

    def ball(self, p, r, c, n=12, m=8):
        x, y, z = p
        rx, ry, rz = r
        self.lathe(
            x,
            y,
            z,
            [
                (rz * sin(a), max(0.001, rx * cos(a)), max(0.001, ry * cos(a)))
                for a in np.linspace(-pi / 2, pi / 2, m + 1)
            ],
            c,
            n,
        )

    def rod(self, a, b, r, s, c, n=8):
        a, b = np.asarray(a), np.asarray(b)
        d = unit(b - a)
        u = unit(np.cross(d, [0, 0, 1] if abs(d[2]) < 0.9 else [0, 1, 0]))
        v = np.cross(d, u)
        circle = [u * cos(q) + v * sin(q) for q in seq(n)]
        rings = [[a + r * e for e in circle], [b + s * e for e in circle]]
        self.loft(rings, c)
        self.face(rings[-1], c)


def ik(a, b, pole, L, M):
    a, b, pole = map(np.asarray, (a, b, pole))
    d = np.linalg.norm(b - a)
    axis = unit(b - a)
    bend = unit(pole - a - axis * np.dot(pole - a, axis))
    d = max(0.0001, min(d, L + M - 0.00001))
    h = (L * L - M * M + d * d) / (2 * d)
    return a + h * axis + sqrt(max(0, L * L - h * h)) * bend


def basis(d):
    d = unit(np.array(d, dtype=float))
    u = unit(np.cross([0, 0, 1], d)) * -1
    return np.array([u, np.cross(d, u), d], dtype="f")


def raster(pts, w, h):
    src = Path(__file__).with_name("raster.cpp")
    lib = Path(tempfile.gettempdir()) / (
        "garden-" + hashlib.sha256(src.read_bytes()).hexdigest()[:14] + ".so"
    )
    if not lib.exists():
        obj = lib.with_suffix("." + str(os.getpid()) + ".so")
        subprocess.run(
            ["c++", "-O2", "-std=c++17", "-shared", "-fPIC", str(src), "-o", str(obj)],
            check=True,
        )
        obj.replace(lib)
    dll = ctypes.CDLL(str(lib))
    f = dll.draw
    depth = np.full((h, w), -1e6, np.float32)
    idx = np.full((h, w), -1, np.int32)
    vertices = np.ascontiguousarray(pts, dtype="f")
    f(
        w,
        h,
        len(vertices),
        *[ctypes.c_void_p(x.ctypes.data) for x in [vertices, depth, idx]]
    )
    return depth, idx


def render(mesh, path, width=1024, cam=(1, 1, 1), params=None, measure=False):
    par = params or {}
    ss = par.get("supersample", 1.5)
    w = int(width * ss)
    h = int(w * 9 / 16)
    H = round(width * 9 / 16)
    vertices = np.asarray(mesh.tris, dtype="f")
    colors = np.asarray(mesh.cols, dtype="f")
    d1 = vertices[:, 1] - vertices[:, 0]
    d2 = vertices[:, 2] - vertices[:, 0]
    norm = np.cross(d1, d2)
    norm /= np.maximum(1e-8, np.linalg.norm(norm, axis=-1, keepdims=True))
    model = np.array(mesh.parts) != "ground"
    B = basis(cam)
    v = vertices @ B.T
    body = v[model]
    lo = body.min(axis=(0, 1))
    hi = body.max(axis=(0, 1))
    scale = min(
        (w * par.get("fit_width", 0.9)) / (hi[0] - lo[0]),
        (h * par.get("fit_height", 0.86)) / (hi[1] - lo[1]),
    )
    off = np.array([w * 0.5, h * 0.49]) - (lo[:2] + hi[:2]) / 2 * scale
    v[:, :, :2] = v[:, :, :2] * scale + off
    depth, idx = raster(v, w, h)
    sun = unit(np.array(par.get("sun", [-0.65, 0.32, 1.25])))
    L = basis(sun)
    l = vertices @ L.T
    bounds = l[model].reshape(-1, 3)
    edge = bounds[:, :2].min(axis=0) - 3
    sc = min(135, scale * 1.2)
    span = (bounds[:, :2].max(axis=0) + 4 - edge) * sc
    l[:, :, :2] = (l[:, :, :2] - edge) * sc
    sd, _ = raster(l, int(span[0]) + 1, int(span[1]) + 1)
    norm[np.sum(norm * B[2], axis=1) < 0] *= -1
    illumination = np.clip(norm @ sun, -1, 1)
    shade = (
        0.83 + 0.17 * np.maximum(0, illumination) + 0.05 * np.minimum(0, illumination)
    )
    colors = colors * shade[:, None] + (1 - shade[:, None]) * np.array([28, 43, 63])
    bg = rgb(par.get("paper", "f5ebd4"))
    out = np.full((h, w, 3), bg, dtype=np.uint8)
    for y0 in range(0, h, 100):
        y1 = min(h, y0 + 100)
        ids = idx[y0:y1]
        ys, xs = np.where(ids >= 0)
        ti = ids[ys, xs]
        yy = ys + y0
        pos = (
            np.stack(
                [
                    (xs + 0.5 - off[0]) / scale,
                    (yy + 0.5 - off[1]) / scale,
                    depth[yy, xs],
                ],
                axis=1,
            )
            @ B
        )
        light = pos @ L.T
        uv = ((light[:, :2] - edge) * sc).astype(int)
        shade_count = np.zeros(len(ti), np.float32)
        for j, k in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            x = uv[:, 0] + j
            y = uv[:, 1] + k
            valid = (x >= 0) & (y >= 0) & (x < sd.shape[1]) & (y < sd.shape[0])
            shade_count[valid] += sd[y[valid], x[valid]] > light[
                valid, 2
            ] + 0.018 + 0.028 / np.maximum(0.10, np.abs(illumination[ti[valid]]))
        shade_count[illumination[ti] < -0.015] = 4
        shadow = shade_count[:, None] * 0.25
        c = colors[ti] * (1 - shadow * np.array([0.195, 0.165, 0.12])) + shadow * [
            1.5,
            4.5,
            10,
        ]
        # Fine, fixed paper grain. The coarser scale varies like pigment on stock.
        ix = xs.astype(np.uint32)
        iy = yy.astype(np.uint32)
        hsh = ix * 1597334677 + iy * 3812015801
        hsh = (hsh ^ (hsh >> 13)) * 1274126177
        grain = ((hsh >> 24).astype(float) / 255 - 0.5) * 4.6
        c += grain[:, None]
        out[yy, xs] = np.uint8(np.clip(c, 0, 255))
    # Raised paper-colour stock and fine ink key at genuine silhouette discontinuities.
    if par.get("ink", 0) > 0:
        edges = np.zeros((h, w), bool)
        delta = depth[:, :-1] - depth[:, 1:]
        edges[:, :-1] |= delta > 0.14
        edges[:, 1:] |= delta < -0.14
        delta = depth[:-1] - depth[1:]
        edges[:-1] |= delta > 0.14
        edges[1:] |= delta < -0.14
        out[edges] = np.asarray(
            out[edges] * (1 - par["ink"]) + np.array([53, 66, 58]) * par["ink"],
            dtype="uint8",
        )
    image = Image.fromarray(out).resize((width, H), Image.Resampling.LANCZOS)
    metadata = PngInfo()
    if par.get("title"):
        metadata.add_text("Title", par["title"])
    image.save(path, pnginfo=metadata)
    if measure:
        return {
            name: round(
                100
                * np.isin(idx, np.flatnonzero(np.array(mesh.parts) == name)).sum()
                / (h * w),
                3,
            )
            for name in ("cistern", "water", "stairs", "gardeners")
        } | {
            "subject_width_pct": round(scale * (hi[0] - lo[0]) * 100 / w, 1),
            "subject_height_pct": round(scale * (hi[1] - lo[1]) * 100 / h, 1),
        }


def pipe(m, points, radii, color, n=9):
    """Parallel cross-sections along a bent stroke, with a continuous outer contour."""
    ps = np.asarray(points, dtype=float)
    rs = [radii] * len(ps) if isinstance(radii, (int, float)) else radii
    rings = []
    prev = None
    for i, (p, r) in enumerate(zip(ps, rs)):
        tangent = unit(ps[min(i + 1, len(ps) - 1)] - ps[max(0, i - 1)])
        if prev is None:
            prev = unit(
                np.cross(tangent, [0, 0, 1] if abs(tangent[2]) < 0.8 else [0, 1, 0])
            )
        u = unit(prev - tangent * np.dot(prev, tangent))
        v = np.cross(tangent, u)
        prev = u
        rings.append([p + r * (cos(a) * u + sin(a) * v) for a in seq(n)])
    m.loft(rings, color)
    m.face(rings[-1], color(len(ps) - 1, 0) if callable(color) else color)


def plane_tile(m, x, y, z, w, h, c):
    m.face([(x, y, z), (x + w, y, z), (x + w, y + h, z), (x, y + h, z)], c)


def flat_arc(m, x, y, z, rx, ry, t1, t2, width, c):
    for a, b in zip(np.linspace(t1, t2, 18), np.linspace(t1, t2, 18)[1:]):
        m.face(
            [
                (x + r * cos(t), y + s * sin(t), z)
                for r, s, t in [
                    (rx, ry, a),
                    (rx, ry, b),
                    (rx - width, ry - width, b),
                    (rx - width, ry - width, a),
                ]
            ],
            c,
        )


def pot(m, x, y, z, r, h, c, soil=True):
    rings = m.lathe(
        x,
        y,
        z,
        [
            (0, 0.62 * r, 0.62 * r),
            (0.075 * h, 0.68 * r, 0.68 * r),
            (0.11 * h, 0.66 * r, 0.66 * r),
            (0.78 * h, 0.92 * r, 0.92 * r),
            (0.815 * h, r, r),
            (0.965 * h, 0.99 * r, 0.99 * r),
            (h, 0.92 * r, 0.92 * r),
            (h, 0.84 * r, 0.84 * r),
            (0.90 * h, 0.82 * r, 0.82 * r),
        ],
        c,
        24,
        False,
    )
    m.face(rings[-1], "624b39" if soil else mix(c, "543b33", 0.48))
