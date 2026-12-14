"""The Clouds Leave a Passage. Native ink deposits, painted back to front."""

import argparse, json, random
from pathlib import Path
import numpy as np
from PIL import Image, PngImagePlugin
from geometry import world, project, pose
from ink import Brush, noise, profile, smooth, project_ridge
from stone import rock_paint
from trees import forest
from river import river_stones

BASE = Path(__file__).resolve().parent
P = json.loads((BASE / "parameters.json").read_text())
G = json.loads((BASE / "geography.json").read_text())
CAM = G["camera"]


def deck_and_walker(tone, scale):
    # Upper surface and its two soles share the exact slope of the deck.
    w, h = tone.shape[1], tone.shape[0]
    b = Brush((w, h), scale)
    ends = project(G["bridge_world"], CAM)
    a, z = ends
    u = z - a
    length = np.linalg.norm(u)
    u /= length
    normal = np.array([-u[1], u[0]])
    b.polygon([a + normal * 0.1, z, z + normal * 1.8, a + normal * 2.2], 205)
    b.stroke([a - 1.4 * u, a + u * 17, z - u * 9, z + 2 * u], [0.7, 1.1, 0.7, 0.4], 124)
    c = a + 0.47 * length * u
    s = 16.5 * CAM[2]

    def pts(arr):
        v = np.asarray(arr)
        return c + v[:, 0, None] * s * u + v[:, 1, None] * s * normal

    def stroke(p, width, ink):
        b.stroke(pts(p), np.asarray(width) * s, ink)

    def poly(p, k):
        b.polygon(pts(p), k)

    joints = pose()
    for key, k in [("far leg", 177), ("near leg", 229)]:
        p = joints[key]
        stroke(p, [0.108, 0.088, 0.045], k)
        x, y = p[-1]
        poly(
            [
                (x - 0.021, y - 0.018),
                (x + 0.046, y - 0.016),
                (x + 0.09, -0.007),
                (x + 0.083, 0.001),
                (x - 0.026, 0.002),
            ],
            k,
        )
    poly(
        [
            (-0.052, -0.76),
            (0.06, -0.757),
            (0.139, -0.681),
            (0.091, -0.581),
            (0.116, -0.439),
            (0.147, -0.39),
            (0.067, -0.355),
            (-0.07, -0.379),
            (-0.167, -0.393),
            (-0.108, -0.505),
        ],
        169,
    )
    poly(
        [
            (0.082, -0.651),
            (0.105, -0.612),
            (0.085, -0.538),
            (0.132, -0.392),
            (0.057, -0.38),
            (0.014, -0.504),
        ],
        208,
    )
    # Bundled brushwood, the tied waist and ends silhouetted on damp paper.
    for i in range(11):
        rng = random.Random(71 + i)
        x = rng.uniform(-0.20, -0.075)
        top = rng.uniform(-0.96, -0.74)
        stroke(
            [(x + 0.04, -0.435), (x - 0.024, -0.59), (x - 0.164, top)],
            [0.042, 0.051, 0.019],
            rng.randint(168, 223),
        )
        if i % 3 == 1:
            stroke([(x - 0.085, -0.73), (x - 0.235, top + 0.027)], [0.026, 0.009], 184)
    stroke(
        [(-0.286, -0.639), (-0.19, -0.674), (-0.107, -0.688)],
        [0.031, 0.044, 0.022],
        105,
    )
    stroke(joints["far arm"], [0.092, 0.074, 0.049], 179)
    stroke(joints["near arm"], [0.119, 0.098, 0.044], 214)
    poly(
        [
            (0.034, -0.901),
            (0.143, -0.864),
            (0.154, -0.817),
            (0.131, -0.811),
            (0.13, -0.775),
            (0.072, -0.749),
            (0.028, -0.778),
        ],
        202,
    )
    poly(
        [
            (-0.132, -0.851),
            (-0.07, -0.897),
            (0.04, -1.00),
            (0.091, -0.962),
            (0.227, -0.853),
            (0.149, -0.86),
            (0.044, -0.838),
        ],
        217,
    )
    stroke(
        [(-0.121, -0.858), (0.032, -0.867), (0.203, -0.86)], [0.012, 0.021, 0.009], 117
    )
    stroke([(0.224, -0.47), (0.26, -0.27), (0.309, -0.001)], [0.028, 0.029, 0.02], 166)
    d = b.field()
    return np.where(d > 0, d, tone)


def route(tone, s):
    b = Brush((tone.shape[1], tone.shape[0]), s)
    for j, section in enumerate(G["trail_sections"]):
        p = project([world(x, y, section["depth"]) for x, y in section["path"]], CAM)
        for i, (a, z) in enumerate(zip(p, p[1:])):
            if i in ((5, 9) if j == 0 else (4, 8, 9, 10) if j == 1 else (4, 10)):
                continue
            diff = z - a
            off = np.array([0, 1.0])
            width = 2.4 if j == 0 else 1.7 if j == 1 else 2.1
            b.stroke(
                [a - off * 0.1, a + 0.37 * diff + off * 0.2, z],
                [width * 0.42, width, width * 0.14],
                197,
            )
            if i % 4 in (0, 1):
                b.stroke(
                    [a + off * 1.2, a + diff * 0.5 + off * 1.3, z + off * 0.6],
                    [0.18, 0.52, 0.12],
                    77,
                )
    d = b.field()
    return np.where(d > 0, tone * (1 - d) + 0.10 * d, tone)


def render(construction=False):
    w, h = (1008, 567) if construction else (2560, 1440)
    size = (w, h)
    s = w / 1200.0
    seed = P["seed"]
    xx = np.arange(w, dtype="float32")[None, :] / s
    yy = np.arange(h, dtype="float32")[:, None] / s
    grain = np.random.default_rng(seed).standard_normal((h, w), dtype=np.float32)
    tone = np.zeros((h, w), "float32") if construction else river_stones(size, s)
    if not construction:
        # Damp air folds behind the rock, evaporating into the paper.
        damp = noise(size, 74 * s, seed + 9)
        tone += (
            0.026
            * np.exp(-(((yy - 186 + 0.055 * xx + damp * 15) / 49) ** 2))
            * smooth(0.65 + 0.4 * damp)
        )
    for r in G["ridges"]:
        a, b = project_ridge(r, CAM, world, project)
        tx, ty = profile(a, s, r["seed"], 1.35)
        bx, by = profile(b, s, r["seed"] + 4, 0.81)
        crest = np.interp(xx[0], tx, ty).astype("float32")
        base = np.interp(xx[0], bx, by).astype("float32")
        if not construction:
            deposit, cover = rock_paint(
                r,
                size,
                s,
                xx,
                yy,
                tx,
                ty,
                bx,
                by,
                grain,
                P["granulation"],
                P["cloud_depth"],
            )
            tone = tone * (1 - cover) + deposit
            tone = forest(r, size, s, tx, ty, tone, grain)
            continue
        t = (yy - crest) / np.maximum(base - crest, 4)
        margin = np.minimum(xx - tx[0], tx[-1] - xx)
        bottom = base - yy
        cloud = noise(size, 38 * s, r["seed"] + 30)
        edge = smooth((yy - crest) * s * 0.85 + 0.6) * smooth(
            margin * (0.02 if r["depth"] > 170 else 0.18)
        )
        if r["depth"] > 170:
            veil = smooth((1 - t + cloud * 0.065) * 1.55)
        else:
            veil = smooth((bottom + cloud * 5) / (32 if r["depth"] > 0 else 15))
        alpha = edge * veil
        field = 0.76 + 0.14 * noise(size, 60 * s, r["seed"]) - 0.08 * t
        tone = tone * (1 - alpha) + r["ink"] * field * alpha
    tone = route(tone, s)
    tone = deck_and_walker(tone, s)
    paper = np.array(P["paper_rgb"])
    black = np.array(P["carbon_rgb"])
    tone = np.clip(tone * P["ink_concentration"], 0, 1)
    rgb = paper[None, None, :] + tone[:, :, None] * (black - paper)[None, None, :]
    if not construction:
        # Pulp grain and long fibres stay quieter than the granulation of the ink.
        fibre = noise(size, 2.35 * s, seed + 11)
        slow = noise(size, 127 * s, seed + 29)
        rgb += (1.15 * grain + 0.61 * fibre + 0.62 * slow)[:, :, None]
        # Barely perceptible cool tint in dilute ink, earth in deeper rock.
        rgb += (
            np.sin(tone * np.pi)[:, :, None] * np.array([-3.5, 0.1, 2.4])[None, None, :]
        )
    return Image.fromarray(np.uint8(np.clip(rgb, 0, 255)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("output", nargs="?", default="passage.png")
    ap.add_argument("--construction", action="store_true")
    args = ap.parse_args()
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("Title", P["title"])
    render(args.construction).save(args.output, pnginfo=metadata)
