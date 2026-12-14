"""Hand-built marine forms: shell interiors, bladder wrack and anemone crowns."""

import math
import numpy as np
import cv2
from math import pi, cos, sin
from pencil import smooth, oval, blend, rgb


def unit(a):
    return np.array([cos(a), sin(a)])


def transform(q, origin, angle, scale=1):
    q = np.asarray(q) * scale
    return q @ np.array([[cos(angle), sin(angle)], [-sin(angle), cos(angle)]]) + origin


def shells(sc):
    p = sc.p
    r = np.random.default_rng(105)

    # Broken cockle / scallop valves. Both the irregular fracture and each fluted rib
    # are evaluated on one curved, fan-shaped shell surface.
    def fan(x, y, size, a, style, muted):
        o = np.array([x, y])
        aa, bb = [(-0.88, 0.68), (-0.41, 0.76), (-0.8, 0.09)][style % 3]
        angles = np.linspace(aa, bb, 95)
        color = blend("#e4d7b7", sc.params["shallow_water"], muted)

        def f(t, u):
            t = np.asarray(t)
            u = np.asarray(u)
            rim = 1 + 0.032 * np.cos(t * 48) + 0.025 * np.sin(t * 15)
            # A missing lower quadrant leaves a stepped, serrated break through the ribs.
            if style % 3 == 0:
                rim -= np.clip((t + 0.08) * 1.80, 0, 0.65) * (1 + 0.12 * np.sin(44 * t))
                rim -= 0.18 * np.clip((t + 0.20) * 32, 0, 1) * np.clip((0.13 - t) * 24, 0, 1)
            if style % 3 == 1:
                rim -= np.clip((-0.08 - t) * 1.7, 0, 0.44)
            radius = u * rim * size
            return o + np.stack([np.cos(t + a) * radius, np.sin(t + a) * radius], -1)

        inner = (
            0.10
            + 0.12 * np.maximum(0, np.sin(angles * 7 + style))
            + 0.018 * np.sin(angles * 52)
        )
        top = f(angles, 1)
        bottom = f(angles, inner)
        contour = np.vstack([top, bottom[::-1]])
        boundary = sc.P(contour, 4)
        p.fill(sc.P(contour + [3.0, 3.7], 0), blend(color, "#516866", 0.68))
        p.fill(boundary, blend(color, "#887f7c", 0.45))
        rib_angles = np.linspace(aa, bb, int((bb - aa) * 10) + 1)
        for i, (l, h) in enumerate(zip(rib_angles, rib_angles[1:])):
            uv = np.linspace(l, h, 7)
            start = (
                0.10 + 0.12 * np.maximum(0, np.sin(uv * 7 + style)) + 0.018 * np.sin(uv * 52)
            )
            surf = np.vstack([f(uv, 1), f(uv, start)[::-1]])
            col = blend(
                color,
                "#a08d85",
                0.09 + 0.12 * (1 + cos(i * 1.5)) * 0.5 + 0.12 * (i / len(rib_angles)),
            )
            p.fill(sc.P(surf, 5), col)
            m = (l + h) * 0.5
            for rad, off, c, w in [
                (0.94, 0, "#ac8d81", 0.78),
                (0.98, 0.030, "#fff1ce", 1.0),
                (0.84, 0.047, "#d6bba1", 0.65),
            ]:
                uu = np.linspace(0.22 + 0.10 * cos(i * 0.8), rad, 12)
                theta = m + off + 0.014 * np.sin(uu * 4)
                p.line(sc.P(f(theta, uu), 5), blend(col, c, 0.70 - muted * 0.38), w)
        for j in range(13):
            u = r.uniform(0.36, 0.97)
            q = r.uniform(aa, bb - 0.14)
            ts = np.linspace(q, min(bb, q + r.uniform(0.09, 0.67)), 21)
            p.line(sc.P(f(ts, u), 5), blend(color, "#a79486", r.uniform(0.18, 0.49)), 0.45)
        p.line(sc.P(top, 5), blend(color, "#fff5d9", 0.44), 0.78)
        p.line(sc.P(bottom, 5), blend(color, "#886a6a", 0.61), 0.94)
        for j in range(22):
            t = r.uniform(aa, bb)
            u = r.uniform(0.26, 0.94)
            q = f(t, u)
            p.line(
                sc.P([q, q + unit(t + a) * size * 0.07], 5),
                blend(color, r.choice(["#c19f94", "#fbebc8"]), 0.57),
                0.5,
            )

    for j, (x, y, s, a) in enumerate(sc.shells):
        fan(x, y, s * 1.54, a, j, 0.53 if j >= 7 or j in [3, 4] else 0.16)

    # Mussel fragments in the lee of the narrow shelf: dark periostracum folds
    # over a thin mother-of-pearl lip; the shells have two very different fractures.
    def mussel(x, y, size, a, broken=False):
        o = np.array([x, y])
        outline = [
            (-0.93, -0.05),
            (-0.87, -0.25),
            (-0.54, -0.38),
            (-0.1, -0.425),
            (0.35, -0.40),
            (0.77, -0.27),
            (0.96, -0.04),
            (0.86, 0.23),
            (0.52, 0.38),
            (0.20, 0.39),
            (-0.04, 0.32),
            (-0.36, 0.22),
            (-0.66, 0.16),
        ]
        if broken:
            outline = [
                (-0.48, -0.29),
                (-0.11, -0.43),
                (0.33, -0.4),
                (0.78, -0.26),
                (0.97, -0.025),
                (0.85, 0.22),
                (0.51, 0.38),
                (0.12, 0.38),
                (-0.22, 0.27),
                (-0.10, 0.15),
                (-0.28, 0.087),
                (-0.22, -0.03),
                (-0.41, -0.09),
                (-0.32, -0.19),
            ]
        rim = smooth(outline, steps=7, tension=0.30)

        def loc(z, depth=5):
            return sc.P(transform(z, o, a, size), depth)

        p.fill(loc(rim, 0) + [2.0, 2.6], "#74867e")
        p.fill(loc(rim, 4), "#484f60")
        for k in range(22):
            t = k / 21
            rad = 0.94 - 0.59 * t
            center = np.array([-0.14, -0.12]) * (1 - rad)
            path = center + rim * np.array([rad, rad * 0.96])
            val = blend("#777483", "#c6b9ba", min(1, t * 1.7))
            col = blend(val, "#93afa9", max(0, (t - 0.49) * 1.7))
            p.fill(loc(path, 6), col)
        for k in range(13):
            start = r.integers(4, len(rim) - 10)
            stop = min(len(rim), start + r.integers(10, 31))
            scl = r.uniform(0.74, 1)
            p.line(
                loc(rim[start:stop] * scl, 6),
                r.choice(["#b6bac1", "#ac9eab", "#d2d2c3", "#656175"]),
                r.uniform(0.44, 0.96),
            )
        p.line(loc(rim[: len(rim) // 3] * 0.96, 6), "#d9d8c4", 1)
        for j in range(42):
            i = r.integers(len(rim))
            t = r.uniform(0.21, 0.87)
            if broken and i > len(rim) * 0.61:
                continue
            q = rim[i] * t
            p.line(
                loc([q, q + [0.035, 0.018]], 6),
                r.choice(["#b5a8b6", "#cad1bd", "#c4b2ae", "#b0b3b6"]),
                0.63,
            )
        if not broken:
            p.fill(
                loc(
                    smooth(
                        [(-0.72, -0.12), (-0.48, -0.16), (-0.39, -0.02), (-0.59, -0.015)], True
                    ),
                    6,
                ),
                "#b4ae9d",
            )

    mussel(326, 465, 26, -0.38)
    mussel(349, 461, 19, 0.85, True)
    mussel(558, 681, 23, -0.72, True)
    mussel(582, 669, 13, 0.39, True)
    mussel(755, 244, 22, 1.08)
    mussel(719, 216, 14, 0.6, True)
    # Shell grit collects locally with curved, layered edges and scattered hinge teeth.
    for cx, cy, spread, n in [
        (439, 533, 62, 74),
        (533, 656, 48, 45),
        (321, 469, 25, 36),
        (706, 220, 63, 47),
        (222, 172, 30, 23),
        (92, 538, 42, 22),
    ]:
        for j in range(n):
            ox, oy = r.normal([cx, cy], [spread, spread * 0.44])
            L = r.lognormal(0.7, 0.58)
            a = r.uniform(-pi, pi)
            local = np.array(
                [
                    [-1, -0.23],
                    [-0.46, -0.49],
                    [0.82, -0.27],
                    [0.91, 0.11],
                    [0.30, 0.4],
                    [-0.11, 0.19],
                    [-0.5, 0.34],
                ]
            )
            q = sc.P(transform(local + [r.uniform(-0.12, 0.1), 0], [ox, oy], a, L), 3)
            cl = blend(
                p.color(*q[0]),
                r.choice(["#e9d7b7", "#d6bdb5", "#666975", "#999484"]),
                r.uniform(0.44, 0.88),
            )
            p.fill(q + [0.5, 0.8], blend(cl, "#617770", 0.53))
            p.fill(q, cl)
            if L > 2.2:
                p.line(q[:4], blend(cl, "#f5e6c7", 0.55), 0.64)


def wrack(sc):
    p = sc.p
    r = np.random.default_rng(sc.seed + 27)
    sc.life_mask = np.zeros(p.im.shape[:2], np.uint8)
    material = []
    for i, (b, n, w, phase, depth) in enumerate(sc.weg):
        t = np.linspace(0, 1, len(b))
        angle = phase + sin(i * 0.28)
        # Rippling strap margins and an inflated, stippled tip on some terminal forks.
        width = w * (1.04 + 0.18 * np.sin(t * 8.6 + angle) + 0.08 * np.sin(t * 20.1 + angle))
        if depth == 0:
            # The blunt fertile receptacle is lobed at the end of the ribbon.
            width = width * (1.31 + 0.82 * np.sin(pi * t) ** 1.8)
            width += 0.34 * w.max() * np.cos(t * pi / 2) ** 7
        if depth > 0:
            width += w.max() * (0.52 * np.cos(t * pi / 2) ** 8 + 0.48 * np.sin(t * pi / 2) ** 5)
        width *= 1.10
        z = 13 + (5 + depth * 0.85) * np.sin(pi * t) + 0.8 * np.sin(phase + t * 2)

        def edge(f):
            f = np.asarray(f)
            offset = f * width
            return sc.P(b + n * offset[:, None], z + (0.6 + 0.4 * (1 - np.abs(f))) * 2)

        left = edge(-1)
        right = edge(1)
        shape = np.vstack([left, right[::-1]])
        sh = sc.P(
            np.vstack([b - n * width[:, None], (b + n * width[:, None])[::-1]])
            + np.vstack([z[:, None] * sc.sun, (z[:, None] * sc.sun)[::-1]]) * 0.56,
            0,
        )
        material.append((b, n, width, z, phase, depth, left, right, shape))
        if i == 0:
            shadow = np.zeros(p.im.shape[:2], np.uint8)
        cv2.fillPoly(shadow, [p.coords(sh)], 255, shift=4)
    shadow[sc.land_mask > 190] = 0
    from minerals import tint

    tint(p, cv2.GaussianBlur(shadow, (0, 0), 2.3 * p.s), "#4b6055", 0.52)
    for i, (b, n, width, z, phase, depth, left, right, shape) in enumerate(material):
        t = np.linspace(0, 1, len(b))

        def strip(f):
            return sc.P(b + n * (width * f)[:, None], z + (1 - abs(f)) * 1.8)

        bronze = blend(
            sc.params["wrack_amber"], "#9a914a", 0.07 + 0.34 * (1 + sin(i * 1.8)) * 0.5
        )
        dark = blend("#493934", bronze, 0.14)
        p.fill(shape, dark)
        cv2.fillPoly(sc.life_mask, [p.coords(shape)], 255, shift=4)
        for a in range(10):
            f = -0.94 + a * 0.192
            g = f + 0.194
            l = strip(f)
            rr = strip(g)
            for j in range(0, len(b) - 1, 4):
                end = min(j + 5, len(b))
                time = t[j]
                val = (
                    0.48
                    + 0.25 * sin(f * 3 + phase * 0.3)
                    + 0.24 * cos(time * 7 + phase + f * 1.9)
                )
                ink = blend(dark, bronze, val + 0.11)
                if f > 0:
                    ink = blend(ink, "#ce985b", 0.31 * max(0, sin(time * 8 + phase + f * 0.9)))
                p.fill(np.vstack([l[j:end], rr[j:end][::-1]]), ink)
        for f in [-0.83, -0.63, -0.38, -0.08, 0.08, 0.27, 0.59, 0.81]:
            q = strip(f + 0.045 * np.sin(t * 9 + phase))
            for j in range(0, len(q) - 3, 6):
                if r.random() < 0.32:
                    continue
                cl = p.color(*q[j + 1])
                light = "#d5ac6d" if f >= -0.18 else "#c8a16c"
                p.line(
                    q[j : j + r.integers(3, 8)],
                    blend(cl, light, r.uniform(0.14, 0.63)),
                    r.uniform(0.35, 0.79),
                )
        center = strip(0.02 + 0.055 * np.sin(4 * t + phase))
        p.line(center[1:-2], blend(bronze, "#d7a261", 0.49), max(0.65, width.max() * 0.092))
        p.line(center[3:14], blend(bronze, "#ecd197", 0.61), max(0.55, width.max() * 0.055))
        for j in range(4, len(b) - 2, 3):
            f = r.uniform(-0.8, 0.79)
            cl = strip(f)
            org = cl[j]
            p.line(
                cl[j : j + r.integers(2, 5)],
                blend(p.color(*org), r.choice(["#d3a367", "#443f37"]), 0.46),
                0.57,
            )
        # Paired gas bladders beside the midrib. Their highlights follow the strap's bend.
        if depth in (1, 2, 3, 4) and i % 4 != 1:
            for f, j in [(-0.48, 23), (0.46, 25)]:
                q = strip(f)[j]
                v = center[j + 1] - center[j - 1]
                ang = math.atan2(v[1], v[0])
                size = max(2.1, width[j] * 0.45)
                p.ellipse(*q, size * 1.65, size * 0.93, blend(dark, "#514535", 0.4), ang)
                for k in range(7):
                    h = k / 8
                    c = blend(bronze, "#e0ad65", h * 0.7)
                    o = q + np.array([-size * 0.26, -size * 0.32]) * h
                    p.ellipse(*o, size * 1.40 * (1 - h), size * 0.86 * (1 - h), c, ang)
                p.line(
                    [q + [-size * 0.5, -size * 0.47], q + [size * 0.16, -size * 0.48]],
                    "#d7b47a",
                    0.57,
                )
        if depth == 0:
            for k in range(22):
                j = r.integers(17, 40)
                f = r.uniform(-0.78, 0.78)
                q = strip(f)[j]
                p.ellipse(
                    *q,
                    r.uniform(0.23, 0.65),
                    r.uniform(0.22, 0.61),
                    blend(p.color(*q), dark, 0.59)
                )


def anemones(sc):
    p = sc.p
    r = np.random.default_rng(sc.seed + 141)
    rose = rgb(sc.params["anemone_rose"])
    # Distinct extension states. The more contracted crowns retain a fleshy column and
    # bring the innermost tentacles across the oral disc.
    for idx, (x, y, R, state) in enumerate(sc.polyps):
        openness = [1, 0.72, 0.65, 0.40][idx]
        body = [0.47, 0.47, 0.51, 0.62][idx] * R
        origin = np.array([x, y])
        c = sc.P([origin], 25)[0]
        u = sc.P([origin + [1, 0]], 25)[0] - c
        v = sc.P([origin + [0, 1]], 25)[0] - c

        def at(q):
            return c + q[..., 0, None] * u + q[..., 1, None] * v

        def pig(col, a):
            return blend(col, rose, a)

        disc = body * (0.70 + 0.22 * openness)
        lip = at(oval(0, 0, body, body * 0.84, -0.14))
        base = lip + [1.4, R * 0.213]
        shade = at(oval(R * 0.11, R * 0.15, body * 1.13, body * 0.91))
        p.fill(shade, blend(p.color(*c), "#554b50", 0.66))
        column = np.vstack([lip, base[::-1]])
        p.fill(base, pig("#8a675d", 0.17))
        p.fill(column, pig("#8b6058", 0.28))
        p.fill(lip, pig("#b98976", 0.20))
        for j in range(85):
            a = r.uniform(0.02, pi)
            rr = r.uniform(0.82, 0.99)
            q = at(np.array([body * rr * cos(a), body * 0.85 * rr * sin(a)])) + [
                0,
                r.uniform(0, R * 0.18),
            ]
            s = r.uniform(0.43, 1.5) * R / 45
            p.ellipse(*q, s, s * 0.8, blend(pig("#99766a", 0.16), "#d8ad8a", r.random() * 0.8))
        # Slender tapered tentacles with different root positions and local current;
        # sorted from the back half of each crown to its near side.
        tent = []
        angle_phase = r.uniform(-pi, pi)
        for tier, count in [(0, 27), (1, 24), (2, 20)]:
            for j in range(count):
                a = 2 * pi * j / count + tier * 0.10 + angle_phase + r.normal(0, 0.036)
                vec = unit(a)
                side = unit(a + pi / 2)
                direction = sin(2.3 * a + 0.73 * idx)
                start = vec * disc * (1.08 - 0.15 * tier)
                start[1] *= 0.85
                length = (
                    R * (0.32 + 0.34 * openness) * (1 - 0.19 * tier) * r.uniform(0.78, 1.25)
                )
                splay = openness * (0.72 + 0.27 * cos(a + idx)) + 0.15
                if idx == 3:
                    splay = 0.25 + 0.25 * cos(a + 1.0)
                bend = r.uniform(-0.33, 0.42) + direction * 0.53
                t = np.linspace(0, 1, 25)
                curl = 1.2 * max(0, 0.70 - openness) + r.uniform(0.10, 1.06)
                # Integrating changing tangents makes each curved arm continuous.
                direction2 = (
                    a + bend * np.sin(t * pi * 0.86) + np.sign(bend + 0.04) * curl * t * t
                )
                step = (
                    np.stack(
                        [
                            np.cos(direction2) * splay + 0.13 * openness,
                            np.sin(direction2) * splay * 0.80,
                        ],
                        1,
                    )
                    * length
                    / (len(t) - 1)
                )
                pts = start + np.vstack([[0, 0], np.cumsum(step[:-1], axis=0)])
                pts[:, 1] -= length * (0.30 + 0.35 * (1 - openness)) * np.sin(t * pi * 0.78)
                if idx == 3 or (idx == 1 and tier == 2):
                    pts -= vec * length * (0.49 if idx == 3 else 0.22) * t[:, None] ** 2
                path = at(pts)
                diff = np.gradient(path, axis=0)
                norm = np.stack([-diff[:, 1], diff[:, 0]], 1)
                norm /= np.linalg.norm(norm, axis=1)[:, None] + 1e-5
                w = (
                    R
                    * (0.049 + 0.013 * (1 - openness))
                    * (1 - 0.10 * tier)
                    * r.uniform(0.86, 1.20)
                )
                width = (
                    w
                    * (0.96 - 0.53 * t**1.1)
                    * (0.40 + 0.60 * np.minimum(1, t / 0.14))
                    * np.sqrt(np.maximum(0, 1 - np.maximum(0, (t - 0.90) / 0.10) ** 2))
                )
                tint = r.uniform(0, 0.5)
                local = blend(rose, ["#d9a087", "#ce9890", "#bd9587", "#bb8577"][idx], tint)
                tent.append((tier, start[1], path, norm, width, w, local, a, j))

        def arm(data):
            tier, dep, q, n, ww, w, col, a, j = data
            outline = np.vstack([q - n * ww[:, None], (q + n * ww[:, None])[::-1]])
            dcol = blend(col, "#755957", 0.70)
            p.fill(outline, dcol)
            cv2.fillPoly(sc.life_mask, [p.coords(outline)], 255, shift=4)
            # Wet, fleshy side and a soft pigmented tip. Narrow line follows the bend.
            l = q - n * (ww * 0.71)[:, None]
            rt = q + n * (ww * 0.89)[:, None]
            for k in range(0, len(q) - 1, 4):
                end = min(k + 5, len(q))
                t = k / (len(q) - 1)
                pigment = blend(col, "#ead1b4", 0.12 + 0.38 * t)
                if j % 7 == 0:
                    pigment = blend(pigment, "#b79ca2", 0.23)
                p.fill(np.vstack([l[k:end], rt[k:end][::-1]]), pigment)
                inner = q + n * (ww * 0.39)[:, None]
                p.fill(np.vstack([inner[k:end], rt[k:end][::-1]]), blend(pigment, dcol, 0.22))
            hi = q - n * (ww * 0.28)[:, None] - [0.15, 0.32]
            p.line(hi[3:17], blend(col, "#f1dac4", 0.55), max(0.5, w * 0.42))
            if j % 3:
                p.line(hi[17:23], blend(col, "#eac4b3", 0.71), max(0.44, w * 0.30))
            if w > 2:
                for k in [8, 14, 19]:
                    if r.random() < 0.58:
                        f = ww[k] * r.uniform(-0.50, 0.53)
                        v = q[k] + n[k] * f
                        p.ellipse(*v, 0.43, 0.34, blend(col, "#9e746d", 0.47))

        tent.sort(key=lambda z: (z[0], z[1]))
        for armdata in tent:
            if armdata[0] < 2:
                arm(armdata)
        # Striped oral disc and slightly raised oval mouth, unequally visible in each crown.
        rad = disc * (0.81 - 0.08 * (1 - openness))

        def disk(rx, ry, off=0):
            return at(oval(0, off, rx, ry, -0.18, 72))

        p.fill(disk(rad * 1.15, rad * 0.92), "#ad8270")
        for k in range(17):
            t = k / 17
            col = blend(
                ["#c8aa8a", "#c3a085", "#cdaa91", "#c4887c"][idx],
                ["#c19779", "#a78577", "#b48b77", "#a6746a"][idx],
                t,
            )
            p.fill(disk(rad * (1 - 0.74 * t), rad * 0.82 * (1 - 0.74 * t)), col)
        for j in range(56):
            a = j * pi / 28 + 0.06 * sin(j)
            rr = rad * r.uniform(0.35, 0.74)
            q0 = unit(a) * rr
            q1 = unit(a + 0.03) * rad
            q0[1] *= 0.79
            q1[1] *= 0.79
            p.line(
                at(np.array([q0, q1])),
                r.choice(["#ba9581", "#d9c3a2", "#a88374", "#c5a286"]),
                r.uniform(0.43, 1.04),
            )
        mouth = at(oval(0, 0.2, rad * 0.38, rad * 0.156, -0.23, 51))
        p.fill(mouth, "#c68e80")
        p.fill(at(oval(-0.4, 0.45, rad * 0.29, rad * 0.071, -0.23, 42)), "#745553")
        p.line(mouth[3:21], "#dfb4a1", max(0.58, R * 0.020))
        for armdata in tent:
            if armdata[0] == 2:
                # Back-rank roots finish at the outside rim, never in the middle of the mouth.
                arm(armdata)
        cv2.fillPoly(sc.life_mask, [p.coords(base)], 255, shift=4)
