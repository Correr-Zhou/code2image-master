"""Swept profiles for the riding surface, apron, rail, vomitories and upper bowl."""

import math
import numpy as np
from geometry import Mesh, ringpoint, TAU
from cycles import height
from architecture import fixtures


def ribbon(m, angle, r0, z0, r1, z1, col, kind=0):
    grid = np.stack([ringpoint(angle, r0, z0), ringpoint(angle, r1, z1)])
    m.grid(grid, col, kind)


def arena(m, formal=False):
    ang = np.linspace(-math.pi, math.pi, 481)
    wr = 23.4
    crown = height(wr)

    def band(r0, z0, r1, z1, g, k=0):
        ribbon(m, ang, r0, z0, r1, z1, g, k)

    band(0.02, -0.23, 15.20, -0.23, 50)
    band(15.20, -0.23, 15.65, -0.024, 84)
    band(15.65, -0.024, 16.20, -0.004, 199)
    band(16.20, 0, 17.0, 0, 91)
    # The light washes broadly across the bend. Real parallel boards then carry this wash.
    rad = np.linspace(17, wr, 31)
    pts = []
    tones = []
    for r in rad:
        pool = 14 * np.cos(ang * 4.1 - 0.52) + 5 * np.cos(ang * 8.3 + 0.4)
        pts.append(ringpoint(ang, r, height(r)))
        tones.append(201 + pool + 13 * np.cos((r - 18) * 0.56))
    m.grid(pts, tones, 1)
    for r, wide, g in [
        (17.005, 0.049, 229),
        (17.19, 0.058, 24),
        (17.84, 0.064, 79),
        (20.88, 0.065, 137),
    ]:
        band(r, height(r) + 0.003, r + wide, height(r + wide) + 0.003, g)
    band(wr, crown, wr + 0.04, crown + 0.09, 211)
    band(wr + 0.04, crown + 0.09, wr + 0.06, crown + 0.66, 146 + 12 * np.cos(ang * 5))
    for aa in np.arange(-2.25, 1.8, 0.105):
        ribbon(
            m, aa + np.array([0, 0.0005]), wr + 0.038, crown + 0.096, wr + 0.058, crown + 0.657, 101
        )
    band(wr + 0.054, crown + 0.595, wr + 0.057, crown + 0.625, 166)
    band(wr + 0.06, crown + 0.66, wr + 0.13, crown + 0.70, 200)
    band(wr + 0.13, crown + 0.70, wr + 0.4, crown + 0.75, 53)
    # Outer rail rises above a deep, empty walkway.
    band(wr + 0.4, crown + 0.74, wr + 1.68, crown + 0.75, 65)
    for row in range(11):
        r = wr + 1.7 + row * 0.82
        z = crown + 0.76 + row * 0.59
        band(r, z, r, z + 0.55, 34 + row * 0.6)
        band(r, z + 0.55, r + 0.83, z + 0.55, 88 + row * 0.5)
        stride = 0.52 / r
        idx = np.arange(-math.pi, math.pi, stride)
        idx = idx[np.mod(np.floor((idx + 4.0) / stride), 16) < 14]
        # A row of folded shells, the omissions line up into stair aisles.
        for a in idx:
            if math.cos(a) < -0.40:
                continue
            if abs(((a + 0.10) % 0.39) - 0.19) < 0.029:
                continue
            aa = a + np.array([-0.225, -0.195, 0.195, 0.225]) / r
            col = 100 + 18 * math.cos(a * 3.2) + 6 * math.sin(a * 367)
            # Each vacant seat catches light on its upturned rim and its curved pan.
            aa = a + np.array([-0.226, -0.198, -0.10, 0.10, 0.198, 0.226]) / r
            corner = np.array([-0.06, -0.009, 0.0, 0.0, -0.009, -0.06])
            levels = [
                (r + 0.40, z + 0.71),
                (r + 0.51, z + 0.81),
                (r + 0.58, z + 0.986),
                (r + 0.57, z + 1.04),
            ]
            rings = [ringpoint(aa, rr, zz + corner * (k / 3)) for k, (rr, zz) in enumerate(levels)]
            curve = np.array([5.0, -4, 0, 0, -4, 5])
            m.grid(rings, col + curve[None, :] + np.array([-18.0, -9, 4, 23])[:, None])
            ribbon(m, aa, r + 0.13, z + 0.742, r + 0.40, z + 0.713, col + 22)
            ribbon(m, aa, r + 0.13, z + 0.714, r + 0.13, z + 0.742, col - 20)
            if row < 5:
                ribbon(
                    m,
                    a + np.array([-0.051, 0.051]) / r,
                    r + 0.47,
                    z + 0.56,
                    r + 0.48,
                    z + 0.72,
                    col - 46,
                )
            if row < 7:
                # Inset handhold in the back of each folded seat.
                aa = a + np.array([-0.066, 0.066]) / r
                ribbon(m, aa, r + 0.569, z + 0.987, r + 0.566, z + 1.005, col - 47)
    fixtures(m)
    # Recessed upper wall and vault profile; strip lights mark occupied track below.
    band(35, 8.98, 35, 14, 58)
    band(35, 14, 0.02, 15.9, 38)
    for a in np.arange(-2.0, 2.0, 0.19):
        aa = a + np.array([-0.0013, 0.0013])
        ribbon(m, aa, 8, 15.20, 35, 13.88, 21)
        ribbon(m, aa, 20.4, 13.95, 25.1, 13.66, 210)
