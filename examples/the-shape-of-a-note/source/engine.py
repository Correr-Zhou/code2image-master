"""Small CPU wireframe rasterizer. Native units are centimetres."""

import numpy as np
from numba import njit
from scipy.ndimage import maximum_filter
from PIL import Image, ImageFilter
from PIL.PngImagePlugin import PngInfo


def unit(a):
    return a / np.linalg.norm(a)


class Model:
    def __init__(self):
        self.faces, self.face_ids, self.paths = [], [], []
        self.names = ["void"]
        self.part("plate")

    def part(self, name):
        if name not in self.names:
            self.names.append(name)
        self.id = self.names.index(name)

    def face(self, triangles):
        tri = np.asarray(triangles).reshape(-1, 3, 3)
        self.faces.append(tri)
        self.face_ids.append(np.full(len(tri), self.id, np.int32))

    def surface(self, grid):
        a, b, c, d = grid[:-1, :-1], grid[1:, :-1], grid[1:, 1:], grid[:-1, 1:]
        self.face(np.stack((a, b, c), -2))
        self.face(np.stack((a, c, d), -2))

    def line(self, points, role, weight=1.0, tone=1.0, ghost=0.0):
        self.paths.append(
            (np.asarray(points, dtype=float), self.id, role, weight, tone, ghost)
        )


class Lens:
    def __init__(self, model, settings, width, height):
        yaw, pitch, roll, dist, fit = settings[:5]
        yaw, pitch, roll = np.deg2rad((yaw, pitch, roll))
        eye = np.array(
            [np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)]
        )
        right = unit(np.cross([0, 1, 0], eye))
        up = np.cross(eye, right)
        self.basis = np.array(
            [
                right * np.cos(roll) + up * np.sin(roll),
                -up * np.cos(roll) + right * np.sin(roll),
                eye,
            ]
        )
        self.target = np.array([0, 48, 5])
        self.dist = dist
        p = self.raw(np.concatenate([v[0] for v in model.paths]))
        lo, hi = p[:, :2].min(axis=0), p[:, :2].max(axis=0)
        self.scale = fit * min(width / (hi[0] - lo[0]), height / (hi[1] - lo[1]))
        self.offset = np.array([width, height]) / 2 - (lo + hi) / 2 * self.scale
        if len(settings) > 5:
            self.offset += np.array(settings[5:7]) * [width, height]

    def raw(self, pt):
        v = (pt - self.target) @ self.basis.T
        factor = self.dist / (self.dist - v[..., 2:3])
        # Scaled reciprocal eye distance is affine on screen for planar triangles.
        return np.concatenate([v[..., :2] * factor, (factor - 1) * self.dist], axis=-1)

    def __call__(self, pt):
        v = self.raw(pt)
        v[..., :2] = v[..., :2] * self.scale + self.offset
        return v


@njit
def depth_pass(tris, ids, zbuf, owner):
    h, w = zbuf.shape
    for k in range(len(tris)):
        a, b, c = tris[k]
        dx1, dy1 = b[0] - a[0], b[1] - a[1]
        dx2, dy2 = c[0] - a[0], c[1] - a[1]
        det = dx1 * dy2 - dy1 * dx2
        if abs(det) < 1e-7:
            continue
        for y in range(
            max(0, int(np.floor(min(a[1], b[1], c[1])))),
            min(h, int(max(a[1], b[1], c[1])) + 1),
        ):
            for x in range(
                max(0, int(np.floor(min(a[0], b[0], c[0])))),
                min(w, int(max(a[0], b[0], c[0])) + 1),
            ):
                p = x - a[0]
                q = y - a[1]
                v = (p * dy2 - q * dx2) / det
                t = (q * dx1 - p * dy1) / det
                if v >= 0 and t >= 0 and t + v <= 1:
                    z = a[2] + v * (b[2] - a[2]) + t * (c[2] - a[2])
                    if z > zbuf[y, x]:
                        zbuf[y, x] = z
                        owner[y, x] = ids[k]


@njit
def ink(
    path,
    part,
    colors,
    weight,
    ghost,
    ghostrgb,
    zbuf,
    owner,
    base,
    out,
    shell_ids,
    boundary,
):
    h, w = zbuf.shape
    radius = weight / 2
    for n in range(len(path) - 1):
        a, b = path[n], path[n + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        length_sq = dx * dx + dy * dy
        if length_sq < 1e-9:
            continue
        for y in range(
            max(0, int(min(a[1], b[1]) - radius - 1)),
            min(h, int(max(a[1], b[1]) + radius + 2)),
        ):
            for x in range(
                max(0, int(min(a[0], b[0]) - radius - 1)),
                min(w, int(max(a[0], b[0]) + radius + 2)),
            ):
                if shell_ids[part] and not boundary[y, x]:
                    continue
                t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / length_sq))
                edge = np.sqrt((x - a[0] - dx * t) ** 2 + (y - a[1] - dy * t) ** 2)
                alpha = min(1.0, max(0.0, radius + 0.5 - edge)) * min(1.0, weight)
                if alpha <= 0.0:
                    continue
                z = a[2] + t * (b[2] - a[2])
                tol = 0.12 if owner[y, x] != part else 0.53
                visible = z + tol >= zbuf[y, x]
                if not visible and (ghost == 0 or not shell_ids[owner[y, x]]):
                    continue
                for ch in range(3):
                    val = (
                        colors[n, ch] + t * (colors[n + 1, ch] - colors[n, ch])
                        if visible
                        else ghostrgb[ch]
                    )
                    amt = alpha if visible else alpha * ghost
                    out[y, x, ch] = max(
                        out[y, x, ch], base[y, x, ch] + amt * (val - base[y, x, ch])
                    )


class LightMap:
    """Parallel projection from a raking key light, used only to modulate wires."""

    def __init__(self, triangles, ids, direction):
        self.light = unit(np.asarray(direction, float))
        right = unit(np.cross(self.light, [0, 1, 0]))
        self.basis = np.stack([right, np.cross(self.light, right), self.light])
        projected = triangles @ self.basis.T
        lo = projected.min(axis=(0, 1))
        hi = projected.max(axis=(0, 1))
        self.origin = lo[:2] - 1
        self.scale = 10
        projected[..., :2] = (projected[..., :2] - self.origin) * self.scale
        wh = np.ceil((hi[:2] - self.origin + 1) * self.scale).astype(int)
        self.buffer = np.full(wh[::-1], -1e6, np.float32)
        depth_pass(projected, ids, self.buffer, np.zeros(self.buffer.shape, np.int32))

    def visibility(self, points):
        q = points @ self.basis.T
        xy = np.rint((q[:, :2] - self.origin) * self.scale).astype(int)
        vis = np.zeros(len(points))
        for dx, dy in [(0, 0), (-2, 0), (2, 0), (0, -2), (0, 2)]:
            x = np.clip(xy[:, 0] + dx, 0, self.buffer.shape[1] - 1)
            y = np.clip(xy[:, 1] + dy, 0, self.buffer.shape[0] - 1)
            vis += np.clip((q[:, 2] - self.buffer[y, x] + 0.48) / 0.36, 0, 1)
        return vis / 5


def render(model, settings, output, width, palette, meta=False, parameters=None):
    parameters = parameters or {}
    height = round(width * 9 / 16)
    lens = Lens(model, settings, width, height)
    zbuf = np.full((height, width), -1e6, np.float32)
    owner = np.zeros(zbuf.shape, np.int32)
    tris = np.concatenate(model.faces)
    ids = np.concatenate(model.face_ids)
    depth_pass(lens(tris), ids, zbuf, owner)
    key = LightMap(
        tris, ids, parameters.get("key_light_direction", [-0.62, -0.51, 0.42])
    )
    yy, xx = np.ogrid[0:height, 0:width]
    wash = np.exp(
        -(((xx / width - 0.38) / 0.49) ** 2) - ((yy / height - 0.59) / 0.74) ** 2
    )
    bg = np.array(palette["background"])
    tint = np.array(palette["field"])
    base = np.asarray(bg + wash[:, :, None] * tint, np.float32)
    # Low-level dithering prevents broad tonal bands in the quiet field.
    grain = (
        np.random.default_rng(729).normal(0, 0.70, (height, width)).astype(np.float32)
    )
    base += grain[:, :, None]
    for name, lift in [
        ("plate", [10, 4, 2]),
        ("rib", [-2, 5, 9]),
        ("back", [-1, 4, 6]),
        ("bridge", [20, 10, 1]),
        ("board", [0, 1, 5]),
        ("tailpiece", [2, 2, 5]),
    ]:
        if name in model.names:
            base[owner == model.names.index(name)] += lift
    out = base.copy()
    shell_ids = np.array([name in ("back", "plate", "rib") for name in model.names])
    boundary = maximum_filter(owner != 0, size=3)
    ghostrgb = np.array(palette["hidden"], float)
    for points, part, role, weight, tone, ghost in model.paths:
        pp = lens(points)
        xyz = points
        name = model.names[part]
        light = key.visibility(xyz)
        # Each course changes value around the instrument. The broad warm ribbon
        # on the foreground bout leads to a shorter band along the bridge line.
        if name in ("plate", "aperture"):
            body = np.exp(-(((xyz[:, 0] + 8 + 0.16 * (xyz[:, 1] - 26)) / 12) ** 2))
            glint = np.exp(-(((xyz[:, 1] - 33) / 19) ** 2))
            strength = (0.62 + 0.39 * body + 0.16 * glint) * (0.72 + 0.28 * light)
            warms = np.array([1.08, 0.94, 0.92])[None, :]
            colors = np.array(palette[role])[None, :] * strength[:, None] * warms
        elif name in ("rib", "back"):
            gleam = np.exp(-(((xyz[:, 1] - 17) / 17) ** 2))
            strength = (0.74 + 0.34 * gleam) * (0.86 + 0.14 * light)
            colors = np.array(palette[role])[None, :] * strength[:, None]
        else:
            strength = (
                0.85 + 0.15 * light if name != "strings" else np.ones(len(points))
            )
            colors = np.array(palette[role])[None, :] * strength[:, None]
        colors = np.minimum(255, colors * tone)
        lw = weight * parameters.get("stroke_scale", 1.0) * width / 1536
        if width < 1300:
            lw = max(lw, 0.70 * weight**0.40)
        ink(
            pp,
            part,
            colors,
            lw,
            ghost * parameters.get("hidden_curve_strength", 0.46),
            ghostrgb,
            zbuf,
            owner,
            base,
            out,
            shell_ids,
            boundary,
        )
    # A narrow optical bloom is taken from the actual wire image. All contacts
    # retain the analytic coverage of their original strokes.
    light = np.maximum(0, out - base)
    small = Image.fromarray(np.uint8(np.minimum(255, light))).resize(
        (width // 2, height // 2), Image.Resampling.BOX
    )
    glow = small.filter(ImageFilter.GaussianBlur(max(0.65, width / 1536 * 1.6))).resize(
        (width, height), Image.Resampling.BILINEAR
    )
    out += 0.24 * np.asarray(glow)
    img = Image.fromarray(np.uint8(np.clip(np.rint(out), 0, 255)))
    info = PngInfo()
    if meta:
        info.add_text("Title", "The Shape of a Note")
    img.save(output, pnginfo=info)
    return lens, owner
