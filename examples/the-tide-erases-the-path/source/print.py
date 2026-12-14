"""An original virtual monotype. All lengths in the beach scene are metres."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, PngImagePlugin
from scipy.interpolate import PchipInterpolator
from surface import painting
from coast import Camera, shapes, steps, into_world

HERE = Path(__file__).resolve().parent


def clip(a):
    return np.clip(a, 0, 1)


def mix(base, color, amount):
    alpha = clip(amount)[..., None]
    return base * (1 - alpha) + np.asarray(color, dtype=np.float32) * alpha


def smooth(a):
    t = clip(a)
    return t * t * (3 - 2 * t)


class Plate:
    def __init__(self, p, width):
        self.p = p
        self.w = width
        self.h = round(width * p["height"] / p["width"])
        self.colors = p["palette"]
        self.cam = Camera(p["camera"], p["slope"])
        self.mx, self.my = p["margin_x"], p["margin_y"]
        self.u, self.v = np.meshgrid(
            (np.arange(self.w, dtype="float32") + 0.5) / self.w,
            (np.arange(self.h, dtype="float32") + 0.5) / self.h,
        )
        pu = (self.u - self.mx) / (1 - 2 * self.mx)
        pv = (self.v - self.my) / (1 - 2 * self.my)
        self.x, self.y = self.cam.plane(pu, pv)
        self.shore = PchipInterpolator(p["swash_x_m"], p["swash_y_m"])
        self.d = self.y - self.front(self.x)
        self.walk = steps(
            p["walking_line"], p["stride_m"], p["foot_length_m"], p["step_offset_m"]
        )
        self.paper = np.asarray(self.colors["paper"], dtype="float32")

    def front(self, x):
        return (
            self.shore(x)
            + 0.066 * np.sin(5 * x - 0.8)
            + 0.030 * np.sin(9 * x + 0.34)
            - self.p["tide_advance_m"]
        ).astype("float32")

    def project(self, x, y):
        return (
            self.cam.project(x, y) * [1 - 2 * self.mx, 1 - 2 * self.my]
            + [self.mx, self.my]
        ) * [self.w, self.h]

    def construction(self):
        """Registration proof of the big masses, before cutting marks into the film."""
        p = self.colors
        d = self.d
        ground = np.zeros((self.h, self.w, 3), dtype="float32") + np.array(
            p["sand"], dtype="float32"
        )
        basic = Image.new("L", (self.w, self.h))
        dr = ImageDraw.Draw(basic)
        for st in self.walk:
            for contour in shapes(st[-1]):
                pts = self.project(*into_world(contour, st))
                dr.polygon(list(map(tuple, pts)), fill=190)
        m = np.asarray(basic) / 255
        m *= 1 - np.clip(
            (0.54 + 0.53 * np.sin(self.x * 16 + d * 22 + 2 * np.sin(self.x * 6)))
            * np.maximum(d, 0)
            * 1.4,
            0,
            1,
        )
        ink = mix(ground, p["foot_ink"], m)
        water = mix(np.array(p["near_water"]), p["far_water"], clip(d * 0.25))
        amount = smooth((d + 0.05) / 0.13) * (
            0.28 + 0.72 * (1 - np.exp(-np.maximum(d, 0) * 0.85))
        )
        ink = mix(ink, water, amount)
        ink = mix(ink, p["wiped_ink"], np.exp(-(((d - 0.025) / 0.07) ** 2)) * 0.56)
        area = (
            (self.u > self.mx)
            & (self.u < 1 - self.mx)
            & (self.v > self.my)
            & (self.v < 1 - self.my)
        )
        return mix(self.paper, ink, area.astype("float32"))


def save(art, path, title):
    info = PngImagePlugin.PngInfo()
    info.add_text("Title", title)
    info.add_text("Medium", "Code-drawn monotype")
    Image.fromarray(np.uint8(np.clip(art, 0, 255) + 0.0)).save(
        path, pnginfo=info, compress_level=6
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--parameters", type=Path, default=HERE / "parameters.json")
    ap.add_argument("--output", type=Path, default=Path("final.png"))
    ap.add_argument("--proof", action="store_true")
    args = ap.parse_args()
    params = json.loads(args.parameters.read_text())
    plate = Plate(params, 800 if args.proof else params["width"])
    art = plate.construction() if args.proof else painting(plate)
    save(art, args.output, params["title"])
