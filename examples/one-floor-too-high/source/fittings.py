"""Individual architectural fittings and still-life objects, in local drawing units."""

from drawing import *

pal = P["palette"]


def moulding(x, y, w, h, base, deep, light):
    # Recessed field with a light return on the lower and right edges.
    box(x, y, w, h, deep, ink, 1.0)
    poly(
        [
            (x + 3, y + 3),
            (x + w - 3, y + 3),
            (x + w - 3, y + h - 3),
            (x + 3, y + h - 3),
        ],
        base,
        "none",
    )
    path(f"M{x+1},{y+h-1} h{w-2} v{-h+2}", "none", light, 1.45)
    path(f"M{x+3},{y+h-4} v{-h+7} h{w-6}", "none", "#637d73", 0.85)


def rosette(x, y, r):
    oval(x, y, r, r, "#b78d59", ink, 0.9)
    oval(x - 0.3, y - 0.5, r * 0.70, r * 0.70, "#e7cb87", ink, 0.75)


def doors(opened):
    # Thick painted surrounds. The left relief and the right shaded rabbet are separate visible profiles.
    path("M-65,0 V-216 Q-64,-219 -61,-219 H61 L65,-215 V0 H52 V-207 H-51 V0 Z", "#c4aa82")
    path("M-61,0 V-215 H61 V0 H55 V-209 H-55 V0 Z", "#ead7b1", ink, 1.1)
    path("M-58,0 V-212 H58 V0", "none", "#b19978", 1.05)
    path("M-65,-215 H65 L67,-219 H-67 Z", "#e6d3ac", ink, 1.05)
    for side in [-1, 1]:
        x = -66 if side < 0 else 53
        box(x, -22, 13, 22, "#c7b28c", ink, 1.1)
        line([(x + 2, -19), (x + 11, -19)], "#eddbb8", 1.1)
    if opened:
        box(-51, -207, 102, 207, "#5d645b")
        # Warm room visible through the opening. The casement and interior molding share its framing.
        box(-49, -204, 97, 117, "#b09979", "none")
        for i in range(-40, 48, 13):
            line([(i, -202), (i, -89)], "#bba98b", 1.6)
        box(-50, -90, 99, 5, "#dac49b", ink, 1.0)
        poly([(-48, -27), (47, -36), (50, 0), (-51, 0)], "#8d7c66", ink, 1)
        grp("inside-picture", "translate(1 -166) rotate(-2)")
        box(0, 0, 32, 39, "#887259", ink, 1.2)
        box(3, 3, 26, 33, "#e8d8af", ink, 0.8)
        box(6, 7, 20, 24, "#a9bdb0", "none")
        path("M6,27 L14,18 19,23 23,19 26,23 V31 H6 Z", "#7b8f81", "none")
        oval(12, 13, 3, 3, "#e6c997", "none")
        end()
        # Inside face of a partly open paneled door. The narrow edge shows its thickness.
        poly([(-51, -207), (-14, -190), (-14, -6), (-51, 0)], "#749b90")
        poly([(-14, -190), (-10, -189), (-10, -7), (-14, -6)], "#516e66")
        poly([(-45, -190), (-20, -179), (-20, -106), (-45, -110)], "#a1b6a1", ink, 1)
        path("M-42,-185 L-23,-177 -23,-110 -42,-113 Z", "none", "#657f73", 1)
        poly([(-45, -90), (-20, -88), (-20, -20), (-45, -17)], "#87a693", ink, 1)
        path("M-42,-85 L-23,-84 -23,-23 -42,-21 Z", "none", "#647f74", 1)
        path("M-23,-104 L-18,-103 -18,-85 -23,-86 Z", "#c9ae79", ink, 1)
        oval(-18.4, -98.5, 3, 2.9, "#ddc18b", ink, 0.9)
        line([(-17.5, -99), (-12, -100)], ink, 2.3)
        for y in [-178, -42]:
            box(-50.5, y, 2, 9, "#adab8e", ink, 0.65)
    else:
        box(-51, -207, 102, 207, pal["door"])
        moulding(-41, -194, 82, 96, "#9db9ac", "#6d8e83", "#cfceb0")
        # Shaped heads of the two panels.
        path(
            "M-36,-104 V-178 Q-23,-178 -21,-187 H21 Q22,-178 36,-178 V-104 Z",
            "#a6bfb0",
            ink,
            1.0,
        )
        for x in [-40, 3]:
            moulding(x, -77, 37, 62, "#8eafa2", "#6d8c82", "#c2c7a9")
        rosette(0, -145, 2.5)
        oval(0, -145, 1, 1, ink, "none")
        box(-22, -90, 44, 6, "#c19d64", ink, 1.0)
        path("M-19,-87 H19", "none", "#685943", 1.2)
        path("M-46,-115 Q-43,-118 -40,-115 V-95 Q-43,-93 -46,-95 Z", "#be9c64", ink, 0.9)
        rosette(-43, -109, 3.6)
        oval(-43, -100, 1.15, 1.5, "#625747", "none")
    path("M-52,0 L52,0 56,2 -55,2 Z", "#9e8970", ink, 0.9)


def sash():
    # All scenery is original native geometry, contained within the arch opening.
    outer = "M-70,0 V-106 A70,60 0 0 1 70,-106 V0 Z"
    inner = "M-58,-8 V-106 A58,48 0 0 1 58,-106 V-8 Z"
    path(outer, "#d4c3a3", ink, 1.2)
    parts.append(
        '<defs><clipPath id="window-opening"><path d="'
        + inner
        + '"/></clipPath></defs><g clip-path="url(#window-opening)">'
    )
    box(-68, -162, 136, 164, "#c3d9ce", "none")
    path(
        "M-65,-104 Q-57,-111 -46,-108 Q-39,-120 -27,-113 Q-19,-113 -16,-107 Q-8,-109 -4,-103 Z M28,-129 Q34,-135 40,-132 Q48,-139 55,-131 Q64,-132 69,-126 Z",
        "#e4e9d4",
        "none",
    )
    path(
        "M-62,-65 L-50,-65 -50,-79 -29,-79 -29,-86 -21,-86 -21,-79 2,-79 2,-66 17,-66 18,-80 34,-80 34,-91 44,-91 44,-83 65,-83 V-1 H-62 Z",
        "#aec1b5",
        "none",
    )
    # Zinc roofs, chimneys and two dormers, with softer ink than the frame.
    roofline = "#81968e"
    poly([(-65, -47), (-58, -75), (-18, -78), (-8, -52)], "#9db2ab", roofline, 1.05)
    poly([(-63, -47), (-9, -52), (-9, -5), (-63, -5)], "#d8cdb1", roofline, 1)
    poly([(-22, -49), (16, -47), (51, -51), (51, -4), (-22, -4)], "#e0d4b4", roofline, 1)
    poly(
        [(-24, -50), (-11, -76), (33, -80), (52, -51), (16, -46)],
        "#9cafaa",
        roofline,
        1,
    )
    for x, y in [(-42, -76), (13, -78), (20, -79), (45, -63)]:
        box(x, y - 12, 4.5, 12, "#c3b29c", roofline, 0.85)
        box(x - 0.8, y - 13, 6, 2.8, "#b9a28e", roofline, 0.7)
    for x, y in [(-46, -57), (-4, -60), (21, -63)]:
        poly(
            [(x - 6, y), (x, y - 7), (x + 6, y - 1), (x + 5, y + 7), (x - 5, y + 7)],
            "#d7d1b5",
            roofline,
            0.8,
        )
        path(f"M{x-7},{y} l7,-8 7,7", "none", roofline, 1.4)
        box(x - 2.5, y, 5, 5.2, "#98aaa1", roofline, 0.7)
    for x in [-55, -38, -18, 0, 17, 36, 54]:
        box(x, -36, 5, 10, "#acb6a7", roofline, 0.6)
    path(
        "M-32,-3 Q-37,-12 -27,-15 Q-28,-24 -17,-25 Q-16,-33 -5,-29 Q3,-35 8,-24 Q21,-30 25,-19 Q35,-20 39,-10 Q45,-7 43,-1 Z",
        "#9cb59e",
        "#879e8d",
        0.9,
    )
    end()
    path(inner, "none", "#617574", 2.0)
    path("M-64,-4 V-106 A64,54 0 0 1 64,-106 V-4", "none", "#efe1c1", 3.2)
    # Hinged casements and the fanlight. Fan muntins radiate from the meeting rail.
    box(-58, -106, 116, 4, "#e9dbb9", ink, 1)
    for x in [-56, 2]:
        box(x, -101, 54, 91, "none", "#617a74", 2)
        box(x + 1.7, -99, 50.5, 87.5, "none", "#dfd8b5", 1.55)
    for x, y in [(-42, -140), (0, -154), (42, -140)]:
        path(f"M0,-106 L{x},{y}", "none", "#6f827a", 2.8)
        path(f"M0,-106 L{x},{y}", "none", "#d9d3af", 1.35)
    box(-2, -101, 4, 92, "#e1d9b9", ink, 0.95)
    box(-57, -63, 114, 3.1, "#e2dbbb", ink, 0.85)
    path("M2,-59 V-52 L7,-53", "none", ink, 1.7)
    for side in [-1, 1]:
        x = side * 71
        path(f"M{x},-108 h{side*-11} l{side*1},-5 h{side*10} Z", "#e7d4af", ink, 0.8)
    path("M-7,-167 L7,-167 5,-157 -5,-157 Z", "#e8d4ae", ink, 0.85)
    path("M-74,0 L74,0 78,3 74,7 -74,7 -78,3 Z", "#e8d7b2", ink, 1.2)
    path("M-75,3 H75", "none", "#a8997b", 0.9)


def bicycle():
    """Parked in the lower hall. Local origin is the rear tire contact patch."""
    rim = "#c9cdc0"
    contour = "#5a6862"
    rubber = "#586560"
    frame = "#718e88"
    rear = (0, -34.5)
    front = (113, -34.5)
    for wx, wy in [rear, front]:
        oval(wx, wy, 34.3, 34.3, "none", contour, 3.8)
        oval(wx, wy, 32.8, 32.8, "none", "#adb3a5", 2.45)
        oval(wx, wy, 30.9, 30.9, "none", contour, 0.9)
        for k in range(20):
            t = tau * k / 20 + 0.06
            a = t + (0.94 if k % 2 == 0 else -0.94)
            line(
                [
                    (wx + 2.7 * cos(a), wy + 2.7 * sin(a)),
                    (wx + 30.5 * cos(t), wy + 30.5 * sin(t)),
                ],
                "#96a297",
                0.64,
            )
        oval(wx, wy, 3.2, 3.2, "#c6c8b7", contour, 1)

    def tube(d, w=3, c=frame):
        path(d, "none", contour, w + 1.5)
        path(d, "none", c, w)

    # The rear triangle, cranks, fork and front mudguard remain legible through the open frame.
    tube("M0,-34.5 L38,-82 58,-28 Z", 2.7)
    tube("M38,-82 L92,-85 58,-28 39,-80", 3.1)
    tube("M90,-89 L95,-77 Q99,-54 113,-34.5", 2.8)
    tube("M42,-74 L32,-92", 2, "#b2b9af")
    path(
        "M19,-94 Q24,-98 32,-95 Q37,-93 46,-93 Q48,-91 44,-90 Q32,-89 23,-90 Q17,-89 19,-94 Z",
        "#776957",
        contour,
        1.4,
    )
    tube("M92,-85 L88,-97 96,-101 110,-99", 1.8, "#c1c6b8")
    path(
        "M105,-100 Q115,-101 117,-95 Q119,-88 113,-85 Q109,-84 106,-87",
        "none",
        contour,
        3.8,
    )
    path("M109,-100 Q117,-101 117,-94 Q116,-88 111,-88", "none", "#958a72", 2.5)
    path("M107,-98 Q104,-91 99,-90 Q89,-88 93,-77", "none", contour, 0.85)
    path(
        "M-32,-52 Q-16,-79 10,-72 Q23,-69 28,-60 M88,-63 Q115,-83 139,-60",
        "none",
        contour,
        1.9,
    )
    tube("M-28,-77 L13,-77 M-24,-76 L0,-34 M12,-76 L0,-34", 1.35, "#9da999")
    oval(58, -28, 8, 8, "#a4afa1", contour, 1.1)
    oval(58, -28, 5.4, 5.4, "none", contour, 1.05)
    path("M-.6,-38.5 L56,-35.7 M-.6,-30.8 L56,-20.5", "none", contour, 1)
    tube("M58,-28 L64,-18", 1.6, "#bbbca9")
    path("M59,-17 H69", "none", contour, 2.7)
    path("M56,-28 L48,-40 41,-40", "none", contour, 1.8)
    path("M50,-25 L39,-1 35,-1", "none", contour, 1.7)
    # Lamp and reflector at opposite ends.
    path("M104,-78 L108,-83 Q114,-84 115,-78 Q111,-75 106,-76 Z", "#d0c9aa", contour, 1)
    box(-29, -73, 4, 5, "#a18b73", contour, 0.8)
