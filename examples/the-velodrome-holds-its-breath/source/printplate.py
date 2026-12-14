"""A one-ink impression. The screen uses a ranked cosine spot throughout the image."""

import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from font_assets import font_path
from geometry import Camera, Mesh, render_mesh
from arena import arena
from cycles import Bicycle

PAPER = 249
INK = 13
FONT = font_path("FreeSerifItalic.ttf")


def screened(gray, pitch, angle):
    phase = np.linspace(0, 2 * np.pi, 700, endpoint=False)
    cs = np.cos(phase)
    rank = np.quantile((cs[:, None] + cs).ravel(), np.linspace(0, 1, 2049))
    y, x = np.ogrid[: gray.shape[0], : gray.shape[1]]
    a = math.radians(angle)
    k = 2 * math.pi / pitch
    threshold = np.cos(k * (x * math.cos(a) + y * math.sin(a))) + np.cos(
        k * (y * math.cos(a) - x * math.sin(a))
    )
    cut = rank[np.rint(np.clip(gray / 255, 0, 1) * 2048).astype(int)]
    return Image.fromarray(np.where(threshold >= cut, INK, PAPER).astype("uint8"))


def mount(p, scene, w, screen=True):
    h = round(w * 9 / 16)
    sx = w / 2560
    left, top = round(p["margin"] * sx), round(p["margin"] * sx)
    bottom = round(p["caption"] * sx)
    plate = Image.new("L", (w, h), PAPER)
    # The paper's lower margin is the title slip. Its small ruled oval is an original press mark.
    plate.paste(scene, (left, top))
    draw = ImageDraw.Draw(plate)
    font = ImageFont.truetype(str(FONT), max(5, round(48 * sx)))
    draw.text((left, h - bottom * 0.49), p["title"], font=font, fill=INK, anchor="lm", stroke_width=0)
    # The imprint is a tiny overhead bend: a finish stripe and three rider pips.
    cx = w - left - 50 * sx
    cy = h - bottom * 0.48
    for xl, yl in [(98, 35), (83, 22)]:
        box = (cx - xl * sx / 2, cy - yl * sx / 2, cx + xl * sx / 2, cy + yl * sx / 2)
        draw.rounded_rectangle(box, radius=yl * sx / 2, outline=INK, width=max(1, round(2.1 * sx)))
    for dx in [7, 23, 31]:
        xx = cx + dx * sx
        draw.ellipse((xx - 2.3 * sx, cy - 16.4 * sx, xx + 2.3 * sx, cy - 11.8 * sx), fill=INK)
    draw.line(
        (cx - 11 * sx, cy + 10.5 * sx, cx - 11 * sx, cy + 17 * sx),
        fill=INK,
        width=max(1, round(2 * sx)),
    )
    return plate


def painting(p, cam_params, w, formal=False, mesh=None, sampled=True):
    h = round(w * 9 / 16)
    s = w / 2560
    iw = w - 2 * round(p["margin"] * s)
    ih = h - round(p["margin"] * s) - round(p["caption"] * s)
    cam = Camera(cam_params, iw, ih)
    if mesh is None:
        mesh = make_scene(p, formal)
    val, ids = render_mesh(mesh, cam, formal)
    if sampled:
        # Resolve the final screen before downsampling any review-sized whole image.
        hires = 2560 / w
        if w < 2560:
            val = np.array(
                Image.fromarray(val).resize(
                    (round(iw * hires), round(ih * hires)), Image.Resampling.BILINEAR
                )
            )
        scene = screened(val, p["pitch"], p["screen_angle"])
        if w < 2560:
            scene = scene.resize((iw, ih), Image.Resampling.LANCZOS)
    else:
        scene = Image.fromarray(val.astype("uint8"))
    stats = {}
    for index in range(3):
        yy, xx = np.where(ids == 10 + index)
        if len(yy):
            stats["rider" + str(index + 1)] = [
                round(xx.mean() / iw, 3),
                round(yy.mean() / ih, 3),
                round((xx.max() - xx.min() + 1) / iw, 3),
                round((yy.max() - yy.min() + 1) / ih, 3),
            ]
        else:
            stats["rider" + str(index + 1)] = None
    stats["visible_wood_fraction"] = round(float(np.mean(ids == 1)), 3)
    return mount(p, scene, w), stats


def make_scene(p, formal):
    mesh = Mesh()
    arena(mesh, formal)
    for i, (a, r, v, phase) in enumerate(p["riders"]):
        Bicycle(mesh, math.radians(a), r, v, phase, i, formal).draw()
    return mesh
