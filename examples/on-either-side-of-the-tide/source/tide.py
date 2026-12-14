"""Bidirectional shorebird/fish tile graph and Tide Line screen-print renderer."""

from math import *
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw
from dataclasses import dataclass

W, H = 1280, 720
P = 105


def bez(p0, p1, p2, p3, n=14):
    return [
        (
            u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1],
        )
        for i in range(1, n + 1)
        for t in [i / n]
        for u in [1 - t]
    ]


def edge(start, *ends):
    out = [start]
    for e in ends:
        if len(e) == 2:
            out.append(tuple(e))
        else:
            out += bez(out[-1], e[:2], e[2:4], e[4:])
    return out


def rev(e):
    return list(reversed(e))


def mv(e, x=0, y=0):
    return [(a + x, b + y) for a, b in e]


# Each periodic profile has a junction for the interspecies seam.
UA = edge(
    (0, 0),
    (3, -0.2, 6, 0.2, 9, -1),
    (23, -7, 36, -33, 52, -38.5),
    (58, -40.2, 64, -40.5, 69, -40),
    (91, -35, 111, -22, 121, -10),
)
UB = edge(
    (121, -10),
    (122, -9, 123, -8.5, 124, -8.5),
    (125, -8.5, 125, -9.2, 126, -10),
    (130, -14, 129, -22, 141, -22),
    (150, -22, 152, -17, 154, -13),
    (171, -10, 193, -4, 200, 0),
)
LA = edge(
    (0, 3),
    (4, 3, 6, 4, 9, 5),
    (25, 11, 39, 42, 52, 48.5),
    (57, 50.5, 64, 51.5, 69, 51),
    (90, 44, 112, 24, 121, 13),
)
LB = edge(
    (121, 13),
    (122, 12.5, 123, 12, 124, 11.6),
    (125, 11, 127, 9, 129, 7),
    (135, 2, 142, -3, 151, -5),
    (166, -6, 191, 0, 200, 3),
)
BILL = edge((0, 0), (0, 3))
SNOUT = edge(
    (121, 13),
    (123, 31, 113, 46, 100, 52.0),
    (97.4, 53.9),
    (101, 54.9),
    (99, 56.3),
    (113, 64, 123, 80, 121, 95),
)


def merged(*es):
    return [p for e in es for p in e]


bird = merged(UA, UB, mv(BILL, 200), rev(LB), rev(LA), rev(BILL))
fish = merged(LB, mv(LA, 200), mv(SNOUT, 200), rev(mv(UA, 200, P)), rev(mv(UB, 0, P)), rev(SNOUT))


def iris(x, y, r):
    return [(x + r * cos(t * tau / 32), y + r * sin(t * tau / 32)) for t in range(32)]


def clamp(v):
    return min(1, max(0, v))


def rgb(h):
    return tuple(bytes.fromhex(h))


def mix(c1, c2, t):
    return tuple(int(a + (b - a) * clamp(t) + 0.5) for a, b in zip(c1, c2))


def stops(pairs, t):
    for (a, c), (b, d) in zip(pairs, pairs[1:]):
        if t <= b:
            return mix(rgb(c), rgb(d), (t - a) / (b - a))
    return rgb(pairs[-1][1])


@dataclass
class Cell:
    column: int
    row: int
    bird: bool
    spans: dict


def span_rows(outline, width, height):
    """Half-open scan conversion. Each sample belongs to exactly one cell."""
    hits = {}
    for (ax, ay), (bx, by) in zip(outline, outline[1:] + outline[:1]):
        if ay == by:
            continue
        if ay > by:
            ax, ay, bx, by = bx, by, ax, ay
        first = max(0, ceil(ay - 0.5))
        last = min(height, ceil(by - 0.5))
        for y in range(first, last):
            x = ax + (bx - ax) * ((y + 0.5 - ay) / (by - ay))
            hits.setdefault(y, []).append(x)
    spans = {}
    for y, xs in hits.items():
        xs.sort()
        assert not len(xs) % 2
        parts = [(max(0, ceil(a - 0.5)), min(width, ceil(b - 0.5))) for a, b in zip(xs[::2], xs[1::2])]
        parts = [(a, b) for a, b in parts if b > a]
        if parts:
            spans[y] = parts
    return spans


class Print:
    def __init__(self, parameters, width):
        self.params = parameters
        self.output_width = width
        self.width = width * parameters["supersample"]
        self.height = round(self.width * 9 / 16)
        self.r = self.width / W
        self.image = Image.new("RGB", (self.width, self.height))
        self.cells = []

    def project(self, x, y):
        k = self.params["lattice"]
        u = k["scale_x"] * x + k["shear"] * y + k["offset_x"]
        v = k["scale_y"] * y - k["bend"] * sin((u - 160) / 320) + 0.045 * u + k["offset_y"]
        return u, v

    def points(self, path, i, j):
        return [
            (round(a * self.r, 6), round(b * self.r, 6))
            for x, y in path
            for a, b in [self.project(x + 200 * i, y + P * j)]
        ]

    def mesh(self):
        coverage = [[] for _ in range(self.height)]
        for row in range(-4, 13):
            for col in range(-6, 12):
                for isbird, shape in [(True, bird), (False, fish)]:
                    points = self.points(shape, col, row)
                    xs, ys = zip(*points)
                    if max(xs) < 0 or min(xs) > self.width or max(ys) < 0 or min(ys) > self.height:
                        continue
                    spans = span_rows(points, self.width, self.height)
                    if not spans:
                        continue
                    for y, segs in spans.items():
                        coverage[y].extend(segs)
                    self.cells.append(Cell(col, row, isbird, spans))
        for row in coverage:
            cursor = 0
            for a, b in sorted(row):
                if a != cursor:
                    raise ValueError("Non-partitioning lattice scan line")
                cursor = b
            if cursor != self.width:
                raise ValueError("Canvas outside lattice extent")

    def color(self, cell):
        i, j, b = cell.column, cell.row, cell.bird
        x, y = self.project(200 * i + (90 if b else 160), P * j + (0 if b else 52))
        tide = self.params["tide"]
        bank = tide["bank_y"] + tide["slope"] * x - tide["bend"] * cos(x / 265)
        t = clamp((y - bank) / tide["transition_width"] + 0.5)
        pal = self.params["bird_colors" if b else "fish_colors"]
        fill = stops(pal, t)
        varied = ((i * 7 + j * 11 + i * j * 3 + self.params["seed"]) % 11) / 10
        if b:
            fill = mix(fill, rgb("653f2b"), (0.05 + 0.11 * varied) * (1 - t))
        else:
            tint = rgb("83aca0") if (i + j // 2) % 2 == 0 else rgb("0c304b")
            fill = mix(fill, tint, (0.17 + 0.17 * varied) * t)
        return fill, t, varied

    def paint(self, cell):
        i, j = cell.column, cell.row
        spans = cell.spans
        left = min(a for segs in spans.values() for a, b in segs)
        right = max(b for segs in spans.values() for a, b in segs)
        top, bottom = min(spans), max(spans) + 1
        size = (right - left, bottom - top)
        mask = Image.new("L", size)
        md = ImageDraw.Draw(mask)
        for y, segs in spans.items():
            for a, b in segs:
                md.line((a - left, y - top, b - 1 - left, y - top), fill=255)
        fill, t, varied = self.color(cell)
        layer = Image.new("RGB", size, fill)
        pens = ImageDraw.Draw(layer)

        def mark(path, color):
            pts = [(round(x - left), round(y - top)) for x, y in self.points(path, i, j)]
            pens.polygon(pts, fill=color)

        if cell.bird:
            self.bird_plates(mark, fill, t, varied)
        else:
            self.fish_plates(mark, fill, t, varied)
        self.image.paste(layer, (left, top), mask)

    def bird_plates(self, mark, body, t, v):
        strength = 1 - 0.96 * t
        ink = mix(body, rgb("243237"), strength * 0.93)
        black = mix(body, rgb("262b2b"), strength)
        sienna = mix(body, rgb("d78a50"), strength * (0.63 + 0.15 * v))
        paper = mix(body, rgb("f6dba6"), strength * 0.95)
        gray = mix(body, rgb("b2aaa0"), strength * 0.72)
        # Far wing: a continuous dark primary plane, crossed by its pale bar.
        mark(
            edge(
                (14, 3),
                (30, -7, 36, -28, 52, -39),
                (58, -42, 66, -41, 70, -40),
                (84, -34, 99, -22, 108, -14),
                (95, -16, 71, -22, 62, -18),
                (51, -13, 43, -4, 35, 3),
            ),
            ink,
        )
        mark(
            edge(
                (28, -7),
                (43, -22, 52, -30, 66, -34),
                (75, -34, 84, -31, 90, -28),
                (70, -29, 55, -19, 41, -8),
            ),
            gray,
        )
        for n in range(5):
            a = 47 + 4.6 * n
            mark(
                edge(
                    (a, -36.6 + max(0, n - 2) * 0.45),
                    (a + 2, -36, a + 7, -33, a + 12, -31),
                    (a + 5, -32, a + 1, -34, a, -36.6 + max(0, n - 2) * 0.45),
                ),
                paper,
            )
        # Rump, coverts and the long lower wing are separate stencil plates.
        mark(edge((0, 0), (12, 0, 26, 2, 43, 8), (37, 11, 31, 12, 28, 12), (18, 8, 7, 4, 0, 3)), black)
        mark(
            edge((25, 3), (32, 3, 41, 5, 49, 9), (45, 12, 42, 13, 38, 13), (34, 10, 28, 7, 25, 3)), paper
        )
        mark(
            edge((34, 13), (48, 20, 71, 17, 96, 7), (80, 20, 70, 36, 58, 45), (49, 35, 39, 22, 34, 13)),
            sienna,
        )
        mark(
            edge((48, 39), (61, 44, 77, 28, 98, 14), (91, 27, 80, 42, 69, 52), (58, 54, 54, 48, 48, 39)),
            ink,
        )
        for n in range(5):
            x = 52 + 3.7 * n
            mark(
                edge(
                    (x, 43 + min(n, 2) * 1.4),
                    (x + 7, 39, x + 14, 31, x + 21, 25),
                    (x + 14, 35, x + 6, 41, x, 43 + min(n, 2) * 1.4),
                ),
                gray if n % 2 else paper,
            )
        mark(
            edge((44, 5), (66, 3, 88, -5, 109, -7), (101, -2, 85, 5, 73, 7), (62, 9, 49, 8, 44, 5)),
            sienna,
        )
        for n in range(6):
            x = 58 + 5.3 * n
            y = 1.5 - 0.27 * n
            mark(
                edge(
                    (x, y),
                    (x + 3, y - 1.6, x + 5, y - 2.5, x + 7, y - 3.0),
                    (x + 5, y - 0.5, x + 3, y + 0.6, x, y),
                ),
                ink,
            )
        mark(
            edge(
                (83, 12),
                (101, 12, 116, 5, 124, -1),
                (133, -5, 139, -6, 151, -6),
                (139, 1, 130, 6, 121, 12),
                (109, 17, 98, 20, 83, 20),
            ),
            paper,
        )
        mark(edge((128, -12), (134, -20, 144, -20, 151, -16), (144, -17, 138, -15, 134, -12)), sienna)
        mark(edge((133, -13), (140, -15, 146, -15, 152, -13), (147, -12, 141, -11, 136, -10)), black)
        mark(iris(141.8, -14, 2.1), paper)
        mark(iris(142.2, -14.1, 1.21), black)
        mark(edge((150, -13), (168, -11, 194, -4, 200, 0), (200, 3), (185, -2, 166, -5, 151, -6)), black)

    def fish_plates(self, mark, body, t, v):
        strength = 0.018 + 0.982 * t

        def shade(h, p=1):
            return mix(body, rgb(h), strength * p)

        ink = shade("0e384b", 0.91)
        blue = shade("326f78", 0.86)
        bluegreen = shade("6ea99a", 0.79)
        pearl = shade("d8cd9d", 0.88)
        # A dorsum, silver belly and the thin lateral line turn with the flank.
        mark(
            merged(
                LB,
                mv(LA[:43], 200),
                edge((269, 51), (250, 51, 231, 33, 212, 24), (185, 12, 143, 10, 108, 23)),
            ),
            ink,
        )
        mark(
            merged(
                mv(UB, 0, P),
                mv(UA[:43], 200, P),
                edge(
                    (269, 65),
                    (249, 66, 235, 76, 212, 82),
                    (183, 88, 154, 75, 131, 72),
                    (120, 72, 116, 82, 108, 90),
                ),
            ),
            bluegreen,
        )
        mark(
            edge(
                (113, 42),
                (147, 26, 179, 26, 210, 39),
                (232, 46, 248, 54, 265, 56),
                (246, 55, 225, 48, 208, 43),
                (175, 32, 145, 34, 113, 42),
            ),
            bluegreen,
        )
        # Short staggered scale cuts diminish toward the rear.
        for r in range(3):
            for k in range(9):
                x = 137 + 10 * k + 4 * (r % 2)
                y = 40 + r * 9 + 0.0028 * (x - 162) ** 2 + sin(k * 0.75 + v) * 1.8
                if x > 210 and r == 2:
                    continue
                sw = 2.6 + 1.4 * sin(k * 0.82 + v * 1.7) ** 2
                sc = shade("94b6a0", 0.23 + 0.12 * ((r + k) % 3))
                mark(
                    edge(
                        (x, y - 2.4),
                        (x + sw, y - 1.8, x + sw, y + 1.8, x - 0.8, y + 3.5),
                        (x + 1.4, y + 1, x + 1.8, y - 0.7, x, y - 2.4),
                    ),
                    sc,
                )
        # The full caudal membrane extends from the body, along both shared
        # wing boundaries and around the adjoining snout in one plate.
        fan = merged(mv(LA[27:], 200), mv(SNOUT, 200), rev(mv(UA[27:], 200, P)))
        bronze = mix(body, rgb("ba905c" if v > 0.45 else "a78754"), 0.93 * strength)
        mark(fan, bronze)
        mark(
            edge(
                (239, 49),
                (252, 52, 263, 55, 273, 54),
                (285, 49, 301, 37, 314, 23),
                (303, 40, 290, 51, 275, 58),
                (261, 59, 250, 55, 239, 49),
            ),
            shade("527d78", 0.91),
        )
        mark(
            edge(
                (250, 61),
                (265, 59, 275, 58, 284, 62),
                (298, 67, 310, 80, 317, 88),
                (303, 77, 292, 70, 280, 65),
                (267, 61, 259, 62, 250, 61),
            ),
            shade("557e78", 0.89),
        )
        # The darker joining edge is ink inside the caudal fork.
        mark(
            merged(
                mv(SNOUT, 200),
                rev(
                    edge(
                        (321, 13),
                        (319, 30, 311, 44, 297, 52),
                        (294, 54),
                        (297, 56),
                        (309, 65, 320, 80, 321, 95),
                    )
                ),
            ),
            shade("193e4b", 0.84),
        )

        # Move the head inlays with the new snout junction.
        def head(path, color):
            mark(mv(path, 19), color)

        head(
            edge(
                (82, 55),
                (99, 55, 109, 60, 115, 70),
                (118, 67, 119, 63, 119, 59),
                (123, 72, 117, 79, 112, 82),
                (97, 70, 88, 64, 82, 55),
            ),
            blue,
        )
        head(
            edge(
                (106, 33),
                (118, 37, 127, 52, 122, 66),
                (120, 73, 117, 76, 113, 78),
                (121, 62, 120, 48, 106, 33),
            ),
            pearl,
        )
        head(
            edge(
                (127, 48),
                (139, 47, 154, 52, 166, 54),
                (159, 62, 145, 67, 134, 61),
                (131, 57, 128, 52, 127, 48),
            ),
            ink,
        )
        head(edge((129, 49), (140, 50, 154, 53, 163, 55), (150, 55, 138, 54, 129, 49)), bluegreen)
        head(edge((131, 52), (140, 55, 150, 57, 158, 58), (148, 59, 137, 56, 131, 52)), blue)
        head(edge((93, 45), (97, 41, 105, 41, 108, 45), (103, 44, 98, 43, 93, 45)), bluegreen)
        head(iris(99, 48.6, 3.3), pearl)
        head(iris(98.7, 48.6, 1.92), ink)
        head(iris(98.1, 47.9, 0.52), shade("f8dfb2"))
        head(edge((80, 54.7), (85, 54.8, 90, 54.5, 95, 53.5), (91, 55.7, 86, 56, 80, 54.7)), ink)

    def render(self, path):
        self.mesh()
        for cell in self.cells:
            self.paint(cell)
        out = self.image.resize(
            (self.output_width, round(self.output_width * 9 / 16)), Image.Resampling.LANCZOS
        )
        out.save(path, compress_level=6)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("output", nargs="?", default="tide.png")
    ap.add_argument("--parameters", default=str(Path(__file__).with_name("parameters.json")))
    ap.add_argument("--width", type=int)
    args = ap.parse_args()
    cfg = json.loads(Path(args.parameters).read_text())
    Print(cfg, args.width or cfg["width"]).render(args.output)
