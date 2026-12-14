"""Worn road markings, a cast-iron cover, standing water and local rain impacts."""

from model import *
from figure import smooth, convex


def polygon_mark(q, along, w):
    n = norm(along)
    cross = (-n[1], n[0])
    return polygon(
        [
            q,
            add(add(q, mul(along, 0.40)), mul(cross, w)),
            add(q, along),
            add(add(q, mul(along, 0.56)), mul(cross, -w * 0.65)),
        ]
    )


def ellipse_arc(c, rx, ry, begin, end):
    return [
        (c[0] + rx * cos(t), c[1] + ry * sin(t))
        for t in [begin + (end - begin) * i / 22 for i in range(23)]
    ]


def cover(C, at):
    # Low relief casting and a group of inset anti-skid lozenges on a road service cover.
    x, y, _ = C.at(*at, 0)
    proj = lambda a, b: C.project((x + a, y + b, 0))

    def ring(r):
        return [proj(r * cos(i * pi / 48), r * sin(i * pi / 48)) for i in range(97)]

    out = poly(ring(0.40), "t", "n", 1.6)
    out += line(ring(0.364), "n", 2.4)
    out += line(ring(0.332), "p", 1.2)
    for i in range(-3, 4):
        for j in range(-3, 4):
            a = i * 0.073
            b = (j + 0.45 * (i % 2)) * 0.073
            if a * a + b * b > 0.265**2:
                continue
            out += line([proj(a - 0.018, b - 0.011), proj(a + 0.019, b + 0.010)], "n", 1.8)
    for theta in [0, pi]:
        a, b = mul(unit(theta), 0.29)
        out += line([proj(a, b - 0.026), proj(a, b + 0.026)], "n", 3.5)
    return group("inspection-cover", out)


def road(C, settings, seed):
    rng = random.Random(seed)
    proj = C.project
    k = W / C.span
    s = poly([(0, 0), (W, 0), (W, H), (0, H)], "t")
    # Shallow aggregate pits and tiny broken stencils lend the open plate a paper tooth.
    cuts = {"p": [], "n": []}
    for i in range(4400):
        p = (rng.uniform(-1, W + 1), rng.uniform(-1, H + 1))
        ln = rng.uniform(0.5, 2.25) * (2.8 if i % 31 == 0 else 1)
        cuts["p" if i % 4 else "n"].append(
            polygon_mark(p, (ln, -ln * 0.16), rng.uniform(0.21, 0.60))
        )
    s += "".join(path(" ".join(v), k) for k, v in cuts.items())
    pitch = settings["stripe_pitch_m"]
    width = settings["stripe_width_m"]
    extent = settings["stripe_length_m"] / 2
    stripe_body = ""
    abrasion = []
    for j in range(-12, 13):
        x = j * pitch
        hi = extent + rng.uniform(-0.028, 0.022)
        lo = -extent + rng.uniform(-0.025, 0.018)
        ends = []
        # Irregular stencil, with a slightly scuffed shoulder on both long edges.
        for i in range(2):
            a = x + [-1, 1][i] * width / 2
            pts = []
            for m in range(181):
                y = lo + (hi - lo) * m / 180
                cut = rng.uniform(-0.005, 0.005) + (rng.random() ** 9) * 0.030 * (
                    1 if not i else -1
                )
                pts.append(proj((a + cut, y, 0)))
            ends.append(pts)
        stripe_body += poly(ends[0] + ends[1][::-1], "p")
        for n in range(380):
            slide = rng.uniform(lo, hi)
            # Roll wear collects at the edges, with long drags following the traffic.
            d = (rng.random() ** 2.5) * width * 0.5
            side = rng.choice([-1, 1])
            a = x + side * (width * 0.5 - d)
            q = proj((a, slide, 0))
            slen = 0.004 + rng.random() ** 3 * 0.041
            t = proj((a + 0.001, slide + slen, 0))
            abrasion.append(polygon_mark(q, sub(t, q), rng.uniform(0.13, 0.61)))
        for n in range(4):
            y = rng.uniform(lo, hi)
            a = x + rng.uniform(-0.17, 0.12)
            strip = [
                proj((a, y, 0)),
                proj((a + 0.046, y - 0.014, 0)),
                proj((a + 0.10, y + 0.007, 0)),
                proj((a + 0.034, y + 0.009, 0)),
            ]
            abrasion.append(polygon(strip))
    s += group("crosswalk-paint", stripe_body + path(" ".join(abrasion), "t"))
    # A few shears along the printed bars. A sliver of wet asphalt interrupts the paint.
    for j, y in [(-3, 1.42), (-2, -1.79), (0, -2.59), (2, 1.52), (3, 0.48), (5, 2.65)]:
        x = j * pitch
        points = [
            proj((x + a, y + b, 0))
            for a, b in [
                (-0.222, 0.018),
                (-0.082, 0.016),
                (-0.055, 0),
                (0.04, 0.006),
                (0.213, -0.02),
                (0.216, -0.007),
                (0.076, 0.020),
                (-0.079, 0.025),
                (-0.21, 0.039),
            ]
        ]
        s += poly(points, "t")
    s += cover(C, (1120, 76))
    return group("street", s)


def water(C, ps, seed):
    out = ""
    rng = random.Random(seed + 19)
    for p in ps:
        # Mirror lower legs across z=0 and sample a few narrow glints through
        # horizontal ripples. This keeps each wet reflection tied to the foot that made it.
        legs, _ = pose(p)
        for i, ch in enumerate(legs):
            mirror = lambda v: C.project((v[0], v[1], -v[2]))
            foot = mirror(ch[2])
            knee = mirror(ch[1])
            hip = mirror(ch[0])
            if knee[1] - foot[1] < 4:
                continue
            for n in range(4 if p.id in ("child", "adult") else 3):
                t = 0.12 + 0.15 * n + rng.uniform(-0.035, 0.03)
                q = lerp(foot, knee, t)
                length_px = (12 if p.id == "adult" else 8) * (1.3 - t) * rng.uniform(0.67, 1.29)
                out += poly(
                    [
                        add(q, (-length_px, 0)),
                        add(q, (-0.32 * length_px, -0.72)),
                        add(q, (length_px * 0.75, -0.47)),
                        add(q, (length_px, 0.22)),
                        add(q, (length_px * 0.31, 0.80)),
                    ],
                    "t" if i else "n",
                )
            if (i + len(p.id)) % 2:
                continue
            loc = C.project((ch[2][0], ch[2][1], 0))
            for n in range(2):
                radius = (13 + 12 * n) * p.h / 1.73
                out += path(
                    smooth(
                        ellipse_arc(loc, radius, radius * 0.185, 0.09 * pi, 0.87 * pi), 0.17, False
                    ),
                    "none",
                    "p",
                    1.5 - n * 0.28,
                )
    return group("footfalls", out)


def rain(C, settings, seed):
    rng = random.Random(seed + 217)
    s = ""
    density = settings["rain"]
    for i in range(round(60 * density)):
        x, y = rng.uniform(-50, W + 20), rng.uniform(-20, H + 40)
        for j in range(rng.choice([1, 1, 2, 2, 3, 4])):
            q = (x + rng.uniform(-14, 16), y + rng.uniform(-16, 15))
            h = rng.uniform(8, 25) * (1.3 if i % 6 == 0 else 1)
            s += path(polygon_mark(q, (-h * 0.43, h), rng.uniform(0.55, 1.04)), "p")
    # Water strikes the street in small open rings; a few points rebound upwards.
    for i in range(round(48 * density)):
        x = rng.uniform(0, W)
        y = rng.uniform(0, H)
        r = rng.uniform(3.7, 11)
        for n in range(1 + (i % 3 == 0)):
            radius = r * (1 + n * 0.85)
            u = rng.uniform(0.02, 0.27) * pi
            s += path(
                smooth(
                    ellipse_arc((x, y), radius, radius * 0.25, u, (1.08 + n * 0.35) * pi),
                    0.15,
                    False,
                ),
                "none",
                "p",
                rng.uniform(1.05, 1.59),
            )
        if i % 3 == 0:
            s += poly([(x - 1.5, y - 2.5), (x - 3.2, y - 7.9), (x + 0.45, y - 2.4)], "p")
    return group("rain-on-the-road", s)
