"""Render the editable terminal grid, one ASCII cell per glyph."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from font_assets import font_path

ROOT = Path(__file__).resolve().parent


def read_grid(path):
    data = path.read_bytes()
    if any(b != 10 and not 32 <= b <= 126 for b in data):
        raise ValueError(f"{path.name} contains a non-printable cell or a non-LF line break")
    rows = data.decode("ascii").splitlines()
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError(f"{path.name} must have equal, nonzero line lengths")
    return rows


def render(grid, ink, settings, root, monochrome=False):
    if len(ink) != len(grid) or len(ink[0]) != len(grid[0]):
        raise ValueError("artwork and ink grid sizes must agree")
    palette = settings["palette"]
    size = tuple(settings["canvas_pixels"])
    filename = settings["font_file"]
    font = font_path(filename) if root == ROOT else root / filename
    face = ImageFont.truetype(str(font), settings["font_size_px"])
    advance = face.getlength("M")
    if any(face.getlength(chr(c)) != advance for c in range(32,127)):
        raise ValueError("The selected font has proportional advances.")
    line_pitch = settings["row_pitch_px"]
    x0 = (size[0] - len(grid[0]) * advance) / 2
    y0 = (size[1] - len(grid) * line_pitch) / 2
    image = Image.new("RGB", size, palette[" "])
    draw = ImageDraw.Draw(image)
    for y, (row, tones) in enumerate(zip(grid, ink)):
        for x, (ch, tone) in enumerate(zip(row, tones)):
            if ch == " ":
                continue
            color = settings["monochrome_ink"] if monochrome else palette[tone if tone.strip() else settings["new_cell_ink"]]
            draw.text((round(x0 + x * advance), round(y0 + y * line_pitch)), ch,
                      font=face, fill=color, anchor="la")
    return image


if __name__ == "__main__":
    root = ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument("--monochrome", action="store_true", help="preview all visible cells in one ink")
    args = parser.parse_args()
    settings = json.loads((root / "print.json").read_text(encoding="utf-8"))
    render(read_grid(root / "artwork.txt"), read_grid(root / "ink.txt"),
           settings, root, args.monochrome).save(args.output)
