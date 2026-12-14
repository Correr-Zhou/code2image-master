"""Coat and shoe silhouettes follow the same solved joints used in the street scene."""

from model import *


def smooth(points, tension=0.18, closed=True):
    if len(points) < 3:
        return polygon(points)
    # Cubic tangents ease around stitched corners without replacing their silhouette.
    arr = list(points)

    def at(i):
        return arr[i % len(arr)] if closed else arr[max(0, min(len(arr) - 1, i))]

    d = "M" + pt(arr[0])
    for i in range(len(arr) if closed else len(arr) - 1):
        a, b = at(i), at(i + 1)
        d += (
            " C"
            + pt(add(a, mul(sub(b, at(i - 1)), tension)))
            + " "
            + pt(sub(b, mul(sub(at(i + 2), a), tension)))
            + " "
            + pt(b)
        )
    return d + (" Z" if closed else "")


def convex(points):
    points = sorted(set(points))

    def chain(ps):
        a = []
        for q in ps:
            while len(a) >= 2:
                x, y = sub(a[-1], a[-2])
                u, v = sub(q, a[-1])
                if x * v - y * u > 0:
                    break
                a.pop()
            a.append(q)
        return a

    return chain(points)[:-1] + chain(points[::-1])[:-1]


def sides(points, widths):
    left = []
    right = []
    for i, p in enumerate(points):
        tangent = norm(sub(points[min(i + 1, len(points) - 1)], points[max(0, i - 1)]))
        n = (-tangent[1], tangent[0])
        left.append(add(p, mul(n, widths[i])))
        right.append(sub(p, mul(n, widths[i])))
    return left, right


def tube(points, widths, col):
    l, r = sides(points, widths)
    return path(smooth(l + r[::-1], 0.115), col)


def shoe(P, C, end, raised, boot, detail):
    h = P.h
    k = W / C.span
    proj = C.project

    def vert(f, s, z):
        # Trailing heel lifts while the sole rolls off its toe.
        if raised and P.id == "adult" and f < 0:
            f *= 0.68
            if z > 0:
                z *= 0.71
        return proj(
            add(
                end,
                add(
                    mul(P.forward, f * h * 0.86),
                    add(
                        mul(P.side, s * h * 0.89),
                        (0, 0, (z - max(0, f) * (0.35 if raised else 0)) * h),
                    ),
                ),
            )
        )

    sole = [
        (-0.044, -0.032, -0.032),
        (0.005, -0.044, -0.038),
        (0.127, -0.043, -0.037),
        (0.158, -0.013, -0.032),
        (0.151, 0.032, -0.032),
        (0.085, 0.043, -0.036),
        (-0.038, 0.038, -0.034),
    ]
    upper = [
        (-0.039, -0.029, 0.035),
        (0.034, -0.029, 0.038),
        (0.093, -0.037, 0.006),
        (0.14, -0.035, -0.008),
        (0.151, 0.017, -0.015),
        (0.086, 0.035, -0.006),
        (-0.034, 0.031, 0.035),
    ]
    if boot:
        upper += [
            (-0.031, -0.031, 0.108),
            (0.034, -0.031, 0.112),
            (0.040, 0.036, 0.109),
            (-0.031, 0.035, 0.106),
        ]
    ink = "r" if P.id == "child" else "n"
    out = path(smooth(convex([vert(*q) for q in sole + upper]), 0.103), ink)
    if detail:
        # A visible edge of tread, rather than a second shoe silhouette.
        q = [
            vert(*v)
            for v in [(0.020, -0.044, -0.032), (0.105, -0.043, -0.031), (0.148, -0.023, -0.024)]
        ]
        out += path(
            smooth(q, 0.15, False), "none", "n" if P.id == "child" else "t", max(1, 0.0055 * h * k)
        )
        if boot:
            q = [vert(-0.029, -0.034, 0.093), vert(0.032, -0.031, 0.094), vert(0.042, 0.018, 0.093)]
            out += line(q, "g" if P.id == "child" else "t", max(1.4, h * k * 0.010))
        elif P.id in ("adult", "merchant", "reader", "parcel"):
            for f in [0.056, 0.080]:
                out += line([vert(f, -0.031, 0.012), vert(f + 0.007, 0.009, 0.016)], "p", 1.12)
    return out


def hand_luggage(P, C, hand):
    """Hang the handle from the free palm. Faces and the depth of the bag share one frame."""
    k = W / C.span
    h = P.h
    kind = P.carrying
    if kind in ("none", "scarf"):
        return ""

    def xy(a, b, z):
        return C.project(
            add(hand, add(mul(P.forward, a * h), add(mul(P.side, b * h), (0, 0, z * h))))
        )

    if kind == "tube":
        return line([xy(-0.22, 0.012, 0.08), xy(0.18, 0.012, -0.06)], "n", 8) + line(
            [xy(-0.19, 0.015, 0.070), xy(-0.12, 0.015, 0.049)], "p", 6
        )
    w, depth, height = {
        "portfolio": (0.145, 0.039, 0.196),
        "bag": (0.092, 0.060, 0.128),
        "parcel": (0.146, 0.060, 0.132),
        "tote": (0.116, 0.035, 0.188),
    }[kind]
    top = -0.079
    ink = "p" if kind in ("parcel", "tote") else ("g" if kind == "bag" else "t")
    q = [
        xy(-w, depth, top),
        xy(w, depth, top),
        xy(w * 0.89, depth, top - height),
        xy(-w * 0.96, depth, top - height),
    ]
    # Small cord loops under the fingers to the two sewn handle mounts.
    out = path(
        "M"
        + pt(xy(-w * 0.54, depth, top))
        + " Q"
        + pt(xy(-w * 0.20, 0, 0.023))
        + " "
        + pt(xy(0.003, 0, 0))
        + " Q"
        + pt(xy(w * 0.21, 0, 0.007))
        + " "
        + pt(xy(w * 0.54, depth, top)),
        "none",
        "n",
        2.8,
    )
    out += poly([xy(-w, -depth, top), xy(w, -depth, top), q[1], q[0]], "t", "n", 1.45)
    out += poly([xy(-w, -depth, top), q[0], q[-1], xy(-w * 0.93, -depth, top - height + 0.01)], "n")
    out += path(smooth(q, 0.035), ink, "n", 1.9)
    if kind == "parcel":
        for u in [-0.57, 0.37]:
            out += line(
                [xy(w * u, -depth, top), xy(w * u, depth, top), xy(w * u, depth, top - height)],
                "n",
                1.8,
            )
    elif kind == "tote":
        for u in [-0.49, -0.39, 0.38, 0.48]:
            out += line(
                [xy(w * u, depth, top - 0.014), xy(w * u * 0.89, depth, top - height + 0.012)],
                "t",
                2.1,
            )
    else:
        out += line([xy(-0.82 * w, depth, top - 0.030), xy(0.82 * w, depth, top - 0.030)], "n", 1.6)
        out += circle(xy(0.56 * w, depth, top - 0.043), 1.6, "p")
    return out


def figure(P, C, detail=True):
    proj = C.project
    k = W / C.span
    h = P.h
    s = k * h
    legs, arms = pose(P)
    proj3 = lambda p: [proj(x) for x in p]
    torso = (
        "t"
        if P.id in ["adult", "commuter", "student", "courier"]
        else ("n" if P.id != "topcoat" else "p")
    )
    if P.id == "child":
        torso = "n"
    accent = "n" if torso in ("t", "p") else "t"
    out = ""
    for i in sorted(range(2), key=lambda i: C.depth(legs[i][0])):
        a, b, c = proj3(legs[i])
        arr = [a, lerp(a, b, 0.36), b, lerp(b, c, 0.33), lerp(b, c, 0.89), c]
        out += tube(arr, [s * t for t in [0.060, 0.056, 0.042, 0.042, 0.029, 0.028]], "n")
        if detail:
            ll, rr = sides(arr, [s * t for t in [0.060, 0.056, 0.042, 0.042, 0.029, 0.028]])
            out += path(
                smooth(
                    [lerp(ll[2], rr[2], 0.18), lerp(ll[3], rr[3], 0.30), lerp(ll[4], rr[4], 0.20)],
                    0.11,
                    False,
                ),
                "none",
                "t",
                max(0.95, s * 0.007),
            )
            if P.id in ("adult", "reader", "topcoat", "commuter"):
                out += line(
                    [lerp(ll[4], ll[3], 0.07), lerp(rr[4], rr[3], 0.07)], "t", max(1.4, s * 0.009)
                )
        out += shoe(
            P,
            C,
            legs[i][2],
            P.step * (2 * i - 1) < 0,
            P.id in ("child", "dancer", "student"),
            detail,
        )

    def garment(z, f, rf, rs):
        return [
            proj(P.loc((f + rf * cos(i * 2 * pi / 16)) * h, rs * sin(i * 2 * pi / 16) * h, z * h))
            for i in range(16)
        ]

    hem = {"skirt": 0.402, "trench": 0.410, "pea-coat": 0.484, "jacket": 0.538, "slicker": 0.446}[
        P.coat
    ]
    skirt = 0.177 if P.coat in ("skirt", "trench", "slicker") else 0.137

    def arm(i):
        a, b, c = proj3(arms[i])
        v = [a, lerp(a, b, 0.42), b, lerp(b, c, 0.38), lerp(b, c, 0.83)]
        art = hand_luggage(P, C, arms[i][-1]) if detail and i == 1 else ""
        art += tube(v, [s * t for t in [0.056, 0.052, 0.044, 0.044, 0.035]], torso)
        hand = "g" if P.id in ("child", "courier", "merchant") else "p"
        art += tube(
            [lerp(b, c, 0.84), c, add(c, mul(norm(sub(c, b)), s * 0.029))],
            [s * 0.022, s * 0.025, s * 0.015],
            hand,
        )
        if detail:
            l, r = sides(v, [s * t for t in [0.056, 0.052, 0.044, 0.044, 0.035]])
            art += line(
                [lerp(l[4], l[3], 0.19), lerp(r[4], r[3], 0.19)], accent, max(1.2, 0.008 * s)
            )
        return art

    far, near = sorted(range(2), key=lambda i: C.depth(arms[i][0]))
    forward_grip = any(P.grip_reach)
    out += arm(far)
    shape = convex(
        garment(hem, -0.068, 0.125, skirt)
        + garment(0.67, 0.004, 0.086, 0.112)
        + garment(0.796, 0.038, 0.082, 0.142)
        + garment(0.843, 0.043, 0.071, 0.10)
    )
    out += path(smooth(shape, 0.11), torso, "n", 1.6)
    if detail:
        seam = [
            proj(P.loc(f * h, -q * h, z * h))
            for f, q, z in [
                (0.09, 0.060, 0.821),
                (0.07, 0.066, 0.739),
                (0.078, 0.074, 0.59),
                (0.049, 0.095, hem + 0.02),
            ]
        ]
        out += path(smooth(seam, 0.12, False), "none", accent, 1.7)
        for u in (0.30, 0.65):
            out += circle(lerp(seam[1], seam[-1], u), 1.7, accent)
        if P.coat == "trench":
            v = [
                proj(P.loc(f * h, -q * h, 0.66 * h))
                for f, q in [(-0.065, 0.104), (0.025, 0.124), (0.082, 0.080)]
            ]
            out += line(v, accent, 2.6)
        if P.id == "child":
            for z in (hem + 0.028, hem + 0.063):
                v = [
                    proj(P.loc(f * h, -q * h, z * h))
                    for f, q in [(-0.14, 0.093), (-0.075, 0.166), (0.00, 0.147), (0.055, 0.080)]
                ]
                out += line(v, "g", 2.3)
    out += arm(near)
    head = proj(P.loc(0.063 * h, 0, 0.923 * h))
    out += circle(head, 0.065 * s, "n")
    grip = proj(P.pole(0.74 * h))
    low = proj(P.pole(0.64 * h))
    upper = proj(P.pole(P.poleHeight + 0.01))
    out += line([low, upper], "n", max(2.2, s * 0.012))
    if detail:
        q1 = add(low, (-s * 0.005, s * 0.033))
        q2 = add(low, (-s * 0.042, s * 0.033))
        q3 = add(low, (-s * 0.040, -s * 0.003))
        out += path(
            "M" + pt(low) + " C" + pt(q1) + " " + pt(q2) + " " + pt(q3),
            "none",
            "n",
            max(2.7, s * 0.016),
        )
    if forward_grip:
        # Far upper arm disappears behind the body. Its bent forearm wraps
        # around the front. Print the curved sleeve and turned cuff over the coat.
        a, b, c = proj3(arms[0])
        start = lerp(a, b, 0.59)
        wrist = lerp(b, c, 0.83)
        widths = [s * 0.040, s * 0.045, s * 0.040, s * 0.030]
        seg = [start, b, lerp(b, c, 0.43), wrist]
        l, r = sides(seg, widths)
        out += path(smooth(l + r[::-1], 0.13), torso, "n" if torso == "t" else "t", 1.65)
        out += path(
            smooth(
                [lerp(r[1], l[1], 0.18), lerp(r[2], l[2], 0.23), lerp(r[3], l[3], 0.26)],
                0.15,
                False,
            ),
            "none",
            accent,
            1.17,
        )
        out += line([lerp(l[3], l[2], 0.12), lerp(r[3], r[2], 0.12)], accent, 2.4)
        direction = norm(sub(upper, low))
        # Highlight on the exposed metal stops where the fingers wrap it.
        out += line(
            [add(grip, mul(direction, -s * 0.075)), add(grip, mul(direction, s * 0.094))], "n", 3.8
        )
        out += line(
            [
                add(add(grip, mul(direction, -s * 0.070)), (0.85, 0)),
                add(add(grip, mul(direction, s * 0.092)), (0.85, 0)),
            ],
            "p" if torso == "t" else "t",
            1.52,
        )
    # Grip is an oval length of palm with a shorter finger crossing the shaft.
    wrist = proj(arms[0][-1])
    out += tube(
        [lerp(proj(arms[0][1]), wrist, 0.91), wrist, add(grip, (s * 0.012, -s * 0.014))],
        [0.021 * s, 0.025 * s, 0.012 * s],
        "g" if P.id == "child" else "p",
    )
    if forward_grip:
        # Thumbnail and short, curved fingers share the edge of the shaft.
        out += path(
            smooth(
                [
                    add(grip, (-0.024 * s, -0.006 * s)),
                    add(grip, (-0.014 * s, -0.021 * s)),
                    add(grip, (0.013 * s, -0.017 * s)),
                    add(grip, (0.018 * s, -0.007 * s)),
                    add(grip, (0.000 * s, -0.005 * s)),
                    add(grip, (-0.012 * s, 0.006 * s)),
                ],
                0.14,
            ),
            "p",
            "n",
            0.9,
        )
    return group("walker-" + P.id, out)
