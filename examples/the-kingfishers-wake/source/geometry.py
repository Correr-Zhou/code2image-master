"""Hand-drawn kingfisher geometry, in nominal view units; +Z points toward the viewer."""

import math
import numpy as np


def bez(p0, p1, p2, p3, t):
    t = np.asarray(t)[..., None]
    return (
        (1 - t) ** 3 * p0
        + 3 * (1 - t) ** 2 * t * p1
        + 3 * (1 - t) * t * t * p2
        + t**3 * p3
    )


def contour(start, segments):
    pts = [np.array(start, float)]
    for x1, y1, x2, y2, x3, y3 in segments:
        pts.extend(
            bez(
                pts[-1],
                np.array([x1, y1]),
                np.array([x2, y2]),
                np.array([x3, y3]),
                np.arange(1, 18) / 17,
            )
        )
    return np.array(pts)


def oval(x, y, rx, ry, angle=0, n=80):
    t = np.arange(n) * 2 * math.pi / n
    a = math.radians(angle)
    u, v = np.cos(t) * rx, np.sin(t) * ry
    return np.c_[
        x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)
    ]


class Camera:
    def __init__(self, yaw=0, elev=13, scale=1.14, dx=0, dy=0):
        self.yaw, self.elev, self.scale, self.dx, self.dy = yaw, elev, scale, dx, dy

    def project(self, p, z=0):
        p = np.asarray(p)
        base = math.radians(13)
        a = math.radians(self.yaw)
        b = math.radians(self.elev)
        x = p[..., 0] - 450
        y = (258 - p[..., 1] + np.asarray(z) * math.sin(base)) / math.cos(base)
        xp = x * math.cos(a) - z * math.sin(a)
        zp = x * math.sin(a) + z * math.cos(a)
        return np.stack(
            np.broadcast_arrays(
                475 + self.dx + self.scale * xp,
                261 + self.dy + self.scale * (-y * math.cos(b) + zp * math.sin(b)),
            ),
            axis=-1,
        )

    def water(self, r, angles, center):
        x, y = center
        z = r * np.sin(angles)
        return self.project(
            np.c_[x + r * np.cos(angles), y + z * math.sin(math.radians(13))], z
        )


def feather_geom(root, tip, bend, width, asym=0.50):
    root, tip = np.array(root), np.array(tip)
    v = tip - root
    axis = v / np.linalg.norm(v)
    side = np.array([-axis[1], axis[0]])
    t = np.linspace(0, 1, 69)
    c = root + v * t[:, None] + side * (np.sin(np.pi * t) * bend)[:, None]
    deriv = v + side * (np.cos(np.pi * t) * np.pi * bend)[:, None]
    n = np.c_[-deriv[:, 1], deriv[:, 0]] / np.linalg.norm(deriv, axis=1)[:, None]
    spread = width * np.sin(np.pi * t) ** 0.64 * (0.79 + 0.42 * t)
    left = c + n * (spread * asym)[:, None]
    right = c - n * (spread * (1 - asym))[:, None]
    return c, left, right


class Bird:
    def __init__(self):
        self.parts = []

    def path(self, k, c, z, start, segments, direction=(1, -0.1), **data):
        self.parts.append(
            dict(
                name=k,
                color=c,
                z=z,
                xy=contour(start, segments),
                kind="patch",
                direction=direction,
                **data
            )
        )

    def shape(self, k, c, z, points, direction=(1, 0), **data):
        self.parts.append(
            dict(
                name=k,
                color=c,
                z=z,
                xy=np.asarray(points),
                kind="patch",
                direction=direction,
                **data
            )
        )

    def feather(self, k, col, z, root, tip, bend, width, asym=0.53, **data):
        c, l, r = feather_geom(root, tip, bend, width, asym)
        self.parts.append(
            dict(
                name=k,
                color=col,
                z=z,
                xy=np.vstack((l, r[::-1])),
                kind="feather",
                axis=c,
                left=l,
                right=r,
                **data
            )
        )


# Each visible vane is drawn from an independently placed root and tip.
NEAR_TIPS = [
    (303, 58),
    (276, 56),
    (252, 64),
    (230, 77),
    (210, 95),
    (198, 117),
    (207, 141),
    (220, 162),
    (242, 185),
    (267, 206),
    (295, 224),
    (327, 240),
    (359, 252),
    (392, 265),
    (419, 278),
]
FAR_TIPS = [
    (629, 90),
    (615, 80),
    (600, 79),
    (583, 85),
    (569, 96),
    (554, 109),
    (542, 127),
    (530, 146),
    (518, 167),
    (506, 186),
    (498, 206),
    (488, 227),
]


def build_bird():
    b = Bird()
    # A curved wrist and a run of asymmetric flight feathers, from the far surface forwards.
    for i, tip in reversed(list(enumerate(FAR_TIPS))):
        t = i / (len(FAR_TIPS) - 1)
        r = (533 - 57 * t, 185 + 79 * t)
        z = -45 - 15 * (1 - t)
        b.feather(
            "far flight",
            ["#4b8895", "#37798c", "#366e87", "#3d718e"][i % 4],
            z,
            r,
            tip,
            5,
            17 + 18 * t,
            0.48,
        )
    b.path(
        "far wing mantle",
        "#337b89",
        -32,
        (466, 270),
        [
            (475, 249, 499, 209, 515, 188),
            (539, 154, 568, 125, 601, 102),
            (579, 142, 566, 164, 548, 190),
            (521, 229, 505, 252, 480, 278),
        ],
        (0.7, -1),
    )
    for i in range(11):
        t = i / 10
        r = (486 + 76 * t, 242 - 109 * t)
        b.feather(
            "far covert",
            "#4b96a0",
            -31,
            r,
            (r[0] - 7 - 5 * t, r[1] - 27 - 7 * t),
            1,
            11,
            0.45,
        )
    for i in range(6):
        b.feather(
            "tail",
            ["#225c72", "#257689", "#398f9f", "#24677e", "#32879a", "#3d99a4"][i],
            1,
            (433 + 3 * i, 310 + 2 * i),
            (348 + 3.6 * i, 356 + 2.4 * i),
            -1,
            15,
            0.55,
        )
    b.path(
        "flank",
        "#af5022",
        3,
        (396, 329),
        [
            (407, 311, 425, 283, 464, 263),
            (480, 247, 494, 243, 512, 243),
            (529, 240, 554, 241, 554, 257),
            (552, 278, 529, 309, 499, 326),
            (474, 343, 429, 351, 396, 337),
        ],
        (0.65, 0.77),
    )
    b.path(
        "breast",
        "#e28c37",
        6,
        (423, 329),
        [
            (435, 309, 464, 280, 493, 263),
            (512, 253, 535, 254, 552, 248),
            (551, 277, 528, 305, 503, 321),
            (478, 336, 453, 341, 424, 338),
        ],
        (-0.85, 0.7),
    )
    b.path(
        "belly sunlight",
        "#efa64b",
        7,
        (469, 323),
        [
            (485, 300, 505, 280, 539, 267),
            (536, 285, 520, 308, 501, 318),
            (482, 330, 462, 335, 450, 336),
        ],
        (-0.7, 0.8),
    )
    b.path(
        "back",
        "#177f91",
        8,
        (376, 340),
        [
            (384, 323, 402, 302, 427, 280),
            (446, 262, 467, 246, 487, 236),
            (490, 243, 482, 264, 466, 282),
            (448, 304, 409, 330, 378, 345),
        ],
        (-0.84, 0.56),
    )
    b.path(
        "rump light",
        "#45c9c9",
        9,
        (377, 337),
        [
            (394, 313, 416, 290, 449, 271),
            (444, 282, 423, 307, 406, 318),
            (392, 329, 384, 335, 375, 342),
        ],
        (-0.75, 0.7),
    )
    # The large head carries small, connected bands rather than a circular icon.
    b.path(
        "crown",
        "#21677c",
        10,
        (461, 255),
        [
            (472, 245, 472, 231, 483, 219),
            (497, 201, 516, 198, 534, 201),
            (546, 203, 555, 208, 561, 215),
            (566, 220, 570, 225, 572, 231),
            (557, 240, 549, 252, 534, 260),
            (511, 270, 480, 270, 460, 263),
        ],
        (0.87, -0.35),
    )
    b.path(
        "bib",
        "#f2dfb6",
        12,
        (491, 259),
        [
            (510, 251, 534, 240, 557, 236),
            (563, 236, 563, 245, 553, 256),
            (542, 263, 536, 271, 522, 279),
            (514, 282, 507, 280, 497, 280),
        ],
        (0.83, -0.6),
    )
    b.path(
        "nape blaze",
        "#ede7ca",
        12,
        (464, 253),
        [
            (469, 248, 476, 243, 488, 237),
            (493, 239, 496, 240, 500, 243),
            (497, 251, 482, 259, 466, 263),
        ],
        (-1, 0.45),
    )
    b.path(
        "ear",
        "#cc6d2e",
        13,
        (483, 239),
        [
            (491, 230, 505, 227, 522, 227),
            (534, 227, 540, 230, 540, 234),
            (532, 244, 516, 253, 501, 255),
            (494, 253, 486, 247, 483, 239),
        ],
        (-0.94, 0.35),
    )
    b.path(
        "cheek blue",
        "#248999",
        14,
        (475, 264),
        [
            (492, 259, 511, 249, 524, 242),
            (541, 233, 553, 227, 566, 226),
            (565, 232, 560, 237, 552, 240),
            (525, 250, 507, 265, 481, 271),
        ],
        (-0.90, 0.42),
    )
    b.path(
        "eye stripe",
        "#143747",
        15,
        (506, 228),
        [
            (520, 218, 539, 215, 550, 219),
            (558, 221, 563, 223, 570, 226),
            (564, 232, 553, 232, 545, 231),
            (535, 228, 522, 233, 512, 236),
        ],
        (0.98, -0.12),
    )
    b.path(
        "lore blaze",
        "#f5ead3",
        15,
        (549, 218),
        [
            (554, 217, 559, 218, 563, 221),
            (566, 223, 566, 225, 565, 226),
            (559, 225, 555, 222, 549, 221),
        ],
        (1, 0.24),
    )
    b.shape("eye ring", "#ba9d67", 17, oval(540.4, 223.7, 5.0, 4.5, -13))
    b.shape("eye", "#0c2029", 18, oval(540.6, 223.4, 4.25, 4.1))
    b.shape("eye light", "#fff9e3", 20, oval(541.8, 221.9, 1.05, 0.91))
    # Two surfaces of the bill cross the grip at different depths.
    b.path(
        "lower mandible",
        "#7e665a",
        15,
        (560, 234),
        [
            (579, 229, 611, 222, 638, 219),
            (653, 217, 668, 215, 677, 214),
            (654, 220, 602, 232, 566, 239),
        ],
        (1, -0.19),
    )
    # Fish spine crosses the bill well out from the face.
    b.path(
        "caudal fin",
        "#8ea9a5",
        18,
        (631, 205),
        [
            (628, 199, 619, 193, 618, 183),
            (625, 186, 630, 188, 634, 192),
            (635, 186, 638, 182, 642, 179),
            (643, 192, 637, 199, 636, 204),
        ],
        (0.2, 1),
    )
    b.path(
        "fish dorsal",
        "#819a9f",
        18,
        (636, 210),
        [
            (641, 206, 642, 202, 643, 200),
            (647, 204, 648, 215, 647, 222),
            (645, 222, 642, 217, 636, 210),
        ],
        (0.2, 1),
    )
    b.path(
        "fish",
        "#a6beba",
        19,
        (630, 201),
        [
            (630, 205, 630, 212, 632, 221),
            (632, 232, 635, 244, 643, 249),
            (649, 249, 654, 245, 653, 238),
            (654, 224, 646, 212, 636, 204),
            (635, 202, 634, 200, 633, 199),
        ],
        (0.86, -0.5),
    )
    b.path(
        "fish flank",
        "#e3e1cb",
        20,
        (633, 211),
        [
            (633, 221, 637, 237, 646, 244),
            (649, 246, 652, 243, 653, 240),
            (650, 249, 645, 252, 640, 248),
            (634, 244, 630, 226, 631, 214),
        ],
        (0.84, -0.55),
    )
    b.shape("fish eye", "#233a44", 21, oval(647.9, 241.3, 1.55, 1.75))
    b.path(
        "upper mandible",
        "#233c4c",
        23,
        (558, 226),
        [
            (580, 224, 609, 221, 632, 218),
            (647, 216, 668, 214, 677, 213.8),
            (652, 219, 620, 225, 589, 231),
            (576, 234, 567, 235, 558, 234),
        ],
        (1, -0.14),
    )
    # The near wing is last at the shoulder; root and body contours remain connected.
    primary = [
        "#29536d",
        "#315c79",
        "#3b6882",
        "#315b79",
        "#335775",
        "#3a6883",
        "#42768d",
    ]
    for i, tip in reversed(list(enumerate(NEAR_TIPS))):
        t = i / 14
        r = (389 + 71 * t**1.7, 150 + 133 * t**1.53)
        b.feather(
            "near flight",
            primary[i % 7],
            25,
            r,
            tip,
            -5 + 8 * t,
            24 + 17 * math.sin(t * math.pi),
            0.61,
        )
    b.path(
        "wing arm",
        "#1f7788",
        27,
        (470, 282),
        [
            (454, 288, 430, 273, 409, 249),
            (379, 219, 351, 182, 327, 148),
            (309, 123, 298, 96, 281, 72),
            (310, 78, 337, 101, 365, 127),
            (387, 146, 404, 157, 422, 175),
            (448, 197, 467, 222, 479, 250),
            (482, 267, 478, 277, 470, 282),
        ],
        (-0.65, -0.8),
    )
    for i in range(15):
        t = i / 14
        r = (319 + 145 * t, 109 + 148 * t**1.16)
        tip = (r[0] - (37 + 20 * math.sin(math.pi * t)), r[1] - 7 + 18 * t)
        b.feather(
            "greater covert",
            ["#267789", "#2d8296", "#317d99", "#2f708d"][i % 4],
            29,
            r,
            tip,
            2,
            14 + 5 * t,
            0.51,
            spot=True,
        )
    for i in range(17):
        t = i / 16
        r = (322 + 150 * t, 104 + 153 * t**1.17)
        b.feather(
            "median covert",
            ["#298b99", "#3293a3", "#277f94"][i % 3],
            30,
            r,
            (r[0] - 22 - 12 * t, r[1] - 11 + 16 * t),
            1.5,
            10 + 5 * t,
            0.46,
            spot=True,
        )
    b.path(
        "shoulder",
        "#218b98",
        31,
        (322, 105),
        [
            (350, 113, 383, 138, 414, 164),
            (437, 184, 461, 212, 477, 240),
            (485, 255, 485, 272, 471, 285),
            (453, 283, 449, 263, 438, 243),
            (411, 192, 358, 142, 322, 105),
        ],
        (-0.63, -0.8),
    )
    return b


def depth_field(part, points):
    """Wing tips sweep outward in depth while both humeri return to the torso."""
    z = part["z"]
    y = np.asarray(points)[..., 1]
    if part["name"].startswith("far"):
        return -10 - np.maximum(270 - y, 0) * 0.63
    if z >= 25:
        return 11 + np.maximum(277 - y, 0) * 0.53
    if part["name"] in ("fish", "caudal fin", "fish flank", "fish dorsal", "fish eye"):
        return 8.0 + (y - 218) * 0.46
    return min(z, 22) * 0.39


WATER_CENTER = (396, 397)
RING_RADII = (23, 52, 93, 150, 219)
ARC_INTERVALS = [
    [(0.1, 2.9), (3.3, 5.5)],
    [(0.15, 3.0), (3.28, 6.05)],
    [(0.04, 2.99), (3.08, 4.22), (4.54, 6.2)],
    [(0.3, 2.92), (3.15, 4.38), (4.82, 5.91)],
    [(0.6, 2.63), (3.31, 3.96), (5.27, 5.9)],
]


def wave_path(cam, r, angles, center=WATER_CENTER, phase=0):
    # Anisotropic wavefronts from a single, short impact. Mild interference breaks the crests.
    t = angles
    rr = r + 0.65 * np.sin(5 * t + r * 0.06) + 0.38 * np.sin(13 * t + phase)
    return cam.water(rr, t, center)


def bank(part, points):
    p = np.asarray(points, float)
    if part["z"] >= 25:
        origin = np.array([472.0, 277.0])
        theta = math.radians(-20)
        v = p - origin
        x = v[..., 0] * 1.07
        y = v[..., 1] * 0.97
    elif part["name"].startswith("far"):
        origin = np.array([475.0, 268.0])
        theta = math.radians(-5)
        v = p - origin
        x = v[..., 0] * 0.90
        y = v[..., 1] * 1.04
    else:
        return p
    return origin + np.stack(
        (
            x * math.cos(theta) - y * math.sin(theta),
            x * math.sin(theta) + y * math.cos(theta),
        ),
        axis=-1,
    )


def project_part(camera, part, points):
    return camera.project(bank(part, points), depth_field(part, points))
