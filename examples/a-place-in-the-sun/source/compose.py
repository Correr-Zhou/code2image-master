"""Make the editable native vector original for A Place in the Sun."""

import json, sys
from xml.sax.saxutils import escape
from pathlib import Path
import drawing as g
import cafe
import figures
from drawing import C, pt, fmt, add, group, end, put, wall, Camera, Chair

params = json.loads(Path(__file__).with_name("parameters.json").read_text())
C.update(params["palette"])
C["paper"] = params["paper"]


def paint(filename):
    g.prepare()
    put("<title>" + escape(params["title"]) + "</title>")
    for index, f in enumerate(params["frames"]):
        w = f["width"]
        put(
            f'<svg x="{f["x"]}" y="18" width="{w}" height="639" viewBox="0 0 {w} 639" overflow="hidden">'
        )
        group(f'id="panel-{index+1}"')
        cam = params["camera"]
        g.P = Camera(
            cam["azimuth"], cam["elevation"], f["scale"], f["origin_x"], f["ground_y"]
        )
        g.LIGHT = tuple(f["ray"])
        c = Chair(f["chair_x"], -0.045, f["chair_tilt"])
        role = ("wait", "push", "sit")[index]
        cafe.setting(index)
        cafe.trained_vine(index)
        cafe.ground_shadows(role, c)
        sill_lift = g.P((0, 0, 0.105))[1] - g.P((0, 0, 0))[1]
        group(f'transform="translate(0 {fmt(sill_lift)})"')
        cafe.service(index)
        if index == 0:
            figures.figure("watch", c)
            # Opaque front of the hatch conceals the lower worker.
            wall(-3.45, 0.32, -0.57, 1.15, C["shadowwall"], 1.19)
        cafe.sill(index)
        end()
        cafe.flower_table(index)
        if index == 2:
            figures.cane("sit", c, [])
        cafe.bentwood(c)
        figures.figure(role, c)
        cafe.awning(index)
        end()
        put("</svg>")
    g.save(filename)


if __name__ == "__main__":
    paint(sys.argv[1])
