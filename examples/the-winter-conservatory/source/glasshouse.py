"""Iron bay sections, screen, cast light and masonry from the shared measured scene."""

from geometry import *
import environment as env
import ironwork


def far_wall(d):
    z = bays[-1]
    tan = np.linspace(0, pi, 90)
    boundary = [vec(3.96, 0, z)] + [roof(a, z) for a in tan] + [vec(-3.96, 0, z)]
    d.data.append('<g opacity=".53">')
    d.face(boundary, tint(plate, paper, 0.80))
    d.end()
    for x in np.linspace(-3.96, 3.96, 11):
        y = 3.15 + 2.56 * math.sqrt(max(0, 1 - (x / 3.96) ** 2))
        c = tone(0.26)
        d.wline(vec(x, 0, z), vec(x, y, z), 0.025, c)
    for y in [0.44, 1.62, 2.62, 3.15]:
        d.wline(vec(-3.96, y, z), vec(3.96, y, z), 0.034, tone(0.29))
    for a in np.linspace(0.22, pi - 0.22, 11):
        d.wire([vec(0, 3.15, z), roof(a, z)], 0.53, tone(0.35))


def floor(d):
    rng = random.Random(702)
    d.group("old-yorkstone-and-roof-shadows")
    d.face([vec(-4, 0, -2), vec(4, 0, -2), vec(4, 0, 27), vec(-4, 0, 27)], tone(0.085))
    z = -2.0
    while z < 27:
        z2 = z + rng.uniform(0.49, 0.90)
        x = -4 - rng.random()
        while x < 4:
            x2 = x + rng.uniform(0.76, 1.62)
            points = [
                vec(x + 0.003, 0, z + 0.004),
                vec(x2 - 0.005, 0, z + 0.004),
                vec(x2 - 0.008, 0, z2 - 0.005),
                vec(x + 0.005, 0, z2 - 0.004),
            ]
            if x2 > bedge(-1, z) - 0.1 and x < bedge(1, z) + 0.1:
                d.face(
                    points,
                    tint(plate, paper, rng.uniform(-0.3, 0.95)),
                    tone(0.45),
                    max(0.4, d.cam.scale(points[0]) * 0.004),
                )
                if d.detail:
                    env.old_stone(d, points, random.Random(int((z + 3) * 10000 + (x + 6) * 1000)))
            x = x2
        z = z2
    for z in bays:
        ps = [shadow(roof(t, z)) for t in np.linspace(0, pi, 65)]
        if d.detail:
            env.shadow_lines(d, ps, 0.092, 0.46, random.Random(int(5023 + z * 10)))
        else:
            d.face(ps + [p + vec(0.005, 0, 0.071) for p in ps[::-1]], tone(0.21))
    for t in np.linspace(0, pi, 15):
        p, q = shadow(roof(t, bays[0])), shadow(roof(t, bays[-1]))
        d.face([p, q, q + vec(0.028, 0, 0), p + vec(0.028, 0, 0)], tone(0.14))
    if d.detail:
        env.threshold_shadow(d)
        for side in (-1, 1):
            env.flag_shadows(d, side)
    d.end()


def ribs(d):
    d.group("vault-and-side-lights")
    for t in np.linspace(0, pi, 15):
        d.wire([roof(t, bays[0]), roof(t, bays[-1])], 1.22, tone(0.57))
        d.wire([roof(t + 0.004, bays[0]), roof(t + 0.004, bays[-1])], 0.5, tone(0.46))
    for s in [-1, 1]:
        for y in [0.48, 1.58, 2.46, 3.15]:
            d.wire([vec(3.96 * s, y, bays[0]), vec(3.96 * s, y, bays[-1])], 1.6, tone(0.51))
    if d.detail:
        ironwork.wall_details(d)
    for z in reversed(bays):
        c = tone(0.73 - max(0, z) / 27 * 0.33)
        sp = d.cam.scale(roof(pi / 2, z))
        for s in [-1, 1]:
            d.wline(vec(s * 3.96, 0, z), vec(s * 3.96, 3.15, z), 0.065, c)
            if not d.detail:
                d.wire(
                    [vec(s * 3.96, 2.57, z), vec(s * 3.72, 3.48, z), vec(s * 3.25, 4.43, z)],
                    max(0.6, sp * 0.012),
                    c,
                )
        ts = np.linspace(0, pi, 81)
        out = [roof(t, z) for t in ts]
        ins = [roof(t, z, 0.118) for t in ts]
        d.wire(out, max(1, sp * 0.035), c)
        d.wire(ins, max(0.53, sp * 0.013), c)
        if d.detail:
            ironwork.rib_details(d, z)
    d.end()


def bed_walls(d):
    rng = random.Random(226)
    d.group("planted-beds")
    for s in (-1, 1):
        zz = np.linspace(-2, 27, 147)
        edge = [vec(bedge(s, z), 0.32, z) for z in zz]
        d.face(edge + [vec(4 * s, 0.32, 27), vec(4 * s, 0.32, -2)], tone(0.53))
        d.face(edge + [vec(p[0], 0, p[2]) for p in edge[::-1]], tone(0.24), tone(0.63), 0.72)
        if d.detail:
            env.soil_shadows(d, s)
            env.soil_bite(d, s)
            env.humus(d, s)
            env.curb_marks(d, s)
        for y, offset, width in [
            (0.23, 0, 1.35),
            (0.255, -0.013, 0.72),
            (0.32, -0.013, 1.75),
            (0.336, 0.105, 1.1),
        ]:
            d.wire([vec(bedge(s, z) + s * offset, y, z) for z in zz], width, tone(0.64))
        for z in np.arange(-1.96, 26, 0.71):
            x = bedge(s, z)
            d.wire([vec(x, 0.02, z), vec(x, 0.23, z + 0.004)], 0.78, tone(0.58))
            d.wire(
                [
                    vec(x - s * 0.013, 0.255, z - 0.1),
                    vec(bedge(s, z - 0.1) - s * 0.013, 0.322, z - 0.1),
                    vec(bedge(s, z - 0.10) + s * 0.10, 0.336, z - 0.10),
                ],
                0.8,
                tone(0.64),
            )
    d.end()


def screen(d):
    d.group("transverse-glazed-screen")
    z = gateZ
    cy = spring
    top = 2.82
    r = gateR

    def rail(x1, y1, x2, y2, width, c, offset=0):
        d.wline(vec(x1, y1, z + offset), vec(x2, y2, z + offset), width, c)

    for s in [-1, 1]:
        start = AisleX + s * (r + 0.042)
        stop = s * 3.96
        xs = np.linspace(start, stop, max(2, round(abs(stop - start) / 0.69) + 1))
        d.face(
            [vec(start, 0.33, z), vec(stop, 0.33, z), vec(stop, 0.65, z), vec(start, 0.65, z)],
            tone(0.40),
        )
        for y, thick in [
            (0.33, 0.035),
            (0.64, 0.043),
            (1.70, 0.021),
            (top, 0.034),
            (top + 0.045, 0.016),
        ]:
            rail(start, y, stop, y, thick, tone(0.79))
        for a, b in zip(xs[:-1], xs[1:]):
            rail(a, top - 0.42, (a + b) * 0.5, top, 0.009, tone(0.49))
            rail((a + b) * 0.5, top, b, top - 0.42, 0.009, tone(0.49))
        for x in xs:
            rail(x, 0.32, x, top, 0.020, tone(0.70))
            rail(x + 0.008, 0.65, x + 0.008, top, 0.005, tone(0.20))
    for y, w in [(top, 0.034), (top + 0.045, 0.016)]:
        rail(AisleX - r - 0.07, y, AisleX + r + 0.07, y, w, tone(0.79))
    for a in np.linspace(0.31, pi - 0.31, 9):
        px = AisleX + (r + 0.08) * cos(a)
        py = cy + (r + 0.08) * sin(a)
        dl = min(
            (top - py) / sin(a), max(0, (r + 0.079 - abs(px - AisleX)) / max(0.001, abs(cos(a))))
        )
        rail(px, py, px + dl * cos(a), py + dl * sin(a), 0.011, tone(0.70))
    aa = arch(r + 0.079)
    bb = arch(r)
    d.face(aa + bb[::-1], tone(0.70), tone(0.88), 0.8)
    for rr, w, c in [
        (r + 0.078, 1.25, tone(0.88)),
        (r + 0.061, 0.83, paper),
        (r + 0.052, 1.15, tone(0.88)),
        (r + 0.016, 0.8, paper),
        (r, 1.45, tone(0.90)),
    ]:
        d.wire(arch(rr), w, c)
    for s in [-1, 1]:
        x = AisleX + s * (r + 0.04)
        for y, h, half in [(0, 0.28, 0.073), (0.27, 0.04, 0.086), (cy - 0.035, 0.07, 0.087)]:
            d.face(
                [
                    vec(x - half, y, z - 0.035),
                    vec(x + half, y, z - 0.035),
                    vec(x + half * 0.86, y + h, z - 0.035),
                    vec(x - half * 0.86, y + h, z - 0.035),
                ],
                tone(0.64),
                tone(0.90),
                1,
            )
        for y, half, w in [
            (0.09, 0.071, 0.012),
            (0.27, 0.085, 0.019),
            (cy + 0.045, 0.091, 0.026),
            (cy - 0.045, 0.08, 0.013),
        ]:
            rail(x - half, y, x + half, y, w, tone(0.91), -0.038)
    if d.detail:
        ironwork.screen_details(d)
    d.end()
