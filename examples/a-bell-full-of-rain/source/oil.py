"""Directional wet-into-wet strokes with bristle lanes, scraped ends and relief."""

import numpy as np
from numba import njit
from PIL import Image
from geometry import (
    BODY,
    BRICK,
    END,
    GLASS,
    GROUND,
    INSIDE,
    LIP,
    MOULD,
    RAIL,
    ROOF,
    SLEEP,
    WATER,
)


def resized(a, size, method=Image.Resampling.BILINEAR):
    return np.asarray(Image.fromarray(a).resize(size, method))


@njit
def scroll(p, seed):
    # Interpolated one-dimensional irregularity, continuous inside each stroke.
    j = int(np.floor(p))
    a = p - j
    a = a * a * (3.0 - 2.0 * a)
    n = (j * 331 + seed * 97 + 27419) % 8191
    b = ((n * 727 + 113) * (n * 313 + 311) % 8191) * 0.000122085
    v = ((j + 1) * 331 + seed * 97 + 27419) % 8191
    e = ((v * 727 + 113) * (v * 313 + 311) % 8191) * 0.000122085
    return b + (e - b) * a


@njit
def lay_strokes(canvas, height, field, tags, angles, loads, seed, scale):
    np.random.seed(seed)
    h, w = tags.shape
    units = w / 2560.0 * scale
    # Length, width, angular deviation, strength of colour mixing and loading.
    length = np.full(24, 40.0)
    width = np.full(24, 9.0)
    scatter = np.full(24, 0.15)
    gain = np.full(24, 11.0)
    length[0] = 95
    width[0] = 20
    scatter[0] = 0.038
    gain[0] = 8.5
    for k in [BODY, INSIDE]:
        length[k] = 67
        width[k] = 17
        scatter[k] = 0.26
        gain[k] = 19.5
    length[LIP] = 47
    width[LIP] = 9
    scatter[LIP] = 0.105
    gain[LIP] = 24.0
    length[MOULD] = 43
    width[MOULD] = 6
    scatter[MOULD] = 0.11
    gain[MOULD] = 19.0
    length[WATER] = 57
    width[WATER] = 5.2
    scatter[WATER] = 0.033
    gain[WATER] = 9.5
    for k in [RAIL, SLEEP]:
        length[k] = 94
        width[k] = 8.8
        scatter[k] = 0.083
        gain[k] = 14.0
    length[END] = 31
    width[END] = 11
    scatter[END] = 0.26
    length[GROUND] = 96
    width[GROUND] = 17
    scatter[GROUND] = 0.075
    gain[GROUND] = 7.4
    length[BRICK] = 36
    width[BRICK] = 12
    scatter[BRICK] = 0.15
    length[ROOF] = 58
    width[ROOF] = 13
    length[GLASS] = 29
    width[GLASS] = 8
    # A thin, broken lay-in followed by tacked strokes. Density comes from
    # brush area so the board fibre and small sky openings stay continuous.
    for layer in range(3):
        for j in range(
            int((17500 if layer == 0 else 52000 if layer == 1 else 93500) / scale**2)
        ):
            cx = np.random.randint(0, w)
            cy = np.random.randint(0, h)
            k = tags[cy, cx]
            ht = loads[cy, cx]
            size = (1.85 if layer == 0 else 0.91 if layer == 1 else 0.43) * units
            # Sparse small strokes on quiet distant surfaces.
            if (
                layer == 2
                and (k == 0 or k >= BRICK and k != GROUND)
                and np.random.random() < 0.67
            ):
                continue
            if layer == 2 and k == GROUND and np.random.random() < 0.42:
                continue
            stretch = np.exp(np.random.normal(0, 0.37))
            L = max(3.0, length[k] * size * stretch)
            bw = max(1.5, width[k] * size * np.exp(np.random.normal(0, 0.36)))
            ang = angles[cy, cx] + np.random.normal(0, scatter[k])
            if np.random.random() < 0.50:
                ang += np.pi
            da = ang
            if k == BRICK and np.random.random() < 0.16:
                da += 1.42
            if k == GROUND and layer == 0 and np.random.random() < 0.27:
                da += 0.26
            co = np.cos(da)
            si = np.sin(da)
            # Bow the spine along adjoining curved planes of the casting.
            bend = (np.random.random() - 0.50) * 0.9 * bw
            if k == BODY or k == INSIDE or k == MOULD or k == LIP:
                tx = min(w - 1, max(0, int(cx + co * L * 0.49)))
                ty = min(h - 1, max(0, int(cy + si * L * 0.49)))
                if tags[ty, tx] == k:
                    delta = angles[ty, tx] - angles[cy, cx]
                    delta = (delta + np.pi / 2) % np.pi - np.pi / 2
                    bend += max(-0.48, min(0.48, delta)) * L * 0.20
            bx = int(abs(co) * L * 0.62 + abs(si) * (bw + abs(bend)) + 3)
            by = int(abs(si) * L * 0.62 + abs(co) * (bw + abs(bend)) + 3)
            pressure = 0.4 + np.random.random() * 0.68
            opacity = (0.77 if layer == 0 else 0.81 if layer == 1 else 0.68) * pressure
            load = ht * pressure * (1 if layer == 0 else 1.38 if layer == 1 else 1.12)
            vshade = np.random.normal(0, gain[k]) * (1.0 if layer != 2 else 0.82)
            warm = np.random.normal(0, 6.5) if k != WATER else np.random.normal(0, 2.4)
            shade = np.empty(3)
            shade[0] = vshade * 1.02 + warm
            shade[1] = vshade * 0.90 + warm * 0.18
            shade[2] = vshade * 0.82 - warm * 0.69
            if k == INSIDE or k == BODY:
                shade[2] += np.random.normal(0, 3.5)
            # Different brushes leave a dragged rounded end or a square knife facet.
            knife = np.random.random() < (
                0.50 if k in (BODY, INSIDE, LIP, GROUND) else 0.22
            )
            bristles = max(2.0, bw * (0.46 + np.random.random() * 0.57))
            split = np.random.random() * 0.40
            pigment = np.empty(3)
            for cc in range(3):
                pigment[cc] = field[cy, cx, cc] + shade[cc]
            for yy in range(max(0, cy - by), min(h, cy + by + 1)):
                for xx in range(max(0, cx - bx), min(w, cx + bx + 1)):
                    if tags[yy, xx] != k:
                        continue
                    dx = xx - cx
                    dy = yy - cy
                    a = (dx * co + dy * si) / L + 0.5
                    if a < -0.055 or a > 1.055:
                        continue
                    s1 = max(0.0, min(1.0, a))
                    z = (dy * co - dx * si - bend * (4 * (s1 - 0.5) ** 2 - 0.3)) / bw
                    wobble = (scroll(s1 * 4.3, j) - 0.5) * 0.22 + (
                        scroll(s1 * 13.2, j + 2) - 0.5
                    ) * 0.080
                    z -= wobble
                    taper = (0.82 + (0.16 if knife else 0.32) * np.sin(s1 * np.pi)) * (
                        0.61 + 0.32 * scroll(a * 3 + 1, j + 9)
                    )
                    if abs(z) > taper * 0.66:
                        continue
                    uv = z / taper + 0.5
                    side = (0.51 - abs(z) / taper) * bw * 0.84
                    if side <= 0:
                        continue
                    trail = scroll(uv * bristles, j + 4)
                    head = (0.055 if knife else 0.12) * 4 * (
                        uv - 0.49
                    ) ** 2 + 0.045 * trail
                    tail = (
                        1.0
                        - (0.063 if knife else 0.18) * 4 * (uv - 0.55) ** 2
                        - (0.050 + split * 0.19) * trail
                    )
                    if a < head or a > tail:
                        continue
                    lane = scroll(uv * bristles * 1.24 + np.sin(a * 4.8) * 0.18, j + 22)
                    ridge = scroll(uv * bristles * 0.49, j + 42)
                    dragged = max(0.0, (s1 - 0.52)) * 2.0
                    coverage = (1.0 - dragged * 0.46 * (1 - lane)) * (
                        0.81 + 0.19 * lane
                    )
                    edge = min(1.0, side * 1.65, min(a - head, tail - a) * L)
                    alpha = opacity * coverage * edge
                    # Each load picks up some wet local undercolour along its run.
                    tint = (
                        (ridge - 0.5) * 11
                        + (lane - 0.5) * 8
                        + (scroll(a * 2.5, j + 62) - 0.5) * 4
                    )
                    local = 0.20 if layer == 0 else 0.13
                    if k == GROUND:
                        local = 0.52
                    elif k == RAIL or k == SLEEP:
                        local = 0.39
                    elif k == BRICK:
                        local = 0.34
                    for cc in range(3):
                        color = (
                            pigment[cc] * (1 - local) + field[yy, xx, cc] * local + tint
                        )
                        canvas[yy, xx, cc] += (color - canvas[yy, xx, cc]) * alpha
                    laid = (
                        load
                        * edge
                        * (0.34 + 0.48 * ridge + 0.34 * lane)
                        * (1.0 - 0.23 * s1)
                    )
                    height[yy, xx] = (
                        height[yy, xx] * (1.0 - alpha * 0.43) + laid * alpha
                    )


def repaint(base, tags, angle, load, width, height, params):
    size = (width, height)
    ref = resized(base, size)
    st = resized(tags.astype(np.uint8), size, Image.Resampling.NEAREST)
    angles = resized(angle.astype(np.float32), size, Image.Resampling.NEAREST)
    thickness = resized(load.astype(np.float32), size)
    # Gentle edge movement leaves a local drawn rhythm in each casting and sill.
    y, x = np.mgrid[:height, :width].astype(np.float32)
    rng = np.random.default_rng(params["seed"])

    def cloud(f):
        small = rng.uniform(
            -1, 1, (max(3, int(height / f)), max(3, int(width / f)))
        ).astype("f")
        return resized(small, size, Image.Resampling.BICUBIC)

    rough = cloud(17)
    broad = cloud(93)
    small = cloud(4.3)
    fx = cloud(24) * 2.0 + cloud(6) * 0.75 + broad * 1.55
    fy = cloud(31) * 1.6 + small * 0.78 + cloud(87) * 1.53
    iy = np.clip(np.int32(np.rint(y + fy)), 0, height - 1)
    ix = np.clip(np.int32(np.rint(x + fx)), 0, width - 1)
    st = st[iy, ix]
    angles = angles[iy, ix]
    thickness = thickness[iy, ix]
    ref = ref[iy, ix].astype(np.float32)
    # Scumbled colour at the scale of the underpainting, visible in stroke interstices.
    pencil = (broad * 7.2 + rough * 3 + small * 1.8) * np.where(st == GROUND, 0.61, 1.0)
    ref += pencil[:, :, None] * np.array([1.0, 0.89, 0.78], np.float32)
    canvas = ref * 0.90 + np.array([64, 49, 45], np.float32) * 0.10
    relief = np.zeros(st.shape, np.float32)
    lay_strokes(
        canvas,
        relief,
        ref,
        st,
        angles,
        thickness,
        params["seed"],
        params["stroke_scale"],
    )
    # Raking light over the uneven binder. Only paint actually deposited has an
    # associated ridge; dark wet areas retain a thinner textile tooth.
    incline = (np.roll(relief, 1, axis=0) - np.roll(relief, -1, axis=0)) * 0.82 + (
        np.roll(relief, 1, axis=1) - np.roll(relief, -1, axis=1)
    ) * 0.66
    weave = (
        np.sin(x * 2.72 + 0.15 * np.sin(y * 0.15))
        + 0.59 * np.sin(y * 2.49 + 0.18 * np.sin(x * 0.10))
    ) * 0.93
    grit = rng.normal(0, 1.04, (height, width)).astype(np.float32) + weave
    sheen = (incline * 24 + np.maximum(0, incline - 0.13) * 9) * params["relief"] + grit
    canvas += sheen[:, :, None]
    return Image.fromarray(np.uint8(np.clip(canvas, 0, 255)))
