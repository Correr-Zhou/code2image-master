"""Cross-shore surfaces, ink sweeps, detached whitewater and windborne spume."""

import numpy as np
from PIL import Image, ImageDraw
from geometry import poly, line, ridge3, breaker, cubic


def ribbon(im, q, width, value, W):
    q = np.asarray(q)
    if len(q) < 3:
        return
    tangent = np.gradient(q, axis=0)
    norm = np.sqrt(np.sum(tangent * tangent, axis=1)) + 0.000001
    side = np.stack((-tangent[:, 1] / norm, tangent[:, 0] / norm), axis=-1)
    side *= np.broadcast_to(width, (len(q),))[:, None]
    poly(im, np.r_[q, (q + side)[::-1]], value, W)


def length_axis(q):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    return d / d[-1]


def interval(q, arc, t):
    return np.column_stack([np.interp(t, arc, q[:, i]) for i in range(q.shape[1])])


def sea_ridge(im, cam, s, W, layer, rng, detail):
    x = np.linspace(-56, 56, 1400)
    h, z = ridge3(x, s)
    q = cam.project(np.column_stack((x, h, z)))
    poly(im, np.r_[q, [[q[-1, 0], 1.4], [q[0, 0], 1.4]]], (29, 18, 23, 12)[layer], W)
    # The nearer sheet travels onshore while the lip drops in gravity.
    dt = (0.14 + 0.10 * np.sin(x * 0.49 + layer) + 0.055 * np.sin(x * 1.12)) * (
        0.58 + 0.33 * h
    )
    floor = cam.project(
        np.column_stack((x + 0.8 * dt, h - 0.5 * 9.81 * dt**2 - 0.024, z - 1.7 * dt))
    )
    poly(im, np.r_[q, floor[::-1]], (114, 139, 151, 157)[layer], W)
    if not detail:
        return
    npass = [210, 210, 240, 205][layer]
    for j in range(npass):
        i = rng.integers(6, len(x) - 80)
        n = rng.integers(4, 57)
        v = slice(i, i + n)
        if not -0.1 < q[i, 0] < 1.1:
            continue
        dt2 = rng.uniform(0.045, 1.95)
        phi = rng.uniform(0, 6.28)
        fall = (h[v] - 0.02) * np.exp(-1.6 * dt2) - dt2 * 0.10
        path = cam.project(
            np.column_stack((x[v] + 0.79 * dt2, fall, z[v] - 1.62 * dt2))
        )
        rad = np.sin(np.linspace(0, np.pi, n)) ** 0.65
        width = (0.00035 + 0.0017 * (layer / 3) ** 2) * rng.uniform(0.3, 1.2) * rad
        ribbon(im, path, width, rng.integers(38, 155), W)
    # Thin torn saddles along the surface; the dark bites interrupt the foam.
    for i in np.where((q[:, 0] > -0.01) & (q[:, 0] < 1.01))[0][::3]:
        if rng.random() < 0.64:
            n = rng.integers(2, 15)
            if i + n >= len(q):
                continue
            f = rng.uniform(0.20, 0.86)
            a = (1 - f) * q[i : i + n] + f * floor[i : i + n]
            ribbon(
                im,
                a,
                0.0005 * rng.uniform(0.6, 2.5) * np.sin(np.linspace(0, np.pi, n)),
                rng.choice([24, 44, 198]),
                W,
            )


def falling_fold(im, cam, jet, W, detail, rng):
    # Sheet tears across its moving edge. Each parcel inherits momentum
    # at the crest, accelerates under gravity and is drawn apart by wind.
    for j in range(7 if detail else 4):
        t = np.linspace(0, 0.19 + 0.1 * np.sin(j * 1.55) ** 2, 66)
        base = jet[max(0, len(jet) - 1 - 2 * j)].copy()
        p = base + np.column_stack(
            ((1.65 + 0.10 * j) * t - 4.6 * t * t, -2.30 * t - 4.905 * t * t, -1.65 * t)
        )
        q = cam.project(p)
        width = (0.0023 + 0.0011 * np.cos(j)) * (1 - t / t[-1]) ** 0.87
        ribbon(im, q, width, ([174, 226, 77, 202, 140, 100, 214][j]), W)
        if detail:
            for k in range(3):
                t1 = t[-1] + rng.uniform(0.014, 0.12)
                kpt = base + [
                    1.85 * t1 - 4.6 * t1 * t1,
                    -2.3 * t1 - 4.905 * t1 * t1,
                    -1.65 * t1,
                ]
                scr = cam.project(kpt)
                line(im, [scr, scr + [0.0006, 0.0018]], rng.integers(105, 241), W)
    if detail:
        # Clinging aerated water gathers briefly in a descending torn strand.
        root = jet[-7]
        for j, (birth, end, bulge) in enumerate(
            [
                (0.070, 0.190, 0.0042),
                (0.092, 0.245, 0.0028),
                (0.118, 0.202, 0.0031),
                (0.138, 0.264, 0.0018),
            ]
        ):
            t = np.linspace(birth, end, 49)
            u = (t - birth) / (end - birth)
            p = root + np.column_stack(
                (
                    (1.93 - 0.19 * j) * t - 4.4 * t * t,
                    -2.30 * t - 4.905 * t * t,
                    -1.65 * t,
                )
            )
            q = cam.project(p)
            q[:, 0] += 0.0011 * j + 0.00065 * np.sin(4.7 * u + j)
            thick = (
                bulge * np.sin(np.pi * u) ** 0.70 * (0.64 + 0.36 * np.cos(8 * u + j))
            )
            ribbon(im, q, thick, [229, 209, 132, 177][j], W)


def main_sea(im, cam, s, W, rng, detail):
    p0, jet, inside, p2 = breaker(cam, s, W)
    pieces = [cam.project(i) for i in (p0, jet, inside, p2)]
    q = np.concatenate(pieces)
    poly(im, np.r_[q, [[q[-1, 0], 1.3], [q[0, 0], 1.3]]], 3, W)
    ridge = np.r_[pieces[0], pieces[1]]
    ridge = ridge[ridge[:, 0] > -0.13]
    arc = length_axis(ridge)
    for lo, hi, ofs, w, val in [
        (0.03, 0.26, 0.012, 0.009, 144),
        (0.264, 0.53, 0.012, 0.012, 209),
        (0.543, 0.73, 0.011, 0.0098, 219),
        (0.75, 0.842, 0.006, 0.0054, 180),
        (0.848, 0.974, 0.005, 0.0047, 186),
        (0.13, 0.43, 0.044, 0.0042, 143),
        (0.45, 0.65, 0.034, 0.0033, 105),
    ]:
        t = np.linspace(lo, hi, 100)
        p = interval(ridge, arc, t)
        p[:, 1] += ofs * (0.3 + 0.7 * (1 - t))
        width = w * np.sin(np.linspace(0, np.pi, len(t))) ** 0.68
        ribbon(im, p, width, val, W)
    line(im, pieces[2][:57], 104, W, max(1, W // 800))
    falling_fold(im, cam, jet, W, detail, rng)
    if detail:
        sea_marks(im, cam, s, W, rng, ridge, arc, pieces)


def sea_marks(im, cam, s, W, rng, ridge, arc, pieces):
    face = Image.new('L', im.size, 3)
    crest = np.r_[pieces[0], pieces[1], pieces[2], pieces[3]]
    cut = Image.new('L', im.size, 0)
    poly(cut, np.r_[crest, [[crest[-1, 0], 1.5], [crest[0, 0], 1.5]]], 255, W)

    def sheet(t, depth):
        pts = interval(ridge, arc, t)
        pts[:, 0] -= depth * (0.16 + 0.65 * np.sin(t * np.pi) ** 1.25)
        pts[:, 1] += depth * (0.48 + 0.71 * np.sin(t * np.pi * 0.95))
        return pts

    # Three brush scales form nested sheets of moving water inside the hard lip.
    for j in range(18):
        lo = rng.uniform(-0.08, 0.72)
        hi = min(1, lo + rng.uniform(0.14, 0.72))
        t = np.linspace(max(0, lo), hi, 110)
        k = np.linspace(0, np.pi, len(t))
        d = rng.uniform(0.022, 0.235) * (0.9 + 0.25 * np.sin(k - rng.uniform(0, 3)))
        pt = sheet(t, d)
        ribbon(
            face,
            pt,
            (0.001 + rng.uniform(0.003, 0.014) * np.sin(k) ** 0.9),
            rng.integers(8, 27),
            W,
        )
    for j in range(180):
        depth = rng.exponential(0.085) + 0.012
        lo = rng.uniform(-0.02, 0.93)
        hi = min(1, lo + rng.uniform(0.014, 0.49))
        t = np.linspace(max(0, lo), hi, 52)
        u = np.linspace(0, 1, len(t))
        d = depth * (0.90 + 0.23 * np.sin(3.2 * u + j * 1.1))
        pt = sheet(t, d)
        p = 0.0004 + 0.0012 * np.exp(-depth / 0.085)
        ribbon(
            face,
            pt,
            p * np.sin(np.pi * u) ** 0.78,
            rng.choice([35, 48, 65, 87, 119, 147]),
            W,
        )
    # Keep the original shoulder highlights independent of the surfacing currents.
    prior = np.asarray(im)
    f = np.maximum(np.asarray(face), prior)
    im.paste(Image.fromarray(f), mask=cut)
    # Densely packed, connected foam tongues separated by reserved pockets and holes.
    froth = Image.new('L', im.size, 0)
    for j in range(580):
        lo = rng.beta(2.0, 1.55) * 0.99
        hi = min(1.0, lo + rng.uniform(0.006, 0.096))
        t = np.linspace(lo, hi, 27)
        u = np.linspace(0, 1, 27)
        d = 0.001 + rng.exponential(0.009) * (0.45 + 0.7 * np.sin(lo * np.pi))
        wobble = 0.0015 * np.sin(np.pi * u + j) * np.sin(np.pi * u)
        path = sheet(t, d + wobble)
        width = rng.uniform(0.0005, 0.0036) * np.sin(np.pi * u) ** 0.65
        ribbon(froth, path, width, rng.integers(95, 254), W)
    for j in range(290):
        lo = rng.uniform(0.09, 0.99)
        hi = min(1, lo + rng.uniform(0.003, 0.041))
        t = np.linspace(lo, hi, 18)
        u = np.linspace(0, 1, 18)
        d = rng.exponential(0.011)
        path = sheet(t, d + 0.001 * np.sin(u * 3 + j))
        ribbon(froth, path, rng.uniform(0.0006, 0.0029) * np.sin(np.pi * u), 0, W)
    f = np.maximum(np.asarray(im), np.asarray(froth))
    im.paste(Image.fromarray(f), mask=cut)
    # Wind strips small packets from the crest and carries them back over its shoulder.
    for j in range(450):
        t = rng.beta(3.0, 1.6)
        pt = interval(ridge, arc, np.array([t]))[0]
        age = rng.exponential(0.067) * (0.55 + 0.45 * np.sin(np.pi * t))
        drift = np.array([-0.20 * age, -0.15 * age + 0.40 * age**2])
        pos = pt + drift + [rng.normal(0, 0.0025), rng.normal(0, 0.0014)]
        le = rng.uniform(0.0004, 0.0034) * (0.55 + age * 2.5)
        line(
            im,
            [pos, pos + [-le, -le * 0.27]],
            rng.integers(103, 241),
            W,
            max(1, int(le * W * 0.46)),
        )
    # A falling foam train follows the visible inside contour into the trough.
    inside = pieces[2]
    inner_arc = length_axis(inside)
    for j in range(170):
        lo = rng.uniform(0.04, 0.94)
        hi = min(1, lo + rng.uniform(0.010, 0.118))
        t = np.linspace(lo, hi, 43)
        u = np.linspace(0, 1, 43)
        p = interval(inside, inner_arc, t)
        depth = rng.exponential(0.009)
        p[:, 0] -= depth * (0.35 + 0.75 * np.sin(t * np.pi))
        p[:, 1] += depth
        width = rng.uniform(0.0004, 0.0027) * np.sin(np.pi * u) ** 0.78
        ribbon(im, p, width, rng.integers(66, 208), W)
    falling_fold(im, cam, breaker(cam, s, W)[1], W, True, rng)
