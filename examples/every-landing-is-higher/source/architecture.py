import math
import random
import numpy as np
from PIL import Image
from fittings import details, compass_inlay, pier, parquet, rug
from illumination import grade

V = np.array


def vec(x, y, z):
    return V([x, y, z], float)


def rgb(s):
    return V(tuple(bytes.fromhex(s)), float)


def unit(x):
    return x / max(1.0e-12, np.linalg.norm(x))


X, Y, Z = map(lambda a: V(a, float), np.eye(3))
PAL = {
    "limestone": "e9c992",
    "riser": "a67454",
    "wood": "a45b42",
    "wood_dark": "624539",
    "wall": "42635f",
    "back": "253f43",
    "base": "324c4c",
    "black": "253838",
    "gold": "e5aa61",
    "metal": "57726a",
    "band": "654c42",
    "polished": "c98b60",
    "red": "ce694a",
    "paper": "f3daaa",
}


def color(s):
    return rgb(PAL.get(s, s))


class Scene:
    def __init__(self, formal=False):
        self.faces = []
        self.formal = formal

    def face(self, pts, col, light=True, offset=0):
        pts = V(pts)
        n = unit(np.cross(pts[1] - pts[0], pts[2] - pts[0]))
        if n[2] < -0.98:
            n = -n
        c = color(col) if isinstance(col, str) else col
        if light:
            c = c * (
                0.80
                + 0.20 * max(0, np.dot(n, unit(vec(-0.4, 0.55, 0.82))))
                + 0.045 * max(0, n[0])
            )
        self.faces.append((pts, c, offset))

    def quad(self, p, u, v, col, light=True, off=0):
        self.face([p, p + u, p + u + v, p + v], col, light, off)

    def box(self, p, u, v, h, top, side=None, end=None):
        if side is None:
            side = top
        if end is None:
            end = side
        self.quad(p + h, u, v, top)
        for a, d, q in [(p, u, side), (p + v, u, side), (p, v, end), (p + u, v, end)]:
            self.quad(a, d, h, q)

    def rod(self, a, b, r, col, n=6):
        axis = unit(b - a)
        v = np.cross(axis, X if abs(axis[0]) < 0.8 else Y)
        v = unit(v)
        w = np.cross(axis, v)
        ring = [
            r * (math.cos(i * math.tau / n) * v + math.sin(i * math.tau / n) * w)
            for i in range(n)
        ]
        for i, k in enumerate(ring):
            self.face([a + k, a + ring[i - 1], b + ring[i - 1], b + k], col)
        self.face([b + k for k in ring], col)


def plane(s, p, u, v, col, bias=0.001):
    s.quad(p, u, v, col, True, bias)


def shelf(s, p, u, v, length, height, seed, rows=3):
    # p is near left foot, v points towards the open aisle
    r = random.Random(seed)
    deep = 0.28
    s.box(
        p - v * deep, u * length, v * deep, Z * height, "wood_dark", "back", "wood_dark"
    )
    step = height / rows
    colors = [
        "858a73",
        "b99875",
        "7c5c51",
        "985f48",
        "5e7770",
        "caa36e",
        "717b74",
        "9f7b60",
        "7c8980",
        "bf815a",
        "708678",
        "a28770",
    ]
    for k in range(rows):
        h = step * k + 0.065
        x = 0.12
        while x < length - 0.20:
            bw = r.uniform(0.08, 0.20) if s.formal else r.uniform(0.13, 0.24)
            bh = (step - 0.10) * r.uniform(0.63, 0.96)
            q = p + v * 0.012 + u * x + Z * h
            col = r.choice(colors)
            s.quad(q, u * bw, Z * bh, col, True, 0.006)
            if s.formal and r.random() < 0.68:
                line = color(col) * 1.16
                s.quad(q + Z * (bh * 0.79), u * bw, Z * 0.022, line, True, 0.009)
                if r.random() < 0.45:
                    s.quad(q + Z * (bh * 0.16), u * bw, Z * 0.024, line, True, 0.009)
            x += bw + r.uniform(0.012, 0.055)
            if r.random() < 0.11:
                x += r.uniform(0.10, 0.28)
        s.box(
            p + Z * (step * k), u * length, v * 0.09, Z * 0.071, "polished", "wood_dark"
        )
    for x in [0, length - 0.085]:
        s.box(p + u * x, u * 0.085, v * 0.105, Z * height, "wood", "wood")
    s.box(p + Z * height, u * length, v * 0.12, Z * 0.095, "polished", "wood")


def lamp(s, p, height=1.10):
    if s.formal:
        s.lights.append((p + Z * (height * 0.83), 0.9, 1.21))
    s.rod(p, p + Z * 0.075, 0.16, "wood_dark", 10)
    s.rod(p, p + Z * height * 0.83, 0.029, "gold", 6)
    zs = [0.63, 0.68, 0.83, 0.94, 1.00]
    rr = [0.16, 0.235, 0.205, 0.101, 0.009]
    for i in range(len(zs) - 1):
        for k in range(12):
            a = k * math.tau / 12
            b = (k + 1) * math.tau / 12
            v = lambda t: X * math.cos(t) + Y * math.sin(t)
            s.face(
                [
                    p + Z * height * zs[i] + rr[i] * v(a),
                    p + Z * height * zs[i] + rr[i] * v(b),
                    p + Z * height * zs[i + 1] + rr[i + 1] * v(b),
                    p + Z * height * zs[i + 1] + rr[i + 1] * v(a),
                ],
                "ffdf9e",
                False,
            )


def desk(s, p):
    for xx in [-0.82, 0.82]:
        for yy in [-0.34, 0.34]:
            q = p + X * xx + Y * yy
            s.box(q, X * 0.105, Y * 0.105, Z * 0.80, "wood", "wood_dark")
    s.box(
        p - X * 1.04 - Y * 0.51 + Z * 0.78,
        X * 2.08,
        Y * 1.02,
        Z * 0.13,
        "polished",
        "wood",
    )
    q = p + Z * 0.923
    for side in [-1, 1]:
        a = q + X * 0.02
        b = q + X * (side * 0.31) - Z * 0.012
        d = Y * 0.40
        s.face(
            [a - Y * 0.18, b - Y * 0.21, b + Y * 0.19, a + Y * 0.22],
            "paper",
            True,
            0.003,
        )
    lamp(s, q - X * 0.70 - Y * 0.18, 0.73)
    # seat and rake-back
    q = p + Y * 0.91
    s.box(
        q - X * 0.28 - Y * 0.22 + Z * 0.44,
        X * 0.56,
        Y * 0.46,
        Z * 0.09,
        "red",
        "wood_dark",
    )
    for xx in [-0.24, 0.24]:
        for yy in [-0.17, 0.17]:
            a = q + X * xx + Y * yy
            s.rod(a, a + Z * (0.90 if yy > 0 else 0.45), 0.041, "wood_dark")
    s.box(
        q - X * 0.27 + Y * 0.15 + Z * 0.70, X * 0.54, Y * 0.06, Z * 0.29, "wood", "red"
    )


def gallery(s, a, u, length, v, seed, wide=False):
    # Open storey with segmental arches. Skin is a continuous spandrel above the curved soffits.
    bottom = -2.80
    top = a[2] - 0.38
    height = top - bottom
    panel = length / max(1, round(length / 2.8))
    count = round(length / panel)
    for j in range(count):
        mid = a + u * (j + 0.5) * panel
        base = mid.copy()
        base[2] = bottom
        radius = panel * 0.395
        crown = min(height * 0.68, 2.25)
        spring = height - crown - 0.25
        for k in range(12):
            t0 = math.pi * k / 12
            t1 = math.pi * (k + 1) / 12

            def arch(t, r=radius, add=0):
                return (
                    base
                    + u * (r * math.cos(t))
                    + Z * (spring + (crown + add) * math.sin(t))
                )

            c, d = arch(t0), arch(t1)
            c1, d1 = c.copy(), d.copy()
            c1[2] = d1[2] = top
            s.face([c, d, d1, c1], "wall")
            s.face([c, d, d - v * 0.16, c - v * 0.16], "back")
            outerA, outerB = arch(t0, radius + 0.13, 0.12), arch(
                t1, radius + 0.13, 0.12
            )
            s.face(
                [c + v * 0.012, d + v * 0.012, outerB + v * 0.012, outerA + v * 0.012],
                "718175" if k % 2 else "798779",
            )
        for x0, x1 in [(-panel / 2, -radius), (radius, panel / 2)]:
            p = base + u * x0
            s.box(p - v * 0.19, u * (x1 - x0), v * 0.19, Z * height, "metal", "wall")
            if s.formal:
                for hh in np.arange(0.32, height, 0.43):
                    s.quad(p + v * 0.009 + Z * hh, u * (x1 - x0), Z * 0.017, "back")
        q = base - u * radius - v * 0.29
        shelf(
            s,
            q,
            u,
            v,
            radius * 2,
            min(height - 0.4, spring + 0.25),
            seed + j * 17,
            2 if spring < 1.15 else 3,
        )


def outer_library(s):
    # Continuous basement pavement is the shared support plane of the four galleries.
    g = -2.91
    s.quad(vec(-42, -42, g), X * 86, Y * 86, "304649")
    for k in range(-30, 41, 2):
        s.quad(vec(k, -30, g + 0.008), X * 0.018, Y * 72, "3c5252")
        s.quad(vec(-30, k, g + 0.008), X * 72, Y * 0.018, "3c5252")
    for origin, u, v, seed in [
        (vec(-4.8, -4.6, g), X, Y, 883),
        (vec(-4.8, -4.6, g), Y, X, 1533),
    ]:
        s.box(origin - v * 0.4, u * 47, v * 0.42, Z * 6.4, "465957", "31474b")
        for j in range(14):
            q = origin + u * (j * 3.38) + v * 0.035
            s.box(q, u * 0.28, v * 0.23, Z * 6.5, "475e59", "405756")
            for row in range(4):
                h = row * 1.13 + 0.41
                p = q + u * 0.45 + Z * h
                s.quad(p, u * 2.76, Z * 1.0, "293f44")
                r = random.Random(seed + j * 13 + row * 3)
                xx = 0
                while xx < 2.62:
                    bw = r.uniform(0.09, 0.28)
                    ht = r.uniform(0.49, 0.89)
                    s.quad(
                        p + u * xx + v * 0.016,
                        u * bw,
                        Z * ht,
                        r.choice(
                            ["435858", "4b5d5a", "58645d", "455554", "5c6560", "4d5b57"]
                        ),
                    )
                    xx += bw + 0.035
                s.box(p - Z * 0.09, u * 2.80, v * 0.13, Z * 0.09, "55665f", "405553")
        for h, c in [(4.97, "586a63"), (5.14, "354b4f"), (6.30, "53665e")]:
            s.box(origin + Z * h, u * 47, v * 0.25, Z * 0.102, c, c)


def build(formal=False, rev=0, study=False, params=None):
    s = Scene(formal)
    s.settings = params or {}
    s.lights = []
    if rev:
        outer_library(s)
    E = math.radians(40)
    A = math.radians(43)
    rises = (
        s.settings.get("flight_rises", [2.43, 2.43, 1.16, 1.16])
        if rev >= 2
        else [1.40] * 4
    )
    levels = np.r_[0.0, np.cumsum(rises)]
    shift = sum(rises) / math.tan(E)
    dx = shift * math.sin(A)
    dy = shift * math.cos(A)
    coords = [(0, 0), (14.5, 0), (14.5, 14.2), (dx, 14.2), (dx, dy)]
    W = s.settings.get("stair_width", 2.52)
    half = W / 2
    centers = [vec(x, y, levels[i]) for i, (x, y) in enumerate(coords)]
    s.centers = V(centers)
    s.W = W
    for i, c in enumerate(centers):
        thick = 0.065 if rev and i in (0, 4) else 0.37
        s.box(
            c - X * half - Y * half - Z * thick,
            X * W,
            Y * W,
            Z * thick,
            "limestone",
            "wood",
            "riser",
        )
        if formal and i not in [0, 4]:
            pier(s, c, W, Z, X, Y, i)
        if i not in [0, 4]:
            q = c - X * half - Y * half
            s.box(
                vec(q[0] + 0.1, q[1] + 0.1, -2.85),
                X * (W - 0.2),
                Y * (W - 0.2),
                Z * (c[2] + 2.49),
                "wall",
                "wall",
            )
        if i == 4:
            continue
        rise = rises[i]
        b = centers[i + 1]
        u = unit(vec(b[0] - c[0], b[1] - c[1], 0))
        v = vec(-u[1], u[0], 0)
        a = c + u * half
        L = np.linalg.norm((b - c)[:2]) - W
        N = round(L / (1.30 if rev >= 2 and i in (0, 1) else (0.95 if rev else 0.56)))
        run = L / N
        dz = rise / N
        # outer edge is right-hand side of the clockwise walk
        out = -v
        support = a + out * (half - 0.13)
        gallery(s, support, u, L, out, 130 + i * 200)
        if i in (0, 3):
            # Recessed staircase carriage connects each run's understructure to both landing piers.
            railbase = a + v * (half - 0.44) - Z * 0.42
            for off in (0, 0.17):
                j = railbase - v * off
                s.face(
                    [
                        j,
                        j + u * L + Z * rise,
                        j + u * L + Z * (rise - 0.35),
                        j - Z * 0.35,
                    ],
                    "755747",
                )
            for k in range(1, 5):
                t = k / 5
                j = railbase + u * (t * L) + Z * (t * rise - 0.34)
                s.rod(j - u * 0.41 - Z * 0.39, j + u * 0.1, 0.085, "596059")
        for n in range(N):
            p = a + u * (n * run) - v * half + Z * ((n + 1) * dz)
            s.box(
                p - Z * (0.36 + dz),
                u * run,
                v * W,
                Z * (0.36 + dz),
                "limestone",
                "wood",
                "riser",
            )
            if rev:
                # Cantilevered coping: a bright tread over a shadowed vertical nose. Each cheek follows one step, leaving the silhouette toothed.
                span = 0.17 if rev >= 2 else 0.12
                extra = 0.18 if rev >= 2 else 0.095
                nose = p - u * span - v * extra + Z * 0.014
                total = W + 2 * extra
                s.box(
                    nose - Z * 0.099,
                    u * (run + span),
                    v * total,
                    Z * 0.099,
                    "ebcd9b",
                    "ae8068",
                    "845841",
                )
                s.quad(nose + Z * 0.004, u * 0.055, v * total, "f7e3bc", True, 0.003)
                if rev >= 2 and i in (0, 1):
                    # Ray from the overhanging next nose to the lower horizontal receiver. A short dark band at contact gives way to a warmer penumbra.
                    throw = dz * 1.06
                    if n < N - 1:
                        edge = p + u * (run - span) + Z * 0.023 - v * extra
                        s.quad(
                            edge - u * throw,
                            u * throw,
                            v * total,
                            "b39472",
                            True,
                            0.009,
                        )
                        s.quad(
                            edge - u * 0.10, u * 0.10, v * total, "986d55", True, 0.012
                        )
                    for yside in [-extra, W + extra]:
                        cheek = p + v * yside - u * span
                        s.quad(
                            cheek - Z * (dz + 0.13),
                            u * (run + span),
                            Z * (dz + 0.10),
                            "8e5948",
                            True,
                            0.003,
                        )
                        s.quad(
                            cheek - Z * 0.085,
                            u * (run + span),
                            Z * 0.06,
                            "d8ab77",
                            True,
                            0.006,
                        )
                        s.quad(
                            cheek - Z * (dz + 0.11),
                            u * 0.055,
                            Z * (dz + 0.08),
                            "d19863",
                            True,
                            0.009,
                        )
                    if n == 0:
                        sill = a - v * half - u * (throw + span) + Z * 0.036
                        s.quad(sill, u * (throw + span), v * W, "a78363", True, 0.040)
                for side in [nose, nose + v * total]:
                    s.quad(
                        side - Z * 0.038,
                        u * (run + span),
                        Z * 0.03,
                        "cba379",
                        True,
                        0.006,
                    )

            s.quad(p + Z * 0.003, u * 0.055, v * W, "f7ddb0", True, 0.003)
            line_w = 0.075 if study and i in (0, 1) else 0.031
            s.quad(
                p + u * (run - line_w) + Z * 0.003,
                u * line_w,
                v * W,
                "977456" if study else "ae8c64",
                True,
                0.003,
            )
            if formal:
                for k in range(2):
                    yy = (k + 1) * W / 3 + (0.20 if n % 2 else -0.09)
                    s.quad(
                        p + v * yy + Z * 0.028,
                        u * (run - 0.15),
                        v * 0.013,
                        "af9474",
                        True,
                        0.007,
                    )
                # Paired fine incisions and a line of oxide across the worn nosing.
                for xoff in [0.055, 0.11]:
                    s.quad(
                        p + u * xoff - v * 0.12 + Z * 0.028,
                        u * 0.013,
                        v * (W + 0.24),
                        "c1a57d",
                        True,
                        0.006,
                    )
                for kk in range(4):
                    rr = random.Random(i * 199 + n * 23 + kk)
                    j = rr.uniform(0.16, run - 0.04)
                    ss = rr.uniform(0.12, W - 0.17)
                    s.quad(
                        p + u * j + v * ss + Z * 0.029,
                        u * 0.017,
                        v * rr.uniform(0.06, 0.16),
                        "d8b98a",
                        True,
                        0.007,
                    )
        # outer balustrade, a lower less continuous inner curb
        low = a + (v if rev and i in [1, 2] else out) * (half - 0.13)
        nh = max(3, round(L / 0.82))
        for j in range(nh + 1):
            t = j / nh
            h = rise * min(1, (math.floor(t * N + 1.0e-6) + 1) / N)
            q = low + u * (L * t) + Z * h
            s.rod(
                q,
                q + Z * (0.73 + rise * t - h),
                0.038 if j not in (0, nh) else 0.067,
                "metal",
            )
        for hh, r, col in [(0.73, 0.060, "gold"), (0.42, 0.020, "metal")]:
            s.rod(low + Z * hh, low + u * L + Z * (hh + rise), r, col)
        q = a + v * (half - 0.055)
        if not rev:
            s.rod(q + Z * 0.095, q + u * L + Z * (rise + 0.095), 0.072, "polished")
    # Single terminal room perched against a tall double-sided stack; front opens onto both flights
    p = centers[-1]
    room = p.copy()
    rw = 6.00
    dep = 3.55
    q = room - X * (rw - half) - Y * (dep + half)
    cap = 0.075 if study else 0.4
    s.box(q - Z * cap, X * rw, Y * (dep + W), Z * cap, "limestone", "wood", "riser")
    s.box(q - Y * 0.15, X * rw, Y * 0.26, Z * 3.25, "wood", "back", "wood_dark")
    shelf(s, q + Y * 0.12, X, Y, rw, 3.12, 551, 4)
    s.box(q - X * 0.15, X * 0.24, Y * (dep + W), Z * 2.65, "wood_dark", "wood_dark")
    shelf(s, q + X * 0.11, Y, X, dep + W, 2.56, 618, 3)
    if formal:
        details(s, room, q, rw, dep, half, X, Y, Z)
        parquet(s, q, X, Y, Z, rw, dep + W)
        rug(s, room - X * 1.75 - Y * 1.68, X, Y, Z)
        court = vec(9.3, 8.5, -2.883)
        compass_inlay(s, court, X, Y, Z, 3.10, "516963", "394e4f")
    desk(s, room - X * 1.75 - Y * 1.83)
    # Lamps at the wide landing corners. Orthographic light stays consistent across wall faces.
    for i in [1, 2, 3]:
        q = centers[i] + ([0, X - Y, X + Y, -X + Y][i]) * (half - 0.23)
        lamp(s, q, 1.33)
    return s



def project(points, cam, width):
    angle, elev, zoom, offset = cam
    a = math.radians(angle)
    e = math.radians(elev)
    ux = vec(math.cos(a), -math.sin(a), 0)
    dy = vec(math.sin(a) * math.sin(e), math.cos(a) * math.sin(e), -math.cos(e))
    front = np.cross(ux, dy)
    scale = width * 0.0394 * zoom
    q = points - vec(7.35, 6.7, 1.90)
    return V(
        [
            q @ ux * scale + width * 0.46,
            q @ dy * scale * 0.54 + width * (0.290 + offset),
            q @ front,
        ]
    ).T


def paint(s, cam, width, out):
    height = width * 9 // 16
    ax = np.arange(width, dtype=np.float32)[None, :] / width
    ay = np.arange(height, dtype=np.float32)[:, None] / height
    light = np.exp(-(((ax - 0.40) / 0.64) ** 2) - ((ay - 0.26) / 0.76) ** 2)
    buf = np.empty((height, width, 3), np.uint8)
    for channel, (base, gain, lower) in enumerate(
        zip([20, 36, 43], [38, 45, 43], [0, 2, 3])
    ):
        buf[:, :, channel] = np.uint8(base + gain * light + lower * ay)
    del light
    depth = np.full((height, width), -np.inf, dtype=np.float32)
    for pts, c, off in s.faces:
        pts = project(pts, cam, width)
        for k in range(1, len(pts) - 1):
            t = pts[[0, k, k + 1]]
            x0, y0 = np.maximum([0, 0], np.floor(t[:, :2].min(axis=0)).astype(int))
            x1, y1 = np.minimum(
                [width - 1, height - 1], np.ceil(t[:, :2].max(axis=0)).astype(int)
            )
            if x1 < x0 or y1 < y0:
                continue
            a, b, d = t
            ab = b - a
            ad = d - a
            den = ab[0] * ad[1] - ad[0] * ab[1]
            if abs(den) < 0.00001:
                continue
            xx = np.arange(x0, x1 + 1)[None, :] + 0.5 - a[0]
            yy = np.arange(y0, y1 + 1)[:, None] + 0.5 - a[1]
            ub = (xx * ad[1] - yy * ad[0]) / den
            ud = (ab[0] * yy - ab[1] * xx) / den
            zz = a[2] + ub * ab[2] + ud * ad[2] + off
            dep = depth[y0 : y1 + 1, x0 : x1 + 1]
            mask = (ub >= -1e-7) & (ud >= -1e-7) & (ub + ud <= 1.0000001) & (zz >= dep)
            pix = buf[y0 : y1 + 1, x0 : x1 + 1]
            pix[mask] = c.clip(0, 255).astype("uint8")
            dep[mask] = zz[mask]
    if s.formal:
        grade(s, cam, width, buf, depth, s.lights, s.settings)
    result = Image.fromarray(buf)
    result.save(out)
    return project(s.centers, cam, width)
