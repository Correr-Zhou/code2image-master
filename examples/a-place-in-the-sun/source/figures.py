"""The two figures, drawn over the projected joint chains, in local ink shapes."""

import math
import drawing as g
from drawing import (
    C,
    path,
    ellipse,
    poly,
    line,
    group,
    end,
    fmt,
    pt,
    add,
    sub,
    mul,
    unit,
    mix,
    length,
    person_setup,
    rib,
    stroke3,
)


def origin(point, scale, mirror=1, angle=0):
    group(
        f'transform="translate({pt(point)}) rotate({fmt(angle)}) scale({fmt(scale*mirror)} {fmt(scale)})"'
    )


def contour(points, widths, fill):
    rib(points, [w * g.P.s for w in widths], fill)


def eyebrow(x, y, k, ink):
    path(f"M{x} {y} q8 -5 {k} -1 l-1.8 2 q-5.5 -1.5 -14 2Z", ink)


def portrait(worker, role, skin):
    """Small profile drawn as connected neck, brow, cheek, nose and mouth."""
    ink = "#34383c"
    shade = "#915b49" if worker else "#c7896c"
    lit = "#cf8963" if worker else ("#f5bf8b" if role == "sit" else "#e6b497")
    hair = "#283a3c" if worker else "#d8d4bb"
    # Behind-ear plane ends inside the collar.
    path(
        "M-25 -48 Q-14 -35 13 -36 L8 -13 L15 0 Q0 15 -25 8 L-33 -3 Q-21 -14 -25 -48Z",
        shade,
    )
    path("M-20 -27 Q-8 -17 9 -21 L9 -8 Q-8 -2 -21 -9Z", skin)
    path(
        "M-32 -32 C-41 -40 -42 -64 -34 -81 Q-24 -100 -3 -101 Q15 -102 25 -89 Q32 -80 31 -71 L34 -66 L31 -60 Q33 -54 45 -48 Q50 -44 43 -41 L36 -40 L36 -35 Q39 -31 33 -29 L34 -25 Q30 -17 19 -16 Q2 -16 -8 -28 L-16 -44Z",
        skin,
    )
    path("M20 -88 Q29 -84 29 -73 L30 -68 L20 -70 Q12 -78 12 -88Z", lit)
    path("M25 -57 Q29 -55 33 -53 L42 -46 L34 -45 L30 -47Z", lit)
    path("M12 -45 Q22 -50 31 -44 Q27 -37 11 -36 Q8 -39 12 -45Z", lit)
    if worker:
        path(
            "M-38 -33 Q-49 -38 -47 -52 Q-58 -65 -49 -78 Q-53 -94 -39 -98 Q-29 -111 -18 -106 Q-3 -118 8 -109 Q20 -115 30 -105 Q46 -104 42 -88 Q48 -76 31 -72 Q22 -70 18 -80 Q14 -70 3 -67 Q3 -56 -9 -51 L-15 -35 L-22 -39 L-25 -25 Q-33 -24 -38 -33Z",
            hair,
        )
        path(
            "M-42 -75 Q-64 -85 -69 -66 Q-78 -50 -66 -44 Q-60 -34 -45 -40 Q-32 -45 -36 -60Z",
            "#26383b",
        )
        path(
            "M-59 -72 Q-69 -65 -64 -57 M-42 -88 Q-45 -98 -34 -101 M-13 -104 Q-4 -110 2 -105 M17 -102 Q29 -107 32 -97 M-22 -93 Q-19 -102 -10 -100",
            "none",
            "#53615b",
            2.5,
        )
        path("M-46 -66 Q-48 -62 -46 -53", "none", "#d6a35c", 4)
        path("M-16 -57 Q-26 -65 -27 -54 Q-27 -41 -16 -41 L-12 -45Z", skin)
        path("M-22 -52 Q-18 -57 -16 -50", "none", shade, 2)
        ellipse(-22, -41, 3.4, 4.1, "#ebc47d")
        eyebrow(12, -69, 15, ink)
        path("M17 -60 Q23 -64 30 -61 Q23 -59 17 -60Z", ink)
        ellipse(25, -60.8, 2.6, 2.8, ink)
        path("M33 -33 Q37 -33 38 -35 M31 -29 L34 -29", "none", "#713f34", 1.8)
    else:
        # Stiff wool beret with a little stem; a longer sideburn below the binding.
        path(
            "M-35 -32 Q-48 -44 -44 -65 Q-47 -80 -34 -88 L3 -86 L4 -70 Q-2 -63 -8 -61 L-14 -45 L-18 -40 L-24 -41 L-27 -28Z",
            hair,
        )
        path(
            "M-41 -65 Q-34 -72 -27 -74 M-37 -56 Q-33 -60 -29 -63 M-29 -41 L-20 -56",
            "none",
            "#a8afa4",
            2.3,
        )
        path(
            "M-52 -76 Q-57 -80 -54 -91 Q-49 -104 -28 -109 Q-18 -116 5 -114 Q24 -113 34 -106 Q47 -102 52 -93 Q57 -88 48 -86 Q1 -87 -38 -73Z",
            C["beret"],
        )
        path("M-18 -111 Q-27 -125 -23 -126 Q-20 -128 -18 -124 L-13 -113Z", "#794736")
        path("M-51 -85 Q-28 -100 1 -106 Q20 -109 30 -104 Q-12 -101 -46 -79Z", "#bc6747")
        path("M-45 -78 Q-8 -91 48 -90 L40 -80 Q-1 -81 -35 -70Z", "#743e34")
        path("M-20 -59 Q-28 -62 -29 -52 Q-26 -40 -16 -42 L-13 -49Z", skin)
        path("M-23 -53 Q-17 -58 -17 -51", "none", shade, 2)
        eyebrow(13, -69, 15, "#8c8170")
        if role == "sit":
            path("M17 -59 Q24 -54 30 -60", "none", ink, 2.6)
        else:
            path("M17 -60 Q23 -62 29 -60", "none", ink, 2.4)
            ellipse(25, -59, 2.3, 2.8, ink)
        path("M-18 -59 L10 -61 M32 -61 Q35 -65 38 -61", "none", "#514c42", 2.4)
        path(
            "M10 -62 C12 -71 32 -71 33 -61 C34 -47 14 -47 11 -57Z",
            "none",
            "#514c42",
            2.6,
        )
        path("M38 -38 Q26 -41 16 -33 Q23 -31 27 -33 Q31 -29 38 -33Z", "#c7beaa")
        path("M25 -29 Q31 -26 36 -29", "none", "#915a43", 1.6)
        path("M6 -45 L12 -47 M6 -41 L11 -42 M24 -20 L29 -21", "none", "#b77d62", 1.3)


def scarf(role):
    path("M-41 -13 Q-18 -5 14 -14 Q21 -11 26 -3 L14 11 Q-11 18 -37 2Z", C["scarf"])
    path("M-33 -9 Q-16 0 13 -9 L16 -5 Q-15 6 -31 -4Z", "#efaa6a")
    path("M3 6 Q17 1 23 6 L36 39 L29 66 L8 60 L9 36 L-1 17Z", "#c35338")
    path("M11 30 L35 41 L33 47 L11 38Z M9 47 L31 56 L29 60 L8 54Z", "#f1bb83")
    path(
        "M12 60 L11 67 M18 62 L17 70 M24 63 L23 70 M29 64 L28 69",
        "none",
        "#a74c37",
        2.1,
    )
    path("M-3 9 Q8 -4 20 -2 L26 9 L13 21 L2 16Z", "#e77b49")


def shoe(ankle, face, worker, near):
    P = g.P
    origin(P(ankle), P.s * 0.0028, face)
    leather = (
        ("#2e454b" if near else "#273c43")
        if worker
        else ("#63483f" if near else "#503f3a")
    )
    path(
        "M-22 -10 Q-9 -16 9 -12 L17 -1 Q22 5 33 7 Q49 7 54 18 L53 23 Q43 28 15 25 L-7 23 L-9 26 L-24 23 Q-27 13 -22 -10Z",
        leather,
    )
    path(
        "M-24 18 Q-5 21 14 20 Q38 25 54 18 L53 23 Q43 28 15 25 L-7 23 L-9 26 L-24 23Z",
        "#2c363a",
    )
    path(
        "M-13 -5 Q-1 -6 9 -8 L18 3 M19 7 Q33 5 42 13",
        "none",
        "#758283" if worker else "#a27d60",
        1.8,
    )
    path("M7 -5 L15 -7 M11 -1 L19 -3", "none", "#92968d" if worker else "#c69b75", 1.9)
    end()


def trousers(limb, role, near):
    h, k, a = limb[:3]
    P = g.P
    s = P.s
    worker = role == "push"
    col = ("#344953" if worker else "#3e5358") if near else "#293e47"
    chain = [
        add(h, (0, 0, 0.035)),
        mix(h, k, 0.42),
        k,
        mix(k, a, 0.33),
        mix(k, a, 0.72),
        add(a, (0, 0, -0.008)),
    ]
    if role == "sit":
        chain[0] = add(h, (-0.07, 0, 0.014))
    pts = [P(p) for p in chain]
    contour(pts, [0.098, 0.108, 0.084, 0.069, 0.065, 0.061], col)
    # A long fold follows the pressed line of the trousers through the knee.
    K = P(k)
    A = P(a)
    mid = P(mix(h, k, 0.38))
    dx = -s * 0.028
    path(
        f"M{pt(mid)} Q{pt(add(K,(dx,-s*.029)))} {pt(add(K,(dx,s*.031)))} L{pt(add(A,(dx*.8,-s*.04)))} L{pt(add(K,(dx*.1,s*.027)))}Z",
        "#47595d" if near else "#334951",
    )
    line(
        [add(A, (-0.052 * s, -0.019 * s)), add(A, (0.043 * s, -0.011 * s))],
        "#657070",
        s * 0.007,
    )
    shoe(a, 1, worker, near)


def torso(role, hip, should):
    worker = role in ("watch", "push")
    P = g.P
    H = P(hip)
    S = P(should)
    ang = math.degrees(math.atan2(S[0] - H[0], H[1] - S[1]))
    group(
        f'transform="translate({pt(H)}) rotate({fmt(ang)}) scale({fmt(P.s*.004)} {fmt(length(sub(S,H))/100)})"'
    )
    if worker:
        path(
            "M-39 -93 Q-27 -104 -8 -104 Q13 -103 31 -94 Q48 -86 42 -68 Q33 -56 33 -36 L40 -13 L38 -7 L44 2 L43 16 Q24 22 2 16 Q-27 27 -50 16 L-44 -4 L-46 -14 L-42 -28 Q-49 -60 -45 -77Z",
            "#efe0bd",
        )
        path("M-42 -75 Q-37 -65 -36 -44 L-29 -22 L-43 -9 L-46 -14 L-41 -34Z", "#c4c0ab")
        path(
            "M-17 -102 L-10 -104 Q-2 -88 13 -77 L32 -80 L34 -55 L34 -37 L43 2 L51 33 Q35 44 17 43 L9 47 Q-14 47 -42 39 L-48 35 L-34 -36 L-20 -46 L0 -78Z",
            C["apron"],
        )
        path("M-34 -34 Q-17 -35 4 -40 L37 -43 L37 -37 L-35 -27Z", "#1b4c60")
        path(
            "M-32 -29 Q-48 -20 -59 -12 L-56 -22 L-40 -35 L-62 -29 L-61 -34 L-37 -39Z",
            C["apronD"],
        )
        path("M-31 -14 L11 -19 L15 1 Q-1 16 -25 11Z", "#39778a")
        path("M-26 -10 L7 -14 M-39 33 Q4 46 44 32", "none", "#69919a", 1.1)
        path("M17 -79 Q17 -66 24 -60 L26 -79Z", "#388097")
        ellipse(16, -76, 2.7, 2.2, "#dab46c")
        path("M-22 -103 L-3 -108 L17 -100 L8 -87 Q-9 -91 -22 -103Z", "#faf0d2")
    else:
        coat = C["coat"] if role == "wait" else "#577e6c"
        # The near thigh pushes up the hem of the seated jacket.
        hem = (
            "Q26 12 -2 12 Q-28 14 -46 8 L-42 -7"
            if role == "sit"
            else "Q33 25 19 24 L4 27 Q-26 28 -49 19 L-45 7"
        )
        path(
            "M-33 -93 Q-18 -103 3 -103 Q30 -104 41 -88 Q47 -76 40 -51 Q34 -28 45 -6 L48 8 "
            + hem
            + " Q-45 -21 -44 -48 Q-51 -74 -33 -93Z",
            coat,
        )
        path(
            "M-41 -72 Q-38 -65 -38 -49 L-35 -28 L-35 -2 L-42 14 L-44 0 L-44 -38Z",
            C["coatD"],
        )
        path(
            "M-27 -93 L-15 -107 L2 -104 L18 -94 L7 -81 L17 -76 L1 -58 L-11 -74Z",
            "#365850",
        )
        path("M32 -74 Q26 -49 32 -31 L43 9", "none", "#34554e", 1.8)
        path("M-32 -18 L-8 -26 L-6 -22 L-31 -13Z", "#2f4d4b")
        for j in [-43, -24, -4]:
            ellipse(29 if j < 0 else 34, j, 1.9, 2.1, "#aa9a70")
        path("M-36 6 Q-38 16 -36 19 M-30 -91 L-16 -79", "none", "#769182", 1.15)
        # Wool ribs follow the jacket front, leaving the back as an unbroken color.
        for u, v in [
            (-28, -49),
            (-30, -44),
            (-26, -44),
            (-29, -37),
            (19, -55),
            (21, -48),
            (-29, -2),
            (-25, -3),
            (-21, -5),
        ]:
            path(f"M{u} {v} l2 -2 l1 1", "none", "#698476", 0.85)
        if role == "sit":
            path("M29 -90 Q42 -85 40 -68 L36 -62 Q38 -79 29 -90Z", "#99a384")
    end()


def clothing_arm(role, limb, near):
    P = g.P
    s = P.s
    _, _, _, sh, e, w, h = limb
    worker = role in ("watch", "push")
    skin = (
        (C["skinW"] if near else "#905741")
        if worker
        else (C["skinR"] if near else "#c99372")
    )
    S, E, W, H = map(P, (sh, e, w, h))
    if worker:
        # Exposed forearm narrows to the wrist and enters the palm.
        pts = [
            P(mix(sh, e, 0.66)),
            E,
            P(mix(e, w, 0.31)),
            P(mix(e, w, 0.77)),
            W,
            P(mix(w, h, 0.8)),
        ]
        contour(pts, [0.055, 0.063, 0.056, 0.039, 0.03, 0.030], skin)
        contour(
            [P(mix(sh, e, 0.80)), add(E, (0, 0.025 * s)), P(mix(e, w, 0.56))],
            [0.025, 0.03, 0.008],
            "#9a5d4a" if near else "#844f43",
        )
        pts = [
            P(add(sh, (-0.028, 0, 0.037))),
            S,
            P(mix(sh, e, 0.30)),
            P(mix(sh, e, 0.62)),
            P(mix(sh, e, 0.79)),
        ]
        contour(
            pts, [0.055, 0.10, 0.105, 0.09, 0.076], "#f6e6c3" if near else "#c7bea6"
        )
        a = P(mix(sh, e, 0.65))
        b = P(mix(sh, e, 0.83))
        v = unit(sub(b, a))
        n = (-v[1], v[0])
        poly(
            [
                add(a, mul(n, s * 0.081)),
                add(a, mul(n, -s * 0.080)),
                add(b, mul(n, -s * 0.074)),
                add(b, mul(n, s * 0.073)),
            ],
            "#e6ceaa" if near else "#c4ad94",
        )
        line(
            [add(a, mul(n, s * 0.064)), add(a, mul(n, -s * 0.060))],
            "#fbedcf",
            s * 0.006,
        )
        line([P(mix(sh, e, 0.41)), add(a, mul(n, s * 0.038))], "#cfbfa4", s * 0.007)
    else:
        col = (C["coat"] if role == "wait" else "#577e6c") if near else "#395854"
        pts = [
            P(add(sh, (-0.029, 0, 0.021))),
            S,
            P(mix(sh, e, 0.45)),
            E,
            P(mix(e, w, 0.41)),
            P(mix(w, h, 0.40)),
        ]
        contour(pts, [0.058, 0.100, 0.096, 0.080, 0.072, 0.057], col)
        contour(
            [P(mix(sh, e, 0.34)), add(E, (-0.019 * s, 0.025 * s)), P(mix(e, w, 0.76))],
            [0.017, 0.031, 0.012],
            "#3b5e57" if near else "#304e4d",
        )
        if role == "sit" and near:
            a = P(mix(sh, e, 0.25))
            b = P(mix(sh, e, 0.60))
            c = P(mix(sh, e, 0.82))
            path(
                f"M{pt(add(a,(-.061*s,-.022*s)))} Q{pt(add(b,(-.049*s,-.006*s)))} {pt(add(c,(-.036*s,.008*s)))}",
                "none",
                "#86987e",
                s * 0.006,
            )
        Q = P(mix(w, h, 0.49))
        U = P(mix(e, w, 0.86))
        v = unit(sub(Q, U))
        n = (-v[1], v[0])
        corners = [
            add(U, mul(n, s * 0.053)),
            add(U, mul(n, -s * 0.053)),
            add(Q, mul(n, -s * 0.047)),
            add(Q, mul(n, s * 0.047)),
        ]
        poly(corners, "#385951")
        line(
            [mix(corners[0], corners[3], 0.68), mix(corners[1], corners[2], 0.68)],
            "#71877a",
            s * 0.007,
        )
        contour([P(mix(w, h, 0.2)), P(mix(w, h, 0.70)), H], [0.033, 0.030, 0.030], skin)
    if role == "push":
        origin(H, s * 0.0016, 1, 13)
        # Palm lies over the rear tangent of the rail; pads fold onto its near face.
        path(
            "M-24 -20 Q-13 -26 -3 -22 L13 -16 Q20 -12 18 -5 L23 2 Q26 9 19 12 L14 18 Q8 21 4 15 Q4 22 -3 19 L-11 12 Q-19 12 -22 6 L-28 -5Z",
            skin,
        )
        path(
            "M-9 -13 Q-1 -16 11 -7 L14 -2 M3 2 L13 10 M-4 8 L4 16",
            "none",
            "#794d3e",
            2.2,
        )
        path("M-21 -15 Q-11 -22 -4 -19", "none", "#d2936b", 2.7)
        end()
    elif role == "wait":
        origin(H, s * 0.0016)
        path(
            "M-16 -22 Q-2 -25 7 -14 L16 -10 Q25 -7 21 0 L13 1 Q23 5 18 11 Q17 16 10 14 L5 18 Q-1 21 -9 12 L-19 2Z",
            skin,
        )
        path("M4 -4 L15 0 M-1 3 L12 8 M-4 9 L7 13", "none", "#b57d5f", 2)
        end()
    elif role == "sit":
        origin(H, s * 0.0016)
        path(
            "M-25 -8 Q-12 -12 -4 -16 Q2 -22 10 -20 L15 -12 Q20 -6 16 0 L20 5 Q15 14 6 12 Q-9 21 -22 10Z",
            skin,
        )
        path("M-3 4 L8 -1 M-4 10 L7 6", "none", "#b98462", 2)
        end()
    else:
        origin(H, s * 0.0016)
        path(
            "M-20 -10 Q-3 -21 7 -11 L26 0 Q29 4 23 6 L7 4 L18 11 Q18 16 9 14 L-11 9 Q-21 7 -22 -1Z",
            skin,
        )
        end()


def mug(q, scale, filled=True, angle=0, body="#fff1cf"):
    origin(q, scale, 1, angle)
    path("M13 -12 C30 -17 30 6 14 5", "none", "#b2b5a2", 4.5)
    path("M13 -12 C29 -16 27 4 14 4", "none", body, 3.1)
    path("M-18 -14 Q-1 -12 17 -14 L15 -1 Q12 11 1 12 Q-12 13 -16 0Z", body)
    path("M-17 -12 Q-15 11 -5 11 L2 11 Q-11 5 -10 -12Z", "#c8cbbb")
    ellipse(0, -14, 17.6, 4, "#fff3d5")
    ellipse(0, -14, 14.6, 2.45, "#76513f" if filled else "#aab4a6")
    if filled:
        path("M-7 -14 Q-2 -16 4 -14 Q0 -13 -2 -13", "none", "#c49163", 1)
    end()


def cane(role, c, limbs):
    P = g.P
    if role == "wait":
        hx, yy, hz = limbs[1][-1]
        half = (hx + 0.02, yy - 0.006, hz - 0.021)
        tip = (hx + 0.104, yy - 0.012, 0)
    else:
        tip = (1.28, 0.37, 0)
        half = (1.19, 0.352, 0.733)
    a, b = P(tip), P(half)
    s = P.s
    line([a, b], "#785340", s * 0.02)
    line([mix(a, b, 0.08), mix(a, b, 0.93)], "#a57e58", s * 0.006)
    line([a, mix(a, b, 0.031)], "#445052", s * 0.024)
    origin(b, s * 0.0021)
    path("M1 5 Q4 -11 -4 -13 Q-10 -19 -18 -11 Q-22 -6 -19 -3", "none", "#76513e", 8)
    path("M-15 -12 Q-7 -16 -2 -12", "none", "#c29864", 2)
    end()


def figure(role, c):
    hip, sh, face = person_setup(role, c)
    P = g.P
    s = P.s
    limbs = g.pose(role, c)
    worker = role in ("watch", "push")
    group(f'id="figure-{role}"')
    if role == "wait":
        cane(role, c, limbs)
    if role != "watch":
        trousers(limbs[0], role, False)
        trousers(limbs[1], role, True)
    clothing_arm(role, limbs[0], False)
    torso(role, hip, sh)
    neck = P(add(sh, (0.047, 0, 0.017)))
    angles = {"wait": 30, "push": 11, "watch": 31, "sit": -10}
    group(
        f'transform="translate({pt(neck)}) scale({fmt(s*.00285)}) rotate({angles[role]})"'
    )
    portrait(worker, role, C["skinW"] if worker else C["skinR"])
    end()
    if not worker:
        origin(P(add(sh, (0.059, -0.057, 0.004))), s * 0.00265)
        scarf(role)
        end()
    if role == "sit":
        q = P(add(limbs[1][-1], (0.026, 0.021, 0.027)))
        mug(q, s * 0.00315)
        # The index finger interrupts the handle, with its white return arc visible below.
        origin(q, s * 0.00315)
        path(
            "M17 -10 Q16 -15 20 -16 Q25 -17 26 -13 L24 -8 Q22 -5 19 -7 L20 -12 Q17 -13 17 -10Z",
            "#d39a73",
        )
        path("M23 -14 Q25 -12 22 -9", "none", "#ae795b", 1)
        end()
    clothing_arm(role, limbs[1], True)
    end()
