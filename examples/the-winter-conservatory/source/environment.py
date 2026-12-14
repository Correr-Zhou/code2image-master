"""Marks in glass, the bare wood seen through it, and battered stone and brick."""

from geometry import *


def winter_wood(d):
    """Trees outside the glazed side walls and in the far garden."""
    rng = random.Random(1837)
    d.group("winter-garden-beyond-glass")

    def tree(p, height, seed, depth=6):
        rr = random.Random(seed)
        sc = d.cam.scale(p)
        h = height

        def limb(base, heading, length, rad, level):
            lean = vec(rr.gauss(0, 0.17), rr.uniform(-0.02, 0.08), rr.gauss(0, 0.19))
            mid = base + unit(heading + lean) * length * 0.48
            end = mid + unit(heading - lean * 0.69 + vec(0, 0.045, 0)) * length * 0.52
            ps = d.pp([base, mid, end])
            n = unit(ps[2] - ps[0])
            n = vec(-n[1], n[0])
            w = max(0.25, rad * sc)
            tonebase = 0.16 + 0.18 * min(1, rad / 0.18)
            if w > 1.20:
                d.poly(
                    [
                        ps[0] - n * w,
                        ps[1] - n * w * 0.80,
                        ps[2] - n * w * 0.40,
                        ps[2] + n * w * 0.39,
                        ps[1] + n * w * 0.85,
                        ps[0] + n * w,
                    ],
                    tone(tonebase),
                )
                d.line(
                    [ps[0] + n * w * 0.22, ps[1] + n * w * 0.30, ps[2] + n * w * 0.12],
                    max(0.3, w * 0.19),
                    tone(0.10),
                )
            else:
                d.line(ps, max(0.28, 1.2 * w), tone(tonebase))
            if level <= 2:
                side = rr.choice([-1, 1])
                u = unit(
                    heading + vec(rr.uniform(0.64, 1.1) * side, -0.14, rr.uniform(-0.59, 0.52))
                )
                sprout = lerp(mid, end, rr.uniform(0.23, 0.79))
                l = length * rr.uniform(0.21, 0.44)
                d.wire(
                    [sprout, sprout + u * l * 0.56, sprout + (u + vec(-0.13 * side, 0.17, 0)) * l],
                    max(0.27, w * 0.24),
                    tone(tonebase * 0.90),
                )
            if level > 0:
                dx = rr.choice([-1, 1])
                newdir = unit(
                    heading
                    + vec(
                        rr.uniform(0.30, 1.0) * dx, rr.uniform(-0.28, 0.14), rr.uniform(-0.67, 0.67)
                    )
                )
                limb(end, newdir, length * rr.uniform(0.57, 0.82), rad * 0.65, level - 1)
                newdir = unit(
                    heading
                    + vec(
                        rr.uniform(0.33, 0.95) * -dx,
                        rr.uniform(-0.21, 0.11),
                        rr.uniform(-0.80, 0.80),
                    )
                )
                limb(
                    lerp(mid, end, rr.uniform(0.2, 0.76)),
                    newdir,
                    length * rr.uniform(0.5, 0.85),
                    rad * 0.49,
                    level - 1,
                )
                if level > 2:
                    limb(
                        lerp(base, mid, 0.71),
                        unit(
                            heading + vec(rr.uniform(-1.21, 1.21), -0.32, rr.uniform(-0.88, 0.88))
                        ),
                        length * 0.61,
                        rad * 0.44,
                        level - 2,
                    )

        limb(
            p,
            unit(vec(rr.uniform(-0.21, 0.21), 1, rr.uniform(-0.18, 0.18))),
            h * 0.35,
            h * 0.021,
            depth,
        )

    for z in reversed(list(np.arange(1, 34, 1.70))):
        for s in [-1, 1]:
            x = s * rng.uniform(5.4, 10.2)
            tree(vec(x, -0.16, z), rng.uniform(3.4, 6.75), rng.randrange(99999))
    for x in np.arange(-5.8, 6.3, 1.18):
        tree(vec(x, -0.15, rng.uniform(28, 33)), rng.uniform(3.9, 6.4), rng.randrange(99999), 4)
    d.end()


def glass_marks(d):
    """Frost accumulates at the glazing laps. A few whole panes catch a wiping stroke."""
    rng = random.Random(983)
    d.group("cold-glass")
    for iz, z in enumerate(bays[:-1]):
        for side in [-1, 1]:
            for y0, y1 in [(0.58, 1.58), (1.58, 2.46), (2.46, 3.15)]:
                for sub in (0, 1):
                    za = z + sub * spacing * 0.5
                    zb = za + 0.5 * spacing
                    x = 3.958 * side
                    light = rng.uniform(0.022, 0.078)
                    corners = d.pp([vec(x, y0, za), vec(x, y0, zb), vec(x, y1, zb), vec(x, y1, za)])
                    d.data.append(
                        f'<polygon points="{pts(corners)}" fill="{plate}" opacity="{rng.uniform(.25,.64):.2f}"/>'
                    )
                    for k in range(16 if iz < 5 else 6):
                        v = rng.random() ** 2.65
                        zz = za + (zb - za) * v
                        yy = y0 + (y1 - y0) * rng.uniform(0.05, 1)
                        span = rng.uniform(0.05, 0.65) * (1 - v)
                        end = min(y1, yy + span)
                        d.wire(
                            [vec(x, yy, zz), vec(x, end, zz + 0.042 * (end - yy))],
                            rng.uniform(0.3, 0.65),
                            tone(light * 2.7),
                        )
        for j in range(14):
            if rng.random() > 0.39:
                continue
            aa = j * pi / 14
            bb = aa + pi / 14
            for k in range(rng.randint(9, 24)):
                frac = rng.random() ** 1.6
                t = aa + frac * (bb - aa)
                za = z + rng.uniform(0, 0.76)
                if iz == 0 and 0.3 < t < 2.8:
                    continue
                end = min(z + spacing, za + rng.uniform(0.13, 1.38) * (1 - 0.54 * frac))
                d.wire(
                    [roof(t, za), roof(t + 0.006, end)],
                    rng.uniform(0.29, 0.57),
                    tone(rng.uniform(0.10, 0.22)),
                )
    d.end()


def old_stone(d, points, rng):
    """Chipped pointing, shallow fractures and broken parallel tool marks local to a flag."""
    a, b, c, e = points
    w = b[0] - a[0]
    h = c[2] - b[2]
    z = a[2]
    sc = d.cam.scale(a)

    def p(u, v):
        return vec(a[0] + u * w, 0.001, a[2] + v * h)

    col = tone(rng.uniform(0.40, 0.64))
    corner = rng.choice([0, 1])
    # A pale arris along an uneven chipped mortar joint.
    t = np.linspace(0.015, 0.99, rng.randint(5, 11))
    d.wire(
        [p(u, 0.012 + abs(rng.gauss(0, 0.010))) for u in t],
        max(0.35, sc * 0.005),
        tint(paper, "#fff9e9", 0.5),
    )
    d.wire(
        [p(corner + (0.014 if corner == 0 else -0.014) * rng.random(), v) for v in t],
        max(0.32, sc * 0.003),
        col,
    )
    for side in [0, 1]:
        if rng.random() < 0.74:
            x = rng.uniform(0.05, 0.8)
            u = rng.uniform(0.035, 0.20)
            k = rng.uniform(0.009, 0.045)
            sg = 1 if side == 0 else -1
            d.face(
                [
                    p(x, side),
                    p(x + u * 0.18, side + k * sg),
                    p(x + u * 0.42, side + k * 0.20 * sg),
                    p(x + u * 0.61, side + k * sg),
                    p(x + u, side),
                ],
                tone(rng.uniform(0.40, 0.64)),
            )
    for j in range(rng.randint(2, 6)):
        u, v = rng.uniform(0.04, 0.90), rng.uniform(0.05, 0.93)
        span = rng.uniform(0.035, 0.23)
        for i in range(rng.randint(4, 18)):
            dd = i * min(0.016, max(0.004, 1 / (sc + 5)))
            if v + dd > 0.985:
                continue
            st = u + rng.uniform(-0.04, 0.02)
            en = min(0.97, st + span * rng.uniform(0.19, 1) * sin((i + 1) * 0.13 + 0.35))
            d.wire(
                [p(st, v + dd), p((st + en) / 2, v + dd + 0.005), p(en, v + dd + 0.012)],
                rng.uniform(0.25, 0.57),
                tone(rng.uniform(0.20, 0.45)),
            )
    if rng.random() < 0.32 and z < 13:
        u = rng.uniform(0.1, 0.9)
        v = rng.choice([0, 1])
        s = 1 if v == 0 else -1
        points = [p(u, v)]
        for j in range(rng.randint(4, 9)):
            u += rng.uniform(-0.09, 0.065)
            v += s * rng.uniform(0.025, 0.071)
            if 0 < u < 1:
                points.append(p(u, v))
        d.wire(points, max(0.45, sc * 0.0035), tone(0.68))
        if len(points) > 3:
            d.wire(
                [points[2], points[2] + vec(0.037, 0, 0.014), points[2] + vec(0.058, 0, 0.093)],
                0.46,
                tone(0.45),
            )


def shadow_lines(d, ps, width, strength, rng):
    shade = [p + vec(0, 0, width) for p in ps]
    d.face(ps + shade[::-1], tone(strength * 0.33))
    for j in range(1, 8):
        dep = width * j / 9
        start = rng.randrange(0, 4)
        while start < len(ps) - 1:
            end = min(len(ps), start + rng.randint(3, 15))
            line = [p + vec(0, 0, dep + rng.uniform(-0.001, 0.001)) for p in ps[start:end]]
            d.wire(line, rng.uniform(0.36, 0.74), tone(rng.uniform(strength * 0.55, strength)))
            start = end + rng.randrange(0, 2)


def curb_marks(d, s):
    rng = random.Random(657 + s)
    for z in np.arange(-1.94, 26, 0.71):

        def p(y, zz, off=0):
            return vec(bedge(s, zz) + off * s, y, zz)

        sc = d.cam.scale(p(0.1, z))
        # Porous bands under a projecting limestone coping.
        for n in range(21):
            u = rng.uniform(0.008, 0.70)
            hi = rng.uniform(0.039, 0.217)
            length = min(0.7 - u, rng.uniform(0.035, 0.21))
            d.wire(
                [p(hi, z + u), p(hi - rng.uniform(0.011, 0.042), z + u + length)],
                rng.uniform(0.33, 0.60),
                tone(rng.uniform(0.38, 0.65)),
            )
        for n in range(12):
            u = rng.uniform(0.01, 0.69)
            length = rng.uniform(0.011, 0.15)
            d.wire(
                [p(0.222, z + u), p(0.218 - rng.uniform(0.004, 0.045), z + min(0.7, u + length))],
                0.62,
                tone(0.72),
            )
        for n in range(rng.randint(3, 8)):
            u = rng.uniform(0.025, 0.64)
            d.wire([p(0.332, z + u, 0.021), p(0.335, z + u + 0.039, 0.080)], 0.56, tone(0.53))
    for off, y, w, c in [
        (0, 0.222, 1.35, 0.83),
        (-0.014, 0.257, 0.62, 0.88),
        (-0.012, 0.318, 0.86, 0.12),
    ]:
        d.wire([vec(bedge(s, z) + s * off, y, z) for z in np.linspace(-1.95, 26, 95)], w, tone(c))


def humus(d, s):
    rng = random.Random(496 + s)
    for i in range(3900):
        z = rng.uniform(-1.75, 25)
        x = rng.uniform(bedge(s, z) + 0.12 * s, 3.96 * s)
        p = vec(x, 0.331, z)
        a = d.cam.proj(p)
        sc = d.cam.scale(p)
        l = sc * rng.uniform(0.012, 0.068)
        w = max(0.28, sc * 0.0023)
        if 38 < a[0] < 1565 and 32 < a[1] < 830:
            d.line(
                [a, a + vec(l * 0.49, -l * 0.13), a + vec(l, rng.uniform(-0.34, 0.27) * l)],
                w,
                tone(rng.uniform(0.61, 0.88)),
            )
            if i % 5 == 0:
                d.line(
                    [a + vec(l * 0.2, w * 1.3), a + vec(l * 0.68, w * 1.1)], w * 0.62, tone(0.20)
                )


def threshold_shadow(d):
    for r in [gateR, gateR + 0.026, gateR + 0.054, gateR + 0.076]:
        d.wire([shadow(p) for p in arch(r)], 0.74, tone(0.33))
    for s in [-1, 1]:
        x0 = AisleX + s * (gateR + 0.042)
        x1 = 3.96 * s
        for x in np.linspace(x0, x1, max(2, round(abs(x1 - x0) / 0.69) + 1)):
            d.wire([shadow(vec(x, 0.32, gateZ)), shadow(vec(x, 2.82, gateZ))], 1.4, tone(0.25))
        for y in [0.65, 1.70, 2.82]:
            d.wire([shadow(vec(x0, y, gateZ)), shadow(vec(x1, y, gateZ))], 1.7, tone(0.24))


def soil_shadows(d, s):
    zz = np.linspace(-1.98, 26.96, 96)
    outline = d.pp(
        [vec(bedge(s, z) + s * 0.11, 0.336, z) for z in zz]
        + [vec(3.96 * s, 0.336, 27), vec(3.96 * s, 0.336, -1.98)]
    )
    d.clip(outline)
    dx, dz = cfg["light_shear"]

    def shed(p):
        return vec(p[0] + (p[1] - 0.335) * dx, 0.336, p[2] + (p[1] - 0.335) * dz)

    for k in range(len(fronds)):
        for p, m, e, L, _, _ in blades(k):
            ps = d.pp([shed(quad(p, m, e, t)) for t in np.linspace(0, 1, 7)])
            w = max(0.44, d.cam.scale(shed(m)) * L * 0.038)
            d.line(ps, w, tone(0.73))
    for z in bays:
        ps = [shed(roof(t, z)) for t in np.linspace(0, pi, 54)]
        d.face(ps + [q + vec(0, 0, 0.068) for q in ps[::-1]], tone(0.66))
    d.end()


def soil_bite(d, s):
    """Joined runs of hatch give the irregularly raked soil its larger masses."""
    rr = random.Random(27121 + s)
    for j in range(1510):
        z = rr.uniform(-1.95, 25)
        u = rr.random()
        edge = bedge(s, z)
        x = lerp(edge + s * 0.12, 3.96 * s, u)
        v = rr.uniform(0.05, 0.26)
        near = 1 / (1 + max(0, z) * 0.09)
        count = rr.randint(3, 11)
        diff = math.sin(1.5 * z + u * 6) + math.sin(u * 15 - z)
        for k in range(count):
            t = k / count
            ox = rr.uniform(-0.12, 0.10) * v
            oz = (k - count / 2) * 0.026
            start = vec(x + ox, 0.334, z + oz)
            l = v * (0.42 + 0.58 * sin(pi * t)) * rr.uniform(0.62, 1.22)
            if (start[0] - bedge(s, start[2])) * s < 0.11:
                continue
            end = start + vec(l * s, 0, l * (0.45 + diff * 0.16))
            bend = lerp(start, end, 0.46) + vec(0, rr.uniform(0.002, 0.006), 0.01)
            d.wire(
                [start, bend, end],
                (0.45 + 0.29 * near) * rr.uniform(0.75, 1.28),
                tone(rr.uniform(0.58, 0.92)),
            )
        if j % 7 == 0:
            a = vec(x, 0.337, z)
            h = rr.uniform(0.003, 0.018)
            L = rr.uniform(0.013, 0.066)
            d.face(
                [
                    a,
                    a + vec(0.3 * L, h, -0.11 * L),
                    a + vec(L, h * 0.38, 0.3 * L),
                    a + vec(0.67 * L, 0.001, 0.47 * L),
                ],
                tone(0.28),
                tone(0.76),
                0.46,
            )


def flag_shadows(d, s):
    """The projecting stone lip casts a short shadow and accumulates damp at its foot."""
    rr = random.Random(20014 + s)
    zz = np.linspace(-1.96, 26, 121)
    edge = [vec(bedge(s, z), 0.001, z) for z in zz]
    w = 0.23 if s > 0 else 0.064
    shaded = [vec(bedge(s, z) - s * w * (1 + 0.20 * sin(2.3 * z)), 0.001, z) for z in zz]
    d.face(edge + shaded[::-1], tone(0.16))
    for j in range(2500):
        z = rr.uniform(-1.94, 26.0)
        u = rr.random() ** 1.6
        p = vec(bedge(s, z) - s * u * w, 0.005, z)
        L = rr.uniform(0.012, 0.11) * (1.04 - u * 0.50)
        d.wire(
            [p, p + vec(-s * L * 0.22, 0, L * 0.45), p + vec(-s * L * 0.42, 0, L)],
            rr.uniform(0.30, 0.66),
            tone(rr.uniform(0.36, 0.69)),
        )
    for j in range(24):
        z = rr.uniform(-1.85, 19.0)
        p = vec(bedge(s, z) - s * 0.033, 0.009, z)
        for k in range(rr.randint(7, 16)):
            th = rr.uniform(0, 2 * pi)
            l = rr.uniform(0.006, 0.047)
            q = p + vec(rr.gauss(0, 0.012), 0, rr.gauss(0, 0.023))
            d.wire([q, q + vec(cos(th) * l, l * 0.76, sin(th) * l)], 0.52, tone(0.69))
