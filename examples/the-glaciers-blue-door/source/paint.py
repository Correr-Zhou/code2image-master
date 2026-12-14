"""Perspective triangle drawing, exact directional visibility and planar water reflection."""

import math
import numpy as np
from PIL import Image
from scene import unit, channel
from sun import prepare, visibility
from materials import ice_field, current_field, gravel_field

LIGHT = unit(np.array([-0.78, -0.67, 0.94]))
# Endpoint pairs grade each material from sky fill to sun.
PALETTE = {
    "toe": ("#216a9d", "#acdfe5"),
    "lip": ("#86bfd2", "#fcf9e9"),
    "crevice": ("#185b82", "#9ccfd9"),
    "talus": ("#448eac", "#def2df"),
    "stone": ("#5a7282", "#aaac9e"),
    "shale": ("#586d7b", "#b0bab8"),
    "warmstone": ("#736e75", "#cbb89e"),
    "face": ("#185f9b", "#c6eee7"),
    "crown": ("#76bad8", "#f0f7ed"),
    "vault": ("#102e50", "#347baf"),
    "bank": ("#8797ac", "#f8dfbc"),
    "wetbank": ("#576f7c", "#b5bab0"),
    "plate": ("#8bc5cf", "#e7f6e8"),
    "plateedge": ("#3d859a", "#87d3d4"),
    "far": ("#9cabc5", "#dccdcc"),
    "farsnow": ("#c6d2dd", "#faf0dd"),
    "ridge": ("#6f8ba4", "#cdc0b4"),
    "ridgesnow": ("#adbdce", "#f2eadd"),
}


def rgb(c):
    return np.array(list(bytes.fromhex(c.lstrip("#"))), float)


def mix(a, b, t):
    return a + (b - a) * t


def projection(view, w, h):
    eye, at, fov = view
    eye = np.array(eye, float)
    f = unit(np.array(at) - eye)
    r = unit(np.cross(f, [0, 0, 1]))
    u = np.cross(r, f)
    camera = np.stack([r, -u, f], axis=1)
    return eye, camera, 0.5 * w / math.tan(math.radians(fov * 0.5))


def raster(verts, camera, w, h):
    """Nearest visible triangle per sample. Clip triangles that straddle the eye plane."""
    eye, base, scale = camera
    pts = (verts - eye) @ base
    out = np.full((h, w), -1, np.int32)
    depth = np.full((h, w), np.inf, np.float32)

    def draw(p, idx):
        z = p[:, 2]
        screen = (p[:, :2] / z[:, None]) * scale + [w * 0.5, h * 0.5]
        x0, y0 = np.maximum(0, np.floor(screen.min(axis=0)).astype(int))
        x1, y1 = np.minimum([w, h], np.ceil(screen.max(axis=0)).astype(int) + 1)
        if x0 >= x1 or y0 >= y1:
            return
        x = np.arange(x0, x1, dtype=np.float32)[None, :] + 0.5
        y = np.arange(y0, y1, dtype=np.float32)[:, None] + 0.5
        (ax, ay), (bx, by), (cx, cy) = screen
        d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(d) < 1e-9:
            return
        a = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / d
        b = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / d
        c = 1 - a - b
        zz = 1 / np.maximum(0.000001, a / z[0] + b / z[1] + c / z[2])
        dz = depth[y0:y1, x0:x1]
        region = out[y0:y1, x0:x1]
        visible = (a >= -2e-6) & (b >= -2e-6) & (c >= -2e-6) & (zz < dz)
        np.copyto(dz, zz, where=visible, casting="unsafe")
        region[visible] = idx

    for idx, p in enumerate(pts):
        if min(p[:, 2]) >= 0.25:
            draw(p, idx)
        elif max(p[:, 2]) > 0.25:
            poly = []
            for i, b in enumerate(p):
                a = p[i - 1]
                if (a[2] > 0.25) != (b[2] > 0.25):
                    poly.append(a + (b - a) * ((0.25 - a[2]) / (b[2] - a[2])))
                if b[2] >= 0.25:
                    poly.append(b)
            for i in range(1, len(poly) - 1):
                draw(np.array([poly[0], poly[i], poly[i + 1]]), idx)
    return out, depth


def ray_rows(camera, w, h, lo, hi):
    eye, b, scale = camera
    x = (np.arange(w, dtype=float) + 0.5 - w * 0.5) / scale
    y = (np.arange(lo, hi, dtype=float) + 0.5 - h * 0.5) / scale
    return x[None, :, None] * b[:, 0] + y[:, None, None] * b[:, 1] + b[:, 2]


def sky(d):
    # Rain shadow above the valley. A few flat wind-stretched cloud veils at altitude.
    altitude = d[:, :, 2]
    t = np.clip(altitude * 1.7, 0, 1)[..., None]
    out = mix(rgb("ffe3c8"), rgb("78b5cf"), t**0.8)
    az = np.arctan2(d[:, :, 0], d[:, :, 1])
    for center, level, width, thick, slant in [
        (0.17, 0.48, 0.42, 0.018, 0.08),
        (0.36, 0.505, 0.15, 0.008, 0.10),
        (-0.45, 0.34, 0.24, 0.012, 0.045),
        (0.37, 0.298, 0.51, 0.024, -0.05),
        (0.60, 0.33, 0.29, 0.014, -0.054),
        (0.44, 0.268, 0.15, 0.009, -0.038),
        (-0.72, 0.41, 0.35, 0.029, 0.025),
    ]:
        dx = (az - center) / width
        hump = np.maximum(0, 1 - np.abs(dx))
        line = (
            level
            + slant * (az - center)
            + 0.009 * np.maximum(0, 1 - np.abs(2.7 * dx + 0.42))
        )
        shoulder = np.maximum(0, 1 - np.abs(dx + 0.14) * 1.27)
        height = altitude - line
        inside = np.minimum(
            (height + thick * hump * 0.4) / (thick * 0.8),
            (thick * (0.4 * hump + 0.7 * shoulder) - height) / (thick * 0.7),
        )
        factor = np.clip(inside, 0, 1) * np.minimum(1, hump * 4) * 0.6
        out = mix(out, rgb("fff1df"), factor[..., None])
    return out


def render(scene, view, w, h, stream_shade="#135077"):
    faces = scene.faces
    verts = np.array([f.vertices for f in faces])
    normals = np.array([f.normal for f in faces])
    kinds = np.array([f.kind for f in faces])
    vari = np.array([f.variation for f in faces])
    facing = np.clip(normals @ LIGHT, 0, 1)
    lo_col = np.array([rgb(PALETTE[k][0]) for k in kinds])
    hi_col = np.array([rgb(PALETTE[k][1]) for k in kinds])
    shadow = prepare(verts, LIGHT)
    sky_open = prepare(verts, unit(np.array([-0.59, 0.38, 0.96])))

    def dry(w, h, mirror=False):
        camera = projection(view, w, h)
        eye = camera[0]
        vm = verts * np.array([1, 1, -1]) if mirror else verts
        ids, depth = raster(vm, camera, w, h)
        img = np.zeros((h, w, 3), np.uint8)
        for row in range(0, h, 80):
            end = min(h, row + 80)
            sl = np.s_[row:end, :]
            ray = ray_rows(camera, w, h, row, end)
            J = ids[sl]
            idx = J.clip(0)
            z = np.minimum(depth[sl], 1000)
            world = eye + z[..., None] * ray
            Z = world[:, :, 2]
            if mirror:
                Z *= -1
            illumination = visibility(world, shadow)
            k = kinds[idx]
            wall = np.isin(k, ["face", "toe", "lip", "crevice", "crown"])
            vault = k == "vault"
            t = (
                0.14
                + 0.78 * np.sqrt(facing[idx]) * illumination
                + 0.07 * normals[idx, 2]
                + vari[idx] * 0.035
            )
            t += wall * (0.23 * np.clip(Z / 17, 0, 1) - 0.13) + vault * (
                0.16 * np.clip(Z / 8, 0, 1) - 0.05
            )
            value = mix(lo_col[idx], hi_col[idx], np.clip(t, 0, 1)[..., None])
            X, Y = world[:, :, 0], world[:, :, 1]
            # Blue-green transmission near upper ice and saturated compression ice at its foot.
            relative = np.clip(Z / 16.0, 0, 1)
            value += wall[..., None] * (
                np.maximum(0, 0.68 - relative)[..., None] * [-20, -2, 12]
                + relative[..., None] * [-4, 6, 5]
            )
            strata = ice_field().sample(X + 0.15 * Y, Z + 0.055 * Y)
            trace_strength = np.where(
                k == "crevice", 0.09, 0.44 + 0.56 * np.abs(normals[idx, 1])
            )
            value += (
                wall[..., None] * (strata * trace_strength)[..., None] * [48, 36, 28]
            )
            tone = np.clip(
                np.abs(normals[idx, 0]) * 0.75 + normals[idx, 1] * 0.32, 0, 1
            )
            depth_in = np.clip((Y + 3) / 11, 0, 1)
            value += vault[..., None] * (
                tone[..., None] * [4, 26, 37] + depth_in[..., None] * [1, 13, 16]
            )
            # Two exposed shoulders of blue ice at the back of the undercut, fading along the roof.
            for band, width in [(1.3, 0.21), (4.9, 0.44), (7.25, 0.19)]:
                bounded = np.exp(
                    -(((Y + 0.14 * X - 0.14 * Z - band) / width) ** 2)
                ) * np.clip(0.58 + 0.5 * np.sin(X * 0.6 + band), 0, 1)
                value += vault[..., None] * bounded[..., None] * [3, 13, 16]
            bank = np.isin(k, ["bank", "wetbank"])
            stones = gravel_field().sample(X, Y)
            value += bank[..., None] * stones[..., None] * [42, 37, 27]
            wet = k == "wetbank"
            wet_tint = np.clip(
                0.55 + 0.27 * np.sin(X * 0.37 + Y * 1.7) + 0.2 * np.sin(Y * 3.7), 0, 1
            )
            damp = mix(rgb("a6b5af"), rgb("dacdb2"), wet_tint[..., None]) + (
                illumination[..., None] - 1
            ) * [41, 36, 29]
            value = np.where(
                wet[..., None], damp + stones[..., None] * [32, 31, 28], value
            )
            # Low veins of finer silt printed along each receding terrace.
            lam = np.maximum(
                0, 1 - np.abs(Z - (0.28 + 0.09 * np.sin(Y * 0.66 + X * 0.15))) / 0.06
            )
            value -= bank[..., None] * lam[..., None] * [12, 10, 7]
            if mirror:
                ray[:, :, 2] *= -1
            value = np.where((J < 0)[..., None], sky(unit(ray)), value)
            img[sl] = np.uint8(np.clip(value, 0, 255))
        return img, ids, depth

    refl, _, _ = dry(max(120, w // 2), max(67, h // 2), True)
    rh, rw = refl.shape[:2]
    img, ids, depth = dry(w, h)
    camera = projection(view, w, h)
    eye = camera[0]
    for row in range(0, h, 80):
        end = min(h, row + 80)
        sl = np.s_[row:end, :]
        ray = ray_rows(camera, w, h, row, end)
        dz = ray[:, :, 2]
        z = -eye[2] / np.minimum(-0.0001, dz)
        wet = (dz < -0.0001) & (z < depth[sl]) & (z < 210)
        world = eye + np.minimum(z, 1000)[..., None] * ray
        x, y = world[:, :, 0], world[:, :, 1]
        light = visibility(world, shadow) * (0.18 + 0.82 * visibility(world, sky_open))
        wave = np.sin(y * 3.2 + 0.55 * np.sin(x * 0.43 + y * 0.22)) + 0.44 * np.sin(
            y * 5.7 + x * 0.38
        )
        dy = wave * (0.005 + 0.011 * np.clip(1 - z / 50, 0, 1)) * rh
        col = np.arange(w)[None, :] * rw / w + 0.001 * rw * np.sin(y * 2 + 0.5 * x)
        ry = (np.arange(row, end)[:, None] * rh / h + dy).astype(int).clip(0, rh - 1)
        reflection = refl[ry, np.broadcast_to(col, z.shape).astype(int).clip(0, rw - 1)]
        t = (0.15 + 0.18 * np.exp(-4.2 * np.abs(dz)))[..., None]
        center, half_width = channel(y)
        margin = np.clip(1 - (half_width - abs(x - center)) / 2.5, 0, 1)
        bed = mix(rgb("3eabb7"), rgb("a5d3c7"), margin[..., None] ** 1.4)
        water = mix(mix(rgb(stream_shade), bed, light[..., None]), reflection, t)
        facet = np.sin(y * 2.9 + x * 0.13 + 0.48 * np.sin(x * 1.65)) + 0.56 * np.sin(
            x * 0.55 + y * 1.49
        )
        broken = np.clip((facet - 0.27) * 2.2, 0, 1) - np.clip(
            (-facet - 0.47) * 1.7, 0, 1
        )
        water += broken[..., None] * [4, 5, 5]
        marks = current_field().sample(x, y)
        water += marks[..., None] * (0.37 + 0.63 * light)[..., None] * [67, 65, 52]
        img[sl] = np.where(wet[..., None], water, img[sl]).clip(0, 255).astype("uint8")
    return Image.fromarray(img)
