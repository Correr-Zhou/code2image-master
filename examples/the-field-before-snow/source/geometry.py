"""Native curves, equine construction and camera for The Field Before Snow."""

import math
import re
import numpy as np

W, H = 1200, 675


def curve(s):
    """Sample the original cubic and quadratic contours in the horse's drawing plane."""
    tokens = iter(re.findall(r"[MLQCZ]|[-+]?(?:\d*\.\d+|\d+)", s))
    out = []
    for cmd in tokens:
        if cmd == "Z":
            out.append(out[0])
            continue
        pts = [
            np.array([float(next(tokens)), float(next(tokens))])
            for _ in range({"M": 1, "L": 1, "Q": 2, "C": 3}[cmd])
        ]
        if cmd in ("M", "L"):
            out.append(pts[0])
            continue
        p0 = out[-1]
        steps = max(
            5, min(32, int(sum(np.linalg.norm(a - b) for a, b in zip([p0] + pts, pts)) / 3))
        )
        for t in np.linspace(0, 1, steps + 1)[1:]:
            u = 1 - t
            out.append(
                u * u * p0 + 2 * u * t * pts[0] + t * t * pts[1]
                if cmd == "Q"
                else u**3 * p0 + 3 * u * u * t * pts[0] + 3 * u * t * t * pts[1] + t**3 * pts[2]
            )
    return np.array(out)


class Camera:
    def __init__(self, azimuth, height, distance, aim, field, center=0.0):
        a = math.radians(azimuth)
        self.right = np.array([math.cos(a), -math.sin(a), 0.0])
        target = np.array([center, 0.0, aim])
        self.eye = np.array([center - math.sin(a) * distance, -math.cos(a) * distance, height])
        self.forward = target - self.eye
        self.forward /= np.linalg.norm(self.forward)
        self.up = np.cross(self.right, self.forward)
        self.focal = 600 / math.tan(math.radians(field) / 2)
        self.horizon = H * 0.5 - self.focal * self.up[1] / self.forward[1]

    def project(self, pts):
        d = np.array(pts) - self.eye
        z = d @ self.forward
        return np.stack(
            (W * 0.5 + self.focal * (d @ self.right) / z, H * 0.5 - self.focal * (d @ self.up) / z),
            axis=-1,
        )


# Drawn in centimetres with hoof soles on the 182 datum. The side planes
# carry chest, rump, neck and far/near limbs to distinct depths.
BODY = """M 13 72 C 14 57 25 45 40 43 C 51 40 57 43 69 47 C 91 55 108 52 124 43 Q 132 38 141 40
 C 151 44 155 57 155 70 C 156 87 146 95 135 102 C 122 107 105 110 89 108 C 73 107 62 100 53 98
 C 47 107 40 111 31 108 C 17 103 10 89 13 72 Z"""
NECKS = [
    """M 110 56 Q 130 43 139 30 C 152 15 162 6 178 4 Q 184 4 188 9 L 185 26 Q 178 37 166 48 C 157 58 159 79 150 89 Q 134 100 115 89 Z""",
    """M 109 57 Q 131 41 145 38 C 158 34 174 23 188 20 Q 200 17 205 24 L 199 40 C 187 48 175 51 163 61 C 155 73 157 87 147 93 Q 129 99 118 87 Z""",
    """M 109 58 Q 131 39 148 43 C 166 46 182 32 202 33 Q 212 33 216 38 L 211 54 C 191 62 177 61 167 70 Q 157 77 152 88 Q 133 101 114 85 Z""",
]
# Head coordinates placed at the poll. The wedge broadens into the cheek,
# narrows across the face, then turns again at the two lips of the muzzle.
HEAD = """M -5 4 Q -5 -1 1 -1 Q -1 -8 2 -16 Q 8 -11 8 -1 L 12 -1
 Q 14 -7 18 -13 Q 20 -6 16 2 Q 21 7 20 13 C 21 22 28 33 30 40 Q 32 42 30 47
 Q 28 51 22 51 L 17 49 Q 14 48 15 44 L 11 39 Q 7 36 3 32
 C -8 32 -13 27 -13 19 Q -13 11 -5 4 Z"""
POLL = [(179, 5, -8), (196, 22, -11), (207, 35, -30)]
TAIL = """M 18 59 C 10 58 6 65 4 80 C 1 96 4 114 -10 133 Q -14 140 -20 141
 Q -9 143 -2 135 L -6 145 Q 3 143 9 131 Q 9 137 5 140 C 19 127 14 108 20 91 Q 25 72 18 59 Z"""
# Chains from hip/shoulder, stifle/elbow, hock/knee, fetlock to hoof.
CHAINS = [
    [
        [(37, 78), (51, 107), (31, 132), (28, 167), (33, 182)],
        [(134, 74), (135, 107), (133, 134), (135, 168), (140, 182)],
        [(39, 78), (52, 108), (35, 132), (35, 168), (39, 182)],
        [(136, 77), (139, 105), (143, 132), (147, 169), (153, 182)],
    ],
    [
        [(35, 76), (54, 104), (34, 131), (49, 159), (61, 171)],
        [(129, 77), (133, 109), (149, 130), (164, 159), (175, 173)],
        [(38, 79), (48, 106), (24, 133), (6, 167), (9, 182)],
        [(139, 75), (134, 107), (131, 139), (119, 167), (121, 182)],
    ],
    [
        [(36, 77), (52, 108), (31, 132), (34, 167), (40, 182)],
        [(132, 76), (136, 107), (155, 134), (164, 165), (172, 181)],
        [(35, 78), (48, 108), (24, 133), (15, 168), (19, 182)],
        [(138, 77), (137, 109), (140, 134), (141, 168), (148, 182)],
    ],
]


def leg(chain, hind):
    p = np.array(chain, float)
    left = []
    right = []
    for i, (x, y) in enumerate(p[:4]):
        l, r = (
            [(16, 20), (10, 8), (5.5, 5), (3.4, 3.3)]
            if hind
            else [(14, 14), (7, 6), (4.3, 4.8), (3.3, 3.5)]
        )[i]
        left.append((x - l, y))
        right.append((x + r, y))
    # Draw the two leg contours through rounded joints, retaining the hock point.
    a, b, c, d = left
    h = p[4]
    D, C, B, A = right[::-1]
    fmt = lambda p: f"{p[0]:.2f} {p[1]:.2f}"
    return curve(
        f"M {fmt(a)} Q {a[0]-4} {a[1]+13} {fmt(b)} Q {b[0]-1} {b[1]+4} {fmt(c)} Q {c[0]-1.8} {c[1]+3} {c[0]+.5} {c[1]+7} L {fmt(d)} Q {d[0]-2} {d[1]+3} {d[0]+1} {d[1]+5} L {h[0]-4} {h[1]-6} L {h[0]-6} {h[1]-.8} Q {h[0]-1} {h[1]+.5} {h[0]+6} {h[1]-.1} L {h[0]+3} {h[1]-7} Q {D[0]-1} {D[1]+4} {fmt(D)} Q {D[0]+1} {D[1]-2} {D[0]-.4} {D[1]-5} L {fmt(C)} Q {C[0]+.5} {C[1]-4} {C[0]-1} {C[1]-7} L {fmt(B)} Q {A[0]+2} {A[1]+11} {fmt(A)} Z"
    )


def head_coords(p, i):
    x, y, ang = POLL[i]
    c = math.cos(math.radians(ang))
    s = math.sin(math.radians(ang))
    return np.array(p) @ np.array([[c, s], [-s, c]]) + [x, y]


def world(p, anchor, side=0):
    x, y, angle, size = anchor[:4]
    a = math.radians(angle)
    local = np.array(p, dtype=float).copy()
    reach = anchor[4] if len(anchor) > 4 else (0.34 if angle == 20 else 0)
    local[:, 0] += np.clip((local[:, 0] - 143) * reach, 0, 32)
    u = (local[:, 0] - 92) * 0.01 * size
    z = (182 - np.array(p)[:, 1]) * 0.01 * size
    return np.column_stack(
        (x + u * math.cos(a) - side * math.sin(a), y + u * math.sin(a) + side * math.cos(a), z)
    )


HORSES = [(-3.62, -1.69, 10, 1.09), (-0.74, 0.56, 15, 1.04), (2.91, 0.83, 20, 1.04)]


def wall_x(y):
    return 3.58 - 0.28 * (y - 0.85) - 0.039 * max(0, y - 1) ** 2


def wall_spans():
    return [(-9, 0.50), (2.18, 28.0)]


def wall_height(y):
    return (
        1.13
        + 0.18 * math.exp(-(((y - 0.50) / 0.42) ** 2))
        + 0.14 * math.exp(-(((y - 2.18) / 0.63) ** 2))
        + 0.055 * math.sin(y * 1.7)
        + 0.04 * math.sin(y * 3.2)
    )
