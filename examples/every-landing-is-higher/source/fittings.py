"""Carved bindings, furniture and glazing assembled on the room's native planes."""

import math, random
import numpy as np


def arch_window(s, p, u, v, Z):
    r = 0.78
    spring = 1.44
    c = p + Z * spring

    def rim(radius):
        return [
            c
            + u * (radius * math.cos(k * math.pi / 28))
            + Z * (radius * math.sin(k * math.pi / 28))
            for k in range(29)
        ]

    def arch(radius, bottom, col, ofs):
        pts = [c - u * radius - Z * bottom, c + u * radius - Z * bottom] + rim(radius)
        s.face([q + v * ofs for q in pts], col)

    arch(r + 0.18, 0.80, "402f32", 0)
    arch(r + 0.12, 0.76, "cc9961", 0.021)
    arch(r + 0.045, 0.70, "514c43", 0.043)
    arch(r, 0.68, "83a7a0", 0.070)
    # Circular fan of alternating opal glass pieces and slender lead divisions.
    for k in range(9):
        a = k * math.pi / 9
        b = (k + 1) * math.pi / 9

        def point(t, rr):
            return c + u * rr * math.cos(t) + Z * rr * math.sin(t) + v * 0.085

        s.face(
            [
                point(a, 0.15),
                point(a, r - 0.023),
                point((a + b) / 2, r - 0.023),
                point(b, r - 0.023),
                point(b, 0.15),
            ],
            ["9fb3a0", "a2c0ab", "bac5a8"][k % 3],
            False,
        )
        s.rod(point(a, 0.14), point(a, r), 0.014, "715d49")
    for x in [-0.48, -0.18, 0.18, 0.48]:
        q = c + u * x + v * 0.093
        s.rod(q - Z * 0.65, q, 0.015, "725e4c")
    s.rod(c - u * r + v * 0.09, c + u * r + v * 0.09, 0.029, "8c684b")
    for h in [-0.31, -0.61]:
        s.rod(
            c - u * r + v * 0.09 + Z * h, c + u * r + v * 0.09 + Z * h, 0.021, "7a6850"
        )
    s.box(
        p - u * (r + 0.24) + Z * (spring - 0.76),
        u * (2 * r + 0.48),
        v * 0.22,
        Z * 0.08,
        "cf9e6b",
        "795342",
    )


def bindings(s, p, u, v, Z, seed, n=3):
    rr = random.Random(seed)
    for k in range(n):
        dx, dy = rr.uniform(-0.046, 0.046), rr.uniform(-0.042, 0.042)
        w = rr.uniform(0.42, 0.57)
        h = rr.uniform(0.075, 0.12)
        q = p + u * dx + v * dy
        col = rr.choice(["b67c50", "526f66", "ad6347", "705144", "8d6d53"])
        s.box(q, u * w, v * 0.37, Z * 0.018, col, col)
        s.box(
            q + u * 0.012 + v * 0.008 + Z * 0.018,
            u * (w - 0.027),
            v * 0.34,
            Z * h,
            "e3c69b",
            "b99c78",
        )
        s.box(q + Z * (h + 0.018), u * w, v * 0.37, Z * 0.019, col, col)
        p = p + Z * (h + 0.038)


def details(s, room, q, rw, dep, half, X, Y, Z):
    arch_window(s, q + X * (rw * 0.55) + Y * 0.245, X, Y, Z)
    # Articulated brass-capped cornices and paired jambs divide the two walls.
    for origin, u, v, L, H in [
        (q + Y * 0.12, X, Y, rw, 3.20),
        (q + X * 0.12, Y, X, dep + 2 * half, 2.64),
    ]:
        for f in [0, 0.29, 0.72, 1]:
            a = origin + u * (L * f) + v * 0.10
            s.box(a - u * 0.055, u * 0.11, v * 0.08, Z * H, "ac7556", "7d5141")
            s.box(
                a - u * 0.079 + Z * (H - 0.16),
                u * 0.158,
                v * 0.105,
                Z * 0.10,
                "c79965",
                "98684c",
            )
        for hh, col, off in [(H, "84533b", 0.20), (H + 0.09, "d1a870", 0.26)]:
            s.box(origin - Z * 0.04 + Z * hh, u * L, v * off, Z * 0.07, col, col)
    # A short rolling stack ladder rests on the floor; the two rails grasp a real top rail.
    bottom = q + Y * 1.28 + X * 0.62
    top = bottom - Y * 0.80 + Z * 2.36
    for dx in [-0.22, 0.22]:
        s.rod(bottom + X * dx, top + X * dx, 0.052, "c89966")
        s.rod(
            bottom + X * dx + Z * 0.05, bottom + X * dx + Z * 0.14, 0.077, "wood_dark"
        )
    for k in range(1, 7):
        a = bottom + (top - bottom) * (k / 7)
        s.rod(a - X * 0.22, a + X * 0.22, 0.034, "bd885d")
    d = room - X * 1.75 - Y * 1.83
    bindings(s, d + X * 0.42 - Y * 0.2 + Z * 0.911, X, Y, Z, 81, 3)
    # Wall-side book trolley with two shelves and metal ends.
    p = q + X * 0.73 + Y * (dep + 1.00)
    for yy in [0, 0.76]:
        for xx in [0, 0.43]:
            a = p + X * xx + Y * yy
            s.rod(a + Z * 0.045, a + Z * 0.94, 0.032, "metal")
        s.rod(p + Y * yy + Z * 0.94, p + Y * yy + X * 0.43 + Z * 0.94, 0.037, "gold")
    for h in [0.13, 0.55]:
        s.box(p + Z * h, X * 0.45, Y * 0.77, Z * 0.06, "wood", "wood_dark")
        bindings(s, p + Y * 0.10 + Z * (h + 0.06), Y, X, Z, 33 + int(h * 100), 2)
    # Narrow magazine rug leaves both open entry sills fully exposed.


def compass_inlay(s, p, u, v, Z, radius, light, dark):
    # Polygonal four-point inlay with continuous fillets, designed as paving rather than a sign.
    def point(angle, r):
        return p + u * (r * math.cos(angle)) + v * (r * math.sin(angle))

    for j in range(40):
        a = j * math.tau / 40
        b = (j + 1) * math.tau / 40
        s.face(
            [
                point(a, radius),
                point(b, radius),
                point(b, radius * 0.965),
                point(a, radius * 0.965),
            ],
            light,
            True,
            0.004,
        )
    for j in range(8):
        a = j * math.tau / 8
        b = a + math.pi / 8
        d = a - math.pi / 8
        tip = point(a, radius * (0.84 if j % 2 == 0 else 0.55))
        s.face([p, point(d, radius * 0.18), tip], light, True, 0.009)
        s.face([p, tip, point(b, radius * 0.18)], dark, True, 0.009)


def pier(s, center, W, Z, X, Y, index):
    base = center.copy()
    base[2] = -2.83
    h = center[2] - base[2] - 0.43
    hw = W / 2 - 0.09
    for u, v in [(X, Y), (Y, X)]:
        p = base - u * hw + v * (hw + 0.015)
        L = W - 0.20
        # The plinth is continuous beneath a panel of recessed oak casework.
        for z, w, hh, col, side in [
            (0, 0.15, 0.16, "718478", "4a615e"),
            (0.17, 0.10, 0.095, "596f68", "405a55"),
            (h - 0.19, 0.09, 0.16, "7f8271", "50625a"),
        ]:
            s.box(p + Z * z - u * 0.05, u * (L + 0.10), v * w, Z * hh, col, side)
        s.quad(
            p + u * 0.17 + Z * 0.43 + v * 0.012,
            u * (L - 0.34),
            Z * (h - 0.82),
            "344e4c",
            True,
            0.007,
        )
        xa = 0.24
        for pos in [xa, L - xa]:
            q = p + u * pos + v * 0.04 + Z * 0.4
            s.box(
                q - u * 0.035, u * 0.07, v * 0.035, Z * (h - 0.77), "8c896f", "607569"
            )
        for j in range(1, int(h / 0.48)):
            z = j * 0.48
            if 0.55 < z < h - 0.42:
                s.quad(p + Z * z + v * 0.02, u * 0.15, Z * 0.018, "283f41")
                s.quad(
                    p + u * (L - 0.15) + Z * z + v * 0.02, u * 0.15, Z * 0.018, "283f41"
                )
        if index == 2:
            # Panelled library catalogue built into the approach pier; brass drawer pulls signal scale.
            bottom = 0.55
            top = min(h - 0.48, bottom + 1.63)
            dh = (top - bottom) / 5
            for row in range(5):
                for column in range(3):
                    w = (L - 0.56) / 3
                    q = p + u * (0.28 + column * w) + Z * (bottom + row * dh) + v * 0.05
                    s.quad(
                        q,
                        u * (w - 0.022),
                        Z * (dh - 0.027),
                        "715340" if row % 2 else "755944",
                        True,
                        0.007,
                    )
                    s.quad(
                        q + u * (w * 0.37) + Z * (dh * 0.54) + v * 0.008,
                        u * (w * 0.26),
                        Z * (dh * 0.14),
                        "c4a170",
                        True,
                        0.009,
                    )
        else:
            # Corniced pier face and a small oculus-shaped stone inlay.
            cp = p + u * (L / 2) + Z * (h * 0.60) + v * 0.050
            compass_inlay(s, cp, u, Z, v, 0.33, "85917b", "5c7469")


def parquet(s, origin, X, Y, Z, L, D):
    for x in np.arange(0.15, L - 0.14, 0.35):
        s.quad(
            origin + X * x + Y * 0.1 + Z * 0.012,
            X * 0.012,
            Y * (D - 0.20),
            "c49e76",
            True,
            0.001,
        )
        for y in np.arange(0.15 + (int(x / 0.35) % 3) * 0.65, D - 0.15, 1.85):
            s.quad(
                origin + X * x + Y * y + Z * 0.013,
                X * min(0.35, L - x - 0.10),
                Y * 0.011,
                "c49e76",
                True,
                0.002,
            )
    # Border accents run along the closed stacks and leave the two stair mouths without a lip.
    for dx in [0.14, 0.23]:
        s.quad(
            origin + X * dx + Y * 0.04 + Z * 0.017,
            X * 0.025,
            Y * (D - 0.13),
            "a77a57",
            True,
            0.004,
        )
        s.quad(
            origin + Y * dx + X * 0.04 + Z * 0.017,
            X * (L - 0.13),
            Y * 0.025,
            "a77a57",
            True,
            0.004,
        )


def rug(s, p, X, Y, Z):
    w = 3.12
    h = 2.16
    origin = p - X * (w / 2) - Y * (h / 2) + Z * 0.027
    for delta, c in [
        (0, "995d48"),
        (0.05, "b17d57"),
        (0.084, "9d604a"),
        (0.17, "bf9468"),
        (0.20, "a4664c"),
    ]:
        s.quad(
            origin + X * delta + Y * delta + Z * (delta * 0.025),
            X * (w - 2 * delta),
            Y * (h - 2 * delta),
            c,
            True,
            0.005 + delta * 0.01,
        )
    for off in [-1, 1]:
        for t in range(15):
            q = origin + Y * (0.07 + t * (h - 0.14) / 14) + X * (0 if off < 0 else w)
            s.quad(q, X * (off * 0.065), Y * 0.025, "c0a77e", True, 0.005)
    for xx, yy in [(-1.04, -0.57), (1.04, -0.57), (-1.04, 0.57), (1.04, 0.57)]:
        compass_inlay(
            s, p + X * xx + Y * yy + Z * 0.043, X, Y, Z, 0.185, "c29769", "885942"
        )
