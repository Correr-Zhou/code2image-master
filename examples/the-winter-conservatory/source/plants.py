"""Vegetation of the two beds; the feather palm is built from independent pinnae."""

from geometry import *
import botany


def ribbon(d, a, m, e, width, turn, c, side=1):
    ts = np.linspace(0, 1, 12)
    centres = []
    left = []
    right = []
    for t in ts:
        p = quad(a, m, e, t)
        axis = unit((1 - t) * (m - a) + t * (e - m))
        n = vec(-axis[1], axis[0])
        h = width * max(0, sin(t * pi)) ** 0.72
        centres.append(p)
        left.append(p + n * h * (1 + turn * t))
        right.append(p - n * h * (0.8 - turn * t * 0.5))
    d.poly(left + right[::-1], c, tone(0.86), 0.66)
    d.poly(centres + right[::-1], tint(c, ink, 0.33))
    d.line(centres, 0.54, tint(plate, paper, 0.7))
    return centres, left, right


def leaf(d, P, M, E, L, s, i, k):
    a, m, e = d.pp([P, M, E])
    rng = random.Random(k * 1600 + i * 7 + s + 5)
    width = d.cam.scale(M) * L * rng.uniform(0.027, 0.042)
    amount = rng.uniform(0.30, 0.60) if s == 1 else rng.uniform(0.52, 0.78)
    ribbon(d, a, m, e, width, rng.uniform(-0.3, 0.7), tone(amount), s)


def palm(d):
    d.group("feather-palm")
    a, b = d.pp([foot, crown])
    horizontal = vec(1, 0)
    N = 44
    left = []
    right = []
    for j in range(N):
        t = j / (N - 1)
        p = lerp(a, b, t) + vec(-9 * sin(pi * t), 0)
        rad = 28 * (1 - 0.48 * t) + 3 * sin(t * pi * 2) ** 2
        left.append(p - horizontal * rad)
        right.append(p + horizontal * rad)
    if d.detail:
        botany.trunk(d)
    else:
        d.poly(left + right[::-1], tone(0.61), tone(0.91), 1.6)
    for k in sorted(range(len(fronds)), key=lambda j: -d.cam.depth(rachis(j, 0.56))):
        stem = d.pp([rachis(k, t) for t in np.linspace(0, 1, 42)])
        if d.detail:
            botany.stem(d, k)
        else:
            d.line(stem, 2.85, ink)
            d.line(stem, 0.70, paper)
        for P, M, E, L, s, i in sorted(blades(k), key=lambda b: -d.cam.depth(b[1])):
            if d.detail:
                botany.pinna(d, P, M, E, L, s, i, k)
            else:
                leaf(d, P, M, E, L, s, i, k)
    d.end()


def clump(d, x, z, h, species, seed):
    rng = random.Random(seed)
    p = vec(x, 0.328, z)
    sc = d.cam.scale(p)
    if d.detail:
        botany.root_contact(d, p, h, seed)
        if (species > 0 and (z < 2.1 or 5 < z < 8.5)) or (species < 0 and (z < 0.5 or 3.3 < z < 7)):
            botany.fern(d, p, h, seed)
        else:
            botany.broad_clump(d, p, h, seed)
        return
    for j in range(rng.randint(6, 12)):
        th = rng.uniform(0, 2 * pi)
        L = h * rng.uniform(0.60, 1.13)
        v = vec(cos(th) * L * 0.76, L * rng.uniform(0.38, 1.02), sin(th) * L * 0.68)
        e = p + v
        m = p + v * 0.54 + vec(0, L * 0.32, 0)
        a, b, c = d.pp([p, m, e])
        ribbon(d, a, b, c, max(0.6, sc * L * 0.072), 0.22, tone(rng.uniform(0.40, 0.66)))


def plant_beds(d, front, near_toe=False):
    rng = random.Random(243)
    d.group(
        ("foreground-ferns" if near_toe else "near-bed-foliage") if front else "far-bed-foliage"
    )
    for z in np.arange(25, -1.68, -0.19):
        for s in [-1, 1]:
            phase = 0.49 + 0.46 * cos(z * (1.36 if s > 0 else 1.79) + s * 0.34)
            if rng.random() > 0.40 + 0.38 * phase:
                continue
            x = bedge(s, z) + s * rng.uniform(0.13, 1.43)
            h = rng.uniform(0.28, 0.50) + 0.31 * phase
            seed = rng.randrange(100000)
            if (z < gateZ) == front and (not front or (z < foot[2] - 0.02) == near_toe):
                clump(d, x, z, h, s, seed)
    if d.detail:
        for s, z in [(-1, -0.12), (1, 2.21), (-1, 7.36), (1, 10.50)]:
            if (z < gateZ) == front and (not front or (z < foot[2] - 0.02) == near_toe):
                botany.label(d, bedge(s, z) + 0.10 * s, z, s * 0.66)
    d.end()


def trunk_toe(d):
    clump(d, foot[0] - 0.015, foot[2] - 0.13, 0.42, 0, 2213)
    if d.detail:
        botany.fern(d, foot + vec(0.19, 0.067, -0.20), 0.37, 1107)
        botany.fern(d, foot + vec(-0.09, 0.067, -0.29), 0.43, 1912)
