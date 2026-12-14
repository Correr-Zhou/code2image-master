"""The small italic pencil inscription is original single-line lettering."""

from geometry import curve
import numpy as np

# Origin is the baseline. All coordinates are in nib-width units.
letters = {
    "T": (13, ["M -1 -12 Q 2 -14 5 -13 Q 11 -12 14 -14", "M 8 -13 C 7 -9 4 -2 4 0 Q 4 1 6 0"]),
    "h": (
        8,
        [
            "M 0 -1 Q 3 -8 5 -13 Q 6 -15 6 -13 Q 6 -10 1 -5 L 0 0 Q 5 -10 7 -7 Q 8 -6 5 -1 Q 5 1 8 -1"
        ],
    ),
    "e": (7, ["M -1 -2 Q 6 -5 5 -7 Q 3 -9 1 -5 C -2 0 1 2 6 -1"]),
    "F": (
        11,
        [
            "M -1 0 Q 1 1 3 -5 L 6 -13",
            "M 1 -12 Q 4 -14 8 -13 Q 12 -12 13 -14",
            "M 2 -7 Q 5 -8 9 -8",
        ],
    ),
    "i": (4, ["M 2 -7 Q 2 -5 0 -1 Q 0 1 4 -1", "M 3 -10 L 3.5 -11"]),
    "l": (5, ["M -1 -2 Q 6 -11 5 -14 Q 3 -15 1 -7 Q -2 2 4 -1"]),
    "d": (8, ["M 6 -6 C 1 -11 -4 0 1 0 Q 4 -1 7 -8 L 9 -14 Q 5 -5 5 -1 Q 5 1 8 -1"]),
    "B": (
        13,
        ["M -1 0 Q 1 0 2 -4 L 6 -13", "M 1 -12 C 12 -17 16 -10 6 -7 C 15 -7 11 1 4 0 Q 3 0 2 -1"],
    ),
    "f": (6, ["M -3 4 Q -1 6 1 -2 Q 4 -14 8 -14 Q 10 -14 9 -12", "M -1 -6 L 6 -7"]),
    "o": (8, ["M 6 -7 C 2 -10 -2 -3 0 -1 Q 2 2 5 -2 Q 8 -5 6 -7 Q 6 -4 9 -5"]),
    "r": (6, ["M -1 0 L 2 -7 Q 4 -9 3 -5 Q 6 -9 8 -7"]),
    "S": (12, ["M 12 -12 C 10 -16 2 -12 4 -9 C 5 -7 11 -6 9 -3 C 6 2 -1 2 0 -2"]),
    "n": (8, ["M -1 0 L 2 -7 Q 2 -9 1 -4 Q 6 -10 7 -7 Q 8 -6 5 -1 Q 6 1 8 -1"]),
    "w": (12, ["M 2 -7 Q -2 4 3 -1 L 7 -7 Q 4 3 8 -1 Q 12 -4 12 -8 Q 11 -4 14 -5"]),
    " ": (5, []),
}


def draw_title(draw, text, center, base, scale):
    total = sum(letters[ch][0] + 0.85 for ch in text)
    x = center - total * scale / 2
    for ch in text:
        w, ds = letters[ch]
        for s in ds:
            q = curve(s) * scale + [x, base]
            draw.line(
                [tuple(t) for t in q],
                fill=(83, 85, 79),
                width=max(1, round(1.0 * scale)),
                joint="curve",
            )
        x += (w + 0.85) * scale
