"""Regenerate the editable text and ink from the original character-cell drawing."""
import math
import json
import random
from pathlib import Path


class Grid:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.characters = [[" "] * width for _ in range(height)]
        self.inks = [[" "] * width for _ in range(height)]

    def put(self, x, y, character, ink):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.characters[y][x] = character
            self.inks[y][x] = ink if character != " " else " "

    def line(self, x, y, cells, ink):
        for i, ch in enumerate(cells):
            self.put(x + i, y, ch, ink)

    def write(self, directory):
        for name, rows in (("artwork.txt", self.characters), ("ink.txt", self.inks)):
            (directory / name).write_bytes("".join("".join(row) + "\n" for row in rows).encode("ascii"))


def rain(grid, scene):
    rng = random.Random(scene["rain_seed"])
    mast = scene["mast_column"]
    for y in range(-4, 31):
        for x in range(-6, grid.width + 2):
            intercept = x - y
            density = sum(strength * math.exp(-((intercept - axis) / width) ** 2)
                          for axis, width, strength in scene["rain_bands"])
            if rng.random() > .006 + density:
                continue
            length = rng.choices([1, 2, 3, 4, 5], [4, 6, 6, 2, 1])[0]
            for i in range(length):
                gx, gy = x + i, y + i
                if abs(gx - mast) < 6 + max(0, gy - 12) * .29:
                    continue
                slash = 0 < i < length - 1 or (length > 1 and rng.random() < .66)
                ch = chr(92) if slash else rng.choice(["`", "'"])
                tone = "r" if rng.random() < .28 else "s"
                grid.put(gx, gy, ch, tone)


def remote_roofs(grid, scene):
    rng = random.Random(scene["skyline_seed"])
    x = -4
    while x < grid.width:
        w = rng.randint(3, 8)
        y = round(21 + 11 * math.exp(-((x - scene["mast_column"] + 1) / 25) ** 2)
                  + 2 * math.sin(x * .16) + rng.random() * 2)
        grid.line(x, y, "." + "_" * (w - 2) + ".", "g")
        for yy in range(y + 1, grid.height):
            grid.line(x, yy, " " * w, " ")
            grid.put(x, yy, ":", "g")
            grid.put(x + w - 1, yy, "|", "g")
            for xx in range(x + 1, x + w - 1):
                if rng.random() < .27:
                    ch = rng.choice([":", "'", "."])
                    grid.put(xx, yy, ch, "h" if rng.random() < .50 else "g")
        x += w


def facade(grid, block):
    x, roof, width, cap, rows = block
    # Blank cells of each nearer facade occlude far buildings and rain.
    for y in range(roof, grid.height):
        grid.line(x, y, " " * width, " ")
        grid.put(x, y, "|", "h")
        grid.put(x + width - 1, y, "|", "d")
    grid.line(x, roof, cap[0] + cap[1] * (width - 2) + cap[2], "c")
    for i, row in enumerate(rows):
        for offset, word, tone in row:
            grid.line(x + offset, roof + 1 + i, word, tone)


def roof_details(grid, details):
    for x, roof, rows in details:
        for i, (cells, ink) in enumerate(rows):
            grid.line(x, roof - len(rows) + i, cells, ink)


def tower(grid, scene):
    center = scene["mast_column"]
    rows = scene["mast_bays"]
    for i, beam in enumerate(rows):
        y = scene["station_roof"] - len(rows) + i
        for j, ch in enumerate(beam):
            if ch == " ":
                continue
            ink = "b" if i == 0 else "i" if ch in "+/\\*X=" or i < 5 else "t"
            grid.put(center - len(beam) // 2 + j, y, ch, ink)
    for dx, y, glyphs, ink in scene["aerial_fittings"]:
        grid.line(center + dx, y, glyphs, ink)


def compose(scene):
    grid = Grid(*scene["grid"])
    rain(grid, scene)
    remote_roofs(grid, scene)
    for block in scene["blocks"]:
        facade(grid, block)
    roof_details(grid, scene["roof_details"])
    tower(grid, scene)
    return grid


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    compose(json.loads((root / "scene.json").read_text(encoding="utf-8"))).write(root)
