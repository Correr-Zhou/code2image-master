"""Native raster plate lettering, relief and hydrography."""

import argparse
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import map_coordinates
import terrain as T
from font_assets import font_path

PAPER = "#f5f1e5"
INK = "#202f29"
DIM = "#52675a"
OCHRE = "#995b35"
RIVER = "#266372"
RULE = "#a9ab98"


@lru_cache()
def face(name, size):
    names = {
        "ser": "LiberationSerif-Regular",
        "ital": "LiberationSerif-Italic",
        "sans": "LiberationSans-Regular",
        "bold": "LiberationSans-Bold",
    }
    return ImageFont.truetype(str(font_path(f"type/{names[name]}.ttf")), size)


class Page:
    def __init__(self, scale):
        self.s = scale
        self.im = Image.new("RGB", (round(1280 * scale), round(720 * scale)), PAPER)
        self.d = ImageDraw.Draw(self.im)

    def pt(self, p):
        return tuple(round(i * self.s) for i in p)

    def line(self, pts, color=RULE, width=0.7):
        self.d.line(
            [self.pt(p) for p in pts],
            fill=color,
            width=max(1, round(self.s * width)),
            joint="curve",
        )

    def rect(self, rect, fill, outline=None, w=1):
        self.d.rectangle(
            self.pt(rect), fill=fill, outline=outline, width=max(1, round(w * self.s))
        )

    def txt(
        self,
        x,
        y,
        txt,
        size=13,
        f="sans",
        c=INK,
        anchor="la",
        track=0,
        halo=0,
        halo_color=PAPER,
    ):
        font = face(f, max(1, round(size * self.s)))
        xy = self.pt((x, y))
        if track:
            span = sum(font.getlength(ch) for ch in txt) + track * self.s * (
                len(txt) - 1
            )
            xx = xy[0] - ({"l": 0, "m": 0.5, "r": 1}[anchor[0]]) * span
            for ch in txt:
                self.d.text(
                    (round(xx), xy[1]),
                    ch,
                    font=font,
                    fill=c,
                    anchor="l" + anchor[1],
                    stroke_width=round(halo * self.s),
                    stroke_fill=halo_color,
                )
                xx += font.getlength(ch) + track * self.s
        else:
            self.d.text(
                xy,
                txt,
                font=font,
                fill=c,
                anchor=anchor,
                stroke_width=round(halo * self.s),
                stroke_fill=halo_color,
            )


def dem_at(scene, x, y):
    xx = np.atleast_1d(x)
    yy = np.atleast_1d(y)
    return map_coordinates(
        scene["z"],
        [
            (yy - scene["ys"][0]) / (scene["ys"][1] - scene["ys"][0]),
            (xx - scene["xs"][0]) / (scene["xs"][1] - scene["xs"][0]),
        ],
        order=1,
        mode="nearest",
    )


def plate(scene, view, scale, layout="margin", formal=False, return_metrics=False):
    p = Page(scale)
    s = scale
    horizontal = layout == "horizon"
    box = (27, 123, 886, 656) if horizontal else (345, 53, 1251, 667)
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    relief, front = T.image_for_view(scene, round(w * s), round(h * s), view)
    p.im.paste(relief, p.pt((x0, y0)))

    def screen(x, y, z=None):
        if z is None:
            z = dem_at(scene, x, y)
        xx, yy = T.project_xy(x, y, z, view)
        return x0 + xx * w, y0 + yy * h

    def point(x, y):
        a, b = screen(x, y)
        return float(a[0]), float(b[0])

    # True river surface positions are mapped with visibility against the first DEM hit.
    visible = []
    for i, (a, b) in enumerate([(0.338, T.YF), (0.388, T.YF), (T.YF, 1.02)]):
        ys = np.linspace(a, b, 440)
        xs = T.sample_curve(i, ys)
        zs = dem_at(scene, xs, ys)
        px, py = screen(xs, ys, zs)
        inside = (px >= x0) & (px < x1) & (py >= y0) & (py < y1)
        good = inside.copy()
        if isinstance(front, np.ndarray):
            col = np.clip(np.rint((px - x0) * s).astype(int), 0, front.shape[1] - 1)
            row = np.clip(np.rint((py - y0) * s).astype(int), 0, front.shape[0] - 1)
            good &= zs + 88 >= front[row, col]
        visible.append(float(np.mean(good[inside])))
        indices = np.where(good)[0]
        for ids in np.split(indices, np.where(np.diff(indices) > 1)[0] + 1):
            if len(ids) < 2:
                continue
            line = list(zip(px[ids], py[ids]))
            p.line(line, "#d6e0c7", 3.15 if i < 2 else 3.9)
            p.line(line, RIVER, 1.6 if i < 2 else 2.25)
    # An unbroken neatline and modest ticks articulate the map boundary.
    p.d.rectangle(p.pt(box), outline="#5a6a59", width=max(1, round(s * 0.9)))
    for k in range(1, 10):
        xx = x0 + k * w / 10
        p.line([(xx, y0), (xx, y0 + 4)], "#546650")
        p.line([(xx, y1 - 4), (xx, y1)], "#546650")

    def label(x, y, txt, dx=0, dy=0, kind="place", anch="mm"):
        xx, yy = point(x, y)
        if kind == "ice":
            p.txt(
                xx + dx,
                yy + dy,
                txt,
                17,
                "ital",
                "#264c55",
                anch,
                halo=0.95,
                halo_color="#dce6db",
            )
        elif kind == "rock":
            p.txt(
                xx + dx,
                yy + dy,
                txt,
                11,
                "bold",
                INK,
                anch,
                track=1.8,
                halo=1,
                halo_color="#dedac2",
            )
        else:
            p.txt(
                xx + dx,
                yy + dy,
                txt,
                15,
                "ital",
                INK,
                anch,
                halo=1,
                halo_color="#dde0c4",
            )

    label(0.22, 0.165, "Serein Glacier", kind="ice")
    label(0.748, 0.199, "Vesper Glacier", kind="ice")
    label(0.468, 0.304, "KEEL ARÊTE", kind="rock")
    label(0.57, 0.872, "Needle Gate", dx=26, dy=5, anch="lm")
    cx, cy = point(0.555, T.YF)
    p.line([(cx + 3, cy), (cx + 29, cy - 1), (cx + 32, cy - 1)], INK, 1)
    p.txt(
        cx + 31,
        cy - 5,
        "Confluence",
        13,
        "ital",
        INK,
        "ls",
        halo=0.7,
        halo_color="#d8d9be",
    )
    if formal:
        # Register summit symbols at actual local DEM maxima in the named spurs.
        for name, (xa, xb, ya, yb), side in [
            ("Orison Horn", (0.08, 0.18, 0.27, 0.42), 1),
            ("Fallow Crag", (0.78, 0.91, 0.44, 0.59), 1),
            ("Lintel Tor", (0.20, 0.30, 0.70, 0.82), 1),
        ]:
            maskx = (scene["xs"] >= xa) & (scene["xs"] <= xb)
            masky = (scene["ys"] >= ya) & (scene["ys"] <= yb)
            zz = scene["z"][np.ix_(masky, maskx)]
            ri, ci = np.unravel_index(np.argmax(zz), zz.shape)
            X = scene["xs"][maskx][ci]
            Y = scene["ys"][masky][ri]
            H = zz[ri, ci]
            px, py = point(X, Y)
            dz = 3.5
            pts = [(px, py - dz), (px - dz, py + dz), (px + dz, py + dz), (px, py - dz)]
            p.line(pts, INK, 1.1)
            p.txt(
                px + 8, py - 1, name, 14, "ser", INK, "ls", halo=1, halo_color="#e4dfcd"
            )
            p.txt(
                px + 8,
                py + 12,
                f"{round(H):,} m",
                9.5,
                "sans",
                INK,
                "ls",
                halo=0.65,
                halo_color="#ddd7c5",
            )
        bx, by = x0 + 19, y1 - 18
        unit = w / T.SPAN_X
        p.rect((bx - 6, by - 18, bx + 2 * unit + 9, by + 6), "#e9e7d4")
        p.txt(bx, by - 5, "0", 9, "sans", INK, "ls")
        p.txt(bx + 2 * unit, by - 5, "2 km", 9, "sans", INK, "rs")
        p.rect((bx, by, bx + unit, by + 2), INK)
        p.rect((bx + unit, by, bx + 2 * unit, by + 2), None, INK, 0.8)
    # North indicator.
    nx, ny = x1 - 30, y0 + 42
    p.line([(nx, ny + 13), (nx, ny - 10)], INK, 1.5)
    p.d.polygon(
        [
            p.pt(q)
            for q in [(nx, ny - 14), (nx - 3, ny - 3), (nx, ny - 6), (nx + 3, ny - 3)]
        ],
        fill=INK,
    )
    p.txt(nx, ny - 16, "N", 10, "bold", INK, "ms", halo=0.5)
    p.line([(27, 32), (1252, 32)], INK, 1.2)
    p.txt(28, 24, "ATLAS OF IMAGINED LANDFORMS", 10, "bold", INK, "ls", track=2.15)
    p.txt(
        1252,
        24,
        "ALPINE HYDROGRAPHY     /     PLATE 07",
        10,
        "bold",
        INK,
        "rs",
        track=1.25,
    )
    if horizontal:
        p.txt(27, 98, "The Serein watershed", 50, "ser", INK, "ls")
        p.txt(
            1249,
            79,
            "Two glacial basins  /  one mountain outlet",
            19,
            "ital",
            DIM,
            "rs",
        )
        p.txt(1249, 99, "ILLUSTRATIVE TERRAIN", 9, "bold", OCHRE, "rs", track=1.6)
        p.txt(936, 171, "DRAINAGE NOTES", 10, "bold", OCHRE, "ls", track=1.5)
        p.txt(934, 213, "The meltwater", 32, "ser", INK, "ls")
        p.txt(934, 249, "course", 32, "ser", INK, "ls")
        p.line([(936, 273), (1248, 273)], RULE)
        for no, title, lines, ypos in [
            (
                "I",
                "Ice divide",
                ["Two glaciers occupy opposing", "troughs of the Keel Arête."],
                314,
            ),
            (
                "II",
                "Confluence",
                ["The two glacial streams converge", "at an elevation of 1,480 m."],
                417,
            ),
            (
                "III",
                "Final gorge",
                ["A single stream incises the", "narrow passage at Needle Gate."],
                522,
            ),
        ]:
            p.txt(936, ypos, no, 15, "ital", OCHRE, "ls")
            p.txt(966, ypos, title, 24, "ser", INK, "ls")
            for j, line in enumerate(lines):
                p.txt(966, ypos + 23 + j * 20, line, 15, "ser", DIM, "ls")
        p.line([(936, 607), (1248, 607)], RULE)
        p.line([(939, 636), (965, 636)], RIVER, 2)
        p.txt(975, 640, "Meltwater", 13, "sans", INK, "ls")
        p.rect((1090, 628, 1112, 639), "#dbedeb", "#7f9491", 0.8)
        p.txt(1120, 640, "Glacier ice", 13, "sans", INK, "ls")
    else:
        p.txt(28, 79, "GLACIAL GEOMORPHOLOGY", 10, "bold", OCHRE, "ls", track=1.5)
        p.txt(25, 155, "The Serein", 58, "ser", INK, "ls")
        p.txt(25, 211, "watershed", 58, "ser", INK, "ls")
        p.line([(28, 230), (307, 230)], INK, 0.85)
        for k, t in enumerate(
            [
                "Two glacial troughs gather the",
                "morning melt on opposite flanks",
                "of the Keel Arête. Their streams",
                "join above the cut of Needle Gate.",
            ]
        ):
            p.txt(28, 259 + k * 20, t, 16, "ser", INK, "ls")
        p.txt(28, 373, "THALWEG PROFILE", 10, "bold", INK, "ls", track=1.5)
        p.txt(28, 394, "Serein ice front to Needle Gate", 14, "ital", DIM, "ls")
        profile(p, scene)
        p.txt(28, 550, "ELEVATION  /  METRES", 10, "bold", INK, "ls", track=1.5)
        swatches = T.PARAMS["tint_rgb"]
        pwidth = 276 / len(swatches)
        for k, c in enumerate(swatches):
            p.rect((28 + k * pwidth, 566, 28 + (k + 1) * pwidth, 578), tuple(c))
        for xx, word, anc in [
            (28, "850 m", "ls"),
            (163, "2,400", "ms"),
            (304, "4,500", "rs"),
        ]:
            p.txt(xx, 595, word, 10, "sans", DIM, anc)
        p.line([(28, 620), (54, 620)], RIVER, 2)
        p.txt(62, 624, "Meltwater", 12, "sans", INK, "ls")
        p.rect((162, 613, 184, 623), "#dbedeb", "#7f9491", 0.8)
        p.txt(192, 624, "Glacier ice", 12, "sans", INK, "ls")
        p.txt(28, 660, "ILLUSTRATIVE TERRAIN", 10, "bold", OCHRE, "ls", track=1.45)
    p.line([(27, 683), (1252, 683)], INK, 1)
    p.txt(
        28,
        704,
        "MODELLED RELIEF  /  FICTITIOUS GEOGRAPHY",
        9,
        "bold",
        DIM,
        "ls",
        track=1.15,
    )
    p.txt(
        1252,
        704,
        "100 M CONTOURS     /     MORNING LIGHT FROM ENE",
        9,
        "bold",
        DIM,
        "rs",
        track=1.15,
    )
    glacier_points = [point(float(T.sample_curve(i, 0.20)), 0.20) for i in range(2)]
    dist = np.hypot(
        glacier_points[0][0] - glacier_points[1][0],
        glacier_points[0][1] - glacier_points[1][1],
    )
    metrics = dict(
        projected_ice_separation_fraction_of_map_width=round(float(dist / w), 3),
        west_water_visible=round(visible[0], 3),
        east_water_visible=round(visible[1], 3),
        gorge_water_visible=round(visible[2], 3),
        confluence_fractional_map_xy=[round((cx - x0) / w, 3), round((cy - y0) / h, 3)],
    )
    return (p.im, metrics) if return_metrics else p.im


def profile(p, scene):
    xs = []
    ys = []
    zs = []
    for i, a, b in [(0, 0.338, T.YF), (2, T.YF, 1.0)]:
        y = np.linspace(a, b, 180)
        x = T.sample_curve(i, y)
        xs.extend(x)
        ys.extend(y)
        zs.extend(dem_at(scene, x, y))
    dist = np.r_[0, np.cumsum(np.hypot(np.diff(xs) * T.SPAN_X, np.diff(ys) * T.SPAN_Y))]
    xx = 30 + 270 * dist / dist[-1]
    yy = 490 - (np.array(zs) - 1050) / 14
    for height in [1500, 2000]:
        ey = 490 - (height - 1050) / 14
        p.line([(30, ey), (300, ey)], "#bbbdaa", 0.6)
        p.txt(300, ey - 3, f"{height:,} m", 9, "sans", DIM, "rs")
    p.d.polygon(
        [p.pt(q) for q in [(xx[0], 494), *zip(xx, yy), (xx[-1], 494)]], fill="#d4dac2"
    )
    p.line(list(zip(xx, yy)), RIVER, 1.65)
    p.line([(30, 494), (301, 494)], RULE, 0.75)
    idx = 179
    p.line([(xx[idx], yy[idx]), (xx[idx], 494)], "#8c927b", 0.8)
    for j in [0, idx, len(yy) - 1]:
        xj, yj = xx[j], yy[j]
        p.d.ellipse(p.pt((xj - 2, yj - 2, xj + 2, yj + 2)), fill=RIVER)
    for xj, name, pos in [
        (30, "Ice front", "ls"),
        (xx[idx], "Confluence", "ms"),
        (300, "Gorge", "rs"),
    ]:
        p.txt(xj, 510, name, 12, "ital", DIM, pos)
    p.txt(30, 525, "0 km", 9.5, "sans", DIM, "ls")
    p.txt(xx[idx], 525, f"{dist[idx]:.1f}", 9.5, "sans", DIM, "ms")
    p.txt(300, 525, f"{dist[-1]:.1f} km", 9.5, "sans", DIM, "rs")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="relief.png")
    ap.add_argument("--scale", type=float, default=T.PARAMS["figure_scale"])
    ap.add_argument("--res", type=int, default=T.PARAMS["dem_width_samples"])
    ap.add_argument("--view", nargs=2, type=float, default=T.PARAMS["camera_shear"])
    a = ap.parse_args()
    scene = T.make_scene(a.res, True)
    plate(scene, tuple(a.view), a.scale, formal=True).save(a.out)
