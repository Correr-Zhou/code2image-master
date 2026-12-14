"""Lay out matched review crops as lossless, labeled PNGs."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


GAP = 8
LABEL_HEIGHT = 24


def load_rows(specs, label_count):
    rows = []
    for name, *paths in specs:
        if len(paths) != label_count:
            raise ValueError(f"{name} needs one crop for each version label")
        crops = []
        for path in paths:
            with Image.open(path) as image:
                if image.mode not in ("RGB", "RGBA"):
                    raise ValueError(f"{path} needs to be an RGB or RGBA crop")
                crops.append(image.copy())
        if len({crop.size for crop in crops}) != 1:
            raise ValueError(f"crops in {name} must have the same pixel dimensions")
        rows.append((name, crops))
    return rows


def split_pages(rows, width, max_side):
    pages = [[]]
    height = GAP + LABEL_HEIGHT
    for name, crops in rows:
        row_height = LABEL_HEIGHT + crops[0].height + GAP
        if width > max_side or GAP + LABEL_HEIGHT + row_height > max_side:
            raise ValueError(f"a row cannot fit within {max_side}px at original scale. "
                             "Pack large regions separately or open their original crops.")
        if height + row_height > max_side:
            pages.append([])
            height = GAP + LABEL_HEIGHT
        pages[-1].append((name, crops))
        height += row_height
    return pages


def write_page(path, rows, labels, width, column_width, font, profile):
    height = GAP + LABEL_HEIGHT + sum(LABEL_HEIGHT + crops[0].height + GAP for _, crops in rows)
    mode = "RGBA" if any(crop.mode == "RGBA" for _, crops in rows for crop in crops) else "RGB"
    sheet = Image.new(mode, (width, height), "#efefef")
    draw = ImageDraw.Draw(sheet)
    for index, label in enumerate(labels):
        draw.text((GAP + index * (column_width + GAP), GAP), label, fill="#141414", font=font)

    top = GAP + LABEL_HEIGHT
    for name, crops in rows:
        draw.text((GAP, top), name, fill="#141414", font=font)
        for index, crop in enumerate(crops):
            left = GAP + index * (column_width + GAP)
            sheet.paste(crop, (left, top + LABEL_HEIGHT))
        top += LABEL_HEIGHT + crops[0].height + GAP

    sheet.save(path, format="PNG", compress_level=3, icc_profile=profile)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="PNG path or prefix for numbered pages")
    parser.add_argument("--max-side", type=int, default=1800, help="maximum page width and height in pixels")
    parser.add_argument("--labels", nargs="+", required=True, help="neutral version labels in column order")
    parser.add_argument("--row", action="append", nargs="+", required=True, help="region label followed by its crop files")
    args = parser.parse_args()

    try:
        if len(set(args.labels)) != len(args.labels):
            raise ValueError("version labels must be unique")
        rows = load_rows(args.row, len(args.labels))
        font = ImageFont.load_default(size=16)
        column_width = max(
            max(crops[0].width for _, crops in rows),
            max(font.getbbox(label)[2] for label in args.labels),
        )
        width = max(
            GAP + len(args.labels) * (column_width + GAP),
            2 * GAP + max(font.getbbox(name)[2] for name, _ in rows),
        )
        pages = split_pages(rows, width, args.max_side)
        profiles = {crop.info.get("icc_profile") for _, crops in rows for crop in crops}
        if len(profiles) != 1:
            raise ValueError("use crops in the same color space or open their original files")
        profile = profiles.pop()
        paths = [args.output] if len(pages) == 1 else [
            args.output.with_name(f"{args.output.stem}-{index:02d}.png")
            for index in range(1, len(pages) + 1)
        ]
        originals = {Path(path).resolve() for _, *crops in args.row for path in crops}
        if originals.intersection(path.resolve() for path in paths):
            raise ValueError("output path must differ from the original crop paths")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        for path, page in zip(paths, pages):
            write_page(path, page, args.labels, width, column_width, font, profile)
            print(path)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
