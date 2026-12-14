"""The façade, cup service, furniture and light receivers of the corner café."""

from math import sin, cos, pi
import random
import drawing as g
from drawing import (
    C,
    pt,
    fmt,
    add,
    sub,
    mix,
    mul,
    length,
    unit,
    path,
    line,
    poly,
    ellipse,
    rect,
    group,
    end,
    put,
    wall,
    paint3,
    stroke3,
    rnd3,
    disc3,
)
from figures import origin, mug


def clipped(points, dist):
    result = []
    for i, b in enumerate(points):
        a = points[i - 1]
        da, db = dist(a), dist(b)
        if (da < 0) != (db < 0):
            result.append(mix(a, b, da / (da - db)))
        if db >= 0:
            result.append(b)
    return result


def in_shadow(points):
    """Clip to the canopy shadow volume on the receiving polygon itself."""
    a = clipped(points, lambda p: g.sun_x(p[2]) - p[0])
    a = clipped(a, lambda p: p[1] + 1.08 - g.LIGHT[1] * (g.EAVE - p[2]))
    return clipped(a, lambda p: g.FAR + g.LIGHT[1] * (g.EAVE - p[2]) - p[1])


def plane(points, lit, shade):
    paint3(points, lit)
    a = in_shadow(points)
    if len(a) > 2:
        paint3(a, shade)


def tint(p):
    return p[0] < g.sun_x(p[2]) and p[1] >= -1.08 + g.LIGHT[1] * (g.EAVE - p[2])


def wall_band(z, h, sun, shade):
    plane(
        [(-6, g.FAR, z), (6, g.FAR, z), (6, g.FAR, z + h), (-6, g.FAR, z + h)],
        sun,
        shade,
    )


def setting(beat):
    P = g.P
    group('id="pavement-' + str(beat) + '"')
    rect(-4000, -4000, 8000, 8000, C["floor"])
    plane(
        [(-17, -10, 0), (18, -10, 0), (18, 12, 0), (-17, 12, 0)], C["floor"], C["shade"]
    )
    # Paving joints run along the two ground axes and stop at adjoining slabs.
    stones = random.Random(731)
    xs = [-5.4, -3.86, -2.62, -1.19, 0.38, 1.74, 3.20, 4.7]
    for j in range(-6, 3):
        y = j * 0.82 + 0.15
        for i in range(len(xs) - 1):
            x0 = xs[i] + 0.52 * (j % 2)
            x1 = xs[i + 1] + 0.52 * (j % 2)
            for x, y0, x2, y2 in [
                (x0, y, x1 - 0.016, y),
                (x0, y + 0.007, x0, y + 0.80),
            ]:
                start = (x, y0, 0)
                stop = (x2, y2, 0)
                delta = (0, 0.006, 0) if x != x2 else (0.006, 0, 0)
                plane(
                    [start, stop, add(stop, delta), add(start, delta)],
                    "#dcb379",
                    "#91a4ab",
                )
            for n in range(26):
                x = stones.uniform(x0, x1)
                yy = stones.uniform(y + 0.02, y + 0.79)
                sw = stones.uniform(0.006, 0.030)
                ht = stones.uniform(0.002, 0.008)
                p = [
                    (x, yy, 0),
                    (x + sw * 0.72, yy + 0.003, 0),
                    (x + sw, yy + ht, 0),
                    (x - 0.004, yy + ht, 0),
                ]
                paint3(
                    p,
                    (
                        ("#96a7ad" if tint(p[0]) else "#dcb984")
                        if n % 3
                        else ("#b5c2c3" if tint(p[0]) else "#ffe0a2")
                    ),
                )
    end()
    group('id="facade-' + str(beat) + '"')
    wall(-8, 0, 8, 9, C["wall"])
    zone = [(-8, g.FAR, 0), (8, g.FAR, 0), (8, g.FAR, 7), (-8, g.FAR, 7)]
    plane(zone, C["wall"], C["shadowwall"])
    # Broken flecks of lime plaster. Low-frequency passages of unmarked wall remain.
    rng = random.Random(534)
    for j in range(1700):
        x = rng.uniform(-3.65, 2.6)
        z = rng.uniform(0.14, 3.9)
        p = (x, g.FAR, z)
        if -0.62 > x > -3.4 and 1.10 < z < 2.91:
            continue
        if sin(x * 3.1 + z * 3.2) * cos(z * 1.6 - x) > 0.3 and j % 5:
            continue
        q = P(p)
        size = rng.uniform(0.28, 0.9) * P.s / 180
        col = (
            ("#afbbb0" if j % 3 else "#879e9a")
            if tint(p)
            else ("#ffe8b3" if j % 3 else "#e7c68f")
        )
        path(
            f"M{pt(q)} l{fmt(size*2.5)} {fmt(-size*.25)} l{fmt(size*.46)} {fmt(size*.43)} l{fmt(-size*2.7)} {fmt(size*.35)}Z",
            col,
        )
    # Glazed tile skirting, two courses with a slim top moulding.
    wall_band(0.0, 0.25, "#b19c78", "#637e80")
    tile_w = 0.315
    for j in range(-14, 12):
        x = j * tile_w
        wall(
            x + 0.007,
            0.016,
            x + tile_w - 0.005,
            0.222,
            (
                ("#70908b" if j % 3 == 1 else "#789591")
                if tint((x, g.FAR, 0.13))
                else ("#bcae88" if j % 3 == 1 else "#b8a57f")
            ),
        )
        if j % 2 == 0:
            z = 0.12
            cx = x + tile_w / 2
            col = "#658580" if tint((x, g.FAR, 0.13)) else "#a69d79"
            for sign in [-1, 1]:
                paint3(
                    [
                        (cx, g.FAR, z),
                        (cx + sign * 0.048, g.FAR, z + 0.038),
                        (cx + sign * 0.085, g.FAR, z + 0.032),
                        (cx + sign * 0.051, g.FAR, z - 0.003),
                    ],
                    col,
                )
                paint3(
                    [
                        (cx, g.FAR, z - 0.008),
                        (cx + sign * 0.036, g.FAR, z - 0.028),
                        (cx + sign * 0.055, g.FAR, z - 0.060),
                        (cx + sign * 0.017, g.FAR, z - 0.040),
                    ],
                    col,
                )
    wall_band(0.221, 0.028, "#cbb893", "#91a59e")
    wall_band(0.249, 0.014, "#d9c79d", "#9bada4")
    end()


def object_local(x, y, z, s=1):
    origin(g.P((x, y, z)), g.P.s * s)


def espresso():
    # Bell-shaped group head, pressure gauge, a portafilter and two cups at the tray.
    object_local(-1.53, 1.31, 1.158, 0.0034)
    path("M-73 -5 L-72 -21 L46 -20 L53 -10 L48 1 L-67 5Z", "#213d41")
    path("M-68 -16 L47 -17 L48 -11 L-66 -7Z", "#9aa79a")
    path(
        "M-65 -22 L-66 -95 Q-68 -109 -58 -114 Q-62 -132 -48 -144 Q-38 -154 -21 -155 Q-6 -154 5 -142 Q17 -132 13 -113 L20 -108 L18 -69 L4 -63 L-5 -58 L-7 -21Z",
        "#b38d72",
    )
    path("M-63 -102 L-51 -110 L-52 -25 L-64 -22Z", "#827e71")
    path("M-58 -117 Q-58 -143 -34 -150 L-40 -140 Q-49 -129 -47 -118Z", "#d0b497")
    path(
        "M-33 -154 L-33 -162 Q-38 -169 -31 -174 Q-23 -178 -20 -170 Q-18 -165 -25 -162 L-23 -154Z",
        "#d3b99a",
    )
    path("M-65 -115 Q-35 -121 15 -113 L18 -106 Q-23 -111 -65 -108Z", "#c8b096")
    ellipse(-14, -90, 15, 16, "#536c69")
    ellipse(-14, -91, 11.7, 12.5, "#ddd3b6")
    path("M-21 -96 L-15 -88 L-9 -99", "none", "#71827a", 2)
    path("M-23 -64 L21 -68 L27 -62 L24 -56 L-17 -52Z", "#647d77")
    path("M-14 -55 L15 -57 L12 -47 L-6 -45Z", "#d1b69a")
    path("M12 -54 L37 -49 Q45 -50 52 -43 Q53 -39 47 -38 L27 -46 L10 -49Z", "#283f41")
    path("M-3 -47 L-3 -41 M18 -86 Q34 -86 31 -68 L33 -51", "none", "#c4c6b2", 3.1)
    for i in range(6):
        path(f"M{-55+i*5} -91 l0 47", "none", "#978b78", 1.6)
    path("M-16 -32 Q-5 -35 5 -32 L3 -23 Q-5 -19 -13 -24Z", "#d7d5ba")
    path("M3 -32 Q14 -34 11 -28 Q10 -25 3 -26", "none", "#cfd3bc", 2.2)
    end()


def ledge_cups():
    for x, stacks in [(-0.92, 2), (-0.72, 1)]:
        for j in range(2):
            disc3(
                x,
                1.07,
                1.152 + j * 0.009,
                0.087 - j * 0.005,
                0.068 - j * 0.004,
                "#829590" if not j else "#e3d9ba",
            )
        for j in range(stacks):
            q = g.P((x, 1.06, 1.201 + 0.048 * j))
            mug(q, g.P.s * 0.0036, False, 1 if not j else -6, "#d9d5bb")


def service(beat):
    group('id="serving-window-' + str(beat) + '"')
    wall(-3.52, 1.07, -0.50, 2.96, "#78928a", 1.22)
    wall(-3.49, 1.105, -0.53, 2.92, C["frame"], 1.20)
    wall(-3.425, 1.15, -0.608, 2.85, C["glass"], 1.17)
    # Glass panes and the quiet, raked reflections in the top lights.
    for j in range(5):
        x = -3.43 + j * 0.56
        wall(x, 2.17, x + 0.53, 2.84, ["#476663", "#506d69", "#436460"][j % 3], 1.155)
        paint3(
            [
                (x + 0.02, 1.145, 2.20),
                (x + 0.30, 1.145, 2.22),
                (x + 0.51, 1.145, 2.81),
                (x + 0.39, 1.145, 2.81),
            ],
            "#5a7770",
        )
        wall(x + 0.51, 2.15, x + 0.545, 2.85, "#24494a", 1.14)
    wall(-3.43, 2.113, -0.602, 2.17, "#193e40", 1.14)
    wall(-3.43, 2.155, -0.603, 2.172, "#82958a", 1.12)
    # High shelf: grouped jars and handled cups, subdued behind the counter.
    wall(-3.40, 1.756, -0.64, 1.785, "#608079", 1.15)
    for j, x in enumerate([-3.21, -3.045, -2.91, -1.62, -1.46, -1.29]):
        q = g.P((x, 1.19, 1.79))
        origin(q, g.P.s * 0.0026)
        if j < 3:
            h = [-74, -58, -65][j]
            path(
                f"M-17 0 L-19 {h+17} Q-19 {h+10} -12 {h+8} L-11 {h+2} L10 {h+2} L12 {h+8} Q18 {h+9} 17 {h+18} L17 -1Z",
                "#68847c",
            )
            rect(-13, h - 2, 26, 7, "#a6aa92")
            path(f"M-13 {h+18} l2 28", "none", "#98aa98", 2)
        else:
            path("M-17 -25 L18 -25 L16 -4 Q2 4 -12 -3Z", "#8e9f8f")
            path("M16 -21 Q34 -26 29 -12 Q26 -7 16 -9", "none", "#8e9f8f", 3.3)
        end()
    # A continuous back bar runs underneath the machine and meets the service ledge.
    bar = [
        (-3.43, 1.70, 1.151),
        (-0.61, 1.70, 1.151),
        (-0.61, 1.17, 1.151),
        (-3.43, 1.17, 1.151),
    ]
    jamb = g.P((-0.61, 1.17, 1.151))[0]
    paint3(clipped(bar, lambda p: jamb - g.P(p)[0]), "#6f8980")
    wall(-3.43, 1.123, -0.61, 1.151, "#56716d", 1.17)
    espresso()
    end()


def sill(beat):
    group('id="stone-counter-' + str(beat) + '"')
    x0, x1 = -3.49, -0.51
    top = 1.15
    paint3(
        [(x0, 1.22, top), (x1, 1.22, top), (x1, 0.91, top), (x0, 0.91, top)], "#dcc6a5"
    )
    wall(x0, 1.093, x1, top, "#7a8880", 0.91)
    stroke3([(x0, 0.91, top - 0.007), (x1, 0.91, top - 0.007)], "#f0dab9", 0.011)
    paint3(
        [(x1, 1.22, top), (x1, 0.91, top), (x1, 0.91, 1.093), (x1, 1.22, 1.093)],
        "#a19982",
    )
    for x in [-2.74, -1.47, -0.72]:
        paint3(
            [
                (x, 0.905, 1.09),
                (x + 0.045, 0.905, 1.09),
                (x + 0.045, 1.17, 0.97),
                (x, 1.17, 0.97),
            ],
            "#708c86",
        )
    ledge_cups()
    end()


def awning(beat):
    group('id="striped-canvas-' + str(beat) + '"')
    # Bracket pivots under the awning's forward edge.
    for x in [-2.37, 0.98]:
        for z in [2.49, 2.53]:
            stroke3([(x, 1.19, z), (x, -1.03, g.EAVE - 0.05)], "#576f67", 0.02)
        disc3(x, 1.17, 2.48, 0.038, 0.034, "#7b8b78")
    front = -1.08
    n = 23
    band = 0.255
    for i in range(n):
        x = g.END - (n - i) * band
        xr = x + band
        base = ("#c97054", "#eed1a0")[i % 2]
        flap = ("#a85949", "#d8b488")[i % 2]

        def plane_strip(a, b, color):
            paint3(
                [
                    (a, g.FAR, 3.68),
                    (b, g.FAR, 3.68),
                    (b, front, g.EAVE),
                    (a, front, g.EAVE),
                ],
                color,
            )

        plane_strip(x, xr, base)
        if i % 2:
            plane_strip(x + 0.018, x + 0.029, "#d48d68")
            plane_strip(xr - 0.032, xr - 0.022, "#dca37b")
        else:
            plane_strip(x + 0.009, x + 0.014, "#e09e78")
        A, B, Cc, D = [
            g.P(p)
            for p in [
                (x, front, g.EAVE),
                (xr, front, g.EAVE),
                (xr, front, 3.374),
                (x, front, 3.374),
            ]
        ]

        def r(f, z):
            return pt(g.P((x + band * f, front, z)))

        path(
            f"M{pt(A)} L{pt(B)} L{pt(Cc)} C{r(.96,3.303)} {r(.12,3.290)} {pt(D)}Z", flap
        )
        path(
            f"M{r(.04,3.379)} Q{r(.37,3.273)} {r(.95,3.366)}",
            "none",
            "#bd9272" if i % 2 else "#8b5347",
            g.P.s * 0.006,
        )
        line([A, B], "#e5b084", 0.9)
    end()


def bentwood(c):
    P = g.P
    scale = P.s
    legs, arcs = c.parts()

    def finish(ps, w):
        # Each section gets the wood color appropriate to its position in the beam.
        for i in range(len(ps) - 1):
            a, b = ps[i : i + 2]
            color = C["woodS"] if tint(mix(a, b, 0.5)) else C["wood"]
            stroke3([a, b], color, w)

    group('class="bentwood-chair"')
    for j in sorted(range(4), key=lambda i: P.depth(legs[i][0])):
        rod = legs[j]
        a, b = rod[0], rod[1]
        out = []
        for i in range(20):
            q = mix(a, b, i / 19)
            q = add(q, (0.010 * sin(i * pi / 19) * (-1 if j % 2 else 1), 0, 0))
            out.append(q)
        finish(out, 0.028)
        stroke3(
            [
                add(mix(out[0], out[-1], t), (0.004, -0.009, 0))
                for t in [0.08, 0.44, 0.84]
            ],
            "#b68970" if tint(b) else "#d5915d",
            0.006,
        )
        stroke3([a, mix(a, b, 0.029)], "#4f4a42", 0.030)
        if len(rod) > 2:
            finish(rod[1:], 0.032)
    ring = [
        c(
            0.194 * cos(i * pi / 36),
            0.186 * sin(i * pi / 36),
            0.191 + 0.017 * cos(i * pi / 36),
        )
        for i in range(73)
    ]
    finish(ring, 0.018)
    # The second bent strip is housed into the rear of the seat; both tips meet it.
    backs = [
        c.arc(0, 0.205, 0.375, -0.213, 0.54),
        c.arc(0, 0.142, 0.296, -0.207, 0.459),
    ]
    for j, a in enumerate(backs):
        finish(a, 0.036 if j == 0 else 0.025)
        stroke3(
            [add(p, (0.008, -0.008, 0.003)) for p in a[4:27]],
            "#aa7d68" if tint(a[17]) else "#dc9867",
            0.006,
        )
    top = c.seat(0.462)
    bottom = c.seat(0.426)
    for i in range(len(top)):
        j = (i + 1) % len(top)
        p = [bottom[i], bottom[j], top[j], top[i]]
        plane(p, "#9b4e35", "#71514a")
    plane(top, C["cane"], "#bc9c80")
    # Individual interleaved seat strands are trimmed analytically to an ellipse.
    for direction in [-1, 1]:
        for j in range(-12, 13):
            offset = j / 12.6
            limit = (1 - offset**2) ** 0.5
            strand = []
            for k in range(9):
                v = -limit + (2 * limit) * k / 8
                x = (v + offset) * 0.707 * 0.218
                y = (v - offset) * 0.707 * 0.203 * direction
                strand.append(c(x, y, 0.463))
            stroke3(
                strand,
                (
                    "#997a65"
                    if tint(strand[4])
                    else ("#c08046" if direction == 1 else "#f1c681")
                ),
                0.0056,
            )
    rim = top + [top[0]]
    finish(rim, 0.016)
    for side in [-1, 1]:
        p = P(c(-0.197, side * 0.191, 0.49))
        ellipse(*p, scale * 0.0085, scale * 0.009, "#cbad79")
    end()


def flower_table(beat):
    x = 1.38
    y = 0.49
    P = g.P
    group('id="bistro-table-' + str(beat) + '"')
    # A cast iron stem flares on four feet. All touch the same pavement.
    for j in [1, 0, 2, 3]:
        theta = j * pi / 2 + 0.27
        dx = 0.20 * cos(theta)
        dy = 0.18 * sin(theta)
        ps = [
            (x + dx * t, y + dy * t, 0.147 * (1 - t) ** 2 + 0.023)
            for t in [0, 0.15, 0.34, 0.54, 0.70, 0.86, 1]
        ]
        stroke3(ps, "#35494b", 0.027)
        disc3(x + dx, y + dy, 0.015, 0.033, 0.024, "#35494b")
    stroke3([(x, y, 0.074), (x, y, 0.69)], "#35494b", 0.035)
    stroke3(
        [(x + 0.009, y - 0.012, 0.18), (x + 0.009, y - 0.012, 0.63)], "#78867b", 0.009
    )
    for z, r in [(0.12, 0.048), (0.165, 0.034), (0.61, 0.037), (0.681, 0.105)]:
        disc3(x, y, z, r, r, "#425752")
    disc3(x, y, 0.686, 0.313, 0.28, "#855643")
    disc3(x, y, 0.713, 0.313, 0.28, "#e0b68a")
    disc3(x, y, 0.723, 0.311, 0.279, "#f7e3b6")
    stroke3(
        rnd3(x, y, 0.724, 0.286, 0.254, 88) + [(x + 0.286, y, 0.724)], "#d3b88f", 0.004
    )
    vx = x - 0.005
    vy = y + 0.006

    def fp(dx, z):
        return P((vx + dx, vy, 0.725 + z))

    origin(fp(0, 0), P.s * 0.002)
    # Glazed bud vase, the stem occluded by its scalloped neck.
    path(
        "M-6 -49 Q-11 -76 -27 -97 Q-32 -103 -32 -111 M-3 -40 Q-2 -76 12 -96 M-4 -62 Q7 -82 29 -78",
        "none",
        "#47674f",
        3.0,
    )
    path(
        "M-11 -70 Q-35 -70 -36 -86 Q-21 -84 -11 -70Z M0 -69 Q3 -86 16 -85 Q14 -77 0 -69Z M16 -79 Q26 -90 35 -87 Q32 -80 16 -79Z",
        "#66815c",
    )
    for dx, dy, r, a in [
        (-31, -112, 1.05, -22),
        (12, -99, 0.72, 16),
        (32, -78, 0.45, 37),
    ]:
        group(f'transform="translate({dx} {dy}) rotate({a}) scale({r})"')
        path(
            "M-2 4 Q-14 9 -19 -2 Q-27 -18 -12 -17 Q-8 -24 -1 -17 Q6 -25 14 -18 Q24 -20 21 -10 Q19 5 6 6Z",
            "#cc5a39",
        )
        path(
            "M-18 -8 Q-11 -11 -6 -3 Q-2 -14 7 -13 Q10 -3 2 4 Q-8 11 -18 -8Z", "#e57845"
        )
        ellipse(0, 2, 4.6, 2.5, "#6c593c")
        end()
    path(
        "M-9 -49 L9 -49 L8 -34 Q9 -28 18 -20 Q23 -9 16 -1 Q-1 4 -18 -1 Q-22 -8 -17 -20 Q-5 -31 -8 -38Z",
        "#3f7778",
    )
    path(
        "M4 -46 L8 -46 L7 -34 Q9 -26 16 -20 Q20 -15 16 -8 Q13 -4 8 -6 Q11 -17 6 -24 Q1 -32 4 -46Z",
        "#78a9a0",
    )
    ellipse(0, -48, 10, 2.3, "#92b4a1")
    end()
    if beat == 2:
        disc3(x - 0.175, y - 0.011, 0.730, 0.088, 0.060, "#b8b7a0")
        disc3(x - 0.177, y - 0.014, 0.738, 0.087, 0.060, "#f9edcc")
        stroke3(rnd3(x - 0.177, y - 0.014, 0.741, 0.043, 0.028, 32), "#c6bfa6", 0.004)
    end()


def trained_vine(beat):
    """A jasmine runner trained just clear of the plaster, seen best in the coda."""
    P = g.P
    group('id="jasmine-' + str(beat) + '"')
    vine = [
        [
            (2.45, 3.03),
            (1.82, 2.86),
            (1.53, 2.66),
            (1.08, 2.58),
            (0.83, 2.44),
            (0.51, 2.38),
            (0.26, 2.33),
            (0.08, 2.20),
        ],
        [(1.66, 2.75), (1.45, 2.49), (1.41, 2.26), (1.14, 2.05), (0.94, 1.96)],
        [(1.24, 2.60), (1.10, 2.79), (0.90, 2.88), (0.61, 2.91)],
        [(0.76, 2.42), (0.60, 2.57), (0.37, 2.65)],
    ]
    leaves = []
    for j, branch in enumerate(vine):
        for i in range(1, len(branch)):
            a, b = branch[i - 1 : i + 1]
            L = length(sub(a, b))
            for k, t in enumerate([0.27, 0.75]):
                x, z = mix(a, b, t)
                sign = 1 if (i + k + j) % 2 else -1
                direction = (
                    -0.095 - 0.025 * sin(i * j + k),
                    sign * (0.11 + 0.03 * sin(i + k)),
                )
                leaves.append(((x, z), direction, 0.034 + 0.009 * cos(i + k + j)))
    for shadow in [True, False]:

        def world(x, z):
            y = 1.199
            if shadow:
                t = (g.FAR - y) / g.LIGHT[1]
                return x + t * g.LIGHT[0], g.FAR, z - t
            return x, y, z

        for j, branch in enumerate(vine):
            coords = [P(world(x, z)) for x, z in branch]
            stroke = "#bcaf87" if shadow else "#77805d"
            d = "M" + pt(coords[0])
            for i in range(1, len(coords) - 1):
                d += " Q" + pt(coords[i]) + " " + pt(mix(coords[i], coords[i + 1], 0.5))
            path(
                d + " L" + pt(coords[-1]),
                "none",
                stroke,
                P.s * (0.012 if j == 0 else 0.006),
            )
        for i, ((x, z), (dx, dz), w) in enumerate(leaves):
            A = P(world(x, z))
            B = P(world(x + dx, z + dz))
            c1, c2, c3, c4 = [
                P(world(x + dx * f + u * w, z + dz * f + v * w))
                for f, u, v in [
                    (0.15, 1, 1),
                    (0.67, 1.6, 1),
                    (0.47, -0.9, -1),
                    (0.3, -0.9, -0.5),
                ]
            ]
            shade = tint(world(x, z))
            if shadow:
                color = "#95a599" if shade else "#ddc68e"
            else:
                color = (
                    ["#687e71", "#809385", "#658176"]
                    if shade
                    else ["#899360", "#9aa469", "#75875d"]
                )[i % 3]
            path(f"M{pt(A)} C{pt(c1)} {pt(c2)} {pt(B)} Q{pt(c3)} {pt(A)}Z", color)
            if not shadow and i % 3 == 0:
                line([mix(A, B, 0.12), mix(A, B, 0.71)], "#b0b38c", P.s * 0.004)
    end()


def ground_shadows(role, c):
    P = g.P
    group('class="cast-shadows"')
    limbs = g.pose(role, c)

    def groundpoint(p):
        return (p[0] + g.LIGHT[0] * p[2], p[1] + g.LIGHT[1] * p[2], 0)

    edge = g.sun_x(0)
    front = -1.08 + g.LIGHT[1] * g.EAVE

    def lit_patch(points, col):
        # Two disjoint convex clips cover the sunlit part of the pavement.
        for piece in (
            clipped(points, lambda p: front - p[1]),
            clipped(clipped(points, lambda p: p[1] - front), lambda p: p[0] - edge),
        ):
            if len(piece) > 2:
                paint3(piece, col)

    def castline(points, col, w):
        points = [groundpoint(p) for p in points]
        for a, b in zip(points, points[1:]):
            v = unit(sub(b, a))
            n = (-v[1] * w / 2, v[0] * w / 2, 0)
            lit_patch([add(a, n), add(b, n), sub(b, n), sub(a, n)], col)
        for a in points:
            lit_patch(rnd3(a[0], a[1], 0, w / 2, w / 2, 12), col)

    # Under the canopy the diffuse contact marks stay close to the feet.
    for limb in limbs:
        x, y, z = limb[2]
        disc3(
            x + 0.032,
            y,
            0.001,
            0.152,
            0.078,
            "#94a3a8" if tint((x, y, 0)) else "#d4af7e",
        )
    for a in c.parts()[0]:
        x, y, z = a[0]
        disc3(
            x,
            y,
            0.001,
            0.04 + z * 0.08,
            0.021 + z * 0.06,
            "#94a5ac" if tint(a[0]) else "#d3ac7a",
        )
    col = "#bba47c"
    hip, sh, face = g.person_setup(role, c)
    for limb in limbs:
        h, k, a, should, e, w, hand = limb
        castline([h, k, a], col, 0.13)
        castline([should, e, w, hand], col, 0.086)
    castline([hip, sh], col, 0.28)
    castline([sh, add(sh, (0.055, 0, 0.22))], col, 0.175)
    legs, arcs = c.parts()
    for a in legs + arcs:
        castline(a, col, 0.026)
    lit_patch([groundpoint(p) for p in c.seat(0.456)], col)
    castline(
        [
            c(0.194 * cos(i * pi / 30), 0.186 * sin(i * pi / 30), 0.191)
            for i in range(61)
        ],
        col,
        0.016,
    )
    x = 1.38
    y = 0.49
    lit_patch([groundpoint(p) for p in rnd3(x, y, 0.723, 0.313, 0.279, 56)], col)
    castline([(x, y, 0), (x, y, 0.723)], col, 0.034)
    castline([(x, y, 0.725), (x - 0.05, y, 0.945)], col, 0.022)
    end()
