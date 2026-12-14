"""Build the layered, editable geometry for The Garden of Green Tara."""

from pathlib import Path
import json, sys
from pen import *
import figure, treasury, landscape, garden

ROOT = Path(__file__).resolve().parent


def edgepaint():
    v = ""
    for q, col, w in [(6, "#49615c", 1), (10, "#ad9869", 1.05), (13, "#b89e71", 0.53)]:
        v += path(f"M{q} {q}H{1280-q}V{720-q}H{q}Z", s=col, w=w)
    for x, y, sx, sy in [
        (13, 13, 1, 1),
        (1267, 13, -1, 1),
        (13, 707, 1, -1),
        (1267, 707, -1, -1),
    ]:
        corner = path(
            "M0 42 Q3 31 0 22 Q-2 13 7 13 Q13 13 12 7 Q12 -2 23 0 Q32 2 43 0 M0 28 Q7 17 15 15 Q18 8 28 0 M3 3 Q12 4 9 9 Q4 12 3 3Z",
            s="#d2af71",
            w=1.25,
        )
        corner += ellipse(16, 16, 1.9, 1.9, "#ceb17b") + path(
            "M19 18 Q25 20 28 27 Q22 26 19 18Z", "#b99f68"
        )
        v += at(corner, x, y, sx, sy)
    return group(v, id="painted-edge-rules")


def build():
    par = json.loads((ROOT / "parameters.json").read_text())
    p = par["palette"]
    treasury.gold = p["gold"]
    defs = figure.paintdefs(p) + landscape.defs(p)
    scene = landscape.landscape(p) + garden.garden() + treasury.figure() + edgepaint()
    from xml.dom.minidom import parseString

    document = parseString(svg(scene, par["width"], par["height"], defs))
    document.getElementsByTagName("title")[0].firstChild.data = par["title"]
    return document.toprettyxml(indent="  ")


if __name__ == "__main__":
    Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "painting.svg").write_text(build())
