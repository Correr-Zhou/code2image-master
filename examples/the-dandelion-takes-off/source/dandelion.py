"""Wind-deflected stalk and depth-sorted achene parachutes on a shared seed clock."""

from geometry import *


def stalk(c, grip, hub, load):
    samples = [-0.27 + i * 1.27 / 80 for i in range(81)]
    world = stem_samples(grip, hub, load, samples)
    dots = [c.at(*p) for p in world]
    left = []
    right = []
    for i, ((x, y), t) in enumerate(zip(dots, samples)):
        a = dots[max(0, i - 1)]
        b = dots[min(i + 1, len(dots) - 1)]
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        length = math.hypot(dx, dy)
        width = c.s * (2.2 + 0.45 * (1 - t) + 1.7 * max(0, (t - 0.84) / 0.16) ** 1.5)
        left.append((x - dy * width / length, y + dx * width / length))
        right.append((x + dy * width / length, y - dx * width / length))
    l = [pline(left + right[::-1], P["stem"], P["ink"], 1.4 * c.s, True)]
    l.append(
        pline(
            [
                (x * 0.67 + a * 0.33, y * 0.67 + b * 0.33)
                for (x, y), (a, b) in zip(right[3:77], left[3:77])
            ],
            "none",
            P["stemlit"],
            1.10 * c.s,
        )
    )
    # A small cast-shadow strip belongs to the exposed stalk immediately below the palm.
    l.append(pline(dots[9:15], "none", "#7a8067", 2.2 * c.s))
    return group("flexed-dandelion-stalk", l)


def cap(ee, ux, uy, radius, width, count, colors, rng):
    px, py = -uy, ux
    light, mid = colors
    items = []
    tilt = rng.uniform(-0.18, 0.18)
    for j in range(count):
        t = 2 * j / (count - 1) - 1
        span = radius * t * (0.93 + 0.09 * rng.random())
        rise = radius * (0.46 + 0.49 * (1 - t * t) + tilt * t) * rng.uniform(0.87, 1.12)
        tip = (ee[0] + ux * rise + px * span, ee[1] + uy * rise + py * span)
        ctl = (
            ee[0] + ux * rise * 0.89 + px * span * (0.40 + tilt),
            ee[1] + uy * rise * 0.89 + py * span * (0.40 + tilt),
        )
        items.append(
            qr(
                ee,
                ctl,
                tip,
                mid if j % 4 == 0 else light,
                width * (0.77 if j % 3 == 0 else 1),
            )
        )
        if j in (0, 3, count - 2):
            v = (tip[0] - ctl[0], tip[1] - ctl[1])
            items.append(
                qr(
                    (tip[0] - 0.17 * v[0], tip[1] - 0.17 * v[1]),
                    tip,
                    (tip[0] + px * 1.65 + ux * 0.85, tip[1] + py * 1.65 + uy * 0.85),
                    light,
                    width * 0.67,
                )
            )
    return "".join(items)


def seed_head(c, hub, r, n):
    rng = random.Random(62)
    hx, hy, hz = hub
    seeds = []
    for i in range(n):
        nz = 1 - 2 * (i + 0.5) / n
        rr = sqrt(1 - nz * nz)
        phi = 2.39996323 * i + 0.41
        nx, ny = rr * cos(phi), rr * sin(phi)
        if nx > 0.56 and ny < 0.18 and i % 5 != 1:
            continue
        radius = r * (0.88 + 0.13 * rng.random())
        bend = 7.2 * (1 + nx)
        a = (hx + nx * 6.3, hy + ny * 6.3, hz + nz * 6)
        e = (
            hx + nx * radius + bend,
            hy + ny * radius * 0.88 - 4,
            hz + nz * radius * 0.68,
        )
        seeds.append((nz, i, nx, ny, a, e))
    pieces = []
    for near in [False, True]:
        for nz, i, nx, ny, a, e in sorted(seeds):
            if (nz >= 0) != near:
                continue
            aa, ee = c.at(*a), c.at(*e)
            dx, dy = ee[0] - aa[0], ee[1] - aa[1]
            length = math.hypot(dx, dy)
            ux, uy = dx / length, dy / length
            px, py = -uy, ux
            bow = rng.uniform(-3.2, 3.2)
            mid = ((aa[0] + ee[0]) * 0.5 + px * bow, (aa[1] + ee[1]) * 0.5 + py * bow)
            lvl = 0.13 + rng.uniform(0, 0.075)
            ax, ay = aa[0] + dx * lvl, aa[1] + dy * lvl
            width = (0.77 if near else 0.54) * c.s
            bright = nx * -0.45 + ny * -0.8 + nz * 0.4
            hair = (
                ("#fff6d4" if bright > -0.15 else "#f4e9cd")
                if near
                else ("#e2dccf" if bright > 0 else "#c9c6cd")
            )
            shade = "#e8d5b8" if near else "#b5aebf"
            stem_line = "#edddb9" if near else "#c2b9c7"
            pieces.append(qr(aa, mid, ee, stem_line, width * 1.38))
            # Ridged, tapering cypsela around the root before its thin ascending beak.
            hw = (0.9 if near else 0.72) * c.s
            b0 = (aa[0] + px * hw * 0.18, aa[1] + py * hw * 0.18)
            b1 = (ax - px * hw * 0.17, ay - py * hw * 0.17)
            k1 = (
                aa[0] + dx * lvl * 0.6 + px * hw * 1.7,
                aa[1] + dy * lvl * 0.6 + py * hw * 1.7,
            )
            k2 = (
                aa[0] + dx * lvl * 0.42 - px * hw * 1.25,
                aa[1] + dy * lvl * 0.42 - py * hw * 1.25,
            )
            pieces.append(
                path(
                    "M"
                    + pp(b0)
                    + "Q"
                    + pp(k1)
                    + " "
                    + pp(b1)
                    + "Q"
                    + pp(k2)
                    + " "
                    + pp(b0)
                    + "Z",
                    "#b3917f" if near else "#a393a3",
                )
            )
            fan = (8.4 + rng.uniform(1.8, 7)) * (0.85 if not near else 1.05) * c.s
            pieces.append(
                cap(ee, ux, uy, fan, width, 12 if near else 9, (hair, shade), rng)
            )
        if not near:
            h = c.at(*hub)
            x, y = h
            pieces.append(
                ellipse(x, y, 8 * c.s, 8.4 * c.s, "#b29980", "#776276", 1.4 * c.s, -15)
            )
            pieces.append(
                ellipse(
                    x - 1.5 * c.s,
                    y - 1.8 * c.s,
                    5.7 * c.s,
                    4.2 * c.s,
                    "#ead0a5",
                    rot=-18,
                )
            )
            for a in range(6):
                ang = a * 2.4
                pieces.append(
                    ellipse(
                        x + cos(ang) * 3.7 * c.s,
                        y + sin(ang) * 4 * c.s,
                        1.05 * c.s,
                        0.8 * c.s,
                        "#936f69",
                    )
                )
    return group("dandelion-clock", pieces)


def loose_seed(x, y, s, angle, seed):
    rng = random.Random(seed)
    l = [
        path("M0 3 Q-3 13 -2.6 25", "none", "#f2e1c1", 1.45),
        path(
            "M-2.6 23 C-.2 22 -.2 25 -1 29 Q-2 33 -4.4 35 Q-5.7 30 -4 25Z",
            "#bc978a",
            "#74677f",
            1.05,
        ),
        path("M-2.7 25 Q-3.7 30 -3.9 32", "none", "#f0d1a4", 0.75),
        cap((0, 3), 0, -1, 15, 1.16, 14, ("#fff1cb", "#e7d6bd"), rng),
    ]
    return group(
        "windborne-achene-" + str(seed),
        l,
        f"translate({N(x)} {N(y)}) rotate({angle}) scale({N(s)})",
    )
