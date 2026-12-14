"""Render The Kingfisher's Wake from native geometry and procedural thread."""

import argparse
import json
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, PngImagePlugin
from geometry import Camera, project_part, wave_path, RING_RADII, ARC_INTERVALS, oval
from design import finished_design, anatomy_lines
from textile import linen, pass_stitches, rgb

HERE = Path(__file__).resolve().parent


def unit(v):
    return v / max(0.0001, np.linalg.norm(v))


def mix(a, b, f):
    return a * (1 - f) + b * f


def path_point(path, t):
    s = np.clip(t, 0, 1) * (len(path) - 1)
    j = min(int(s), len(path) - 2)
    return path[j] + (path[j + 1] - path[j]) * (s - j)


def breast_dye(point):
    x, y = point
    u = ((x - 397) * 0.91 - (y - 333) * 0.415) / 157
    v = (x - 397) * 0.415 + (y - 333) * 0.91
    lit = math.exp(-(((u - 0.73) / 0.64) ** 2) - ((v - 9) / 32) ** 2)
    pale = math.exp(-(((u - 0.77) / 0.44) ** 2) - ((v - 14.8) / 18.1) ** 2)
    return mix(mix(rgb("#ac502b"), rgb("#e49547"), lit), rgb("#f5bb73"), pale * 0.79)


def arclength(path):
    return np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]


def at_distance(path, lengths, s):
    j = min(max(np.searchsorted(lengths, s) - 1, 0), len(path) - 2)
    return mix(
        path[j],
        path[j + 1],
        min(1, max(0, (s - lengths[j]) / max(1e-7, lengths[j + 1] - lengths[j]))),
    )


class Embroidery:
    def __init__(self, params):
        self.p = params
        self.random = np.random.default_rng(params["seed"])
        self.width, self.height = params["canvas"]
        self.zoom = self.width / 1000
        self.camera = Camera(**params["camera"])
        self.canvas = linen(
            self.width, self.height, params["linen"], params["seed"] + 4
        )
        self.queue = []
        self.spacing = params["floss_spacing"]
        self.lustre = params["floss_lustre"]

    def stitch(self, a, b, dye, width=1.1, arc=0.08, gloss=17):
        z = self.zoom
        self.queue.append(
            [
                a[0] * z,
                a[1] * z,
                b[0] * z,
                b[1] * z,
                arc * z,
                width * z,
                *dye,
                self.random.uniform(0, 6.28),
                gloss * self.lustre,
            ]
        )

    def flush(self):
        if self.queue:
            pass_stitches(self.canvas, np.array(self.queue, dtype=float))
            self.queue.clear()

    def bed(self, points, dye, relief=0.75):
        """Stitch padding and directional shadow cast by the raised edge onto lower plies."""
        self.flush()
        q = points * self.zoom
        x0 = max(0, int(q[:, 0].min()) - 9)
        y0 = max(0, int(q[:, 1].min()) - 9)
        x1 = min(self.width, int(q[:, 0].max()) + 10)
        y1 = min(self.height, int(q[:, 1].max()) + 10)
        if x0 >= x1 or y0 >= y1:
            return
        loc = q - [x0, y0]
        size = (x1 - x0, y1 - y0)
        mask = Image.new("L", size)
        m = ImageDraw.Draw(mask)
        cast = np.array([0.57, 0.84]) * relief * self.zoom
        m.polygon(list(map(tuple, loc + cast)), fill=85)
        shadow = (
            np.asarray(
                mask.filter(
                    ImageFilter.GaussianBlur(max(0.5, relief * self.zoom * 0.64))
                )
            )
            / 255
        )
        sub = self.canvas[y0:y1, x0:x1]
        sub[:] = np.uint8(sub * (1 - shadow[..., None]))
        m.rectangle((0, 0, *size), fill=0)
        m.polygon(list(map(tuple, loc)), fill=255)
        inside = np.asarray(mask) > 0
        sub[inside] = np.uint8(np.clip(dye, 0, 255))

    def cord(self, path, dye, width=1, run=6, gap=0.14, gloss=17, bend=0.12, var=0.04):
        path = np.asarray(path, float)
        s = arclength(path)
        r = self.random
        pos = 0
        while pos < s[-1] - 0.14:
            end = min(s[-1], pos + run * r.uniform(0.67, 1.26))
            a = at_distance(path, s, pos)
            b = at_distance(path, s, end)
            mid = at_distance(path, s, (pos + end) * 0.5)
            normal = unit(np.array([a[1] - b[1], b[0] - a[0]]))
            curve = (mid - (a + b) * 0.5) @ normal
            self.stitch(
                a,
                b,
                rgb(dye) * r.uniform(1 - var, 1 + var),
                width * r.uniform(0.93, 1.07),
                curve + bend,
                gloss,
            )
            pos = end + gap * r.uniform(0.65, 1.3)

    def feather(self, p):
        name = p["name"]
        project = lambda a: project_part(self.camera, p, a)
        axis = project(p["axis"])
        left = project(p["left"])
        right = project(p["right"])
        color = rgb(p["color"])
        r = self.random
        self.bed(
            np.concatenate((left, right[::-1])),
            color * 0.62,
            0.72 if "flight" in name else 0.56,
        )
        length = arclength(axis)[-1]
        coarse = "flight" in name or name == "tail"
        width = (1.22 if coarse else 1.08) * self.spacing
        n = max(8, round(length / (width * 0.77)))
        phase = r.uniform(0, 6)
        spot = p.get("spot", False)
        for edge, face in [(right, 0), (left, 1)]:
            for i in range(n):
                t = (i + r.uniform(0.20, 0.80)) / n
                # The tipward barb inclines out from a more proximal insertion on the rachis.
                u = max(
                    0, t - (0.18 if coarse else 0.23) * math.sin(t * math.pi) ** 0.88
                )
                a = path_point(axis, u)
                b = path_point(edge, t)
                if np.linalg.norm(b - a) < 0.24:
                    continue
                if "near flight" == name:
                    cold = mix(rgb("#286981"), rgb("#495f92"), t**1.45)
                    c = mix(color, cold, 0.68)
                    c = mix(c, rgb("#8eacb2"), max(0, (t - 0.84) / 0.16) * 0.28)
                    c *= 1 + 0.075 * math.cos(2 * math.pi * (t - 0.15) + phase * 0.35)
                    c += np.array([2, 11, 14]) * (math.sin(t * math.pi) ** 1.3)
                elif name == "tail":
                    c = mix(color, rgb("#6ab6b5"), t * 0.25)
                elif "far" in name:
                    c = mix(color, rgb("#80949c"), t * 0.24) * 0.90
                else:
                    c = mix(color, rgb("#40aab3"), 0.33 * (1 - t))
                    c = mix(c, rgb("#264e71"), 0.35 * t)
                c = c * (1.14 if face else 0.86) * r.uniform(0.90, 1.095)
                if spot:
                    # A little terminal pair of turquoise silk marks exposes the covert's turn.
                    band = math.exp(-(((t - 0.74) / 0.11) ** 4))
                    c = mix(
                        c,
                        rgb("#8acfc9") if face else rgb("#50aebc"),
                        band * (0.78 if face else 0.64),
                    )
                arc = math.sin(t * math.pi) * (0.31 if face else -0.33)
                self.stitch(
                    a, b, c, width * r.uniform(0.98, 1.18), arc, 28 if coarse else 25
                )
        shaft = mix(color, rgb("#bfceba"), 0.32 if coarse else 0.23)
        if "glint" in p:
            # Two short, raised strands at a few exposed ends of the smallest coverts.
            for side in (left, right):
                a = path_point(axis, 0.64)
                b = path_point(side, 0.85)
                self.stitch(
                    a, b, mix(color, rgb("#8accc5"), p["glint"]), 0.85, -0.05, 29
                )
        self.cord(axis[12:63], shaft, 0.60 if coarse else 0.51, 8, 0.21, 15, 0.05, 0.08)
        if coarse:
            self.cord(
                left[42:65], mix(color, rgb("#9db8c4"), 0.31), 0.49, 6, 0.54, 19, 0.04
            )

    def patch(self, p):
        name = p["name"]
        proj = lambda a: project_part(self.camera, p, a)
        shape = proj(p["xy"])
        center = shape.mean(axis=0)
        dye = rgb(p["color"])
        rand = self.random
        self.bed(shape, dye * 0.69, 0.67 if "mandible" not in name else 0.96)
        mid = p["xy"].mean(axis=0)
        direction = np.array(p.get("direction", (1.0, 0.0)))
        local = np.linalg.inv(
            np.column_stack(
                (proj(mid + [1, 0]) - proj(mid), proj(mid + [0, 1]) - proj(mid))
            )
        )
        origin = proj(mid)
        axis = unit(proj(mid + direction) - proj(mid))
        normal = np.array([-axis[1], axis[0]])
        u = (shape - center) @ axis
        v = (shape - center) @ normal
        length = np.ptp(u)
        span = np.ptp(v)
        fine = name.startswith("fish") or name in (
            "pectoral fin",
            "caudal fin",
            "ventral fin",
        )
        body = name in ("flank", "breast", "belly sunlight")
        head = name in ("crown", "ear", "cheek blue", "bib", "nape blaze")
        shaft = "mandible" in name
        flow = 0.19 if body or head else 0.095

        def bulge(x):
            return flow * x * x / max(length * 0.47, 3) + 0.054 * x

        v = v - bulge(u)
        un = np.roll(u, -1)
        vn = np.roll(v, -1)
        lo, hi = min(v), max(v)
        umin, umax = min(u), max(u)
        pitch = (0.77 if fine or shaft or "eye" in name else 0.97) * self.spacing
        diam = pitch * (1.29 if fine else 1.34)
        row = lo + pitch * 0.29
        while row < hi:
            hit = (np.minimum(v, vn) <= row) & (np.maximum(v, vn) > row)
            loc = u[hit] + (un[hit] - u[hit]) * ((row - v[hit]) / (vn[hit] - v[hit]))
            loc.sort()
            for j in range(0, len(loc) - 1, 2):
                start, end = loc[j : j + 2]
                s = start
                each = rand.uniform(7.0, 14.7)
                if "eye" in name:
                    each = 2.1
                if shaft:
                    each = rand.uniform(15, 28)
                if fine:
                    each = end - start + 1
                while s < end - 0.10:
                    finish = min(end, s + each * rand.uniform(0.68, 1.23))
                    a = center + axis * s + normal * (bulge(s) + row)
                    b = (
                        center
                        + axis * finish
                        + normal * (bulge(finish) + row + rand.uniform(-0.16, 0.16))
                    )
                    x = (s + finish) * 0.5
                    fu = (x - umin) / max(1, umax - umin)
                    fv = (row - lo) / max(1, hi - lo)
                    c = dye.copy()
                    if body:
                        # Breast feathers graduate from tawny shadow to honey on the inflated face.
                        c = breast_dye(mid + local @ ((a + b) * 0.5 - origin))
                        c *= 0.98 + 0.045 * math.sin(math.pi * fv)
                    elif fine:
                        c = mix(
                            rgb("#6e8e98"),
                            dye,
                            0.43 + 0.57 * math.sin(math.pi * fu) ** 0.65,
                        )
                        c += np.array([13, 13, 12]) * math.sin(math.pi * fv)
                    elif name == "shoulder" or name == "wing arm":
                        c = mix(c, rgb("#46b7b7"), 0.28 * math.sin(fv * math.pi))
                    var = 0.072 if body or head else 0.047
                    c *= rand.uniform(1 - var, 1 + var) * (
                        0.95 + 0.09 * math.sin(math.pi * fv)
                    )
                    self.stitch(
                        a,
                        b,
                        c,
                        diam * rand.uniform(0.93, 1.06),
                        -0.12 + rand.uniform(-0.20, 0.17),
                        42 if fine else 18,
                    )
                    s = finish + rand.uniform(-0.27, 0.30) if finish < end else end
                    if each < 0.25:
                        break
            row += pitch * rand.uniform(0.95, 1.05)

    def crown(self, p):
        rng = self.random
        proj = lambda a: project_part(self.camera, p, np.asarray(a))
        # Bands follow the domed crown, widening over the nape and dissolving near the lore.
        for band in range(5):
            left = 480 + 3 * max(0, 2 - band)
            right = 551 - 2 * band
            n = 11 + band
            for i in range(n):
                t = (i + 0.4 + rng.uniform(-0.20, 0.20)) / n
                x = left + (right - left) * t
                y = (
                    229
                    - 24.8 * math.sin(0.06 + math.pi * 0.80 * t)
                    - 0.13 * (x - 487)
                    + band * 2.72
                )
                # Intersect the crown's upper cap and limit the bar groups to its own contour.
                if not contains(p["xy"], [x, y]):
                    continue
                w = (1.8 + math.sin(t * math.pi) * 2.8) * rng.uniform(0.70, 1.18)
                a = np.array([x, y])
                b = np.array([x + w * 0.93, y - w * 0.30])
                if not contains(p["xy"], b):
                    continue
                col = mix(rgb("#26839b"), rgb("#93d6cf"), rng.uniform(0.38, 0.93))
                self.stitch(
                    proj(a), proj(b), col, 0.96 + rng.uniform(0, 0.45), -0.15, 30
                )
                if band % 2 == 0:
                    self.stitch(
                        proj(a + [0.4, 1.05]),
                        proj(b + [0, 0.72]),
                        col * 0.79,
                        0.76,
                        0.14,
                        27,
                    )

    def plumage(self, p):
        name = p["name"]
        rng = self.random
        # Small groups of nested, tapered stitches form an irregular nap on breast and scapulars.
        options = {
            "shoulder": (3.5, 6.1, 9.3, "#58c0c0", 0.62),
            "wing arm": (4.4, 6.3, 9.6, "#3ba2ae", 0.56),
            "far wing mantle": (4.8, 6.0, 9.8, "#84aab0", 0.52),
            "ear": (3.1, 5.0, 7.2, "#f0a85b", 0.76),
            "cheek blue": (2.7, 5.5, 7.8, "#69c4c2", 0.68),
            "bib": (4.0, 6.6, 9.0, "#fff1ce", 0.48),
            "nape blaze": (4.0, 5.8, 6.0, "#fff1d8", 0.45),
            "flank": (4.8, 7.8, 9.7, "#d78b45", 0.64),
            "breast": (4.3, 7.0, 9.2, "#f4b768", 0.53),
            "belly sunlight": (4.0, 7.4, 10.1, "#ffda8f", 0.55),
            "back": (3.8, 7.0, 10.5, "#5bb3b5", 0.53),
            "rump light": (3.2, 6.0, 9.6, "#a0e1d2", 0.52),
        }
        if name not in options:
            return
        spacing, long_step, reach, light, amount = options[name]
        base = rgb(p["color"])
        light = rgb(light)
        poly = p["xy"]
        anchor = poly.mean(axis=0)
        direc = unit(np.asarray(p["direction"], float))
        side = np.array([-direc[1], direc[0]])
        us = (poly - anchor) @ direc
        vs = (poly - anchor) @ side
        i = 0
        for v in np.arange(vs.min(), vs.max(), spacing):
            i += 1
            for u in np.arange(
                us.min() + long_step * (0.47 if i % 2 else 0), us.max(), long_step
            ):
                if rng.random() < (0.19 if name == "shoulder" else 0.37):
                    continue
                cen = (
                    anchor
                    + direc * (u + rng.uniform(-1.3, 1.3))
                    + side * (v + rng.uniform(-0.85, 0.85))
                )
                if not contains(poly, cen):
                    continue
                fan = unit(
                    direc
                    + side
                    * (0.28 * math.sin(0.04 * u + 0.053 * v) + rng.uniform(-0.14, 0.14))
                )
                n = np.array([-fan[1], fan[0]])
                sz = reach * rng.uniform(0.52, 1.12)
                tip = cen + fan * sz * 0.54
                if not contains(poly, tip):
                    continue
                local_dye = breast_dye(cen) if name == "breast" else base
                if name == "breast":
                    light = local_dye + np.array([19, 24, 19])
                    if rng.random() < 0.31:
                        light = local_dye * np.array([0.92, 0.84, 0.82])
                dy = mix(local_dye, light, amount * rng.uniform(0.48, 1.0))
                for j in range(rng.integers(2, 5)):
                    root = (
                        cen - fan * sz * rng.uniform(0.14, 0.5) + n * (j - 1.5) * 0.78
                    )
                    if not contains(poly, root):
                        continue
                    end = tip + n * (j - 1.3) * 0.28 - fan * abs(j - 1.5) * 1.1
                    a, b = project_part(self.camera, p, np.array([root, end]))
                    self.stitch(
                        a,
                        b,
                        dy * rng.uniform(0.90, 1.06),
                        rng.uniform(0.68, 1.05),
                        rng.uniform(-0.18, 0.16),
                        21,
                    )

    def region(self, p):
        if p["kind"] == "feather":
            self.feather(p)
        else:
            self.patch(p)
            self.plumage(p)
            if p["name"] == "crown":
                self.crown(p)
        for col, w, line in anatomy_lines().get(p["name"], []):
            self.cord(
                project_part(self.camera, p, np.array(line)),
                rgb(col),
                w,
                6,
                0.08,
                21,
                0.04,
            )
        self.flush()

    def water(self):
        rgen = self.random
        colors = ["#94c0be", "#70a9af", "#578c9b", "#426e83", "#385f72"]
        for idx in reversed(range(len(RING_RADII))):
            r = RING_RADII[idx] * self.p["water_spread"]
            for count, (a, b) in enumerate(ARC_INTERVALS[idx]):
                angles = np.linspace(a, b, max(110, int(r * 1.5)))
                path = wave_path(self.camera, r, angles, self.p["water_center"])
                # A laid line reflects in brief, unequal groups; tiny cross-ties hold the brighter crests down.
                s = arclength(path)
                p0 = 0.0
                col = rgb(colors[idx])
                nth = 0
                while p0 < s[-1] - 0.15:
                    p1 = min(s[-1], p0 + rgen.uniform(3.0, 8.4))
                    a1 = at_distance(path, s, p0)
                    b1 = at_distance(path, s, p1)
                    mid = at_distance(path, s, (p0 + p1) / 2)
                    tan = unit(b1 - a1)
                    nor = np.array([-tan[1], tan[0]])
                    arc = (mid - (a1 + b1) / 2) @ nor
                    strength = (
                        0.77
                        + 0.19 * np.sin((p0 / r + 0.4) * 4.7 + idx)
                        + 0.12 * np.cos(p0 * 0.072 + idx)
                    )
                    width = (1.13 - idx * 0.118) * (
                        0.87 + 0.23 * math.sin(math.pi * p0 / s[-1])
                    )
                    self.stitch(a1, b1, col * strength, width, arc + 0.04, 17)
                    if (
                        math.sin(p0 / (11 + idx * 3) + idx) > -0.2
                        and idx <= 3
                        and nth % 6 != 0
                    ):
                        bias = nor * (1.20 + idx * 0.065)
                        self.stitch(
                            a1 + bias,
                            b1 + bias,
                            col * (0.83 if nth % 4 else 1.04),
                            width * 0.72,
                            arc - 0.05,
                            18,
                        )
                    if idx < 3 and nth % 5 == 1 and rgen.random() < 0.55:
                        self.stitch(
                            mid - nor * 0.45,
                            mid + nor * 1.5,
                            col * 1.14,
                            0.65,
                            0.03,
                            21,
                        )
                    p0 = p1 + rgen.uniform(0.15, 0.75)
                    if nth % 7 == 2 and idx >= 2:
                        p0 += rgen.uniform(1.9, 6.4) * idx * 0.47
                    nth += 1
        self.flush()
        # Little broken horizontal crests at the puncture do not fill the water plane.
        cen = self.camera.water(0, np.array([0.0]), self.p["water_center"])[0]
        for i in range(23):
            dx = rgen.normal(0, 12)
            dy = rgen.normal(0.1, 2.15)
            a = cen + [dx, dy]
            b = a + [rgen.uniform(1.7, 7.3), rgen.normal(0, 0.26)]
            self.stitch(
                a,
                b,
                mix(rgb("#426d79"), rgb("#bad9cd"), rgen.random() * 0.81),
                rgen.uniform(0.52, 0.99),
                -0.09,
                17,
            )
        self.flush()

    def drops(self):
        # Water falling from flight and tail, worked as small pearled satin shapes.
        for x, y, rx, ry, angle in [
            (379, 358, 1.65, 2.35, 28),
            (374, 371, 1.35, 2.0, 21),
            (366.3, 386, 1.0, 1.43, 20),
            (382, 365, 0.77, 1.0, 13),
        ]:
            part = dict(
                name="drop",
                xy=oval(x, y, rx, ry, angle),
                z=1.0,
                color="#94b8ba",
                direction=(0.9, -0.35),
            )
            self.patch(part)
            a = self.camera.project([x - rx * 0.47, y - ry * 0.48], 0.39)
            self.stitch(a, a + [rx * 0.74, -0.21], rgb("#e0e5c8"), 0.72, -0.09, 25)
        self.flush()

    def paint(self):
        self.water()
        self.drops()
        for p in finished_design():
            self.region(p)
        return Image.fromarray(self.canvas)


def contains(poly, point):
    x, y = point
    a = poly
    b = np.roll(poly, -1, axis=0)
    ids = (a[:, 1] > y) != (b[:, 1] > y)
    if not np.any(ids):
        return False
    a = a[ids]
    b = b[ids]
    return (
        np.count_nonzero(
            x < a[:, 0] + (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / (b[:, 1] - a[:, 1])
        )
        % 2
        == 1
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument("--parameters", type=Path, default=HERE / "parameters.json")
    args = parser.parse_args()
    params = json.loads(args.parameters.read_text())
    result = Embroidery(params).paint()
    info = PngImagePlugin.PngInfo()
    info.add_text("Title", params["title"])
    result.save(args.output, pnginfo=info, compress_level=7)
