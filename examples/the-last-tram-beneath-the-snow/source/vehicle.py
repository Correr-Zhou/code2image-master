"""Service motor. Surfaces are authored in metres, rasterized once on the logical grid."""

from pixels import *


def running_gear(c):
    # Axle centres sit above the 1.56 m gauge. Covered near faces project beyond the running rail.
    for front, rear in [(-4.26, -2.83), (2.73, 4.13)]:
        for x in [front, rear]:
            for z in [-0.78, 1.02]:
                for r, color, bias in [
                    (0.47, "ink", 0),
                    (0.34, "wood", 0.00003),
                    (0.17, "steel", 0.00010),
                ]:
                    pts = [
                        (x + r * math.cos(a), 0.47 + r * math.sin(a), z)
                        for a in np.linspace(0, 2 * math.pi, 23)
                    ]
                    c.poly(pts, color, bias)
                c.line(
                    [(x - 0.24, 0.17, z + 0.015), (x + 0.16, 0.11, z + 0.015)],
                    "steel",
                    1,
                    0.00012,
                )
        c.box(
            front - 0.19, rear + 0.21, 0.43, 0.70, 0.73, 1.17, ("steel", "dark", "ink")
        )
        for q in [front, rear]:
            c.line([(q - 0.14, 0.53, 1.18), (q + 0.11, 0.53, 1.18)], "bank", 1, 0.00014)
    c.box(-5.66, 5.60, 0.66, 1.05, -1.29, 1.29, ("steel", "dark", "ink"))
    c.box(-5.48, 5.53, 1.04, 1.39, -1.43, 1.43, ("wood", "red", "rust"))
    c.line([(-5.48, 1.37, 1.45), (5.51, 1.37, 1.45)], "stripe", 1, 0.00007)
    for x in [-5.09, -2.08, 0.33, 2.20, 4.80]:
        c.line([(x, 0.96, 1.32), (x + 0.23, 0.96, 1.32)], "steel")
    c.box(-5.82, -5.50, 0.69, 0.87, -1.23, 1.25, ("steel", "dark", "ink"))
    front = [
        (-5.77, 0.37, -1.49),
        (-5.94, 0.36, -0.82),
        (-6.04, 0.39, 0),
        (-5.91, 0.37, 0.83),
        (-5.76, 0.39, 1.48),
        (-5.48, 0.90, 1.26),
        (-5.48, 0.93, -1.22),
    ]
    c.poly(front, "steel")
    c.line(front[:5], "bank", 1, 0.00018)
    c.box(-6.06, -5.58, 0.76, 0.97, -0.22, 0.22, ("wood", "ink", "dark"))


def walls(c):
    # Front windscreen is inclined. A shallow roof brow overhangs the window posts.
    face = lambda y: -5.43 + 0.112 * max(0, y - 2.18)

    def front(z0, z1, y0, y1, col, bias=0.00014):
        c.poly(
            [
                (face(y0), y0, z0),
                (face(y1), y1, z0),
                (face(y1), y1, z1),
                (face(y0), y0, z1),
            ],
            col,
            bias,
        )

    def side(x0, x1, y0, y1, col, dz=0, bias=0.00013):
        c.poly(
            [
                (x0, y0, 1.292 + dz),
                (x1, y0, 1.292 + dz),
                (x1, y1, 1.292 + dz),
                (x0, y1, 1.292 + dz),
            ],
            col,
            bias,
        )

    front(-1.23, 1.28, 1.37, 2.19, "red", 0)
    front(-1.23, 1.28, 2.19, 3.58, "rust", 0)
    c.poly(
        [
            (face(1.38), 1.38, 1.29),
            (-0.53, 1.38, 1.29),
            (-0.53, 3.58, 1.29),
            (face(3.58), 3.58, 1.29),
            (face(2.17), 2.17, 1.29),
        ],
        "rust",
    )
    # Roof has a steel gutter, two snow-covered shoulders, recessed dark pan under the collector.
    rim = [
        (-5.61, 3.60, -1.28),
        (-5.47, 3.60, -1.45),
        (-0.50, 3.60, -1.45),
        (-0.34, 3.60, -1.23),
        (-0.34, 3.60, 1.25),
        (-0.49, 3.60, 1.46),
        (-5.42, 3.60, 1.46),
        (-5.61, 3.60, 1.28),
    ]
    peak = [(x + (0.13 if x < -3 else -0.12), 3.88, z * 0.91) for x, y, z in rim]
    for n in range(8):
        c.poly(
            [rim[n], rim[n - 1], peak[n - 1], peak[n]],
            "wood" if n in [5, 6, 7] else "steel",
        )
    c.poly(peak, "snow")
    c.line(peak[4:8], "ice", 1, 0.00008)
    c.box(-4.91, -2.81, 3.87, 3.95, -0.5, 0.51, ("steel", "wood", "wood"))
    c.box(-1.61, -0.79, 3.87, 4.05, -0.48, 0.28, ("ice", "steel", "wood"))
    for z0, z1, color in [(-1.09, -0.09, "glow"), (0.075, 1.1, "honey")]:
        front(z0 - 0.06, z1 + 0.06, 2.28, 3.50, "dark")
        front(z0 + 0.03, z1 - 0.04, 2.4, 3.38, color, 0.00026)
        front(z0 + 0.03, z1 - 0.04, 3.18, 3.36, "lamp" if z0 > 0 else "honey", 0.00034)
    # Single wiper rests along the front glass. One near mounting point serves its short and long blade.
    c.line(
        [
            (face(2.38) - 0.022, 2.38, 0.22),
            (face(2.76) - 0.025, 2.76, 0.71),
            (face(2.96) - 0.031, 2.96, 0.84),
        ],
        "rust",
        1,
        0.00035,
    )
    front(-1.21, 1.23, 2.10, 2.18, "stripe", 0.0003)
    front(-0.48, 0.49, 1.63, 1.97, "wood", 0.00033)
    front(-0.37, 0.39, 1.71, 1.92, "steel", 0.00040)
    for z in [-0.89, 0.89]:
        front(z - 0.17, z + 0.17, 1.68, 1.96, "dark", 0.00034)
        front(z - 0.10, z + 0.10, 1.75, 1.91, "lamp", 0.00048)
    # The rightmost window belongs to the inset access door.
    side(-2.11, -0.73, 1.42, 3.49, "wood", 0.015)
    side(-2.00, -0.83, 1.52, 3.42, "red", 0.023)
    for x0, x1, glass in [
        (-5.13, -3.92, "honey"),
        (-3.68, -2.34, "glow"),
        (-1.91, -0.91, "amber"),
    ]:
        side(x0 - 0.07, x1 + 0.08, 2.25, 3.51, "dark", 0.031)
        side(x0 + 0.01, x1 - 0.01, 2.38, 3.36, glass, 0.045, 0.00022)
        side(
            x0 + 0.01,
            x1 - 0.01,
            3.20,
            3.33,
            "lamp" if x0 < -3.8 else "honey",
            0.05,
            0.00029,
        )
        side(
            x0 + 0.02,
            x1 - 0.06,
            2.38,
            2.49,
            "amber" if x0 < -2 else "rust",
            0.053,
            0.00031,
        )
    side(-5.28, -2.16, 1.63, 1.74, "stripe", 0.015)
    side(-2.0, -0.85, 1.63, 1.74, "stripe", 0.028)
    c.line([(-1.0, 2.08, 1.35), (-1.24, 2.08, 1.35)], "frost", 1, 0.0002)
    # Handrail and a grating step beside the door.
    c.line(
        [
            (-0.73, 2.66, 1.42),
            (-0.65, 2.64, 1.48),
            (-0.65, 1.66, 1.48),
            (-0.73, 1.64, 1.42),
        ],
        "haze",
        1,
        0.00019,
    )
    c.box(-2.03, -0.69, 0.91, 1.01, 1.27, 1.64, ("steel", "dark", "wood"))
    c.box(-2.03, -0.69, 0.63, 0.74, 1.25, 1.68, ("bank", "wood", "steel"))
    # Corner marker shared with the snow field.
    c.line([(-5.59, 1.06, 0.89), (-5.59, 1.23, 0.89)], "lamp", 2, 0.0004)


def deck(c):
    c.box(-0.38, 5.38, 1.38, 1.46, -1.27, 1.27, ("steel", "wood", "dark"))
    c.box(-0.01, 1.68, 1.44, 2.19, -1.01, 0.98, ("bank", "wood", "dark"))
    c.box(-0.08, 1.74, 2.17, 2.27, -1.04, 1.04, ("snow", "steel", "wood"))
    c.line([(0.7, 1.87, 1.015), (0.97, 1.87, 1.015)], "haze")
    # A cable reel on its cradle. Two flange disks bound the coiled cable.
    for z, r, col in [
        (-0.54, 0.61, "rust"),
        (0.34, 0.56, "dark"),
        (0.56, 0.64, "rust"),
        (0.59, 0.43, "wood"),
        (0.63, 0.17, "steel"),
    ]:
        pts = [
            (2.62 + r * math.cos(a), 2.05 + r * math.sin(a), z)
            for a in np.linspace(0, 2 * math.pi, 21)
        ]
        c.poly(pts, col, 0.00008)
    for x in [1.98, 3.18]:
        c.box(x, x + 0.19, 1.44, 1.75, -0.47, 0.59, ("amber", "rust", "wood"))
    c.box(3.69, 4.37, 1.45, 2.35, -0.53, 0.54, ("red", "rust", "dark"))
    # Folded crane is a tapered solid with a narrow band of snow; triangular ram and open suspended hook.
    verts = [
        (4.29, 2.13),
        (3.70, 3.74),
        (3.48, 3.85),
        (0.36, 3.20),
        (0.32, 3.02),
        (3.37, 3.52),
        (3.85, 2.12),
    ]
    c.poly([(x, y, 0.06) for x, y in verts], "ink")
    c.line(
        [(3.70, 3.73, 0.08), (3.48, 3.83, 0.08), (0.41, 3.19, 0.08)], "haze", 1, 0.00019
    )
    c.line([(4, 2.21, 0.13), (2.38, 3.27, 0.13)], "wood", 2)
    c.line([(2.45, 3.30, 0.16), (1.72, 3.46, 0.16)], "ice", 1, 0.00014)
    c.line(
        [
            (0.47, 3.05, 0.06),
            (0.47, 2.53, 0.06),
            (0.60, 2.45, 0.06),
            (0.78, 2.54, 0.06),
        ],
        "dark",
        1,
        0.00017,
    )
    for x in [3.85, 5.23]:
        c.line([(x, 1.43, 1.36), (x, 2.14, 1.36)], "dark")
    c.line([(3.85, 2.14, 1.36), (5.23, 2.14, 1.36)], "haze")


def collector(c):
    # Height and near-level contact wire are a shared 5.0 m reference.
    for x in [-4.63, -3.49]:
        c.box(x, x + 0.20, 3.91, 4.03, -0.46, 0.47, ("haze", "steel", "dark"))
    c.line(
        [
            (-4.16, 3.98, -0.13),
            (-3.00, 4.49, -0.13),
            (-3.64, 4.98, -0.13),
            (-4.91, 4.45, -0.13),
            (-4.16, 3.98, -0.13),
        ],
        "dark",
        1,
        0.00014,
    )
    c.line([(-4.86, 4.46, -0.09), (-3.64, 4.97, -0.09)], "steel", 1, 0.00017)
    c.line([(-3.67, 4.99, -0.56), (-3.67, 4.99, 0.57)], "dark", 1, 0.0002)


def vehicle(c):
    running_gear(c)
    walls(c)
    deck(c)
    collector(c)
