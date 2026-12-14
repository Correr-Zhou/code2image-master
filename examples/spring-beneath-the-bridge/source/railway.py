"""Railway superstructure, masonry, overhead contact line and the electric train."""

import pen
from pen import n, xy, tint, join, hatch, bounds, boxpath
from math import sin, cos
from random import Random


def rivet(sc, s, y, z, r=0.032):
    g = sc.g
    k = sc.cam.scale(s, z)
    a, b = sc.p(s, y, z)
    rad = r * k
    if a < -4 or a > pen.W + 5:
        return
    # The dark crescent is continuous with the shadow side of the shank.
    g.ellipse(a + 0.30 * rad, b + 0.46 * rad, 0.91 * rad, rad, tint(0.84))
    g.ellipse(
        a, b, 0.82 * rad, 0.90 * rad, tint(0.35), tint(0.79), max(0.28, rad * 0.19)
    )
    if rad > 1.1:
        g.path(
            f"M{n(a-rad*.57)} {n(b-rad*.05)}q{n(rad*.12)} {n(-rad*.57)} {n(rad*.69)} {n(-rad*.60)}",
            "none",
            tint(0.02),
            max(0.36, rad * 0.39),
        )


def masonry(sc):
    g = sc.g
    rr = Random(pen.seed + 159)
    g.group("stone-piers")
    for s in (-72, -50, -32, -13):
        hi = s + 0.85
        lo = s - 0.85

        # Slightly battered stonework. Both the water reflection and the pier use y=0.
        def end(y, z):
            return (hi + 0.11 * (1 - y / 4.55), y, z)

        def near(x, y):
            return (x, y, -0.28 + 0.13 * y / 4.55)

        for side in (0, 1):
            # (u,y) runs over each of the two visible faces.
            proj = (
                (lambda u, v: sc.p(*end(v, u)))
                if side
                else (lambda u, v: sc.p(*near(u, v)))
            )
            u0, u1 = (-0.25, 6.54) if side else (lo, hi + 0.1)
            corners = [proj(u0, 0), proj(u1, 0), proj(u1, 4.55), proj(u0, 4.55)]
            d = join(corners) + "Z"
            g.path(d, tint(0.14 if side else 0.09), tint(0.7), 1.3)
            g.clip(d)
            for j in range(12):
                bot = j * 0.39 - 0.15
                top = bot + 0.39
                u = u0 - rr.uniform(0.29, 1.20)
                while u < u1:
                    span = rr.uniform(0.78, 1.87)
                    # Ashlar edges turn and chip slightly at the bed joints.
                    pts = [
                        proj(u, bot + 0.018),
                        proj(u + span * 0.44, bot + rr.uniform(0.001, 0.026)),
                        proj(u + span - 0.05, bot + 0.014),
                        proj(u + span, bot + 0.065),
                        proj(u + span - 0.015, top - 0.018),
                        proj(u + span * 0.22, top - 0.008),
                        proj(u + 0.018, top - 0.034),
                    ]
                    sh = join(pts) + "Z"
                    g.path(
                        sh,
                        tint(rr.uniform(0.09, 0.25) + (0.10 if side else 0.01)),
                        tint(0.69),
                        rr.uniform(0.55, 1.05),
                    )
                    if rr.random() < 0.79:
                        hatch(
                            g,
                            sh,
                            bounds(pts),
                            -0.85 + rr.uniform(-0.19, 0.17),
                            rr.uniform(2.9, 5.3) / pen.density,
                            rr.uniform(0.42, 0.77),
                            tint(rr.uniform(0.35, 0.63)),
                            rr.uniform(6, 17),
                            rr,
                        )
                    for k in range(10):
                        xx = u + rr.random() * span
                        yy = bot + rr.uniform(0.055, 0.335)
                        g.line(
                            [
                                proj(xx, yy),
                                proj(xx + rr.uniform(0.012, 0.047), yy + 0.026),
                            ],
                            0.58,
                            tint(0.56),
                        )
                    g.line(
                        [
                            proj(u + span * 0.08, top - 0.043),
                            proj(u + span * 0.59, top - 0.039),
                        ],
                        0.93,
                        tint(0.03),
                    )
                    u += span
            # A former waterline and the damp, undercut course below it.
            pts = [
                proj(
                    u0 + (u1 - u0) * i / 31,
                    0.70 + 0.07 * sin(i * 0.76) + rr.uniform(-0.045, 0.042),
                )
                for i in range(32)
            ]
            g.path(
                join(pts + [proj(u1, -0.1), proj(u0, -0.1)]) + "Z",
                pen.ink,
                "none",
                0,
                'opacity=".17"',
            )
            # Shadow of the overhanging cap, projected onto the face from one light.
            cap = 0.20
            drop = cap / (0.5 if side else 0.96)
            band = [
                proj(u0, 4.37),
                proj(u1, 4.37),
                proj(u1, 4.37 - drop),
                proj(u0, 4.37 - drop),
            ]
            g.poly(band, tint(0.64), "none")
            g.end()
            cappts = [
                proj(u0 - 0.15, 4.37),
                proj(u1 + 0.15, 4.37),
                proj(u1 + 0.15, 4.56),
                proj(u0 - 0.15, 4.56),
            ]
            g.poly(cappts, tint(0.36), tint(0.82), 1.35)
            for y in [4.39, 4.51]:
                g.line([proj(u0 - 0.15, y), proj(u1 + 0.15, y)], 0.74, tint(0.1))
        # Two independent bearing shoes connect the cap to the longitudinal girders.
        for z in (6.15, 0.02):
            for width, y0, y1 in [
                (1.28, 4.56, 4.63),
                (0.98, 4.63, 4.76),
                (1.17, 4.76, 4.87),
            ]:
                sc.side(
                    s - width / 2,
                    s + width / 2,
                    y0,
                    y1,
                    z - 0.15,
                    tint(0.67),
                    tint(0.85),
                    0.85,
                )
                sc.face(
                    [
                        (s + width / 2, y0, z - 0.15),
                        (s + width / 2, y0, z + 0.27),
                        (s + width / 2, y1, z + 0.27),
                        (s + width / 2, y1, z - 0.15),
                    ],
                    tint(0.83),
                    tint(0.88),
                    0.5,
                )
        if s == -13:
            # Painted staff gauge set at the river edge, with grouped decimetre marks.
            zz = 5.33
            pts = [
                sc.p(*end(y, z))
                for y, z in [(0, zz), (0, zz + 0.28), (2.47, zz + 0.28), (2.47, zz)]
            ]
            g.poly(pts, tint(0.04), tint(0.63), 0.75)
            for j in range(25):
                y0 = j * 0.1
                g.line(
                    [
                        sc.p(*end(y0, zz + 0.02)),
                        sc.p(*end(y0, zz + (0.24 if j % 5 == 0 else 0.13))),
                    ],
                    1.07,
                    tint(0.81),
                )
        for j in range(28):
            z = rr.uniform(-0.2, 6.3)
            a, b = sc.p(*end(0.005, z))
            L = rr.uniform(3, 27)
            g.line(
                [(a - L * 0.4, b), (a, b + 0.4), (a + L * 0.6, b - 0.25)],
                rr.uniform(0.5, 1),
                tint(0.77),
            )
    g.end()


def overhead(sc):
    g = sc.g
    g.group("catenary")

    # Contact wire lightly sags between masts; the collector lies at its actual height.
    def wire_y(s):
        return 10.91 - 0.060 * (1 - ((s + 5) / 13) ** 2)

    for s in [-19, -40]:
        z = 5.0
        sc.side(s - 0.08, s + 0.08, 6.68, 11.73, z, tint(0.47), tint(0.75), 0.85)
        sc.line([(s, 11.32, z), (s, 11.30, 1.94), (s, 10.93, 1.94)], 1.7, tint(0.66))
        sc.line([(s, 10.83, z), (s, 11.3, 2.16)], 1.05, tint(0.65))
        for zz in (2.22, 2.31, 2.4, 2.49):
            sc.line([(s, 11.37, zz), (s, 11.21, zz)], 1.15, tint(0.68))
    for j in range(2):
        pts = []
        for i in range(99):
            s = -31 + 0.43 * i
            y = wire_y(s) + (0.45 + 0.14 * ((s + 5) / 13) ** 2 if j else 0)
            pts.append((s, y, 2.2))
        sc.line(pts, 0.76 if j else 1.26, tint(0.47 if j else 0.63))
    for s in (-22, -16, -10, -4, 2, 8):
        sc.line(
            [
                (s, wire_y(s), 2.2),
                (s, wire_y(s) + 0.45 + 0.14 * ((s + 5) / 13) ** 2, 2.2),
            ],
            0.66,
            tint(0.48),
        )
    # Low diamond pantograph at the trailing end of the leading car.
    s = -2.3
    z = 2.2
    yy = wire_y(s)
    sc.line([(s - 0.62, 9.87, z), (s + 0.65, 9.87, z)], 3.5, tint(0.86))
    for dd in (0, 0.16):
        sc.line(
            [
                (s + dd, 9.90, z),
                (s - 0.64 + dd, 10.35, z),
                (s + dd, yy - 0.045, z),
                (s + 0.65 + dd, 10.33, z),
                (s + dd, 9.90, z),
            ],
            1.63,
            tint(0.8),
        )
    sc.line([(s - 0.36, yy, z), (s + 0.37, yy, z)], 2, tint(0.86))
    g.end()


def carriage(sc):
    g = sc.g
    p = sc.p
    rr = Random(pen.seed + 251)
    g.group("commuter-train")
    z = 1.15
    for j in range(5, -1, -1):
        b = 6.53 - j * 10.65
        a = b - 10.46
        if p(b, 8, z)[0] < -55:
            continue
        # Draw gangway and running gear before the opaque car side.
        sc.side(a - 0.22, a + 0.21, 7.38, 9.46, z + 0.25, tint(0.7), tint(0.85), 1)
        for k in range(4):
            sc.line(
                [
                    (a - 0.19 + k * 0.053, 7.45, z + 0.25),
                    (a - 0.19 + k * 0.053, 9.41, z + 0.25),
                ],
                0.74,
                tint(0.3),
            )
        sc.side(a + 0.13, b - 0.17, 6.91, 7.39, z + 0.13, tint(0.75))
        for u in [a + 1.21, a + 2.04, b - 1.54, b - 2.37]:
            x, y = p(u, 6.99, z + 0.20)
            r = 0.27 * sc.cam.scale(u, z + 0.2)
            g.ellipse(x, y, r * 0.79, r, tint(0.87), pen.ink, 0.85)
            g.ellipse(x, y, 0.5 * r, 0.57 * r, tint(0.37), pen.ink, 0.65)
        start = p(a + 0.13, 7.19, z)

        def pt(u, v):
            return xy(p(u, v, z))

        d = (
            f"M{xy(start)} L{pt(b-.25,7.19)} Q{pt(b+.04,7.22)} {pt(b+.04,7.59)} L{pt(b-.04,8.82)} "
            f"Q{pt(b-.03,9.18)} {pt(b-.065,9.50)} Q{pt(b-.18,9.82)} {pt(b-.43,9.82)} "
            f"L{pt(a+.24,9.82)} Q{pt(a,9.78)} {pt(a,9.50)} L{pt(a,7.43)} Q{pt(a,7.22)} {xy(start)}Z"
        )
        g.path(d, tint(0.028), pen.ink, 1.85)
        g.clip(d)
        # Contour-following roof ribs and fading belly fluting.
        sc.side(a - 0.1, b + 0.3, 9.46, 9.90, z, tint(0.18), "none")
        for k in range(10):
            y = 9.47 + k * 0.033
            sc.line(
                [(a, y, z), (b - 0.14, y, z)],
                0.6 + (1 - k / 10) * 0.32,
                tint(0.23 + 0.42 * (1 - k / 10)),
            )
        sc.side(a, b + 0.20, 7.33, 7.59, z, tint(0.42), "none")
        sc.side(a, b + 0.20, 7.98, 8.10, z, tint(0.73), "none")
        for y in [7.24, 7.35, 7.63, 7.69, 7.77, 7.84, 7.94, 8.13, 9.4]:
            sc.line(
                [(a + 0.015, y, z), (b + 0.12, y, z)], rr.uniform(0.62, 1.0), tint(0.54)
            )
        for k in range(230):
            u = rr.uniform(a, b)
            v = rr.uniform(7.23, 7.98)
            span = rr.uniform(0.018, 0.32)
            sc.line(
                [(u, v, z), (u + span, v + rr.uniform(-0.009, 0.01), z)],
                rr.uniform(0.28, 0.66),
                tint(rr.uniform(0.31, 0.59)),
            )
        g.end()

        # Passenger windows, two-leaf sliding doors and the cab side light.
        def window(u0, u1, y0, y1, split=False):
            dwin = boxpath(sc, u0, u1, y0, y1, z, 0.062)
            g.path(dwin, tint(0.58), pen.ink, 1.35)
            frame = boxpath(
                sc, u0 + 0.043, u1 - 0.043, y0 + 0.048, y1 - 0.055, z, 0.043
            )
            g.path(frame, tint(0.24), tint(0.19), 0.74)
            g.clip(frame)
            sc.side(u0, u1, y1 - 0.19, y1, z, tint(0.78), "none")
            # Folded seats and a few seated commuters, cut off by the sill.
            sc.side(u0, u1, y0, y0 + 0.13, z, tint(0.67), "none")
            if rr.random() < 0.76 and u1 - u0 > 0.5:
                cc = (u0 + u1) * 0.5 + rr.uniform(-0.13, 0.13)
                hh = y0 + rr.uniform(0.29, 0.49)
                cx, cy = p(cc, hh, z)
                r = 0.105 * sc.cam.scale(cc, z)
                g.path(
                    f"M{n(cx-r*1.75)} {n(cy+r*4.7)} Q{n(cx-r*1.8)} {n(cy+r*1.6)} {n(cx-r*.54)} {n(cy+r*1.3)} Q{n(cx-r*1.4)} {n(cy+r*.22)} {n(cx-r*.9)} {n(cy-r*.64)} Q{n(cx-r*.5)} {n(cy-r*1.4)} {n(cx+r*.5)} {n(cy-r*1.0)} Q{n(cx+r)} {n(cy-r*.83)} {n(cx+r*.95)} {n(cy-r*.1)} L{n(cx+r*1.16)} {n(cy+r*.3)} L{n(cx+r*.8)} {n(cy+r*.42)} Q{n(cx+r*.9)} {n(cy+r*1.2)} {n(cx+r*.3)} {n(cy+r*1.25)} Q{n(cx+r*2)} {n(cy+r*1.6)} {n(cx+r*2.16)} {n(cy+r*4.4)}Z",
                    tint(rr.uniform(0.66, 0.83)),
                    "none",
                )
            for k in range(rr.randint(5, 11)):
                uu = rr.uniform(u0 - 0.4, u1)
                cc = rr.uniform(0.07, 0.28)
                sc.line(
                    [(uu, y0, z), (uu + cc, y1, z)],
                    rr.uniform(0.35, 1.7),
                    tint(rr.uniform(0.08, 0.31)),
                )
            if split:
                sc.line(
                    [((u0 + u1) * 0.5, y0, z), ((u0 + u1) * 0.5, y1, z)],
                    1.74,
                    tint(0.71),
                )
            sc.line([(u0, y1 - 0.23, z), (u1, y1 - 0.23, z)], 0.85, tint(0.67))
            g.end()

        for off in (0.22, 6.41):
            u = a + off
            dr = 1.14
            g.path(
                boxpath(sc, u, u + dr, 7.31, 9.34, z, 0.042),
                tint(0.082),
                tint(0.72),
                1.02,
            )
            sc.line(
                [(u + dr * 0.5, 7.34, z), (u + dr * 0.5, 9.32, z)], 1.12, tint(0.83)
            )
            for us in (u + 0.07, u + dr * 0.5 + 0.055):
                window(us, us + 0.41, 8.29, 9.19)
            for v in [7.41, 7.48]:
                sc.line([(u + 0.03, v, z), (u + dr - 0.03, v, z)], 0.65, tint(0.52))
        for off, span in [(1.59, 1.45), (3.23, 1.40), (4.81, 1.41), (7.78, 1.08)]:
            window(a + off, a + off + span, 8.23, 9.21, span > 1.20)
        window(b - 1.37, b - 0.40, 8.34, 9.25)
        sc.line([(b - 1.48, 7.30, z), (b - 1.48, 9.39, z)], 0.92, tint(0.73))
        for k in range(6):
            sc.line(
                [(a + 9.18, 7.72 + 0.052 * k, z), (a + 9.62, 7.72 + 0.052 * k, z)],
                1.12,
                tint(0.8),
            )
        # Convex driving cab wraps around the end of the car.
        if j == 0:
            rows = [
                (9.82, -0.43, 1.15, 3.56),
                (9.72, -0.18, 1.15, 3.74),
                (9.48, -0.065, 1.15, 3.82),
                (8.79, 0, 1.15, 3.85),
                (8.11, 0.09, 1.13, 3.85),
                (7.56, 0.08, 1.14, 3.83),
                (7.19, -0.25, 1.28, 3.67),
            ]
            for k in range(len(rows) - 1):
                v, u, zn, zf = rows[k]
                v2, u2, zn2, zf2 = rows[k + 1]
                if (sc.cam.s - b - u) - (u2 - u) / (v2 - v) * (sc.cam.y - v) > 0:
                    sc.face(
                        [
                            (b + u, v, zn),
                            (b + u, v, zf),
                            (b + u2, v2, zf2),
                            (b + u2, v2, zn2),
                        ],
                        tint([0.17, 0.24, 0.28, 0.16, 0.23, 0.37][k]),
                        "none",
                    )
            sc.line([(b + u, v, zf) for v, u, zn, zf in rows], 1.95, pen.ink)
            sc.line([(b + u, v, zn) for v, u, zn, zf in rows], 1.05, tint(0.74))
            for zz1, zz2 in [(1.32, 2.39), (2.49, 3.59)]:
                wind = [
                    (b - 0.059, 9.46, zz1),
                    (b - 0.059, 9.46, zz2),
                    (b + 0.005, 8.65, zz2 + 0.06),
                    (b + 0.005, 8.65, zz1 + 0.04),
                ]
                sc.face(wind, tint(0.72), pen.ink, 1.28)
                for k in range(5):
                    zwin = zz1 + 0.11 + k * 0.10
                    sc.line(
                        [(b - 0.045, 9.34, zwin), (b - 0.002, 8.80, zwin + 0.15)],
                        0.83,
                        tint(0.3),
                    )
                sc.line(
                    [(b + 0.007, 8.68, zz1 + 0.12), (b - 0.024, 9.07, zz2 - 0.11)],
                    1.23,
                    tint(0.91),
                )
            for zz in (1.52, 3.47):
                cx, cy = p(b + 0.085, 8.25, zz)
                g.ellipse(cx, cy, 4.4, 5.3, tint(0.84), pen.ink, 0.72)
                g.ellipse(cx + 0.3, cy - 0.35, 2.7, 3.5, tint(0.05), tint(0.68), 0.65)
            for k in range(6):
                sc.line(
                    [
                        (b + 0.09, 8.18 - k * 0.07, 2.11),
                        (b + 0.09, 8.18 - k * 0.07, 2.91),
                    ],
                    1,
                    tint(0.62),
                )
    g.end()


def underframe(sc):
    g = sc.g
    rr = Random(pen.seed + 400)
    g.group("cross-girders-and-lateral-bracing")
    # Open-deck railway. Several longitudinal track stringers carry the sleepers.
    sc.side(-40, 16, 4.81, 6.60, 6.18, tint(0.51), tint(0.84), 1.4)
    # Light from the river skims the lower web. Vertical drips, horizontal
    # rolling marks and grouped crosshatching give the deep rear plate a surface.
    for j, s in enumerate(range(-40, 16, 2)):
        pts = [
            sc.p(s, 4.83, 6.18),
            sc.p(s + 2, 4.83, 6.18),
            sc.p(s + 2, 6.55, 6.18),
            sc.p(s, 6.55, 6.18),
        ]
        bb = bounds(pts)
        if bb[2] < 0 or bb[0] > pen.W + 4:
            continue
        d = join(pts) + "Z"
        g.path(d, tint(0.54 + 0.05 * sin(j)), tint(0.84), 0.9)
        hatch(g, d, bb, -0.91, 2.5 / pen.density, 0.76, tint(0.83), 15, rr)
        g.clip(d)
        for k in range(82):
            u = rr.uniform(s, s + 2)
            v = rr.uniform(4.84, 5.92)
            sc.line(
                [(u, v, 6.18), (u + rr.uniform(0.015, 0.26), v + 0.007, 6.18)],
                rr.uniform(0.43, 0.93),
                tint(rr.uniform(0.31, 0.70)),
            )
        for k in range(10):
            u = s + 0.08 + k * 0.20
            rivet(sc, u, 4.96, 6.15, 0.031)
        g.end()
    for s in range(-40, 17, 2):
        sc.side(s, s + 0.13, 4.84, 6.56, 6.08, tint(0.75), tint(0.8), 1)
    sc.soffit(-40, 16, 6.04, 6.39, 4.82, tint(0.79))
    sc.soffit(-40, 16, 0, 6.2, 6.44, tint(0.19))
    for s0 in range(-40, 16):
        for ds in (0, 0.48):
            s = s0 + ds
            sc.soffit(
                s,
                s + 0.31,
                0,
                6.16,
                6.43,
                tint(rr.uniform(0.43, 0.67)),
                tint(0.75),
                0.65,
            )
            for i in range(2):
                sc.line(
                    [
                        (s + 0.06 + i * 0.09, 6.423, 0.12),
                        (s + 0.062 + i * 0.09, 6.423, 5.98),
                    ],
                    0.61,
                    tint(0.30),
                )
    for z in [1.19, 2.93, 4.76]:
        sc.side(-40, 16, 5.96, 6.48, z, tint(0.50), tint(0.82), 0.95)
        sc.soffit(-40, 16, z - 0.09, z + 0.13, 5.96, tint(0.8), tint(0.85), 0.9)
    for s in range(-39, 16, 2):
        # Web ribs face the viewer. Their flanges expose a narrow reflected edge.
        face = [
            (s + 0.10, 5.03, 0.05),
            (s + 0.10, 5.03, 6.16),
            (s + 0.10, 6.41, 6.16),
            (s + 0.10, 6.41, 0.05),
        ]
        pts = [sc.p(*v) for v in face]
        d = join(pts) + "Z"
        g.path(d, tint(0.62), tint(0.87), 1)
        x0, y0, x1, y1 = bounds(pts)
        if x1 > -1 and x0 < pen.W + 1:
            hatch(g, d, bounds(pts), -1.04, 2.8 / pen.density, 0.66, tint(0.79), 24, rr)
            # End gussets taper down from the deck, concealing the stiffener ends.
            for zz, sign in [(5.99, -1), (0.17, 1)]:
                sc.face(
                    [
                        (s + 0.115, 5.04, zz),
                        (s + 0.115, 6.36, zz),
                        (s + 0.115, 6.36, zz + sign * 1.22),
                    ],
                    tint(0.37),
                    tint(0.80),
                    0.83,
                )
                for k in range(4):
                    cx, cy = sc.p(s + 0.119, 6.19 - k * 0.25, zz + sign * 0.16)
                    rad = 0.025 * sc.cam.scale(s, zz)
                    g.ellipse(cx, cy, rad * 0.74, rad, tint(0.85))
            for zz in (1.2, 3.05, 4.85):
                sc.line([(s + 0.11, 5.07, zz), (s + 0.11, 6.4, zz)], 1.8, tint(0.8))
        sc.soffit(s - 0.095, s + 0.16, 0.01, 6.25, 5.016, tint(0.77), tint(0.90), 0.95)
        sc.line([(s + 0.16, 5.023, 0), (s + 0.16, 5.023, 6.18)], 0.7, tint(0.18))
        # Lower lateral bracing sits under the crossbeam flanges.
        if s < 15:
            for zz0, zz1 in [(0.07, 6.10), (6.10, 0.07)]:
                dy = 0.086
                strip = [
                    (s - dy, 4.96, zz0),
                    (s + dy, 4.96, zz0),
                    (s + 2 + dy, 4.96, zz1),
                    (s + 2 - dy, 4.96, zz1),
                ]
                sc.face(strip, tint(0.35), tint(0.85), 0.95)
                sc.line(
                    [(s - dy, 4.957, zz0), (s + 2 - dy, 4.957, zz1)], 0.62, tint(0.08)
                )
    g.end()


def front_girder(sc):
    g = sc.g
    rr = Random(pen.seed + 716)
    g.group("riveted-plate-girder")
    # Sleepers just clear the top flange, the rail head rests above both.
    for k in range(-71, 32):
        s = k * 0.41
        sc.side(
            s,
            s + 0.26,
            6.63,
            6.81,
            -0.06,
            tint(rr.uniform(0.43, 0.69)),
            tint(0.83),
            0.78,
        )
        sc.line([(s + 0.03, 6.76, -0.061), (s + 0.22, 6.76, -0.061)], 0.7, tint(0.2))
    for z in (0.48, 2.02):
        for y, th, fill in [
            (6.80, 0.036, 0.75),
            (6.832, 0.074, 0.61),
            (6.89, 0.055, 0.71),
        ]:
            sc.side(-31, 13, y, y + th, z, tint(fill), tint(0.83), 0.64)
        sc.line([(-31, 6.944, z), (13, 6.944, z)], 1.18, tint(0.12))
    # Web plate faces: deep shadow below top angle, corrosion under drips, a light centre.
    for idx, s in enumerate(range(-31, 14, 3)):
        b = s + 3
        z = 0
        face = [(s, 4.82, z), (b, 4.82, z), (b, 6.64, z), (s, 6.64, z)]
        pts = [sc.p(*v) for v in face]
        x0, y0, x1, y1 = bounds(pts)
        if x1 < -5 or x0 > pen.W + 5:
            continue
        d = join(pts) + "Z"
        g.path(d, tint(rr.uniform(0.08, 0.15)), tint(0.79), 1.25)
        g.clip(d)
        # Each cap projects its sunward overhang onto the web.
        cap = 0.22
        drop = cap / 0.96
        sc.side(s, b, 6.58 - drop, 6.58, z, tint(0.52), "none")
        for k in range(6):
            yy = 6.58 - drop + 0.019 * k
            sc.line([(s, yy, z), (b, yy, z)], 0.65, tint(0.75))
        scale = sc.cam.scale(s + 1.4, 0)
        # Accreted hatch bands hug the corner and run out in unequal tapers.
        count = int((x1 - x0) * pen.density / 2.8) + 8
        for k in range(count):
            u = s + 3.1 * (k + rr.uniform(-0.32, 0.32)) / count
            v = (u - s) / 3
            hi = 6.41 - rr.uniform(0.03, 0.10)
            span = (
                0.15
                + 0.38 * (0.5 + 0.5 * cos(v * 4.1 + idx * 1.88)) ** 2
                + rr.uniform(0.02, 0.14)
            )
            if rr.random() < 0.86:
                sc.line(
                    [
                        (u, hi, z),
                        (u - 0.12 * span, hi - span * 0.48, z),
                        (u - 0.26 * span, hi - span, z),
                    ],
                    rr.uniform(0.52, 0.93),
                    tint(rr.uniform(0.45, 0.70)),
                )
            low = 4.96 + rr.uniform(-0.03, 0.09)
            up = (0.15 + 0.21 * (0.5 + 0.5 * sin(v * 8.6 + idx)) ** 2) * rr.uniform(
                0.65, 1.6
            )
            sc.line(
                [
                    (u, low, z),
                    (u + 0.17 * up, low + up * 0.56, z),
                    (u + 0.31 * up, low + up, z),
                ],
                rr.uniform(0.48, 0.85),
                tint(rr.uniform(0.35, 0.67)),
            )
        for j in range(4):
            uu = rr.uniform(s + 0.15, b - 0.15)
            vv = rr.uniform(5.15, 6.19)
            for k in range(rr.randint(8, 28)):
                u = uu + rr.gauss(0, 0.13)
                v = vv + rr.gauss(0, 0.09)
                ln = rr.uniform(0.012, 0.15)
                sc.line(
                    [
                        (u, v, z),
                        (u + ln * 0.07, v - ln * 0.63, z),
                        (u + ln * 0.11, v - ln, z),
                    ],
                    rr.uniform(0.40, 0.92),
                    tint(rr.uniform(0.31, 0.63)),
                )
        # Thicker deposits in the pocket below a seam, disappearing into scratched paper.
        for edge in (s + 0.09, b - 0.16):
            for k in range(round(31 * pen.density)):
                off = abs(rr.gauss(0, 0.105))
                u = edge + off
                v = rr.uniform(5.02, 6.36)
                ll = rr.uniform(0.018, 0.21) * (1 + (0.12 - min(0.12, off)))
                sc.line(
                    [
                        (u, v, z),
                        (u + 0.09 * ll, v - ll * 0.4, z),
                        (u + 0.22 * ll, v - ll, z),
                    ],
                    rr.uniform(0.5, 1.13),
                    tint(rr.uniform(0.43, 0.76)),
                )
        for k in range(round(50 * pen.density)):
            u = rr.uniform(s + 0.1, b - 0.1)
            v = rr.uniform(6.24, 6.40)
            sc.line(
                [(u, v, z), (u + rr.uniform(0.032, 0.16), v - 0.025, z)],
                rr.uniform(0.4, 0.67),
                tint(rr.uniform(0.48, 0.73)),
            )
        # Scattered scratches follow rolling and repairs rather than even screen noise.
        for k in range(62):
            u = rr.uniform(s + 0.04, b - 0.05)
            v = rr.uniform(4.87, 6.49)
            ll = rr.uniform(0.022, 0.20)
            sc.line(
                [(u, v, z), (u + ll, v + rr.uniform(-0.012, 0.012), z)],
                rr.uniform(0.35, 0.68),
                tint(rr.uniform(0.19, 0.42)),
            )
        g.end()
        # Built-up angles: web tongue, offset projecting leg, and its cast edge.
        dz = 0.18
        shadow = [
            (s + 0.07, 4.87, 0),
            (s + 0.07 + dz * 0.50 / 0.96, 4.87, 0),
            (s + 0.07 + dz * 0.50 / 0.96, 6.5 - dz / 0.96, 0),
            (s + 0.07, 6.50, 0),
        ]
        sc.face(shadow, tint(0.58), "none")
        sc.side(s - 0.11, s + 0.10, 4.84, 6.60, -0.025, tint(0.24), tint(0.85), 1.07)
        sc.face(
            [
                (s - 0.035, 4.85, 0),
                (s - 0.035, 4.85, -dz),
                (s - 0.035, 6.59, -dz),
                (s - 0.035, 6.59, 0),
            ],
            tint(0.58),
            tint(0.81),
            0.78,
        )
        sc.side(s - 0.038, s + 0.027, 4.84, 6.60, -dz, tint(0.20), tint(0.85), 1.10)
        for k in range(9):
            yy = 5.03 + k * 0.171
            rivet(sc, s + 0.049, yy, -0.038, 0.031)
        if idx % 3 == 1:
            # Splice plate with staggered columns of rivets.
            sc.side(
                b - 0.57, b - 0.23, 4.94, 6.49, -0.026, tint(0.22), tint(0.75), 0.93
            )
            for k in range(8):
                for h in (0, 1):
                    rivet(
                        sc,
                        b - 0.49 + h * 0.17,
                        5.02 + k * 0.18 + 0.052 * h,
                        -0.029,
                        0.032,
                    )
        for y in (4.90, 6.47):
            sc.side(s, b, y - 0.055, y + 0.075, -0.03, tint(0.38), tint(0.71), 0.68)
            for k in range(14):
                u = s + 0.12 + k * 0.215
                rivet(sc, u, y + 0.003, -0.04, 0.032)
                if rr.random() < 0.32:
                    ln = rr.uniform(0.025, 0.14)
                    sc.line(
                        [
                            (u + 0.015, y - 0.036, -0.015),
                            (u + 0.022, y - 0.036 - ln, -0.015),
                        ],
                        0.53,
                        tint(0.51),
                    )
    for yy, th, zz in [
        (4.80, 0.08, -0.17),
        (4.885, 0.042, -0.125),
        (6.525, 0.065, -0.15),
        (6.60, 0.058, -0.21),
    ]:
        sc.side(
            -31, 13, yy, yy + th, zz, tint(0.47 if yy < 5 else 0.57), tint(0.84), 1.1
        )
        sc.line([(-31, yy + th, zz), (13, yy + th, zz)], 1.1, tint(0.12))
    sc.soffit(-31, 13, -0.18, 0.18, 4.795, tint(0.81), tint(0.89), 0.95)
    for k in range(-90, 64):
        s = k * 0.22
        x, y = sc.p(s, 4.79, -0.073)
        rad = 0.021 * sc.cam.scale(s, 0)
        if -3 < x < pen.W + 3:
            g.ellipse(x, y, rad, rad * 0.51, tint(0.15))
    # Small cast date plate on the web, all lettering drawn as native strokes.
    u = 3.61
    y = 5.64
    z = -0.045
    wid = 0.91
    ht = 0.32
    plaque = [
        (u - wid / 2, y - 0.06, z),
        (u - wid * 0.38, y - ht / 2, z),
        (u + wid * 0.38, y - ht / 2, z),
        (u + wid / 2, y - 0.06, z),
        (u + wid / 2, y + 0.065, z),
        (u + wid * 0.38, y + ht / 2, z),
        (u - wid * 0.38, y + ht / 2, z),
        (u - wid / 2, y + 0.06, z),
    ]
    sc.face(plaque, tint(0.68), tint(0.91), 1)
    digits = [
        [(0, 0.76), (0.48, 1), (0.48, 0), (0.12, 0), (0.86, 0)],
        [
            (0.93, 0.52),
            (0.17, 0.55),
            (0, 0.75),
            (0.1, 0.96),
            (0.71, 1),
            (0.95, 0.84),
            (0.90, 0.19),
            (0.62, 0),
            (0.11, 0.04),
        ],
        [
            (0.1, 0.11),
            (0, 0.32),
            (0.06, 0.86),
            (0.28, 1),
            (0.70, 0.99),
            (0.88, 0.87),
            (0.94, 0.2),
            (0.72, 0.01),
            (0.3, 0),
            (0.1, 0.11),
        ],
        [(0.02, 0.76), (0.03, 1), (0.94, 1), (0.41, 0)],
    ]
    for i, glyph in enumerate(digits):
        sc.line(
            [
                (u - 0.25 + i * 0.137 + dx * 0.088, y - 0.083 + dy * 0.154, z - 0.006)
                for dx, dy in glyph
            ],
            0.92,
            tint(0.075),
        )
    for du in (-0.39, 0.39):
        rivet(sc, u + du, y, z - 0.009, 0.025)
    g.end()
