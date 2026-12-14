"""Export the native editable spline shapes in their full compositing order."""

import argparse, json, math
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from geometry import Pen
from cartoon import landscape


def number(x):
    return f"{float(x):.3f}".rstrip("0").rstrip(".") or "0"


def color(c):
    return c if isinstance(c, str) else "#%02x%02x%02x" % tuple(c)


class VectorSurface:
    def __init__(self):
        self.image = None
        self.root = ET.Element(
            "svg",
            {
                "xmlns": "http://www.w3.org/2000/svg",
                "viewBox": "0 0 1000 540",
                "width": "2000",
                "height": "1080",
            },
        )
        self.parent = self.root

    def section(self, name):
        self.parent = ET.SubElement(self.root, "g", {"id": name.lower().replace(" ", "-")})
        ET.SubElement(self.parent, "title").text = name


class VectorPen(Pen):
    def pairs(self, pts):
        return " ".join(number(x) + "," + number(y) for x, y in (self.transform(*pt) for pt in pts))

    def poly(self, pts, c):
        ET.SubElement(self.surface.parent, "polygon", {"fill": color(c), "points": self.pairs(pts)})

    def width(self, w):
        a, b = self.transform(0, 0)
        c, d = self.transform(0, 1)
        return number(w * math.hypot(c - a, d - b))

    def line(self, pts, c, w=1):
        ET.SubElement(
            self.surface.parent,
            "polyline",
            {
                "stroke": color(c),
                "stroke-width": self.width(w),
                "stroke-linejoin": "round",
                "fill": "none",
                "points": self.pairs(pts),
            },
        )

    def cubic(self, pts, closed, t):
        a = np.asarray(pts, dtype=float)
        n = len(a)
        d = "M" + self.pairs(a[:1])
        for j in range(n if closed else n - 1):
            b = a[j]
            c = a[(j + 1) % n]
            v = (c - a[(j - 1) % n if closed else max(0, j - 1)]) * t
            w = (a[(j + 2) % n if closed else min(n - 1, j + 2)] - b) * t
            d += "C" + self.pairs([b + v / 3, c - w / 3, c])
        return d + ("Z" if closed else "")

    def blob(self, pts, c, t=0.46):
        ET.SubElement(self.surface.parent, "path", {"fill": color(c), "d": self.cubic(pts, True, t)})

    def stroke(self, pts, c, w=1):
        ET.SubElement(
            self.surface.parent,
            "path",
            {
                "fill": "none",
                "stroke": color(c),
                "stroke-width": self.width(w),
                "stroke-linejoin": "round",
                "d": self.cubic(pts, False, 0.46),
            },
        )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--parameters", type=Path, default=Path(__file__).with_name("parameters.json"))
    ap.add_argument("--output", type=Path, default=Path("cartoon.svg"))
    args = ap.parse_args()
    s = VectorSurface()
    landscape(json.loads(args.parameters.read_text()), surface=s, pen_class=VectorPen)
    ET.indent(s.root)
    ET.ElementTree(s.root).write(args.output, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
