"""Paint the visible shapes using the native geometry, pigment and tooth fields."""

import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import argparse, ctypes, json
from math import pi
from pathlib import Path
import numpy as np
from PIL import Image, PngImagePlugin
from guide import render, native, BASE
from scene import Scene, unit


def bound(x):
    return np.clip(x, 0, 1)


def eased(x):
    t = bound(x)
    return t * t * (3.0 - 2.0 * t)


def noise(rng, w, h, pitch):
    nw = max(3, int(w / pitch) + 2)
    nh = max(3, int(h / pitch) + 2)
    small = Image.fromarray(rng.integers(0, 256, (nh, nw), dtype="B"))
    return (
        np.asarray(small.resize((w, h), Image.Resampling.BICUBIC), dtype="f") - 127.5
    ) / 102.0


def distance_to_line(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(x - a[0] - dx * t, y - a[1] - dy * t), t


def picture(p):
    w, h = p["width"], p["height"]
    s = Scene(p, True).build()
    under, f = render(s, p["camera"], w, h, fields=True)
    field = np.array(under).astype("f")
    del under
    geo = f["pos"]
    x, y, z = geo[:, :, 0], geo[:, :, 1], geo[:, :, 2]
    n = f["n"]
    nx, ny, nz = n[:, :, 0], n[:, :, 1], n[:, :, 2]
    tag = f["tag"]
    light = f["lit"]
    shadow = f["shade"]
    obj = s.objects
    codes = {
        "grout": 0,
        "stone": 0,
        "fruit": 1,
        "peel": 1,
        "wood": 2,
        "paper": 3,
        "flesh": 4,
        "pith": 5,
        "juice": 4,
        "calyx": 5,
        "stem": 5,
        "leaf": 5,
        "iron": 5,
    }
    mat = np.array([codes[o["kind"]] for o in obj], dtype="B")[tag]
    kinds = f["kinds"]
    kind = f["kind"]

    def is_kind(name):
        return kind == kinds.index(name)

    def prop(name, default=0):
        return np.asarray([o.get(name, default) for o in obj], dtype="f")[tag]

    rng = np.random.default_rng(p["seed"] + 603)
    sc = w / 2560
    large = noise(rng, w, h, 258 * sc)
    mid = noise(rng, w, h, 71 * sc)
    knit = noise(rng, w, h, 20 * sc)
    crumb = noise(rng, w, h, 5.7 * sc)
    height = z - (p["slope"][0] * x + p["slope"][1] * y)
    seed = prop("seed")
    # An ambient blue band crosses the distant paving. In sunlight the warm
    # mineral caps separate from the joints. At the far end their values merge.
    dusk = eased((y - 1.02 - 0.26 * x + 0.38 * np.sin(x * 0.94) + 0.27 * large) / 1.37)
    shade_mix = bound((1 - shadow) * 0.52 + 0.22 * dusk)
    stone = mat == 0
    for i, (amb, warm, cool) in enumerate([(-2, 12, -41), (4, 9, -32), (4, 1, -20)]):
        value = amb + warm * (1 - dusk) + dusk * cool
        value += (13.5 * large + 8.2 * mid + 4.9 * knit + 3.1 * crumb) * (
            1 - 0.43 * dusk
        )
        value += shade_mix * [-7, 1, 11][i] + mid * [5, -1, -5][i]
        field[:, :, i][stone] += value[stone]
    # Worn crests share light with the stones they belong to. Keep some
    # horizontal scars buried inside the pigment on the stone cap.
    cap = eased((nz - 0.6) * 3)
    lode = 0.53 * mid + 0.36 * large + 0.22 * np.sin(2 * x - 4 * y + seed)
    lichen = eased((lode - 0.21) * 1.9) * cap
    gravel = (0.44 + 0.56 * shadow) * (1 - 0.64 * dusk)
    fleck = (
        eased((knit + 0.41 * crumb + 0.19 * np.sin(6 * x + 9 * y + seed) - 0.59) * 3.2)
        * cap
    )
    for i in range(3):
        field[:, :, i][stone] += (
            lichen * [6, 8, -9][i] + fleck * [14, 13, 10][i] * gravel
        )[stone]
    # Near the fracture, a little juice soaks into stone grain and then drains
    # sideways through the low joint. Slightly interrupted, never a uniform line.
    stain = np.zeros((h, w), "f")
    stroke = [
        (2.14, -2.04),
        (2.31, -2.13),
        (2.46, -2.20),
        (2.58, -2.23),
        (2.65, -2.30),
        (2.81, -2.32),
        (2.98, -2.41),
    ]
    for i, (a, b) in enumerate(zip(stroke, stroke[1:])):
        dist, t = distance_to_line(x, y, a, b)
        width = (0.070 - 0.007 * i) * (1 - 0.22 * t)
        stain = np.maximum(
            stain, eased((width - dist + 0.017 * knit + 0.007 * crumb) / 0.036)
        )
    for dx, dy, rx, ry in [
        (2.47, -2.33, 0.048, 0.021),
        (2.64, -2.45, 0.031, 0.019),
        (2.87, -2.43, 0.026, 0.013),
    ]:
        stain = np.maximum(
            stain, eased((1 - ((x - dx) / rx) ** 2 - ((y - dy) / ry) ** 2) * 2)
        )
    stain *= stone
    for i in range(3):
        ink = [128, 30, 55][i] + 7 * mid + 4 * crumb
        field[:, :, i] = field[:, :, i] * (1 - stain * 0.76) + ink * stain * 0.76
    # Rind. Clean yellow-orange pressure on the shoulder, bittersweet red blush,
    # dense violet-orange contact on the underside and reflected mineral light.
    fruit = is_kind("fruit")
    seedfruit = seed[fruit]
    sh = shadow[fruit]
    nn = n[fruit]
    face = bound(0.17 + 0.83 * (nn @ np.asarray(unit(p["light"]), "f"))) * (
        0.40 + 0.60 * sh
    )
    warm = bound(0.16 + 0.98 * face + 0.03 * mid[fruit])
    bands = 0.86 * warm + 0.14 * (np.floor(warm * 6 + 0.35) / 6)
    variables = np.sin(seedfruit * 31.83)
    blush = (
        eased(
            (
                0.25
                + nn[:, 0] * 0.45
                - nn[:, 2] * 0.4
                + 0.22 * np.sin(3.5 * nn[:, 1] + variables * 2)
                + 0.18 * variables
                + 0.19 * mid[fruit]
                + 0.138 * knit[fruit]
            )
            * 1.45
        )
        * p["rind_warmth"]
    )
    shadow_pig = np.array([134, 49, 39], dtype="f")
    light_pig = np.array([255, 165, 56], dtype="f")
    c = shadow_pig + (light_pig - shadow_pig) * bands[:, None]
    c += blush[:, None] * [-14, -43, -5] + variables[:, None] * [2, 12, 4]
    c += np.maximum(0, nn[:, 2] * -0.88 + 0.16)[:, None] * [12, 5, 12]
    glare = eased((nn @ np.asarray(unit([-0.48, -0.56, 0.68]), "f") - 0.89) * 8) * sh
    c += glare[:, None] * [8, 15, 12]
    c += (4.5 * knit[fruit] + 3.5 * crumb[fruit])[:, None]
    # Dim the fruit nearest the bottom of the loaded box; a warm thin edge survives.
    packed = np.array([o.get("packed", False) for o in obj])[tag[fruit]]
    c -= packed[:, None] * eased((0.95 - height[fruit]) * 1.15)[:, None] * [28, 23, 12]
    # The polar dimple carries a yellow-green collar and a small shaded hollow.
    poles = prop("pole", [0, 0, 1])[fruit]
    pole_cos = (nn * poles).sum(1)
    cavity = eased((pole_cos - 0.970) / 0.03)
    ring = eased((pole_cos - 0.915) / 0.043) * (1 - 0.5 * cavity)
    c += ring[:, None] * [-3, 2, -8] - cavity[:, None] * [36, 24, 12]
    skinmark = eased((crumb[fruit] + 0.40 * knit[fruit] - 0.70) * 2.6) * (
        0.24 + 0.76 * glare
    )
    c += skinmark[:, None] * [11, 14, 7]
    field[fruit] = c
    # Contact is the bottom silhouette of the actual projected fruit, clipped
    # to visible cobbles. Short occlusion meets the longer projected shadow.
    for ident, o in enumerate(obj):
        if o["kind"] != "fruit" or o.get("packed"):
            continue
        yy0, xx0 = np.where(tag == ident)
        if not len(xx0):
            continue
        radius = (xx0.max() - xx0.min()) * 0.5
        bottom = yy0.max()
        xx = float(np.median(xx0[yy0 > bottom - max(2, radius * 0.08)]))
        yy = float(bottom)
        x0 = max(0, int(xx - 1.45 * radius))
        x1 = min(w, int(xx + 1.68 * radius))
        y0 = max(0, int(yy - 0.65 * radius))
        y1 = min(h, int(yy + 0.6 * radius))
        iy, ix = np.mgrid[y0:y1, x0:x1]
        dx = (ix - xx) / radius
        dy = (iy - yy) / radius
        dense = np.exp(
            -(((dx - 0.045) / 0.54) ** 2) - ((dy - 0.025 - 0.095 * dx) / 0.13) ** 2
        )
        soft = np.exp(
            -(((dx - 0.21) / 0.86) ** 2) - ((dy - 0.006 - 0.10 * dx) / 0.29) ** 2
        )
        contact = bound(0.80 * dense + 0.38 * soft) * stone[y0:y1, x0:x1]
        cc = field[y0:y1, x0:x1]
        cc[:] = (
            cc * (1 - contact[:, :, None] * 0.86)
            + np.array([52, 46, 58]) * contact[:, :, None] * 0.86
        )
        lip = (
            eased((dy + 0.49) / 0.53)
            * np.exp(-((dx / 0.87) ** 4))
            * (tag[y0:y1, x0:x1] == ident)
        )
        cc -= lip[:, :, None] * [14, 8, 4]
    # Wood has a growth direction and a sporadic knot rather than a regular hatch.
    wood = mat == 2
    axis = prop("axis")[wood].astype(int)
    xx, yy, zz = x[wood], y[wood], height[wood]
    sn = seed[wood]
    u = np.choose(axis, [xx, yy, zz, 0.89 * xx + 0.45 * yy])
    v = np.choose(
        axis,
        [
            np.where(abs(nz[wood]) > 0.76, yy, zz),
            np.where(abs(nz[wood]) > 0.76, xx, zz),
            xx,
            -0.45 * xx + 0.89 * yy,
        ],
    )
    wavy = 0.027 * np.sin(u * 4 + sn) + 0.041 * np.sin(
        u * 2.1 + sn * 2 + np.sin(u * 3) * 0.4
    )
    knot = np.exp(
        -(((np.mod(u + 0.31 * sn, 1.72) - 0.82) / 0.23) ** 2)
        - ((np.mod(v + 0.24 * sn, 0.54) - 0.26) / 0.093) ** 2
    )
    grain = v + wavy + 0.047 * knot + 0.005 * knit[wood]
    soft = np.sin(grain * 103 + sn + 0.65 * np.sin(u * 2.1 + sn)) + 0.56 * np.sin(
        grain * 166 + 0.42 * sn
    )
    line = eased((np.sin(grain * 269 + sn + 0.7 * np.sin(u * 6.7)) - 0.58) * 2.2) * (
        0.55 + 0.45 * np.sin(u * 4 + sn) ** 2
    )
    scratched = eased(
        (np.cos(grain * 188 + sn + 0.9 * np.sin(u * 8.6)) - 0.84) * 5
    ) * eased((mid[wood] + 0.32) * 1.7)
    field[wood] += (
        7.7 * soft
        - 21 * line
        + 22 * scratched
        - 25 * knot
        + 7 * mid[wood]
        + 4 * knit[wood]
    )[:, None] * [1.08, 0.94, 0.77]
    field[wood] += np.array([1, -5, -8])
    field[wood] -= (dusk[wood] * 10)[:, None]
    # Paper holds parallel translucent planes with broken transverse creases;
    # local strokes can cross the cool ground shadow where the sheet lifts clear.
    paper = mat == 3
    if paper.any():
        nn = n[paper]
        pz = height[paper]
        px = x[paper]
        py = y[paper]
        pu, pv = f["uv"][paper].T
        fold = bound((nn @ np.asarray(unit([-0.46, -0.64, 0.76]), "f")) * 0.55 + 0.47)
        t = pu + 0.11 * (pv - 0.52)
        # A wide backlit face is briefly pinched into a cooler return plane.
        root = 1 - eased((t - 0.28) / 0.24)
        ridge = np.abs(pv - (0.12 + 0.92 * pu + 0.11 * np.sin(pu * 6)))
        facet = eased((pv - (0.09 + 0.94 * pu + 0.11 * np.sin(pu * 6))) * 14)
        turned = eased((pu - 0.74) / 0.20) * eased(
            (pv - 0.40 + 0.22 * np.sin(pu * 8.7)) / 0.25
        )
        dark = bound(
            0.65 * root
            + 0.19 * (1 - fold)
            + 0.14 * facet * (root + 0.23)
            + 0.38 * turned
        )
        rr = (
            np.array([245, 234, 202])
            + (np.array([137, 146, 163]) - np.array([245, 234, 202])) * dark[:, None]
        )
        rr += (3.5 * knit[paper] + 1.15 * crumb[paper] + 2.6 * mid[paper])[:, None]
        rr += (np.exp(-((ridge / 0.017) ** 2)) * (9 + 9 * root))[:, None]
        for a, b, wide, value in [
            ((0.06, 0.37), (0.52, 0.66), 0.014, -12),
            ((0.22, 0.01), (0.44, 0.40), 0.014, -10),
            ((0.44, 0.40), (0.76, 0.74), 0.014, 9),
            ((0.57, 1.0), (0.74, 0.56), 0.009, -10),
            ((0.76, 0.74), (0.93, 0.96), 0.007, 8),
            ((0.08, 0.68), (0.28, 1.0), 0.009, 7),
        ]:
            d, tline = distance_to_line(pu, pv, a, b)
            rr += (
                np.exp(-((d / wide) ** 2))
                * np.maximum(0, np.sin(pi * tline)) ** 0.65
                * value
            )[:, None]
        field[paper] = rr
    flesh = is_kind("flesh")
    # Citrus vesicles form long, irregular compartments aimed toward the pith.
    if flesh.any():
        centers = prop("center", [0, 0, 0])[flesh]
        r = prop("radius", 0.4)[flesh]
        q = (geo[flesh] - centers) / r[:, None]
        e = prop("e", [1, 0, 0])[flesh]
        fvec = prop("f", [0, 1, 0])[flesh]
        du = (q * e).sum(1)
        dv = (q * fvec).sum(1)
        radius = np.hypot(du, dv)
        ang = np.arctan2(dv, du)
        se = seed[flesh]
        lat = ang * (10.0 + 11.5 * radius) + se * 0.85
        lng = radius * 13 + 0.41 * np.sin(np.floor(lat) * 10 + se)
        cells = (
            np.maximum(0, np.sin(pi * np.mod(lat, 1)))
            * np.maximum(0, np.sin(pi * np.mod(lng, 1)))
        ) ** 0.67
        glint = eased(
            (
                np.sin(2 * pi * lat + 0.54) * 0.44
                + np.sin(2 * pi * lng - 0.48) * 0.38
                + 0.42 * knit[flesh]
                + 0.22 * crumb[flesh]
                - 0.56
            )
            * 2.7
        )
        fleshcolor = (
            np.array([124, 19, 53])
            + cells[:, None] * [52, 12, 2]
            + glint[:, None] * [58, 47, 31]
        )
        fleshcolor += (
            np.sin(se * 42.16)[:, None] * [12, 5, 6]
            + mid[flesh, None] * [15, 4, 0]
            + (radius - 0.5)[:, None] * [24, 8, -4]
        )
        field[flesh] = fleshcolor
    # Direction fields follow the native planes. A few abrupt changes of stick
    # direction remain visible inside the stone, as in pressure-layered pastel.
    angle = (
        0.12 + 0.22 * np.sin(seed * 6) + 0.22 * mid + 0.10 * knit + 0.33 * (1 - cap)
    ).astype("f")
    face_x = n[fruit] @ f["cam"].r.astype("f")
    face_y = -(n[fruit] @ f["cam"].u.astype("f"))
    angle[fruit] = np.arctan2(face_y + 0.18, face_x + 0.18) + pi / 2 + 0.18 * mid[fruit]
    angle[wood] = np.choose(axis, [0.17, -0.99, -1.51, -0.16]) + 0.076 * soft
    angle[paper] = -0.58 + 0.81 * nz[paper] + 0.47 * ny[paper] + 0.13 * mid[paper]
    angle[flesh] = -ang * 0.76 + 0.17 * mid[flesh]
    # Bin some large rubbed planes, while retaining the local colors on wood
    # and wet segments underneath new deposits.
    guide = np.uint8(np.clip(field, 0, 255))
    out = np.empty_like(guide)
    tooth = (
        rng.standard_normal((h, w), dtype="f") * 0.64
        + 0.28 * noise(rng, w, h, 2.9 * sc)
        + 0.18 * crumb
    ).clip(-1.65, 1.65)
    ptr = lambda a: ctypes.c_void_p(a.ctypes.data)
    lib = native("pigment")
    lib.pastel(
        w,
        h,
        ctypes.c_float(sc * p["mark_scale"]),
        ctypes.c_uint32(p["seed"] + 32),
        ptr(guide),
        ptr(mat),
        ptr(angle),
        ptr(tooth),
        ptr(tag),
        ptr(out),
    )
    # A few gaps in the upper pigment expose the color laid in earlier. Keep
    # this scratch-back confined to the original wooded plane and its grain.
    reveal = scratched * eased((crumb[wood] + 0.57) * 1.18) * 0.60
    out[wood] = np.uint8(
        bound(
            (
                out[wood] * (1 - reveal[:, None])
                + (guide[wood].astype("f") + [12, 10, 7]) * reveal[:, None]
            )
            / 255
        )
        * 255
    )
    # Paper tooth catches the wax in the pressure troughs. The tooth is less
    # exposed in the juicy fruit than on the dry masonry.
    tooth_amt = np.where(stone, 0.91, 0.54)
    relief = tooth * (4.45 * tooth_amt) + 0.82 * noise(rng, w, h, 2.2 * sc)
    paper_hole = (
        eased((-tooth - 1.03) * 2.75) * (0.21 + 0.20 * eased(mid + 0.2)) * tooth_amt
    )
    final = out.astype("f") + relief[:, :, None]
    for i, c in enumerate([183, 157, 128]):
        final[:, :, i] += paper_hole * (c - final[:, :, i])
    # The edge of a wax shape skips over a few high teeth and catches again.
    # Slow and quick lateral slips break precise projected contours together.
    gy, gx = np.indices((h, w), dtype=np.float32)
    drift_x = (
        1.45 * noise(rng, w, h, 9.1 * sc)
        + 0.82 * noise(rng, w, h, 3.3 * sc)
        + 1.4 * mid
    )
    drift_y = (
        1.55 * noise(rng, w, h, 12 * sc)
        + 0.86 * noise(rng, w, h, 3.9 * sc)
        + 1.1 * knit
    )
    ix = np.clip(np.round(gx + sc * drift_x).astype(int), 0, w - 1)
    iy = np.clip(np.round(gy + sc * drift_y).astype(int), 0, h - 1)
    return Image.fromarray(final[iy, ix].clip(0, 255).astype("uint8"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Render The Windfall in oil pastel.")
    ap.add_argument("--params", type=Path, default=BASE / "parameters.json")
    ap.add_argument("--out", type=Path, default=Path("final.png"))
    args = ap.parse_args()
    params = json.loads(args.params.read_text())
    im = picture(params)
    meta = PngImagePlugin.PngInfo()
    meta.add_text("Title", "The Windfall")
    im.save(args.out, pnginfo=meta, compress_level=7)
