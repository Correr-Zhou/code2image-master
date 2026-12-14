"""The four figures. All elbow and knee positions are solved from working contacts."""

from geometry import *


def gardener(m, x, y, z, turn, role, detail):
    m.part = "gardeners"
    f = V(cos(turn), sin(turn), 0)
    s = V(-sin(turn), cos(turn), 0)
    up = V(0, 0, 1)
    o = V(x, y, z)

    def at(a, b, h):
        return o + a * f + b * s + h * up

    clothes = {
        "pump": ("cc9345", "3f5f64", "b47b55", "3e3931"),
        "plant": ("ce6f4c", "415e56", "a76d48", "493c31"),
        "carry": ("789b97", "385465", "c08c65", "4f4137"),
        "pick": ("e0a353", "4d6862", "a86a49", "4c3c2f"),
    }
    shirt, pants, skin, hair = clothes[role]
    hip = 0.85 if role != "pick" else 0.69
    lean = {"pump": 0.10, "plant": 0.155, "carry": 0.03, "pick": 0.32}[role]
    shoulders = hip + (0.47 if role != "pick" else 0.38)

    def rings(rows, color, n=16):
        array = [
            [at(a + rx * cos(t), ry * sin(t), zz) for t in seq(n)]
            for a, zz, rx, ry in rows
        ]
        m.loft(array, color)
        m.face(array[-1], color)

    for side in [-1, 1]:
        leg = at(0, side * 0.10, hip)
        foot = at(side * 0.13 - 0.018, side * 0.108, 0.087)
        knee = ik(leg, foot, at(0.57, side * 0.12, 0.46), 0.423, 0.406)
        pipe(
            m,
            [foot, foot * 0.65 + knee * 0.35, knee, knee * 0.65 + leg * 0.35, leg],
            [0.068, 0.086, 0.092, 0.118, 0.111],
            pants,
            11,
        )
        boot = foot + 0.048 * f - up * 0.025
        rings2 = [
            [
                boot + f * (0.138 * cos(t)) + s * (0.071 * sin(t)) + up * h
                for t in seq(14)
            ]
            for h in [-0.051, -0.024, 0.037]
        ]
        m.loft(rings2, "76513d")
        m.face(rings2[-1], "896146")
        if detail:
            pipe(
                m,
                [foot + up * 0.012, foot + up * 0.069],
                [0.077, 0.073],
                mix(pants, "e2d2a9", 0.24),
                10,
            )
    rings(
        [
            (-0.015, hip - 0.10, 0.157, 0.197),
            (0.01, hip + 0.055, 0.148, 0.19),
            (lean * 0.65, hip + 0.25, 0.15, 0.193),
            (lean, shoulders - 0.025, 0.14, 0.224),
            (lean, shoulders + 0.045, 0.118, 0.185),
            (lean + 0.008, shoulders + 0.08, 0.08, 0.103),
        ],
        shirt,
    )
    # Side seam and apron surround the pelvis; the lower hem clears both knees.
    if detail and role in ("plant", "carry", "pick"):
        apron = {"plant": "477068", "carry": "525e73", "pick": "a27e4e"}[role]
        lower = hip - 0.185
        rr = []
        for a, h, rx, ry, ang in [
            (0.025, lower, 0.184, 0.220, 1.46),
            (0.025, hip + 0.07, 0.170, 0.2, 1.53),
            (lean * 0.67, hip + 0.26, 0.156, 0.154, 1.30),
            (lean, shoulders, 0.145, 0.109, 1.05),
        ]:
            rr.append(
                [
                    at(a + rx * cos(t), ry * sin(t), h)
                    for t in np.linspace(-ang, ang, 11)
                ]
            )
        for a, b in zip(rr, rr[1:]):
            for i in range(10):
                m.face([a[i], a[i + 1], b[i + 1], b[i]], apron)
        m.face(
            [
                at(0.187, -0.067, hip + 0.04),
                at(0.195, 0.073, hip + 0.04),
                at(0.19, 0.064, hip - 0.055),
                at(0.189, -0.065, hip - 0.055),
            ],
            mix(apron, "f0d4a6", 0.2),
        )
        rings(
            [(0.017, hip + 0.055, 0.157, 0.201), (0.024, hip + 0.078, 0.16, 0.201)],
            mix(apron, "7b6e55", 0.44),
        )
    neck = at(lean + 0.012, 0, shoulders + 0.103)
    m.ball(neck, (0.083, 0.079, 0.103), skin, 12, 7)
    head = at(lean + 0.048, 0, shoulders + 0.232)
    # Turn the face out from the hair: ears, nose, little fringe and neck carry its direction.
    m.ball(head, (0.136, 0.126, 0.175), skin, 16, 11)
    m.ball(head + 0.119 * f - 0.016 * up, (0.043, 0.04, 0.052), skin, 9, 6)
    for side in [-1, 1]:
        m.ball(head + side * 0.119 * s, (0.035, 0.026, 0.045), skin, 10, 6)
    m.ball(head - 0.029 * f + 0.07 * up, (0.135, 0.132, 0.115), hair, 16, 9)
    if detail and role in ("carry", "pick"):
        m.ball(head - 0.137 * f + 0.003 * up, (0.104, 0.093, 0.099), hair, 12, 8)
    if role in ("pump", "plant"):
        hx, hy, hz = head + up * 0.112 - 0.012 * f
        straw = "e4bd79" if role == "pump" else "d2a169"
        m.lathe(
            hx,
            hy,
            hz,
            [
                (-0.016, 0.263, 0.237),
                (0.011, 0.254, 0.231),
                (0.036, 0.139, 0.132),
                (0.097, 0.127, 0.12),
                (0.147, 0.099, 0.092),
            ],
            straw,
            30,
        )
        if detail:
            m.lathe(
                hx,
                hy,
                hz,
                [(0.04, 0.141, 0.136), (0.063, 0.137, 0.133)],
                "9c674b" if role == "plant" else "a5764e",
                30,
                False,
            )
            flat_arc(m, hx, hy, hz + 0.011, 0.22, 0.200, 0, 2 * pi, 0.009, "d9aa66")
    elif detail and role == "pick":
        m.lathe(
            *(head + up * 0.066),
            [(0, 0.137, 0.131), (0.045, 0.141, 0.137), (0.083, 0.12, 0.118)],
            "c87050",
            20
        )
    # Positions are shared with pump, near seedling, carried pot or shears.
    for side in [-1, 1]:
        sh = at(lean, side * 0.185, shoulders - 0.006)
        if role == "pump":
            hand = V(2.91, 3.52 + (side * 0.078), z + 1.06)
        elif role == "plant":
            hand = V(8.51 + side * 0.126, 1.833, z + (1.222 if side == 1 else 1.145))
        elif role == "carry":
            hand = at(
                0.414,
                side * (0.174 if side < 0 else 0.142),
                1.30 if side < 0 else 1.165,
            )
        else:
            hand = at(0.60, side * 0.125, 0.72 if side == 1 else 0.78)
        el = ik(sh, hand, at(lean - 0.112, side * 0.43, shoulders - 0.28), 0.29, 0.267)
        # Rolled sleeve envelopes the elbow-side join. Its arm continues into a tapered palm.
        sleeve_end = sh * 0.24 + el * 0.76
        pipe(
            m,
            [sh - 0.022 * side * s, sh * 0.65 + el * 0.35, sleeve_end],
            [0.103, 0.103, 0.083],
            shirt,
            11,
        )
        if detail:
            pipe(
                m,
                [sleeve_end * 0.15 + sh * 0.85, sleeve_end * 0.75 + sh * 0.25],
                [0.103, 0.089],
                mix(shirt, "e9c59b", 0.09),
                11,
            )
        pipe(
            m,
            [sleeve_end, el, el * 0.53 + hand * 0.47, hand],
            [0.072, 0.07, 0.06, 0.040],
            skin,
            10,
        )
        if detail:
            pipe(
                m,
                [
                    sleeve_end + 0.017 * unit(sh - el),
                    sleeve_end + 0.009 * unit(el - sh),
                ],
                [0.087, 0.085],
                mix(shirt, "f6dfba", 0.30),
                12,
            )
        m.ball(hand, (0.057, 0.051, 0.061), mix(skin, "e4b58c", 0.15), 12, 8)
        if detail and (
            (role == "carry" and side < 0) or (role == "plant" and side > 0)
        ):
            # The thumb and two curved fingers come over the near side of the lip.
            inward = -side * s
            top = hand + up * 0.039
            for j in [0, 1, 2]:
                q = top + (j - 1) * 0.026 * f
                pipe(
                    m,
                    [
                        q + side * s * 0.018,
                        q + up * 0.023 + inward * 0.026,
                        q + inward * 0.066,
                    ],
                    [0.019, 0.018, 0.012],
                    mix(skin, "f1c49b", 0.23),
                    8,
                )
        if detail and role == "pick" and side < 0:
            pipe(
                m,
                [
                    hand + s * 0.025,
                    hand + f * 0.043 + up * 0.021,
                    hand + f * 0.080 + up * 0.016,
                ],
                [0.029, 0.023, 0.016],
                mix(skin, "f1c49b", 0.19),
                8,
            )
    if role == "carry":
        root = at(0.414, 0, 1.064)
        pot(m, *root, 0.180, 0.267, "bb714c")
        if detail:
            m.lathe(
                root[0],
                root[1],
                root[2],
                [(0.221, 0.181, 0.181), (0.240, 0.181, 0.181)],
                "ead1a2",
                24,
                False,
            )
        for ang in seq(5):
            base = root + up * 0.25
            tip = base + V(0.118 * cos(ang), 0.118 * sin(ang), 0.143)
            m.face(
                [
                    base,
                    (base + tip) / 2 + 0.047 * V(-sin(ang), cos(ang), 0.5),
                    tip,
                    (base + tip) / 2 - 0.047 * V(-sin(ang), cos(ang), 0),
                ],
                "6c9a61",
            )
    if detail and role == "pick":
        a = at(0.60, 0.125, 0.72)
        b = a + f * 0.22 - up * 0.052
        pipe(m, [a - 0.05 * f, a + 0.08 * f], [0.026, 0.027], "975c43")
        pipe(m, [a + 0.08 * f, b], [0.024, 0.004], "8b9891")
