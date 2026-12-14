"""Draw the complete impression from its editable scene and native paths."""

from pathlib import Path
import argparse, json, math, random
import numpy as np
from PIL import Image, ImageDraw, PngImagePlugin
from geometry import Camera, W, H, CHAINS, world, wall_spans, wall_x, wall_height
from plate import Plate, field_noise, blend
from horses import Horse
from moor import terrain, fell_marks, growth, sedge_heads
from stone import masonry
from lettering import draw_title

BASE = Path(__file__).resolve().parent


def transfer(im, p):
    """The tooth breaks dry midtones. Substantial tusche retains a closed mass."""
    w, h = im.size
    size = (w, h)
    seed = p["seed"] + 384
    r = np.random.default_rng(seed)
    grain = r.normal(0, 1, (h, w)).astype("float32")
    fine = field_noise(size, (w // 2, h // 2), seed + 1)
    middle = field_noise(size, (w // 6, h // 6), seed + 2)
    flour = field_noise(size, (w // 15, h // 13), seed + 3)
    coarse = field_noise(size, (53, 49), seed + 4)
    # Minute uneven edges follow the same stone on every inked shape.
    yy, xx = np.indices((h, w), dtype="int32")
    dy = np.rint(0.44 * fine + 0.48 * grain + 0.70 * middle).astype("int32")
    dx = np.rint(0.42 * grain - 0.68 * middle + 0.46 * flour).astype("int32")
    rgb = np.asarray(im)[np.clip(yy + dy, 0, h - 1), np.clip(xx + dx, 0, w - 1)].astype("float32")
    light = (rgb[:, :, 0] * 0.26 + rgb[:, :, 1] * 0.54 + rgb[:, :, 2] * 0.20) / 248
    # In a light pass the grains meet; repeated contact under the crayon
    # covers the pits and deepens the drawn planes.
    tooth = grain * 0.72 + fine * 0.65 + middle * 0.42 + flour * 0.22
    pressure = 0.16 + light * 1.37
    skip = np.clip((tooth - (1.75 - pressure)) * 1.43, 0, 1)
    soft = np.clip(0.025 + (light - 0.16) * 0.70, 0, 0.55)
    amount = skip * soft * p["crayon_tooth"]
    stain = (grain * 2.9 + fine * 2.6 + middle * 3.4 + flour * 2.5 + coarse * 3.5) * (
        0.40 + light * 0.70
    )
    for k in range(3):
        chan = rgb[:, :, k]
        chan += amount * (p["paper"][k] - chan) + stain - (chan - 27) * (0.034 + 0.10 * skip.mean())
    return Image.fromarray(np.uint8(np.clip(rgb, 0, 255)))


def paper_print(art, p, out):
    w, h = p["width"], p["height"]
    rng = np.random.default_rng(p["seed"] + 581)
    stock = np.array(p["paper"], "float32")
    surface = (
        rng.normal(0, 1.32, (h, w)).astype("float32")
        + field_noise((w, h), (174, 91), 71) * 1.53
        + field_noise((w, h), (21, 14), 51) * 1.12
    )
    sheet = Image.fromarray(np.uint8(np.clip(stock + surface[:, :, None], 0, 255)))
    aw, ah = art.size
    x = (w - aw) // 2
    y = round(w * 0.0156)
    a, b = np.indices((ah, aw))
    fiber = field_noise(art.size, (aw // 8, ah // 8), 683)
    ruf = rng.normal(0, 0.92, (ah, aw)).astype("float32") + 0.9 * fiber
    dist = np.minimum(np.minimum(a, b), np.minimum(ah - 1 - a, aw - 1 - b))
    mask = Image.fromarray(np.uint8(np.clip((dist - 0.4 + ruf) * 140, 0, 255)))
    sheet.paste(art, (x, y), mask)
    draw_title(ImageDraw.Draw(sheet), p["title"], w * 0.5, (h + y + ah) / 2 + 11, w / 1175)
    meta = PngImagePlugin.PngInfo()
    meta.add_text("Title", p["title"])
    meta.add_text("Medium", "Original code-drawn colour lithograph")
    sheet.save(out, pnginfo=meta, compress_level=6)


def render(p, out):
    width = p["width"]
    pl = Plate(round(width * 0.95625), round(p["height"] * 0.904))
    cam = Camera(*p["camera"])
    seed = p["seed"]
    hills, land, track = terrain(pl, cam, p)
    fell_marks(pl, cam, p, hills, land)
    growth(pl, cam, p, land, track)
    sedge_heads(pl, cam, p)
    horses = [Horse(pl, cam, a, i, p["coat_inks"][i], seed) for i, a in enumerate(p["horses"])]
    for horse in horses:
        horse.shadow()
    masonry(pl, cam, False, seed + 172)
    for horse in horses[::-1]:
        horse.base()
        horse.finish()
    masonry(pl, cam, True, seed + 172)
    # Grass crossing the foot and wall is local to the ground plane.
    r = random.Random(seed + 54)
    for i, horse in enumerate(horses):
        for c, ch in enumerate(CHAINS[i]):
            hand = cam.project(world([ch[-1]], horse.anchor, 0.22 if c < 2 else -0.21))[0]
            if ch[-1][1] < 179:
                continue
            for j in range(22):
                x = hand[0] + r.gauss(0, 6)
                y = hand[1] + r.uniform(-0.2, 2.6)
                pl.brush(
                    [
                        (x, y),
                        (x + r.uniform(-1.4, 1.7), y - r.uniform(0.8, 2.1)),
                        (x + r.uniform(-3.6, 4.5), y - r.uniform(1.3, 4.7)),
                    ],
                    [1.1, 0.7, 0.2],
                    r.choice([(151, 141, 113), (177, 158, 118), (198, 178, 138), (131, 128, 107)]),
                )
    # A few loose flakes, with the great body of the squall still on the fell.
    for k in range(385):
        x = r.uniform(0, 1200)
        y = r.uniform(8, 494)
        if r.random() > (0.92 - 0.61 * x / 1200) * (0.48 if y > cam.horizon else 1):
            continue
        rad = r.uniform(0.27, 0.83) * (1.10 if y > 250 else 0.88)
        pl.brush(
            [(x, y), (x + rad * 0.42, y + rad * 0.55), (x + rad * 0.63, y + rad * 1.44)],
            [rad * 0.25, rad * 1.6, rad * 0.33],
            r.choice([(218, 217, 197), (229, 223, 201), (218, 218, 203)]),
        )
    paper_print(transfer(pl.im, p), p, out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default="final.png")
    parser.add_argument("--parameters", type=Path, default=BASE / "parameters.json")
    args = parser.parse_args()
    render(json.loads(args.parameters.read_text()), args.output)
