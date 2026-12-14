"""Build-up of flat bar, fluted cast columns and scroll webs at the springing."""

from geometry import *


def column(d, x, z):
    sc = d.cam.scale(vec(x, 2, z))
    rng = random.Random(182 + int(z * 90) + int(x * 42))
    fade = min(0.44, max(0, z) / 48)
    deep = tone(0.91 - fade)
    mid = tone(0.56 - fade * 0.67)
    lit = tone(0.22 - fade * 0.22)

    def profile(y, rad):
        return d.cam.proj(vec(x, y, z)) + vec(rad * d.cam.scale(vec(x, y, z)), 0)

    rings = [
        (0.10, 0.107),
        (0.39, 0.107),
        (0.42, 0.090),
        (0.46, 0.077),
        (0.48, 0.087),
        (0.51, 0.063),
        (0.58, 0.058),
        (0.60, 0.048),
        (2.91, 0.042),
        (2.95, 0.060),
        (2.98, 0.056),
        (3.02, 0.075),
        (3.06, 0.097),
        (3.10, 0.114),
        (3.16, 0.118),
    ]
    d.poly(
        [profile(y, -r) for y, r in rings] + [profile(y, r) for y, r in rings[::-1]],
        mid,
        deep,
        max(0.5, sc * 0.0055),
    )
    for f, c, w in [
        (-0.76, deep, 0.009),
        (-0.48, deep, 0.004),
        (-0.31, lit, 0.005),
        (0.14, lit, 0.012),
        (0.59, deep, 0.008),
    ]:
        d.line([profile(y, r * f) for y, r in rings], max(0.32, w * sc), c)
    for y, r in rings[1:]:
        if y not in (0.58, 0.60):
            d.line(
                [profile(y, -r), profile(y + 0.001, r * 0.2), profile(y, r)],
                max(0.3, sc * 0.004),
                deep,
            )
    for i in range(32 if z < 9 else 9):
        y = rng.uniform(0.62, 2.91)
        f = rng.uniform(-0.81, 0.84)
        a = profile(y, 0.044 * f)
        l = sc * rng.uniform(0.009, 0.066)
        d.line(
            [a, a + vec(rng.uniform(-0.9, 0.9), l)], rng.uniform(0.3, 0.69), deep if i % 3 else lit
        )


def rib_details(d, z):
    # Closely set diagonals turn the haunch into an open, riveted arched rib.
    deep = tone(0.88 - max(0, z) / 65)
    light = tone(0.57 - max(0, z) / 100)
    tgrid = np.linspace(0, pi, 73)
    sc = d.cam.scale(roof(0.8, z))
    for idx, (a, b) in enumerate(zip(tgrid[:-1], tgrid[1:])):
        at = roof(a, z, 0.015)
        under = roof(b, z, 0.109)
        if z < 14 or idx % 2 == 0:
            d.wire([at, under], max(0.32, sc * 0.0066), light)
        if idx % 4 == 0 and z < 12:
            p = d.cam.proj(roof(a, z, 0.076))
            d.dot(p, max(0.39, sc * 0.006), max(0.39, sc * 0.005), deep)
    for inset, w, c in [(0.015, 0.004, plate), (0.088, 0.004, tone(0.60)), (0.126, 0.005, light)]:
        d.wire([roof(t, z, inset) for t in tgrid], max(0.34, sc * w), c)
    for s in [-1, 1]:
        x = s * 3.96
        column(d, x, z)

        def p(u, y):
            return vec(x - s * u, y, z - 0.015)

        # Cast spandrel with an S-scroll between the post and vault.
        # Terminate tangent to the inner arc at its actual heel, depth shared with the post.
        ribroot = roof(0.424 if s == 1 else pi - 0.424, z, 0.118)
        toe = ribroot - vec(s * 0.005, 0.007, 0)
        tip_u = (x - toe[0]) * s
        tip_y = toe[1]
        coords = [
            (0, 2.65),
            (0.035, 2.83),
            (0.075, 3.04),
            (0.102, 3.29),
            (0.185, 3.56),
            (0.25, 3.76),
            (tip_u, tip_y),
        ]
        d.wire([p(u, y) for u, y in coords], max(0.75, 0.024 * sc), deep)
        ctrl = [p(0.015, 2.97), p(0.025, 3.77), p(tip_u, tip_y)]
        d.wire([quad(*ctrl, t) for t in np.linspace(0, 1, 26)], max(0.5, sc * 0.016), light)
        cy = 3.59
        u = 0.164
        spiral = [
            p(
                u + (0.144 - t * 0.101) * cos(2.9 + t * 1.9 * pi),
                cy + (0.148 - t * 0.110) * sin(2.9 + t * 1.9 * pi),
            )
            for t in np.linspace(0, 1, 48)
        ]
        d.wire(spiral, max(0.46, sc * 0.016), deep)
        key = d.cam.proj(toe)
        d.dot(key, max(0.72, sc * 0.016), max(0.61, sc * 0.013), deep)
        d.dot(key - vec(0.28, 0.35), max(0.25, sc * 0.005), max(0.24, sc * 0.004), plate)
        for off in (-0.040, 0.040):
            d.wire([p(0, 2.81 + off), p(0.083, 2.81 + off)], max(0.62, sc * 0.015), deep)


def wall_details(d):
    d.group("pipes-glazing-bars-and-vents")
    for s in [-1, 1]:
        x = 3.96 * s
        for z in reversed(bays[:-1]):
            deep = tone(0.70 - max(0, z) / 76)
            sc = d.cam.scale(vec(x, 1, z))
            zm = z + 0.5 * spacing
            for y in (0.56, 2.46):
                d.wline(vec(x, y, z), vec(x, y, z + spacing), 0.018, deep)
            d.wline(vec(x, 0.47, zm), vec(x, 3.15, zm), 0.021, deep)
            # Below glass a dwarf brick wall bears the columns.
            d.face(
                [vec(x, 0, z), vec(x, 0, z + spacing), vec(x, 0.48, z + spacing), vec(x, 0.48, z)],
                tone(0.25),
            )
            for j in range(4):
                y = 0.12 * j
                d.wline(vec(x, y, z), vec(x, y, z + spacing), 0.007, tone(0.61))
                for zz in np.arange(z + (j % 2) * 0.24, z + spacing - 0.04, 0.49):
                    d.wline(vec(x, y, zz), vec(x, y + 0.119, zz), 0.006, tone(0.55))
            # Iron heating pipes and short socket collars wrap each joint.
            for y in [0.48, 0.65]:
                a = vec(x - 0.14 * s, y, z)
                b = vec(x - 0.14 * s, y, z + spacing)
                d.wline(a, b, 0.085, tone(0.69))
                d.wline(a + vec(0, 0.017, 0), b + vec(0, 0.017, 0), 0.012, tone(0.21))
                at = vec(x - 0.14 * s, y, z + 0.43)
                d.wline(at, at + vec(0, 0, 0.074), 0.105, deep)
            ts = np.linspace(0, pi, 65)
            d.wire([roof(t, zm) for t in ts], max(0.42, sc * 0.009), tone(0.46 - max(0, z) / 140))
            # Glazing lap clips on every second light.
            for a in np.linspace(0.07, pi - 0.07, 16):
                p = d.cam.proj(roof(a, zm))
                d.line(
                    [p - vec(sc * 0.011, 0), p + vec(sc * 0.013, sc * 0.008)],
                    max(0.48, 0.005 * sc),
                    deep,
                )
    # A hinged glass vent is lifted a few inches from the right roof slope.
    for z in [6.10, 15.90]:
        a, b = 0.29, 0.70
        end = z + spacing * 0.86
        for zz in [z, end]:
            d.wire([roof(a, zz), roof(a, zz, -0.16), roof(b, zz)], 1.12, tone(0.68))
            d.wire([roof(a + 0.06, zz, 0.14), roof(a + 0.09, zz, -0.13)], 1.40, tone(0.70))
        d.wire([roof(a, z, -0.16), roof(a, end, -0.16)], 1.4, tone(0.69))
        d.wire([roof(b, z), roof(b, end)], 0.91, tone(0.53))
    d.end()


def screen_details(d):
    rng = random.Random(3189)
    z = gateZ
    sc = d.cam.scale(vec(AisleX, 1.3, z))

    def bar(x1, y1, x2, y2, w, c):
        d.wline(vec(x1, y1, z - 0.01), vec(x2, y2, z - 0.01), w, tone(c))

    for s in [-1, 1]:
        start = AisleX + s * (gateR + 0.042)
        stop = s * 3.96
        xs = np.linspace(start, stop, max(2, round(abs(stop - start) / 0.69) + 1))
        for a, b in zip(xs[:-1], xs[1:]):
            lo = min(a, b)
            hi = max(a, b)
            v = 1.70
            # Two incised borders follow each casting around a slotted vent.
            for off, c in [(0.035, 0.83), (0.046, 0.21), (0.067, 0.68)]:
                ps = [
                    vec(lo + off, 0.333 + off, z - 0.014),
                    vec(hi - off, 0.333 + off, z - 0.014),
                    vec(hi - off, 0.635 - off, z - 0.014),
                    vec(lo + off, 0.635 - off, z - 0.014),
                ]
                d.wire(ps + [ps[0]], max(0.43, sc * 0.0054), tone(c))
            for x in np.arange(lo + 0.095, hi - 0.07, 0.043):
                bar(x, 0.417, x + 0.028, 0.542, 0.012, 0.74)
            for y in [0.68, 1.68, 2.798]:
                bar(lo, y, hi, y, 0.005, 0.45)
            # Fine curving corner irons establish the partition plane.
            for side in [-1, 1]:
                u = lo + 0.01 if side == -1 else hi - 0.01
                pp = [
                    vec(u, 2.53, z),
                    vec(u - side * 0.005, 2.776, z),
                    vec(u - side * 0.265, 2.809, z),
                ]
                d.wire([quad(*pp, t) for t in np.linspace(0, 1, 21)], 1.12, tone(0.70))
            for j in range(37):
                x = lo + rng.uniform(0.021, 0.97) * (hi - lo)
                y = rng.uniform(0.651, 2.80)
                if x - lo > 0.073 and y < 2.68:
                    continue
                bar(x, y, x + 0.019, y + min(0.24, 2.81 - y), 0.0038, 0.22)
        x = AisleX + s * (gateR + 0.04)
        for j in range(54):
            y = rng.uniform(0.30, spring - 0.06)
            xx = x + rng.uniform(-0.033, 0.033)
            bar(
                xx,
                y,
                xx + rng.uniform(-0.006, 0.005),
                y + rng.uniform(0.008, 0.075),
                0.004,
                rng.uniform(0.35, 0.91),
            )
        for y in [0.075, 0.21, spring - 0.004]:
            p = d.cam.proj(vec(x, y, z - 0.05))
            d.dot(p, 1.72, 1.30, tone(0.93))
            d.dot(p - vec(0.43, 0.46), 0.56, 0.40, plate)
    for a in np.linspace(0.046, pi - 0.046, 100):
        if rng.random() < 0.73:
            p = d.cam.proj(
                vec(AisleX + (gateR + 0.022) * cos(a), spring + (gateR + 0.022) * sin(a), z)
            )
            q = d.cam.proj(
                vec(
                    AisleX + (gateR + 0.051) * cos(a + 0.011),
                    spring + (gateR + 0.051) * sin(a + 0.011),
                    z,
                )
            )
            d.line([p, q], rng.uniform(0.33, 0.76), tone(rng.uniform(0.34, 0.92)))
