"""Palm scars, pinna folds, fern fans and aspidistras, drawn as cut lines."""

from geometry import *


def pinna(d, P, M, E, L, sign, i, k):
    a, b, c = d.pp([P, M, E])
    sc = d.cam.scale(M)
    rng = random.Random(3217 * k + 117 * i + sign * 8 + 79)
    # A pinna bows first along its midrib and then under its own blade. A slight
    # asymmetric curl is greatest at the outer third, where the blade rolls over.
    direction = unit(c - a)
    normal = vec(-direction[1], direction[0])
    w = L * sc * rng.uniform(0.029, 0.051)
    curl = rng.uniform(-0.08, 0.09) * np.linalg.norm(c - a)
    twist = rng.uniform(-0.72, 0.75)
    ts = np.linspace(0, 1, 16)
    spine = []
    left = []
    right = []
    for t in ts:
        q = quad(a, b, c, t) + normal * (curl * sin(t * pi) * t**1.5)
        u = unit((1 - t) * (b - a) + t * (c - b))
        n = vec(-u[1], u[0])
        bulge = max(0, sin(pi * t**0.81)) ** 0.76
        h = w * bulge
        fold = twist * sin(pi * (t - 0.22))
        spine.append(q)
        left.append(q + n * h * (0.91 + fold))
        right.append(q - n * h * (1.04 - fold))
    front = k in [0, 1, 7, 8, 9]
    amt = rng.uniform(0.20, 0.43) if sign > 0 else rng.uniform(0.35, 0.58)
    if not front:
        amt += 0.07
    d.poly(left + right[::-1], tone(amt), tone(rng.uniform(0.83, 0.99)), rng.uniform(0.63, 1.08))
    sideface = right if sign == 1 else left
    d.poly(spine + sideface[::-1], tone(rng.uniform(0.72, 0.92)))
    # Lines on the light plane crowd toward its turned-under lip.
    other = left if sign == 1 else right
    for f in [0.15, 0.34, 0.53, 0.69, 0.80, 0.90]:
        if w < 2.1 and f in (0.34, 0.69, 0.90):
            continue
        seq = [lerp(p, q, f + (0.016 * sin(7 * t + f))) for p, q, t in zip(spine, other, ts)]
        st = rng.choice([0, 1, 1, 2])
        en = rng.choice([13, 14, 15, 16])
        d.line(seq[st:en], rng.uniform(0.31, 0.59), tone(rng.uniform(0.74, 0.94)))
    d.line(spine[1:-1], max(0.45, min(1.16, w * 0.17)), tint(paper, plate, 0.34))
    if w > 2:
        d.line([lerp(p, q, 0.61) for p, q in zip(spine, sideface)][2:12], 0.48, tone(0.39))
    # Short oblique bites break up a folded or abraded margin.
    if w > 3.3:
        for j in range(rng.randint(3, 12)):
            f = rng.uniform(0.18, 0.77)
            idx = f * 15
            n = int(idx)
            v = idx - n
            x = lerp(other[n], other[n + 1], v)
            y = lerp(spine[n + 1], other[n + 1], rng.uniform(0.46, 0.78))
            d.line([x, y], 0.43, tone(0.79))


def stem(d, k):
    rng = random.Random(738 + k)
    ts = np.linspace(0, 1, 56)
    rr = []
    ll = []
    core = []
    for t in ts:
        q = d.cam.proj(rachis(k, t))
        u = unit(d.cam.proj(rachis(k, t + 0.001)) - q)
        n = vec(-u[1], u[0])
        w = d.cam.scale(rachis(k, t)) * (0.004 + 0.029 * (1 - t) ** 1.55)
        rr.append(q - n * w)
        ll.append(q + n * w)
        core.append(q)
    d.poly(ll + rr[::-1], tone(0.37), tone(0.95), 0.75)
    for f in [0.13, 0.33, 0.68, 0.85]:
        d.line([lerp(x, y, f) for x, y in zip(ll, rr)], 0.45, tone(0.88) if f != 0.33 else plate)
    for i in range(0, 38, 2):
        d.line([lerp(ll[i], rr[i], 0.21), lerp(ll[i + 1], rr[i + 1], 0.84)], 0.55, tone(0.80))


def trunk(d):
    rng = random.Random(839)
    ground = vec(foot[0], 0.332, foot[2])
    a, b = d.pp([ground, crown])
    u = unit(b - a)
    n = vec(-u[1], u[0])
    # The near side of the root collar bears on the curved top of the bed.
    plane = [
        ground + vec(0.207 * cos(t), 0.003, 0.142 * sin(t)) for t in np.linspace(0, 2 * pi, 51)
    ]
    d.face(plane, tone(0.82))
    for j in range(84):
        ang = rng.uniform(-pi, pi)
        r = rng.uniform(0.17, 0.26)
        pos = ground + vec(r * cos(ang), 0.003, 0.66 * r * sin(ang))
        d.wire(
            [pos, pos + vec(rng.uniform(0.019, 0.073), 0, rng.uniform(-0.031, 0.016))],
            rng.uniform(0.45, 1.18),
            tone(rng.uniform(0.68, 0.96)),
        )
    h = np.linalg.norm(b - a)

    def part(t, frac):
        centre = lerp(a, b, t) - vec(9 * sin(t * pi), 0)
        w = (29 - 12 * t + 3 * sin(t * pi * 1.7) ** 2) * (
            1 + 0.031 * sin(t * 48) + 0.017 * sin(84 * t)
        )
        collar = (1 - min(1, max(0, t / 0.085))) ** 2
        return (
            centre
            + n * w * frac * (1 + 0.13 * collar)
            + vec(0, collar * (3.8 * (1 - frac * frac) + 1.6 * sin(frac * 13)))
        )

    ts = np.linspace(-0.009, 1, 140)
    boundary = (
        [part(t, -1.01) for t in ts]
        + [part(t, 1) for t in ts[::-1]]
        + [part(ts[0] + 0.003 * sin(f * 9), f) for f in np.linspace(1, -1, 26)]
    )
    d.poly(boundary, tone(0.55), tone(0.94), 1.17)
    d.clip(boundary)
    for i in range(185):
        t = rng.uniform(-0.012, 1)
        f = rng.uniform(-1, 1)
        end = min(1, t + rng.uniform(0.02, 0.24))
        d.line(
            [part(s, f + 0.055 * sin(s * 24 + f * 11)) for s in np.linspace(t, end, 9)],
            rng.uniform(0.36, 0.8),
            tone(rng.uniform(0.22, 0.95)),
        )
    # Overlapping lozenge scars on the curved visible half of a cylinder.
    for j in range(36):
        t = j / 35
        for col in range(-2, 3):
            frac = col * 0.53 + (j % 2) * 0.264 + rng.uniform(-0.033, 0.033)
            size = 0.30 + rng.uniform(-0.052, 0.05)
            y = t + 0.011 * cos(frac * 1.54)
            top = y + rng.uniform(0.030, 0.050)
            low = y - rng.uniform(0.012, 0.021)
            shape = [
                part(y, frac - size),
                part(y + 0.010, frac - size * 0.73),
                part(top, frac + size * 0.06),
                part(y + 0.018, frac + size * 0.80),
                part(y, frac + size),
                part(low, frac + size * 0.16),
            ]
            val = 0.29 + 0.31 * (0.5 - frac * 0.4) + rng.uniform(-0.12, 0.15)
            d.poly(shape, tone(val), tone(0.83), 0.5)
            d.poly(
                [
                    shape[0],
                    lerp(shape[0], shape[2], 0.42),
                    shape[2],
                    part(y, frac - 0.001),
                    shape[-1],
                ],
                tone(val + 0.20),
            )
            for k in range(6):
                f = rng.uniform(0.07, 0.95)
                p = lerp(shape[0], shape[-1], f)
                q = lerp(p, shape[2], rng.uniform(0.49, 0.95))
                d.line(
                    [p, (p + q) * 0.5 + vec(0.3, 0.3), q],
                    rng.uniform(0.35, 0.68),
                    tone(rng.uniform(0.61, 0.84)),
                )
            d.line([shape[0], shape[-1], shape[-2]], 0.93, tone(0.92))
            d.line([shape[1], lerp(shape[1], shape[2], 0.73)], 0.8, tone(0.13))
    for j in range(45):
        f = rng.uniform(-0.98, 0.97)
        top = rng.uniform(0.015, 0.087)
        df = rng.uniform(-0.12, 0.12)
        d.line(
            [part(top, f), part(top * 0.48, f + df * 0.31), part(0.002, f + df)],
            rng.uniform(0.44, 1.00),
            tone(rng.uniform(0.60, 0.92)),
        )
    d.end()
    # Old leaf bases split along their fibres. Their upward points feed into the crown.
    for i in range(24):
        t = rng.uniform(0.76, 0.965)
        frac = rng.uniform(-0.9, 0.9)
        p = part(t, frac)
        q = part(min(1, t + 0.06), frac + 0.30)
        e = p + u * rng.uniform(14, 36) + n * (rng.uniform(7, 22) * (1 if frac > 0 else -1))
        m = lerp(p, e, 0.65) - u * 1.5
        d.poly([p, q, e, m], tone(rng.uniform(0.48, 0.77)), tone(0.92), 0.69)
        d.line([lerp(p, q, 0.43), e], 0.48, plate)


def broad_clump(d, p, L, seed):
    rr = random.Random(seed)
    scale = d.cam.scale(p)
    indices = rr.randint(7, 12)
    leaves = []
    for j in range(indices):
        ang = (j + rr.uniform(-0.25, 0.25)) * 2 * pi / indices
        l = L * rr.uniform(0.52, 1.2)
        off = vec(cos(ang), 0, sin(ang))
        end = p + off * l * rr.uniform(0.44, 0.94) + vec(0, l * rr.uniform(0.34, 1.08), 0)
        pet = p + off * l * rr.uniform(0.05, 0.22) + vec(0, l * rr.uniform(0.15, 0.36), 0)
        heel = p + off * l * 0.12
        mid = (pet + end) * 0.5 + vec(0, l * rr.uniform(0.20, 0.49), 0)
        leaves.append((d.cam.depth(mid), heel, pet, mid, end, l, j))
    for dep, root, pet, mid, end, l, j in sorted(leaves, key=lambda item: -item[0]):
        a, b, m, e = d.pp([root, pet, mid, end])
        d.line([a, lerp(a, b, 0.52) + vec(0, -1.6), b], max(0.58, scale * l * 0.014), tone(0.82))
        w = scale * l * rr.uniform(0.064, 0.132)
        ts = np.linspace(0, 1, 18)
        centre = []
        left = []
        right = []
        wave = rr.uniform(0, 2 * pi)
        for t in ts:
            pos = quad(b, m, e, t)
            u = unit((1 - t) * (m - b) + t * (e - m))
            norm = vec(-u[1], u[0])
            h = w * max(0, sin(pi * t**0.91)) ** 0.62 * (1 + 0.087 * sin(4 * pi * t + wave))
            centre.append(pos)
            left.append(pos + norm * h * (0.89 + 0.21 * sin(6 * t + wave)))
            right.append(pos - norm * h)
        pale = 0.31 + rr.random() * 0.30
        d.poly(left + right[::-1], tone(pale), tone(0.92), max(0.42, min(1.18, w * 0.10)))
        side = left if j % 3 else right
        other = right if j % 3 else left
        d.poly(centre + side[::-1], tone(pale + 0.18))
        d.line(centre, 0.76 if scale > 100 else 0.43, tone(0.14))
        for f in [0.26, 0.50, 0.68, 0.82]:
            if w < 2.7 and f in (0.50, 0.82):
                continue
            d.line([lerp(v, x, f) for v, x in zip(centre, other)][1:-1], 0.46, tone(pale + 0.28))
        if w > 2.4:
            for idx in range(2, 14, 1 if w > 5.5 else 2):
                for edge in (left, right):
                    tgt = edge[idx + 2]
                    orig = centre[idx]
                    h = lerp(orig, tgt, 0.48) + vec(0, -0.04 * w)
                    d.line([orig, h, tgt], rr.uniform(0.32, 0.55), tone(0.67 + rr.random() * 0.20))


def fern(d, p, h, seed):
    rr = random.Random(seed)
    scale = d.cam.scale(p)
    N = rr.randint(6, 10)
    axes = []
    for j in range(N):
        theta = 2 * pi * (j + rr.random() * 0.5) / N
        l = h * rr.uniform(0.82, 1.38)
        e = p + vec(cos(theta) * l * 0.84, l * rr.uniform(0.35, 1.04), sin(theta) * l * 0.84)
        m = (p + e) * 0.5 + vec(0, l * 0.55, 0)
        axes.append((d.cam.depth(m), m, e, j))
    for _, m, e, j in sorted(axes, key=lambda item: -item[0]):
        a, b, c = d.pp([p, m, e])
        length = np.linalg.norm(a - c)
        steps = max(8, min(20, int(10 + length / 17)))
        curve = [quad(a, b, c, t) for t in np.linspace(0, 1, 23)]
        d.line(curve, max(0.54, scale * h * 0.0095), tone(0.86))
        for ix in range(steps):
            for sg in [-1, 1]:
                t = 0.15 + 0.831 * (ix + (0.30 if sg > 0 else 0)) / steps
                mid = quad(a, b, c, t)
                u = unit((1 - t) * (b - a) + t * (c - b))
                n = vec(-u[1], u[0]) * sg
                l = (
                    scale
                    * h
                    * (0.07 + 0.14 * (1 - t))
                    * max(0.05, sin(pi * t)) ** 0.63
                    * rr.uniform(0.85, 1.15)
                )
                tip = mid + (n * 0.83 + u * 0.58) * l
                axis = unit(tip - mid)
                n2 = vec(-axis[1], axis[0])
                w = l * rr.uniform(0.071, 0.134)
                segs = 13 if l > 5 else 5
                ll = []
                rright = []
                for q in range(segs):
                    v = q / (segs - 1)
                    bump = (0.47 if q % 2 == 1 else 1.07) * sin(pi * v) ** 0.55
                    point = lerp(mid, tip, v) + u * sin(pi * v) * l * 0.11
                    ll.append(point + n2 * w * bump)
                    rright.append(point - n2 * w * bump)
                d.poly(
                    ll + rright[::-1],
                    tone(0.48 + 0.27 * (sg > 0) + rr.uniform(-0.08, 0.11)),
                    tone(0.84),
                    0.44,
                )
                if l > 5:
                    d.line(
                        [mid, lerp(mid, tip, 0.59) + u * l * 0.105, tip],
                        0.36 if l < 17 else 0.55,
                        tone(0.20),
                    )


def label(d, x, z, ang):
    rot = vec(cos(ang), 0, sin(ang))
    base = vec(x, 0.33, z)
    joint = base + vec(0.035, 0.31, 0.012)
    c = joint + vec(0, 0.047, 0)
    d.wline(base, joint, 0.012, tone(0.74))
    d.wline(joint, c, 0.014, tone(0.74))
    corner = [
        c + rot * xx + vec(0, yy, 0)
        for xx, yy in [(-0.108, -0.036), (0.108, -0.036), (0.108, 0.036), (-0.108, 0.036)]
    ]
    d.face(corner, tone(0.14), tone(0.71), 0.63)
    for j, v in enumerate([0.008, -0.008]):
        d.wire(
            [c - rot * 0.063 + vec(0, v, 0), c + rot * (0.061 if j == 0 else 0.016) + vec(0, v, 0)],
            0.55,
            tone(0.62),
        )


def root_contact(d, p, h, seed):
    """A pocket of compressed, damp soil below each clump."""
    rng = random.Random(seed + 4251)
    sc = d.cam.scale(p)
    for j in range(17 if sc > 85 else 6):
        t = rng.uniform(0, 2 * pi)
        radius = h * rng.uniform(0.026, 0.19)
        start = p + vec(cos(t) * radius, 0.007, sin(t) * radius * 0.74)
        d.wire(
            [
                start,
                start + vec(h * 0.047, 0.0002, -h * 0.013),
                start + vec(h * rng.uniform(0.063, 0.17), 0.0003, rng.uniform(-0.028, 0.027) * h),
            ],
            rng.uniform(0.53, 1.03),
            tone(rng.uniform(0.71, 0.95)),
        )
