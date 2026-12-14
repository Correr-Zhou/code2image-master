"""Orthographic harbor and cut-glass cartoon. The palette and corners are in studio units."""

import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1000, 562.5
BASE_PITCH = 24


def arr(v):
    return np.asarray(v, dtype=float)


def mix(a, b, t):
    return np.asarray(a) * (1 - t) + np.asarray(b) * t


def bez(a, b, c, d, t):
    t = np.asarray(t)[..., None]
    return (
        (1 - t) ** 3 * arr(a)
        + 3 * (1 - t) ** 2 * t * arr(b)
        + 3 * (1 - t) * t * t * arr(c)
        + t**3 * arr(d)
    )


def curve(points, samples=42):
    pts = arr(points)
    return np.concatenate(
        [
            bez(*pts[i : i + 4], np.linspace(0, 1, samples))
            for i in range(0, len(pts) - 1, 3)
        ]
    )


def strippt(a, t):
    t = np.clip(np.asarray(t), 0, 1) * (len(a) - 1)
    i = np.minimum(np.floor(t).astype(int), len(a) - 2)
    return a[i] * (1 - (t - i))[..., None] + a[i + 1] * (t - i)[..., None]


def rgb(s):
    return tuple(bytes.fromhex(s))


def hue(a, b, t):
    return tuple(np.clip(mix(rgb(a), rgb(b), t), 0, 255).astype(int))


def world(p, h):
    p = np.atleast_2d(p)
    h = np.broadcast_to(h, len(p))
    a = math.radians(BASE_PITCH)
    return np.column_stack(
        [p[:, 0] - 500, h, (345 - p[:, 1] - h * math.cos(a)) / math.sin(a)]
    )


class Camera:
    def __init__(self, yaw=0, pitch=24, zoom=1, dx=0, dy=0):
        self.y = math.radians(yaw)
        self.p = math.radians(pitch)
        self.zoom = zoom
        self.offset = arr([500 + dx, 345 + dy])

    def __call__(self, pts):
        x, y, z = arr(pts).T
        u = x * np.cos(self.y) - z * np.sin(self.y)
        depth = z * np.cos(self.y) + x * np.sin(self.y)
        v = -np.cos(self.p) * y - np.sin(self.p) * depth
        return self.offset + self.zoom * np.stack([u, v], axis=-1)


class Window:
    def __init__(self, width):
        self.width = width
        self.k = width / W
        self.size = (width, round(H * self.k))
        self.ids = Image.new("I", self.size)
        self.draw = ImageDraw.Draw(self.ids)
        self.colors = [rgb("192844")]
        self.groups = ["sky"]
        self.marks = []

    def pane(self, coords, color, group):
        color = rgb(color) if isinstance(color, str) else tuple(color)
        i = len(self.colors)
        self.colors.append(color)
        self.groups.append(group)
        pts = np.array(coords) * self.k
        self.draw.polygon([tuple(pt) for pt in pts], fill=i)

    def raster(self):
        ids = np.asarray(self.ids)
        edge = np.zeros(ids.shape, np.uint8)
        edge[:, 1:] |= ids[:, 1:] != ids[:, :-1]
        edge[1:] |= ids[1:] != ids[:-1]
        seams = (
            Image.fromarray(edge * 255)
            .filter(ImageFilter.MaxFilter(max(3, 2 * round(self.k * 0.95) + 1)))
            .filter(ImageFilter.GaussianBlur(0.23 * self.k))
        )
        color = Image.fromarray(np.asarray(self.colors, dtype=np.uint8)[ids])
        return Image.composite(Image.new("RGB", self.size, (23, 32, 39)), color, seams)


def ribbon(win, cam, top, base, tops, bottoms, colours, group, hfrom=0, hto=0):
    # Each band uses common tweened boundaries. Individual pieces butt at those boundaries.
    for i in range(len(tops) - 1):
        n = bottoms[i]
        side = np.linspace(0, 1, n + 1)
        side[1:-1] += np.sin(np.arange(1, n) * 73.51 + i * 2.7) * (0.22 / n)
        for j in range(n):
            t = np.linspace(side[j], side[j + 1], max(12, int(230 / n)))
            up = mix(strippt(top, t), strippt(base, t), tops[i])
            down = mix(strippt(top, t), strippt(base, t), tops[i + 1])

            def project(row, f):
                h = (1 - f) * hfrom + f * hto
                return cam(world(row, h)) if cam else row

            u = project(up, tops[i])
            v = project(down, tops[i + 1])
            col = colours[i]
            vary = 0.07 + 0.2 * (0.5 + 0.5 * math.sin(i * 3.25 + j * 7.79))
            win.pane(np.vstack([u, v[::-1]]), hue(col[0], col[1], vary), group)


def canal(win, cam, x, y):
    # The opposed crests leave the center of these flowing glass fields visible.
    bounds = [
        [
            (-240, 261),
            (115, 244),
            (439, 262),
            (618, 251),
            (792, 241),
            (1005, 248),
            (1290, 233),
        ],
        [
            (-260, 304),
            (113, 257),
            (397, 284),
            (635, 260),
            (855, 235),
            (1070, 275),
            (1320, 260),
        ],
        [
            (-270, 357),
            (83, 280),
            (323, 325),
            (598, 283),
            (826, 247),
            (1023, 305),
            (1360, 280),
        ],
        [
            (-290, 383),
            (39, 374),
            (379, 347),
            (590, 317),
            (741, 290),
            (1108, 301),
            (1390, 329),
        ],
        [
            (-280, 471),
            (95, 475),
            (331, 376),
            (546, 348),
            (848, 304),
            (1060, 356),
            (1370, 380),
        ],
        [
            (-240, 563),
            (135, 582),
            (311, 451),
            (521, 396),
            (814, 319),
            (1051, 400),
            (1350, 414),
        ],
        [
            (-220, 705),
            (81, 716),
            (283, 539),
            (552, 453),
            (810, 371),
            (1066, 441),
            (1350, 470),
        ],
        [
            (-200, 845),
            (196, 839),
            (322, 678),
            (581, 535),
            (826, 431),
            (1082, 521),
            (1380, 560),
        ],
        [
            (-200, 1060),
            (306, 998),
            (469, 821),
            (654, 690),
            (830, 555),
            (1111, 591),
            (1410, 620),
        ],
    ]
    colors = [
        ("7896a0", "c2b6ac"),
        ("7d999f", "bcaba9"),
        ("75979b", "c4afa1"),
        ("689499", "baa59a"),
        ("598d99", "aab8ad"),
        ("447f8d", "91a7ad"),
        ("3e7384", "8eacac"),
        ("396879", "91acac"),
    ]
    grid = [curve(b) for b in bounds]
    for j, (top, base) in enumerate(zip(grid, grid[1:])):
        ribbon(win, cam, top, base, [0, 1], [6 if j < 4 else 5], [colors[j]], "route")


def layeredwave(win, cam, A, B, near):
    top, base = curve(A, 60), curve(B, 60)
    levels = [0, 0.075, 0.175, 0.32, 0.53, 0.76, 1.0]
    cols = (
        [
            ("d1dfca", "f0dfb9"),
            ("8cc7bf", "b4d7c5"),
            ("45aca9", "84c7b7"),
            ("168b92", "54afaa"),
            ("176978", "3c98a1"),
            ("204f6b", "537b88"),
        ]
        if near
        else [
            ("d6dec6", "fff0cf"),
            ("94bfbc", "d1d9bb"),
            ("62aaad", "97c6ba"),
            ("358d9d", "73adaa"),
            ("26738b", "549eaa"),
            ("2c5d79", "527c8b"),
        ]
    )
    for j in range(len(levels) - 1):
        n = [6, 6, 7, 8, 9, 8][j]
        splits = np.linspace(0, 1, n + 1)
        splits[1:-1] += np.sin(np.arange(1, n) * 53 + j * 2) * 0.33 / n
        for k in range(n):
            t = np.linspace(splits[k], splits[k + 1], 80)
            edges = []
            for f in levels[j : j + 2]:
                l = f + 0.085 * math.sin(np.pi * f) * np.sin(t * 2 * np.pi + f * 2.3)
                h = (1 - l) * ((22 if near else 18) * (np.sin(t * np.pi) ** 0.8))
                pts = mix(strippt(top, t), strippt(base, t), l[:, None])
                edges.append(cam(world(pts, h)))
            col = hue(*cols[j], 0.10 + 0.27 * (0.5 + 0.5 * np.cos(k * 13.8 + j)))
            win.pane(
                np.vstack([edges[0], edges[1][::-1]]), col, "near" if near else "far"
            )
    if not near:
        # At distance, combine the small crest pieces into three continuously
        # widening slates. Keep a broad luminous middle instead of a bundle of cames.
        start = 0.784
        for left, right, palette, cuts in [
            (0, 0.32, ["a5cabe", "b1cdbe"], [start, 0.913, 1]),
            (0.32, 0.79, ["489ba2", "4898a3", "64a8ac"], [start, 0.875, 0.961, 1]),
            (0.79, 1, ["356e86", "3c7c8b"], [start, 0.924, 1]),
        ]:
            for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
                t = np.linspace(a, b, 110)
                bound = []
                for f in (left, right):
                    l = f + 0.085 * math.sin(np.pi * f) * np.sin(
                        t * 2 * np.pi + f * 2.3
                    )
                    h = (1 - l) * (18 * np.sin(t * np.pi) ** 0.8)
                    pts = mix(strippt(top, t), strippt(base, t), l[:, None])
                    bound.append(cam(world(pts, h)))
                win.pane(np.vstack([bound[0], bound[1][::-1]]), palette[i], "far_taper")


def winding_sky(win, anchor):
    """Rings contract about the iron lantern, expanding into asymmetric wind panes."""
    x0, y0 = anchor
    radii = [0, 22, 43, 72, 114, 176, 249, 353, 487, 655, 850, 1160, 1700]
    colors = [
        "ffdc8a",
        "f3ba67",
        "d89669",
        "bc7976",
        "946d86",
        "6e698a",
        "566486",
        "3c5982",
        "334b74",
        "294266",
        "243753",
        "24344e",
    ]

    def arc(r, theta):
        stretch = 1.10 + 0.25 * (1 - np.cos(theta)) * 0.5
        return np.stack(
            [
                x0 + r * (stretch * np.cos(theta) + 0.31 * np.sin(theta)),
                y0
                + r * (0.70 + 0.06 * np.cos(theta * 2.1)) * np.sin(theta)
                + 0.06 * r * np.sin(theta * 2),
            ],
            axis=-1,
        )

    for ring, (r0, r1) in enumerate(zip(radii, radii[1:])):
        count = [1, 5, 6, 8, 9, 10, 11, 11, 12, 13, 13, 13][ring]
        theta = np.linspace(0, 2 * np.pi, count + 1) + 0.18 * np.sin(ring * 1.6)
        for j, (a, b) in enumerate(zip(theta, theta[1:])):
            alpha = np.linspace(a, b, 150 if ring == 0 else 42)
            outer = arc(r1, alpha)
            inner = arc(r0, alpha + 0.09 * np.sin(ring * 0.82))
            v = 0.24 + 0.18 * np.cos((a + b) / 2) + 0.13 * np.sin(ring * 7.11 + j * 8.1)
            col = hue(colors[ring], colors[min(11, ring + 1)], v)
            win.pane(np.vstack([outer, inner[::-1]]), col, "sky")


def coastal_shelf(win, cam, x, y):
    def patch(points, col):
        win.pane(cam(world(points, 0)), col, "quay")

    patch(
        [
            (-320, 254),
            (-160, 193),
            (-42, 189),
            (23, 201),
            (92, 198),
            (182, 212),
            (246, 216),
            (311, 209),
            (396, 224),
            (493, 234),
            (562, 249),
            (640, 253),
            (-320, 355),
        ],
        "535370",
    )
    patch(
        [
            (-320, 275),
            (-110, 211),
            (-15, 214),
            (33, 205),
            (97, 211),
            (133, 216),
            (164, 215),
            (224, 225),
            (271, 227),
            (347, 219),
            (404, 229),
            (479, 232),
            (535, 243),
            (594, 245),
            (647, 257),
            (-320, 321),
        ],
        "3e425c",
    )
    # A cut ledge beneath the beacon is also the upper stone course of the quay.
    patch(
        [
            (584, 254),
            (634, 248),
            (663, 237),
            (702, 236),
            (724, 226),
            (751, 227),
            (767, 220),
            (793, 217),
            (815, 223),
            (861, 215),
            (940, 195),
            (1003, 192),
            (1101, 176),
            (1270, 172),
            (1320, 299),
            (585, 292),
        ],
        "4e4c65",
    )
    patch(
        [
            (650, 254),
            (688, 239),
            (714, 241),
            (737, 231),
            (770, 228),
            (797, 222),
            (824, 228),
            (852, 222),
            (865, 224),
            (906, 215),
            (934, 218),
            (960, 208),
            (1030, 205),
            (1170, 183),
            (1200, 260),
        ],
        "434255",
    )
    patch(
        [
            (693, 248),
            (719, 238),
            (768, 230),
            (798, 229),
            (814, 232),
            (772, 237),
            (739, 239),
            (721, 245),
        ],
        "7a6a75",
    )


def beacon(win, cam, x, y):
    cos_pitch = math.cos(math.radians(BASE_PITCH))

    def project(p):
        coords = arr(p) + [x, y]
        return cam(world(coords, (y + 44 - coords[:, 1]) / cos_pitch))

    def p(pts, col, typ="tower"):
        win.pane(project(pts), col, typ)

    def pen(pts, col, width):
        win.marks.append((project(pts), rgb(col), width))

    p([(-16, 44), (-10, 41), (-6, 11), (5, 11), (12, 40), (15, 44)], "dbcab0")
    p([(1, 11), (6, 11), (12, 40), (15, 44), (5, 43)], "ac8a82")
    p([(-2, 43), (-2, 37), (0, 35), (2, 37), (2, 43)], "483e4c")
    p([(-9, 9), (-11, 5), (10, 5), (9, 9), (6, 12), (-6, 12)], "605665")
    p([(-8, 5), (-7, -6), (7, -6), (8, 5)], "ffdf83", "lamp")
    p(
        [(-11, -6), (-8, -9), (-4, -11), (0, -15), (3, -11), (7, -10), (11, -6)],
        "4e4654",
    )
    pen([(-10, 4), (-10, 0), (-8, 0)], "493f4b", 0.8)
    pen([(9, 4), (10, 0), (8, 0)], "493f4b", 0.8)
    pen([(0, -13), (0, -18)], "49424e", 1.1)


def sailing_boat(win, cam, x, y, scale):
    # Cloth and rigging share tack, head and clew; the curved seams open with the leech.
    def project(pts, hull=False):
        pts = arr(pts)
        p = pts * scale + [x, y]
        h = np.maximum(0, (-pts[:, 1] - 0.16 * pts[:, 0]) * scale)
        if hull:
            h = np.maximum(0, h * 0.48 + (11 - 0.12 * pts[:, 0]) * scale * 0.15)
        return cam(world(p, h))

    def patch(pts, col, g="boat", smooth=False, hull=False):
        p = curve(pts) if smooth else arr(pts)
        win.pane(project(p, hull), col, g)

    def pen(pts, col, width, smooth=False):
        win.marks.append((project(curve(pts) if smooth else pts), rgb(col), width))

    # Pennant sewn to the masthead with a small fold in the tail.
    patch(
        [
            (-17, -145),
            (-31, -154),
            (-43, -137),
            (-65, -143),
            (-54, -133),
            (-38, -138),
            (-27, -140),
            (-22, -141),
            (-19, -139),
            (-17, -139),
        ],
        "bb605b",
        "pennant",
        True,
    )
    patch([(-17, -16), (-17, -148), (-13, -149), (-12, -15)], "6b5051")
    # Sweeping radial panels of the gaff sail.
    top = curve([(-18, -131), (-31, -138), (-54, -127), (-67, -112)])
    bottom = curve([(-16, -42), (-37, -33), (-72, -23), (-105, -30)])
    seams = [0, 0.38, 0.70, 1]
    for i, (a, b) in enumerate(zip(seams, seams[1:])):

        def edge(t):
            start, end = strippt(top, t), strippt(bottom, t)
            bulge = 7 * t + 3
            return bez(
                start,
                start + [-bulge * 0.6, 25],
                end + [bulge, -21],
                end,
                np.linspace(0, 1, 68),
            )

        us = np.linspace(a, b, 44)
        contour = np.vstack(
            [strippt(top, us), edge(b), strippt(bottom, us[::-1]), edge(a)[::-1]]
        )
        win.pane(project(contour), ["f5dab7", "eaccaa", "dba98e"][i], "sail")
    # A narrow shallow reef band extends the tension of the foot without another closed came.
    pen([(-99, -32), (-69, -30), (-43, -34), (-19, -43)], "a28272", 0.95, True)
    # Inner and outer faces of the lapped jib; the stay itself runs freely onward to the bowsprit.
    a = curve([(-9, -121), (8, -90), (31, -54), (55, -38)])
    b = curve([(-9, -121), (-3, -90), (-2, -61), (-5, -35)])
    middle = a * 0.42 + b * 0.58
    middle[:, 0] += 2.7 * np.sin(np.linspace(0, np.pi, len(a)))
    foot = curve([tuple(a[-1]), (42, -34), (32, -32), tuple(middle[-1])])
    win.pane(project(np.vstack([a, foot, middle[::-1]])), "f3d9ae", "sail")
    foot = curve([tuple(middle[-1]), (15, -31), (3, -32), tuple(b[-1])])
    win.pane(project(np.vstack([middle, foot, b[::-1]])), "f6e4ba", "sail")
    pen([(-11, -134), (12, -98), (42, -57), (69, -32)], "52474d", 1.17, True)
    pen([(-68, -111), (-51, -130), (-26, -139), (-15, -136)], "695450", 2.1, True)
    pen([(-106, -28), (-67, -25), (-33, -34), (-15, -40)], "71524a", 2.0, True)
    # Bows, raised sheer and stern are cut in the same coordinates as the waterline.
    patch(
        [
            (-88, -22),
            (-64, -10),
            (-35, -12),
            (-12, -16),
            (18, -20),
            (49, -25),
            (77, -38),
            (64, -18),
            (31, -2),
            (0, 4),
            (-32, 12),
            (-74, 7),
            (-88, -22),
        ],
        "813f46",
        "hull",
        True,
        True,
    )
    patch(
        [
            (-79, -15),
            (-61, -7),
            (-25, -3),
            (-8, -6),
            (12, -8),
            (41, -17),
            (64, -26),
            (37, -10),
            (7, 2),
            (-22, 5),
            (-49, 7),
            (-70, 1),
            (-79, -15),
        ],
        "a75850",
        "hull",
        True,
        True,
    )
    patch(
        [
            (-88, -22),
            (-57, -12),
            (-22, -11),
            (2, -16),
            (32, -22),
            (56, -28),
            (77, -38),
            (49, -21),
            (18, -14),
            (-10, -9),
            (-44, -3),
            (-70, -10),
            (-88, -22),
        ],
        "d29a74",
        "hull",
        True,
        True,
    )
    patch(
        [(-28, -12), (-25, -21), (-10, -25), (7, -23), (14, -17), (0, -15), (-28, -12)],
        "785c57",
        "hull",
        False,
        True,
    )
    patch(
        [(-26, -21), (-11, -26), (5, -25), (8, -23), (-11, -23), (-26, -19)],
        "c4a58e",
        "hull",
        False,
        True,
    )
    pen([(-83, -20), (-67, -14)], "56474b", 1.3)


def wakes(win, cam, x, y, scale):
    """Three long pale wakes taper aft of the transom, echoing the boat's bearing."""

    def p(points, col):
        win.marks.append((cam(world(curve(points), 0)), rgb(col), 1.3))

    p(
        [
            (x - 75 * scale, y + 2),
            (287, 426),
            (222, 457),
            (150, 463),
            (220, 453),
            (280, 422),
            (x - 75 * scale, y + 2),
        ],
        "8fa9a2",
    )
    p(
        [
            (x - 46 * scale, y + 15),
            (316, 426),
            (297, 443),
            (266, 447),
            (306, 436),
            (322, 428),
            (x - 46 * scale, y + 15),
        ],
        "9cb1a6",
    )


def glass_cartoon(parameters, width):
    cam = Camera(*parameters["camera"])
    win = Window(width)
    x, y = parameters["beacon"]
    height = 44 / math.cos(math.radians(BASE_PITCH))
    pos = world([[x, y]], height)
    lp = cam(pos)[0]
    winding_sky(win, lp)
    coastal_shelf(win, cam, x, y)
    canal(win, cam, x, y)
    # Break up the near-side mirror image of the lantern at the water plane.
    reflected = pos.copy()
    reflected[0, 1] *= -1
    glint = cam(reflected)[0]
    coast = cam(world([[x, y + 71]], 0))[0]
    for off, frac, half, col in [
        (-6, 0.19, 5, "e0b585"),
        (3, 0.58, 11, "d3aa8c"),
        (-12, 0.93, 15, "c6a993"),
        (7, 1.78, 26, "ad9b97"),
        (-13, 2.45, 20, "a59d98"),
    ]:
        sx, sy = mix(coast, glint, frac) + [off, 0]
        p = curve(
            [
                (sx - half, sy + 1),
                (sx - 0.40 * half, sy - 0.9),
                (sx + 0.52 * half, sy + 0.4),
                (sx + half, sy - 1.6),
                (sx + 0.36 * half, sy + 2),
                (sx - 0.40 * half, sy + 2.2),
                (sx - half, sy + 1),
            ]
        )
        # Short flashes are surface colour within the water pieces.
        win.marks.append((p, rgb(col), 2.8 if frac < 1 else 3.7))
    beacon(win, cam, x, y)
    # The lower boundary of each crest unfolds into a different gesture than its curling lip.
    A = [
        (-250, 378),
        (-65, 338),
        (67, 139),
        (163, 147),
        (216, 146),
        (248, 178),
        (236, 201),
        (230, 212),
        (216, 218),
        (215, 205),
        (207, 221),
        (232, 237),
        (263, 244),
        (387, 293),
        (571, 289),
        (712, 249),
    ]
    B = [
        (-250, 482),
        (-24, 419),
        (100, 258),
        (180, 253),
        (219, 250),
        (238, 257),
        (244, 258),
        (246, 259),
        (251, 261),
        (254, 262),
        (255, 262),
        (262, 264),
        (268, 265),
        (391, 315),
        (570, 309),
        (712, 249),
    ]
    layeredwave(win, cam, A, B, False)
    wakes(win, cam, *parameters["boat"])
    sailing_boat(win, cam, *parameters["boat"])
    A = [
        (-250, 666),
        (78, 660),
        (337, 603),
        (547, 488),
        (666, 422),
        (715, 324),
        (825, 295),
        (882, 279),
        (939, 283),
        (949, 311),
        (956, 327),
        (948, 341),
        (935, 340),
        (947, 331),
        (980, 331),
        (1010, 327),
        (1135, 315),
        (1212, 302),
        (1380, 299),
    ]
    B = [
        (-250, 809),
        (88, 777),
        (399, 695),
        (601, 609),
        (742, 550),
        (808, 459),
        (901, 420),
        (970, 393),
        (1010, 389),
        (1035, 386),
        (1046, 386),
        (1050, 386),
        (1055, 386),
        (1059, 386),
        (1074, 385),
        (1085, 384),
        (1226, 368),
        (1298, 354),
        (1410, 354),
    ]
    apron = curve(B, 60)
    ribbon(
        win,
        cam,
        apron,
        apron + [3, 570],
        [0, 0.31, 1],
        [6, 6],
        [("29455f", "597688"), ("253c58", "4d6e82")],
        "near",
    )
    layeredwave(win, cam, A, B, True)
    return win, lp
