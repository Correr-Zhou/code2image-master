"""The gallery, its specimen drawers, mounting hardware and conservators' low table."""

from drawing import *


def polygon(g, pts, c, edge=None, material="flat", angle=-46, width=0.8):
    g.shape(g.view(pts), c, edge, width, False, material, angle)


def arch(x, w, spring, apex, base):
    ts = np.linspace(pi, 0, 57)
    return (
        [(x, base)]
        + [(x + w * (1 + cos(t)) / 2, spring - (spring - apex) * sin(t)) for t in ts]
        + [(x + w, base)]
    )


def wall(g):
    z = -300

    def rect(x, y, w, h, c, mat="wall", angle=-48):
        g.poly(
            [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
            z,
            c,
            None,
            curve=False,
            mat=mat,
            angle=angle,
        )

    rect(-1000, -500, 3100, 1440, 183)
    for x, w, shade in [
        (-377, 490, 124),
        (152, 775, 151),
        (965, 365, 132),
        (1368, 365, 122),
    ]:
        sp = 259
        top = 51
        p = arch(x, w, sp, top, 836)
        g.poly(p, z + 1, shade, None, curve=False, mat="wall", angle=-60)
        for dx, light, W in [
            (-9, 152, 6),
            (-4, 204, 3.8),
            (0, 151, 3),
            (4, 111, 2.1),
            (8, 168, 1.2),
        ]:
            c = arch(x + dx, w - 2 * dx, sp, top + dx, 832)
            g.ln(c, z + 3, light, W, False)
        if g.formal:
            # Individual voussoir divisions fade into the graphite of the spandrel.
            for t in np.linspace(0.12, pi - 0.12, 15):
                u = x + w * 0.5 + w * 0.5 * cos(t)
                v = sp - (sp - top) * sin(t)
                g.ln(
                    [
                        (u + 4 * cos(t), v - 4 * sin(t)),
                        (u + 12 * cos(t), v - 12 * sin(t)),
                    ],
                    z + 4,
                    157,
                    0.65,
                    False,
                )
        for xx in [x - 17, x + w + 10]:
            rect(xx - 3, 259, 7, 484, 176)
            for delta, val in [(0, 141), (4, 193)]:
                g.ln([(xx + delta, 258), (xx + delta, 749)], z + 3, val, 1.4, False)
            rect(xx - 9, 252, 19, 5, 151)
            rect(xx - 12, 246, 25, 4, 194)
            rect(xx - 7, 725, 14, 13, 160)
            rect(xx - 11, 738, 22, 9, 191)
        if x == 965:
            # In the shadowed bay the double doors are shut.
            for xx in [x + 23, x + w * 0.49]:
                rect(xx, 354, w * 0.43, 385, shade - 4)
                for dy, hh in [(372, 190), (587, 125)]:
                    g.poly(
                        [
                            (xx + 14, dy),
                            (xx + w * 0.43 - 13, dy),
                            (xx + w * 0.43 - 13, dy + hh),
                            (xx + 14, dy + hh),
                        ],
                        z + 5,
                        shade - 1,
                        shade - 17,
                        0.9,
                        False,
                        mat="wood",
                        angle=85,
                    )
            g.ln([(x + w * 0.49, 352), (x + w * 0.49, 739)], z + 6, 122, 2, False)
            for xx in [x + w * 0.47, x + w * 0.51]:
                g.ln([(xx, 570), (xx - 2, 572), (xx - 2, 581), (xx, 583)],
                     z + 8, 102, 1.35)
    for y, th, c in [
        (724, 4, 144),
        (731, 9, 180),
        (744, 5, 117),
        (751, 3, 191),
        (813, 14, 151),
        (830, 4, 123),
    ]:
        rect(-700, y, 2900, th, c, "wood", 3)
    polygon(
        g,
        [(-1000, 847, -300), (2200, 847, -300), (2200, 847, 2200), (-1000, 847, 2200)],
        211,
        None,
        "floor",
        -16,
    )
    for zz in [-270, -55, 170, 395, 650, 930]:
        g.stroke(g.view([(-500, 847, zz), (2100, 847, zz)]), 182, 0.76, False)
        g.stroke(g.view([(-500, 847, zz + 4), (2100, 847, zz + 4)]), 221, 0.85, False)
    for x in range(-1200, 2300, 228):
        g.stroke(g.view([(x, 847, -300), (x, 847, 1600)]), 188, 0.85, False)


def display_cabinet(g):
    z = -202
    for x in [-71, 260]:
        g.poly(
            [(x, 774), (x + 10, 774), (x + 9, 839), (x + 3, 846), (x - 2, 843)],
            z,
            128,
            101,
            0.8,
            mat="wood",
        )
    plate(g, -90, 666, -252, 378, 113, 60, 153)
    # Turned brass pulls, paired shallow drawers and an open glass upper volume.
    for col in range(3):
        for row in range(3):
            x = -82 + col * 121
            y = 677 + row * 29
            g.poly(
                [(x, y), (x + 114, y), (x + 114, y + 25), (x, y + 25)],
                z + 13,
                143 + 3 * row,
                113,
                0.8,
                False,
                mat="wood",
                angle=7,
            )
            g.ln(
                [(x + 44, y + 9), (x + 47, y + 13), (x + 65, y + 13), (x + 68, y + 9)],
                z + 14,
                100,
                1.55,
            )
            g.ln([(x + 45, y + 8), (x + 66, y + 8)], z + 14, 178, 0.7)
    plate(g, -93, 658, -252, 382, 8, 67, 182)
    # Old shells and a sectioned shell occupy the shelf behind the fine glass edge.
    for j, (x, sc) in enumerate(
        [(-65, 0.75), (-14, 0.91), (50, 1.34), (136, 0.90), (208, 0.7)]
    ):
        cy = 650
        zz = z - 9
        t = np.linspace(0, 2 * pi, 45)

        def ring(rx, ry):
            return [(x + rx * sc * cos(a), cy - ry * sc + ry * sc * sin(a)) for a in t]

        g.poly(ring(18, 15), zz, 177 + 3 * j, 133, 0.7, False, mat="bone", angle=-31)
        if g.formal:
            pts = []
            for a in np.linspace(0, pi * 3.7, 90):
                r = (a / (pi * 3.7)) ** 1.4
                pts.append(
                    (
                        x + (14 * sc * r) * cos(a),
                        cy - 15 * sc + (11.6 * sc * r) * sin(a),
                    )
                )
            g.ln(pts, zz + 1, 126, 0.84, False)
            for a in np.linspace(0.1, 2 * pi, 20):
                g.ln(
                    [
                        (x + 12.7 * sc * cos(a), cy - 15 * sc + 9 * sc * sin(a)),
                        (
                            x + 16.8 * sc * cos(a + 0.12),
                            cy - 15 * sc + 13.6 * sc * sin(a + 0.12),
                        ),
                    ],
                    zz + 1,
                    147,
                    0.65,
                )
        g.poly(
            [(x + 15, 655), (x + 34, 655), (x + 32, 645), (x + 15, 645)],
            zz + 6,
            195,
            160,
            0.5,
            False,
            mat="flat",
        )
    for x in [-90, 91, 280]:
        g.ln([(x, 591), (x, 661)], z + 11, 116, 2.7, False)
    plate(g, -98, 590, -252, 388, 6, 67, 175)
    for x in [-55, 116]:
        g.ln([(x, 605), (x - 22, 634)], z + 14, 182, 1.3, False)
    # Low lectern independent of the case.
    x = 163
    zz = -65
    plate(g, x - 18, 839, zz - 12, 37, 4, 21, 137)
    g.tube([(x, 839, zz), (x, 684, zz)], [2.2, 2.4], 129, 104, "metal")
    polygon(
        g,
        [
            (x - 44, 681, zz - 11),
            (x + 45, 681, zz - 11),
            (x + 45, 672, zz + 23),
            (x - 44, 672, zz + 23),
        ],
        188,
        120,
        "flat",
    )
    for i in [0, 1, 2]:
        g.ln(
            [(x - 33, 678 - i * 1.8), (x + 23 - i * 6, 678 - i * 1.8)],
            zz + 2 + i * 7,
            141,
            0.5,
            False,
        )


def table(g):
    z = -75
    # Small padded tray for the newly dismounted specimen.
    for zz in [z - 56, z + 10]:
        for x in [986, 1184]:
            g.tube([(x, 713, zz), (x + 1, 836, zz)], [3.4, 2.8], 140, 100, "metal")
            g.poly(
                [(x - 4, 837), (x - 4, 844), (x, 846), (x + 5, 843), (x + 5, 836)],
                zz,
                103,
                91,
                0.6,
                mat="shoe",
            )
    plate(g, 979, 791, z - 64, 212, 5, 83, 164)
    plate(g, 976, 710, z - 69, 222, 7, 92, 169)
    for i in range(3):
        y = 705 - i * 4.2
        g.poly(
            [
                (1000, y),
                (1015, y - 3),
                (1051, y - 1),
                (1089, y - 2),
                (1125, y),
                (1131, y + 4),
                (1110, y + 6),
                (1061, y + 4),
                (1031, y + 7),
                (1001, y + 5),
            ],
            z + 11,
            202 + 4 * i,
            143,
            0.7,
            mat="cloth",
            angle=1,
        )
    for x in [1153, 1168]:
        g.ln(
            [
                (x - 5, 708),
                (x - 7, 702),
                (x - 4, 696),
                (x + 1, 694),
                (x + 6, 698),
                (x + 6, 707),
            ],
            z,
            104,
            2,
        )


def cast_shadow(g, polygons, base=173):
    # Source -> occluder -> floor, followed by a small penumbra on the floor only.
    mask = np.zeros(g.img.shape, np.uint8)
    for points in polygons:
        q = g.view([floorhit(v) for v in points])
        q = cv2.convexHull(q.astype("float32")).reshape(-1, 2)
        cv2.fillPoly(mask, [g.pts(q)], 255, cv2.LINE_AA, 4)
    mask = cv2.GaussianBlur(mask, (0, 0), max(0.7, 2.3 * g.scale))
    a = mask.astype("float32") / 255 * 0.49
    g.img[:] = np.clip(g.img * (1 - a) + (g.img.astype("float32") - 58) * a, 0, 255)


def studio_stool(g):
    for z in [-25, 44]:
        for x, s in [(449, -1), (581, 1)]:
            p = [(x, 685, z), (x + s * 20, 846, z + 6)]
            g.tube(p, [6.3, 4.5], 145 if z < 0 else 165, 99, "wood", angle=79, depth=22)
            if g.formal:
                g.stroke(
                    g.view(
                        [
                            (x - 2, 698, z + 2),
                            (x + s * 9 - 2, 767, z + 2),
                            (x + s * 17 - 2, 830, z + 5),
                        ]
                    ),
                    118,
                    0.75,
                    False,
                )
        plate(g, 438, 784, z, 156, 7, 8, 153)
    for x in [448, 588]:
        polygon(
            g,
            [(x, 740, -27), (x + 3, 752, 71), (x + 3, 758, 71), (x, 748, -27)],
            138,
            105,
            "wood",
        )
    plate(g, 479, 749, 43, 119, 8, 44, 174)
    plate(g, 433, 682, -39, 167, 12.5, 95, 184)
    if g.formal:
        for x in [447, 587]:
            g.ln([(x, 688), (x + 1.1, 689)], 56, 87, 2, False)
            g.ln([(x - 4, 788), (x - 2.5, 788.8)], 47, 91, 1.6, False)
