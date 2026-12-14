"""海寄来的蓝 / Blue from the Sea. Original procedural colored-pencil illustration."""

from pathlib import Path
import argparse, json, math
import numpy as np
import cv2
from pencil import Pencil, rgb, blend, smooth, oval
from scene import layout, cam, wrack_curves
from math import sin, cos, pi

HERE = Path(__file__).resolve().parent


class Pool:
    def __init__(self, params):
        self.params = params
        self.seed = params["seed"]
        self.view = params["camera"]
        self.p = Pencil(params["width"], self.seed, params["pencil_pressure"])
        self.rocks, self.glass, self.weeds, self.polyps, self.shells = layout()
        self.rock_forms = [self.rock_form(i, pts, z) for i, (pts, z) in enumerate(self.rocks)]
        self.g = smooth(self.glass, steps=13, tension=0.53)
        self.weg = wrack_curves(self.weeds)
        self.sun = np.array(params["sun_shadow_per_height"])

    def P(self, pts, z=0):
        return cam(pts, z, self.view)

    def rock_form(self, idx, pts, z):
        p = smooth(pts, steps=8, tension=0.18)
        k = np.arange(len(p))
        center = np.mean(p, axis=0)
        dx = np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0)
        n = np.column_stack([-dx[:, 1], dx[:, 0]]) / (
            np.linalg.norm(dx, axis=1)[:, None] + 0.01
        )
        p = p + n * (0.76 * np.sin(k * 0.97) + 0.85 * np.sin(k * 0.45))[:, None]
        top = p + 0.053 * (center - p)
        h = z + np.sin(k * 0.025 + idx) * 3.6 + np.sin(k * 0.051) * 2.9
        return self.P(p, 1), self.P(top, h), p, top, h

    def rough(self):
        p = self.p
        p.im[:] = rgb(self.params["shallow_water"])
        for base, top, wp, wt, h in self.rock_forms:
            p.fill(self.P(wt + h[:, None] * self.sun, 0), "#6a8984")
        for sx, sy, r, a in self.shells:
            p.fill(self.P(oval(sx, sy, r, r * 0.47, a), 3), "#d1c2a7")
        p.fill(self.P(self.g, 9), "#26417d")
        g = self.g
        p.fill(self.P(g.mean(0) + (g - g.mean(0)) * 0.97, 18), self.params["cobalt"])
        for base, top, *_ in self.rock_forms:
            p.fill(base, "#536168")
            p.fill(top, "#a6a497")
        for pts, n, w, ph, d in self.weg:
            p.fill(
                self.P(np.vstack([pts + n * w[:, None], (pts - n * w[:, None])[::-1]]), 18),
                "#926640",
            )
        for x, y, r, f in self.polyps:
            for i in range(32):
                a = i * 2.39996
                v = np.array([cos(a), sin(a) * 0.86])
                n = np.array([-v[1], v[0]])
                pts = np.array([x, y]) + np.stack(
                    [v * r * 0.15, v * r * 0.6 + n * r * 0.17, v * r * 0.9]
                )
                p.line(self.P(smooth(pts, False), 26), "#c89483", r * 0.10)
            p.fill(self.P(oval(x, y, r * 0.3, r * 0.25), 28), "#ac8c79")

    def draw(self):
        from minerals import water_floor, stone, sea_glass, surface
        from shorelife import shells, wrack, anemones

        water_floor(self)
        shells(self)
        sea_glass(self)
        for idx, form in enumerate(self.rock_forms):
            stone(self, idx, form)
        wrack(self)
        anemones(self)
        surface(self)
        self.p.tooth(self.seed + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params", type=Path, default=HERE / "parameters.json")
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument("--width", type=int, help="Override the width of the 16:9 drawing.")
    parser.add_argument(
        "--construction", action="store_true", help="Render simplified geometry and contacts."
    )
    args = parser.parse_args()
    params = json.loads(args.params.read_text())
    if args.width:
        params["width"] = args.width
    if not 400 <= params["width"] <= 4000:
        parser.error("width must be between 400 and 4000")
    pool = Pool(params)
    if args.construction:
        pool.rough()
    else:
        pool.draw()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pool.p.save(args.output)


if __name__ == "__main__":
    main()
