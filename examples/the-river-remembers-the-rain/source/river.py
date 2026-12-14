"""A sediment pulse and its small trailing eddies, drawn along the channel's tangent."""

from math import pi, sin, cos, exp
from geometry import sample, current, sub, unit


def width_silt(t):
    return (
        87 * exp(-(((t - 0.09) / 0.164) ** 2))
        + 20 * exp(-(((t - 0.275) / 0.058) ** 2))
        + 3.5 * exp(-(((t - 0.41) / 0.14) ** 2))
    )


def edge(t, v):
    # Faster water stretches the middle of the tongue. Softer margins roll into lobes.
    w = width_silt(t)
    d = v * w + (0.43 + 0.57 * abs(v)) * (
        3.2 * sin(58 * t + 1.7 * v) + 1.9 * sin(117 * t + 4 * v)
    ) * (1 - min(1, t / 0.62))
    return current(t, d)


def ellipse_rings(g, x, y, r, flat, tint):
    for j, ratio in enumerate([0.36, 0.69, 1.0]):
        for lo, hi in [
            (0.15 + j * 0.21, 2.71 - 0.13 * j),
            (3.13 + 0.16 * j, 5.98 - 0.19 * j),
        ]:

            def arc(t):
                a = lo + t * (hi - lo)
                return x + r * ratio * cos(a), y + r * ratio * flat * sin(a) + 0.62 * sin(
                    2 * a + 0.32 * j
                )

            g.line(sample(arc, n=42), tint, max(0.63, 1.2 - 0.21 * j))
    g.circle((x - 0.42, y), 1.14, tint)


def field(g):
    g.z = -22
    g.push("rain-on-the-river")
    # Shallow rain dents enter above and on the upstream sediment.
    for x, y, r, q, c in [
        (82, 76, 34, 0.22, "#b4b299"),
        (224, 125, 24, 0.215, "#bdbaa0"),
        (313, 73, 13, 0.21, "#c9c2a8"),
        (110, 164, 17, 0.24, "#b4ad8e"),
        (435, 69, 32, 0.19, "#c7bea2"),
        (465, 77, 8, 0.20, "#c7bea2"),
    ]:
        ellipse_rings(g, x, y, r, q, c)
    g.pop()
    g.push("monsoon-silt")

    def tongue(lo, hi, t0, t1, col, wiggle=0):
        # Each body of pigment ends in a narrow filament, with a different front station.
        def side(t, v):
            f = (t - t0) / (t1 - t0)
            taper = 1 - max(0, (f - 0.64) / 0.36) ** 1.55
            mid = (lo + hi) / 2
            return edge(t, mid + (v - mid) * taper + wiggle * sin(t * 47 + lo) * taper)

        g.path(
            sample(lambda t: side(t, lo), t0, t1, 110) + sample(lambda t: side(t, hi), t1, t0, 110),
            col,
        )

    tongue(-1.03, 1.17, 0, 0.613, "sand", 0.09)
    tongue(-0.99, 0.96, 0, 0.582, "silt", 0.09)
    tongue(-0.94, -0.16, 0, 0.562, "clay", 0.10)
    tongue(-0.80, -0.39, 0.037, 0.382, "earth", 0.08)
    tongue(-0.52, -0.34, 0, 0.40, "silt", 0.12)
    tongue(-0.25, 0.29, 0, 0.513, "#d39f6e", 0.085)
    tongue(0.13, 0.37, 0, 0.432, "#b68559", 0.08)
    tongue(0.57, 0.93, 0, 0.488, "#cba275", 0.085)
    if g.detail:
        rng = g.rng
        # Eddies at the edge of the sediment: a hook rolls out, while the incoming
        # particle path remains aligned with the velocity tangent.
        for t0, direction, length, r in [
            (0.12, -1, 0.09, 21),
            (0.155, 1, 0.068, 16),
            (0.205, -1, 0.072, 13),
            (0.272, 1, 0.07, 16),
            (0.327, -1, 0.048, 10),
            (0.388, 1, 0.055, 8),
        ]:
            t1 = t0 + length
            side = direction

            def swirl(t):
                station = t0 + length * t
                d = side * (width_silt(station) * (0.72 + 0.45 * t) + r * sin(pi * t * 0.72))
                return current(station, d)

            tip = swirl(1)
            dx, dy = unit(sub(swirl(1), swirl(0.998)))

            def spiral(t, off=0):
                a = side * t * 1.65 * pi
                s = r * (1 - 0.79 * t)
                return (
                    tip[0] + s * sin(a) * dx * side + (s * cos(a) - r) * dy * side + off * dy,
                    tip[1] + s * sin(a) * dy * side - (s * cos(a) - r) * dx * side - off * dx,
                )

            for q in range(3):
                path = sample(
                    lambda t: current(
                        t0 + length * t,
                        side
                        * (width_silt(t0 + length * t) * (0.72 + 0.45 * t) + r * sin(pi * t * 0.72))
                        + q * 1.65,
                    ),
                    n=43,
                )
                path += sample(lambda t: spiral(t, q * 1.3), n=55)
                g.line(path, ["#b68f64", "#dfc599", "#cab083"][q], 1.3 - 0.17 * q)
        # Narrow strata wander inside the wet margin and disappear at unequal distances.
        for j in range(28):
            v = -1 + j * 0.077
            t0 = rng.uniform(0, 0.119)
            t1 = rng.uniform(0.25, 0.556)

            def strand(t):
                return edge(t, v + 0.035 * sin(96 * t + j * 0.3) + 0.019 * sin(t * 187 + j))

            g.line(
                sample(strand, t0, t1, 85),
                rng.choice(["#e7cda4", "#d4ac7d", "#bb9067", "#f0d8b2"]),
                rng.uniform(0.6, 1.6),
            )
        # A sparse rim of thrown silt follows the outer curve of the plume.
        for i in range(1820):
            t = 0.013 + rng.random() * 0.57
            v = rng.uniform(-1.5, 1.6)
            if abs(v) > 1 and rng.random() < 0.52:
                continue
            d = v * (width_silt(t) + 3.2)
            p = current(t, d)
            r = rng.uniform(0.27, 1.20) * (1.1 - 0.65 * t)
            if i % 7 == 0:
                a = rng.uniform(0.4, 1.8)
                g.line(
                    [p, current(t + 0.00065 * a, d + 0.35)],
                    rng.choice(["#a7805b", "#d9b98d", "#f4dfb5"]),
                    r * 1.1,
                )
            else:
                g.circle(p, r, rng.choice(["#c5a17a", "#e6c9a2", "#b98f61", "#f1d8ad"]))
        # Small sediment islands persist where the dense pigment releases into paper.
        for i in range(95):
            t = rng.uniform(0.1, 0.49)
            v = rng.choice([-1, 1]) * rng.uniform(0.95, 1.48)
            x, y = current(t, v * (width_silt(t) + 7))
            dx, dy = unit(sub(current(t + 0.001), current(t - 0.001)))
            rad = rng.uniform(0.65, 2.2)
            g.path(
                [
                    (
                        x + rad * (dx * cos(a) * 1.8 - dy * sin(a)),
                        y + rad * (dy * cos(a) * 1.8 + dx * sin(a)),
                    )
                    for a in [j * 2 * pi / 7 for j in range(7)]
                ],
                rng.choice(["#c9a477", "#d4b58b", "#dfc9a7"]),
            )
    g.pop()
    if not g.detail:
        return
    g.push("rain-dents-in-the-pulse")
    # A small depression exposes the lighter liquid surface across the silt ribbons.
    for station, off, r in [(0.103, -12, 22), (0.143, 36, 13)]:
        x, y = current(station, off)
        ellipse_rings(g, x, y, r, 0.295, "#efe0bc")
        g.line(
            sample(
                lambda t: (x + r * 0.44 * cos(t), y + r * 0.13 * sin(t) + 0.75),
                0.18,
                2.6,
                22,
            ),
            "#a28160",
            0.86,
        )
        g.circle((x - 0.6, y - 0.8), 1.28, "#f4e7c6")
    g.pop()
    g.push("current-around-the-school")
    # Broken pale streamlines have their own beginnings and endings around the school.
    for t0, t1, d, c, w in [
        (0.16, 0.38, 106, "#ccbea1", 0.82),
        (0.247, 0.436, 72, "#bdad8d", 0.97),
        (0.276, 0.533, 81, "#d6c9aa", 0.74),
        (0.31, 0.545, -40, "#b5b398", 0.87),
        (0.415, 0.701, 57, "#bfbb9e", 1.03),
        (0.509, 0.753, 72, "#d1c5a8", 0.74),
        (0.55, 0.79, -49, "#b9bd9e", 0.91),
        (0.694, 0.885, 48, "#c2b697", 0.92),
        (0.743, 0.917, 56, "#d1c9ac", 0.75),
    ]:
        for a, b in [(0, 0.27), (0.295, 0.57), (0.605, 0.84), (0.90, 1)]:
            p = t0 + (t1 - t0) * a
            q = t0 + (t1 - t0) * b
            g.line(sample(lambda t: current(t, d + 4 * sin(32 * t + d)), p, q, 32), c, w)
    # Brief shoal wakes: small comma strokes that diverge and break up behind the turn.
    for i in range(154):
        t = g.rng.uniform(0.365, 0.9)
        d = g.rng.choice([-1, 1]) * g.rng.uniform(35, 74)
        q = g.rng.uniform(0.0007, 0.0044)
        g.line(
            sample(lambda a: current(a, d + 2 * sin(140 * a)), t, t + q, 6),
            g.rng.choice(["#b5b69b", "#c6c8ad", "#d8c8a5"]),
            g.rng.uniform(0.55, 1.3),
        )
    g.pop()
