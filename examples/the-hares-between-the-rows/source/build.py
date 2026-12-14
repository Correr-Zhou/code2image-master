"""Resolve the original cut geometry to a single editable SVG compound contour."""

import argparse, json
from pathlib import Path
import pathops
from geometry import outline, joined, svg_d
from field import scene

HERE = Path(__file__).resolve().parent


def build(params, rich):
    inner = outline("M16 16H984V546.5H16Z")
    border = outline("M16 16H984V546.5H16Z M20 20V542.5H980V20Z")
    sheet = pathops.op(scene(params, rich), inner, pathops.PathOp.INTERSECTION)
    sheet = pathops.simplify(joined([sheet, border]))
    contours = list(sheet.contours)
    rim = max(contours, key=lambda c: c.area)
    chips = [c for c in contours if c.clockwise == rim.clockwise and c.area < rim.area]
    # Discard loose chaff left by two cuts crossing. The output has one outside
    # edge and its enclosed holes. Internal rims inside discarded chaff go too.
    sheet = pathops.Path()
    sheet.addPath(rim)
    for c in contours:
        if (
            c.clockwise != rim.clockwise
            and c.area > 0.12
            and not any(chip.contains(c.firstPoints[0]) for chip in chips)
        ):
            sheet.addPath(c)
    print(f"One outer contour, {sum(1 for _ in sheet.contours)-1} cutouts.")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 562.5" width="2560" height="1440">\n'
        "<title>The Hares Between the Rows</title>\n"
        f'<rect id="ground" width="1000" height="562.5" fill="{params["ground"]}"/>\n'
        f'<path id="cut-paper" fill="{params["paper"]}" fill-rule="evenodd" d="{svg_d(sheet)}"/>\n</svg>\n'
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--construction", action="store_true")
    parser.add_argument("output", nargs="?", type=Path, default=HERE / "hares.svg")
    args = parser.parse_args()
    params = json.loads((HERE / "parameters.json").read_text())
    args.output.write_text(build(params, not args.construction))
