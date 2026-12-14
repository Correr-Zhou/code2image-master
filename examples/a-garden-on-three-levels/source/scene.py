from geometry import *
from gardeners import gardener
from waterworks import water_path, bridge
from random import Random


def coords(params):
    h = params["heights"]
    return h["upper"], h["court"], h["kitchen"]


def build(p, detail=True):
    from architecture import architecture, stairs
    from planting import planted_beds, workcourt

    m = Mesh()
    h, t, l = coords(p)
    b = p["heights"]["base"]
    m.box(-60, -60, b - 0.04, 60, 60, b - 0.014, p["paper"])
    roofs = [
        (0, 0, 5.5, 4.5, h),
        (5.5, -1.65, 12, 4.5, t),
        (0, 4.5, 12, 7.8, t),
        (-3, 7.8, 7.5, 11.5, l),
    ]
    architecture(m, roofs, b, p, detail)
    stairs(m, 1.1, 4.51, h, t, detail)
    stairs(m, 3.4, 7.81, t, l, detail)
    water_path(m, (h, t, l), p, detail)
    bridge(m, t)
    planted_beds(m, h, t, l, p, detail)
    workcourt(m, t, detail)
    for x, y, z, turn, r in [
        (2.58, 3.6, h, -0.58, "pump"),
        (8.51, 2.205, t, -pi / 2, "plant"),
        (10.49, 1.62, t, 2.61, "carry"),
        (2.31, 9.16, l, pi, "pick"),
    ]:
        gardener(m, x, y, z, turn, r, detail)
    return m
