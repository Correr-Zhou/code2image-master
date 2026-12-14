"""Distant floodplain, broken reflections, low mud bar and riparian plants."""

import pen
from pen import n, xy, tint, join, stroke
from math import sin, cos, pi
from random import Random


def sky(sc):
    g = sc.g
    rr = Random(pen.seed + 1)
    g.group("high-sky")
    # Very faint deposits of cirrus. Bundles taper at the ends of each cloud.
    for cx, cy, ww in [
        (111, 84, 155),
        (262, 106, 198),
        (40, 174, 108),
        (465, 59, 110),
        (1289, 46, 147),
        (1495, 33, 68),
    ]:
        for j in range(27):
            t = rr.random()
            s = rr.uniform(-0.8, 0.35)
            xx = cx + s * ww
            yy = cy + (t - 0.5) * 17 + s * 5
            span = ww * rr.uniform(0.12, 0.9) * sin(pi * (t * 0.82 + 0.09))
            g.path(
                f"M{n(xx)} {n(yy)} q{n(span*.48)} {n(-3+s*2)} {n(span)} {n(-4+rr.uniform(-2,2))}",
                "none",
                tint(rr.uniform(0.09, 0.24)),
                rr.uniform(0.32, 0.76),
            )
    g.end()


def branches(g, rr, x, y, length, angle, depth, col, w, spring=False):
    dx, dy = cos(angle) * length, sin(angle) * length
    swivel = rr.uniform(-0.14, 0.14)
    xx = x + dx
    yy = y + dy
    g.path(
        f"M{n(x)} {n(y)} q{n(dx*.52+dy*swivel)} {n(dy*.55)} {n(dx)} {n(dy)}",
        "none",
        col,
        w,
    )
    if depth:
        for sign in (-1, 1):
            t = rr.uniform(0.66, 1)
            branches(
                g,
                rr,
                x + dx * t,
                y + dy * t,
                length * rr.uniform(0.52, 0.75),
                angle + sign * rr.uniform(0.25, 0.74),
                depth - 1,
                col,
                max(0.32, w * 0.63),
                spring,
            )
    elif spring:
        for f in (0.45, 0.87):
            bx = x + dx * f
            by = y + dy * f
            g.path(f"M{n(bx)} {n(by)}q-2 -2.5 -1.3 -4.5 q2.5 1.3 1.3 4.5Z", col, "none")


def distance(sc):
    g = sc.g
    rr = Random(pen.seed + 81)
    g.group("far-shore")
    def shore_y(x):
        return sc.cam.h + 4 + sin(x * 0.006) * 2.4 + sin(x * 0.015) * 1.7 + 0.006 * x

    # Shore below the flight path. Tree height falls into the haze on the open bend.
    for depth in range(2):
        pts = []
        for x in range(-9, pen.W + 14, 3):
            amp = 9 + 14 * (0.5 + 0.5 * cos((x - 510) * 0.009)) ** 3
            if x > 840:
                amp *= 0.43
            form = abs(sin(0.034 * x + depth) + 0.5 * sin(0.071 * x + 1.6)) * 0.5 + 0.3
            yy = shore_y(x) - 6 - depth * 1.4 - amp * form - rr.uniform(0, 2)
            pts.append((x, yy))
        g.poly(pts + [(pen.W + 14, shore_y(pen.W) + 4), (-9, shore_y(0) + 4)], tint(0.065 + 0.02 * depth), "none")
        for start in range(0, len(pts) - 10, 7):
            if rr.random() < 0.75:
                g.line(
                    pts[start : start + rr.randint(3, 13)],
                    0.55,
                    tint(rr.uniform(0.21, 0.36)),
                )
    for cx, ht, ct in [
        (82, 15, 6),
        (431, 20, 7),
        (508, 28, 10),
        (672, 15, 7),
        (757, 14, 7),
        (843, 18, 5),
        (1157, 10, 4),
        (1391, 13, 7),
    ]:
        for j in range(ct):
            x = cx + rr.uniform(-30, 30)
            y = shore_y(x) - 3
            branches(
                g,
                rr,
                x,
                y,
                ht * rr.uniform(0.29, 0.59),
                -1.58 + rr.uniform(-0.12, 0.12),
                3,
                tint(rr.uniform(0.31, 0.48)),
                0.85,
            )
        for j in range(ct * 14):
            x = cx + rr.gauss(0, 19)
            yy = shore_y(x) - 4 - abs(rr.gauss(0, ht * 0.37))
            g.path(
                f"M{n(x)} {n(yy)}q1.2 -1.4 2.9 -1 m1.1 .8 1.7 -.6",
                "none",
                tint(rr.uniform(0.18, 0.39)),
                0.62,
            )
    # A small cluster of low boathouses tucked behind the reed line.
    for x, w, h in [(563, 18, 6), (585, 24, 5), (630, 11, 4), (796, 14, 4)]:
        y = shore_y(x) - 3
        g.poly(
            [
                (x, y),
                (x, y - h),
                (x + w * 0.27, y - h - 3),
                (x + w, y - h - 2),
                (x + w, y),
            ],
            tint(0.10),
            tint(0.48),
            0.55,
        )
        g.poly(
            [
                (x - 1, y - h),
                (x + w * 0.27, y - h - 4),
                (x + w + 1, y - h - 3),
                (x + w - 2, y - h),
            ],
            tint(0.47),
            "none",
        )
        for k in range(1, 4):
            g.line(
                [(x + w * k / 5, y - h + 2), (x + w * k / 5, y - 1)], 0.75, tint(0.5)
            )
    for j in range(118):
        x = rr.uniform(-30, pen.W)
        y = shore_y(x) + rr.uniform(-3, 4)
        L = rr.uniform(5, 49)
        stroke(
            g,
            [(x, y), (x + L * 0.5, y + rr.uniform(-0.8, 0.8)), (x + L, y - 0.7)],
            rr.uniform(0.35, 1.3),
            tint(rr.uniform(0.31, 0.63)),
        )
    g.end()


def water(sc):
    g = sc.g
    rr = Random(pen.seed + 99)
    g.group("river")
    # Broken bands cluster about wave trains; the long intervals are bare paper.
    far_water = sc.cam.h + 16
    for i in range(round(342 * pen.water_density)):
        x = rr.uniform(-65, pen.W + 10)
        v = rr.random() ** 1.4
        y = far_water + v * (pen.H + 10 - far_water)
        spread = rr.uniform(8, 34) * (1 + 1.1 * v)
        lines = rr.randrange(2, 8)
        for j in range(lines):
            sx = x + rr.gauss(0, spread * 0.46)
            sy = y + rr.gauss(0, 1.1 + 1.5 * v)
            L = spread * rr.uniform(0.18, 1.58)
            stroke(
                g,
                [
                    (sx, sy),
                    (sx + 0.61 * L, sy + rr.uniform(-1.4, 1.4)),
                    (sx + L, sy + rr.uniform(-0.8, 0.8)),
                ],
                rr.uniform(0.32, 1.0) * (1 + v * 0.3),
                tint(rr.uniform(0.17, 0.44)),
            )
    # Reflect both exposed masonry faces and break their marks with the current.
    for pier_s, count in [(-32, 500), (-13, 1150)]:
        for i in range(round(count * pen.water_density)):
            y = rr.uniform(0, 4.48)
            side_face = i % 6 == 0
            if side_face:
                s, z = pier_s + rr.uniform(-0.85, 0.85), -0.28 + 0.13 * y / 4.55
            else:
                s = pier_s + 0.85 + 0.11 * (1 - y / 4.55)
                z = rr.uniform(-0.25, 6.54)
            xx, yy = sc.p(s, -y, z)
            xx += 4 * sin(0.54 * yy) + 1.5 * sin(0.38 * yy) + rr.uniform(-1, 1) * (2 + 2 * y)
            L = rr.uniform(2.8, 20) * (1 + y * 0.29)
            if xx < -L or yy > pen.H + 3:
                continue
            value = rr.uniform(0.31, 0.78) * (1 - 0.075 * y)
            stroke(
                g,
                [(xx, yy), (xx + L * 0.42, yy + rr.uniform(-1.6, 1.5)),
                 (xx + L, yy + rr.uniform(-0.9, 1.0))],
                rr.uniform(0.40, 1.70), tint(value * (0.79 if side_face else 1)),
            )
    # Deck shadow on the water. A directional ray takes (s,y,z) to its intercept.
    dzds = (0.50, 0.96)
    for i in range(round(480 * pen.water_density)):
        s = rr.uniform(-27, 0)
        z = rr.uniform(0, 6.18)
        height = 4.85
        xx, yy = sc.p(s + height * dzds[0], 0, z + height * dzds[1])
        L = rr.uniform(2, 19)
        if 0 < xx < pen.W and yy > far_water:
            g.line(
                [(xx, yy), (xx + L * 0.6, yy + 0.1), (xx + L, yy - 0.34)],
                rr.uniform(0.35, 0.9),
                tint(rr.uniform(0.15, 0.40)),
            )
    g.end()


def bar_y(x):
    return (
        pen.H
        - (x - 988) * 0.218
        + 5.5 * sin((x - 992) * 0.015)
        + 5 * sin(x * 0.031)
        + 3 * cos(x * 0.065)
        + 1.5 * sin(x * 0.162)
    )


def bank(sc):
    g = sc.g
    rr = Random(pen.seed + 333)
    g.group("exposed-mud-bar")
    edge = [(x, bar_y(x)) for x in range(936, pen.W + 10, 2)]
    d = join(edge + [(pen.W + 10, pen.H + 30), (936, pen.H + 30)]) + "Z"
    g.path(d, tint(0.115), tint(0.66), 1.25)
    g.clip(d)
    for j in range(2250):
        x = rr.uniform(936, pen.W + 5)
        y = rr.uniform(715, pen.H + 6)
        yy = bar_y(x)
        if y < yy:
            continue
        band = sin(y * 0.25 + x * 0.035) + sin(x * 0.087 - y * 0.03) * 0.7
        if band < -0.4 and rr.random() < 0.7:
            continue
        L = rr.uniform(1, 10)
        col = tint(rr.uniform(0.24, 0.68))
        g.path(
            f"M{n(x)} {n(y)}q{n(L*.4)} {n(rr.uniform(-1.8,.8))} {n(L)} {n(rr.uniform(-1.5,.5))}",
            "none",
            col,
            rr.uniform(0.36, 0.97),
        )
    for i in range(156):
        x = rr.uniform(956, pen.W + 4)
        y = bar_y(x) + rr.uniform(1, 44)
        r = rr.uniform(0.6, 3.4)
        g.path(
            f"M{n(x)} {n(y)}q{n(r*.45)} {n(-r)} {n(r*1.2)} {n(-r*.7)} l{n(r*.7)} {n(r*.7)} q{n(-r)} {n(r*.35)} {n(-r*1.9)} 0Z",
            tint(0.16),
            tint(0.51),
            0.58,
        )
    g.end()
    for j in range(64):
        x = rr.uniform(953, pen.W)
        yy = bar_y(x) + rr.uniform(-3, 2)
        L = rr.uniform(4, 34)
        stroke(
            g,
            [(x - L, yy + 1), (x - L * 0.24, yy + 0.7), (x, yy - 0.45)],
            rr.uniform(0.45, 1.1),
            tint(0.67),
        )
    # Individual sedge fans and overwintered seed heads, concentrated on firm ground.
    for cx, dy, ht, num in [
        (1030, 8, 15, 22),
        (1138, 10, 27, 42),
        (1226, 7, 34, 60),
        (1396, 6, 48, 72),
        (1483, 12, 68, 81),
        (1314, 31, 21, 45),
        (1530, 42, 36, 48),
    ]:
        for j in range(num):
            x = cx + rr.gauss(0, 17)
            y = bar_y(x) + dy + rr.uniform(0, 16)
            h = ht * rr.uniform(0.2, 1.17)
            bend = rr.uniform(-0.59, 0.86) * h
            ex, ey = x + bend, y - h
            mid = (x + bend * 0.11, y - h * 0.62)
            if j % 9 == 0 and h > 14:
                g.path(
                    f"M{xy((x,y))}Q{xy(mid)} {xy((ex,ey))}",
                    "none",
                    tint(0.76),
                    rr.uniform(0.55, 1.06),
                )
                for k in range(5):
                    t = k * 0.14
                    xx = ex - bend * 0.23 * t
                    yy = ey + h * 0.30 * t
                    g.path(
                        f"M{xy((xx,yy))}q-3 -.3 -4 -4 q3 .8 4 4 m0 1 q3 -1 4 -5 q-3 1 -4 5Z",
                        tint(0.78),
                        "none",
                    )
            else:
                b = rr.uniform(0.52, 1.7)
                g.path(
                    f"M{xy((x-b*.5,y))}Q{xy(mid)} {xy((ex,ey))} Q{xy((mid[0]+b*1.9,mid[1]))} {xy((x+b*.45,y))}Z",
                    tint(rr.uniform(0.40, 0.84)),
                    "none",
                )
    for x, inset, ht in [(1456, 27, 41), (1465, 30, 55), (1385, 22, 23)]:
        branches(g, rr, x, bar_y(x) + inset, ht, -1.87, 2, tint(0.81), 2.2, True)
    g.end()
