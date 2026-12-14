"""The field is retained paper. Each piece of straw is rooted in a particular rank."""

import math, random
from geometry import outline, poly, strap, lens, joined, cut
from hares import animal
from geometry import FieldCamera

NEAR = """M-40 481 Q35 469 80 467 L111 467 Q157 462 211 464 L239 462
 Q303 464 362 449 L378 445 L386 446 Q415 435 451 429 L484 423
 Q522 418 549 417 L558 415 Q606 413 639 402 L663 399
 Q706 390 744 388 L784 383 L790 383 Q905 369 1040 318 L1040 391
 Q942 405 862 415 L839 417 Q754 422 684 437 Q642 446 596 444
 C488 441 439 455 370 476 Q284 500 204 490 Q89 477 -40 525Z"""
MID = """M-40 284 Q53 284 106 257 L128 249 Q193 220 265 194 L287 183
 Q391 149 466 121 Q524 102 596 100 L627 96 Q688 93 733 95
 Q847 100 930 77 L1040 47 L1040 67 Q905 110 806 111
 L757 111 Q678 109 629 119 Q537 127 437 160 L365 187 Q326 195 297 209
 Q218 238 155 271 L123 286 Q37 323 -40 332Z"""
TOP = """M-40 16H1040V18 Q952 24 894 34 Q809 51 743 48
 Q675 49 622 43 L578 37 Q500 31 434 39 Q378 45 326 57
 L279 67 Q168 89 94 97 Q15 108 -40 103Z"""
FORE = """M-40 550 Q61 517 153 513 L182 513 Q248 515 303 515
 Q414 518 505 491 L548 478 Q630 453 704 450 L742 447
 Q850 448 920 429 L950 423 L1040 390 V567H-40Z"""

# (root, bent joint, end, diameter, plant type); coordinates follow the shelter shown in the study.
SHELTER = [
    ((-12, 482), (25, 394), (42, 319), 5.5, 0),
    ((10, 482), (53, 375), (134, 337), 5, 1),
    ((18, 480), (88, 365), (198, 329), 6.4, 1),
    ((33, 485), (92, 397), (176, 359), 4.0, 2),
    ((46, 479), (81, 417), (144, 388), 5.4, 4),
    ((28, 480), (49, 391), (74, 371), 4, 3),
    ((59, 480), (111, 357), (205, 322), 6, 2),
    ((71, 480), (102, 408), (145, 375), 4, 0),
    ((-8, 476), (21, 360), (51, 334), 4.6, 4),
    ((71, 477), (107, 422), (147, 404), 4, 2),
    ((31, 495), (58, 453), (98, 427), 5.5, 4),
]
BACK_GROUPS = [
    (-5, 294, 1.25, 6, 3),
    (58, 285, 1, 4, 4),
    (165, 235, 0.72, 5, 55),
    (269, 199, 0.80, 4, 44),
    (319, 179, 0.63, 3, 9),
    (429, 138, 0.71, 3, 26),
    (805, 100, 0.78, 5, 18),
    (931, 79, 0.91, 4, 50),
]
FRONT_GROUPS = [
    (9, 480, 0.74, 4, 21),
    (82, 478, 0.69, 4, 31),
    (333, 457, 0.59, 3, 84),
    (485, 429, 0.52, 3, 316),
    (695, 402, 0.8, 3, 2),
    (796, 451, 0.81, 4, 98),
    (583, 478, 0.79, 4, 31),
    (210, 527, 0.65, 4, 84),
]


def along(p, x, y, dx, dy):
    return (p[0] + x * dx - y * dy, p[1] + x * dy + y * dx)


def dry_ear(a, k, w, seed, rich):
    """Grains attach along a tapering rachis, alternating sides with gaps from grain loss."""
    r = random.Random(seed)
    dx = a[0] - k[0]
    dy = a[1] - k[1]
    l = math.hypot(dx, dy) or 1
    dx /= l
    dy /= l
    length = w * (6.3 + r.random() * 1.8)

    def coord(x, y):
        return along(a, x, y, dx, dy)

    stalk = [
        strap(
            coord(-1, 0),
            coord(length * 0.55, 0.7),
            coord(length * 1.19, 1.1),
            w * 0.46,
            0.58,
        )
    ]
    holes = []
    for j in range(6):
        for side in [-1, 1]:
            if r.random() < 0.26:
                continue
            q = (j + 0.40 * (side + 1)) * 0.138 * length
            size = w * r.uniform(1.65, 2.28) * (1 - j * 0.054)
            v = w * r.uniform(0.70, 1.25) * (1 - j * 0.048)
            st = coord(q, 0.5)
            sp = coord(q + size * 0.70, v * side * 1.1)
            tip = coord(q + size * 1.07, v * side)
            stalk.append(lens(st, sp, tip, w * 0.97))
            awn = coord(
                q + size * (2.1 + r.random() * 0.8), v * side * (1.8 + r.random())
            )
            stalk.append(
                strap(
                    coord(q + size * 0.61, v * side * 0.89),
                    coord(q + size * 1.50, v * side * 1.4),
                    awn,
                    w * 0.24,
                    0.16,
                )
            )
            if rich and w > 2.8:
                holes.append(
                    lens(
                        coord(q + size * 0.20, 0.6 + v * side * 0.27),
                        coord(q + size * 0.63, 0.5 + v * side * 0.82),
                        coord(q + size * 0.85, 0.5 + v * side * 0.90),
                        w * 0.17,
                    )
                )
    return cut(joined(stalk), holes)


def straw(a, k, b, w, kind, seed, rich):
    ax, ay = a
    kx, ky = k
    bx, by = b
    dx, dy = kx - ax, ky - ay
    l = math.hypot(dx, dy) or 1
    u, v = dx / l, dy / l
    base = [
        strap(a, ((ax + kx) * 0.50, ay + 0.47 * dy), k, w, w * 0.71),
        strap(
            (kx - 0.6 * u, ky - 0.6 * v),
            ((2 * kx + bx) / 3, (ky * 2 + by) / 3 - 3),
            b,
            w * 0.87,
            w * 0.32,
        ),
    ]
    # Collar with a blunt oblique notch.
    base.append(
        poly(
            [
                along(k, -w * 0.64, -w * 0.49, u, v),
                along(k, w * 0.19, -w * 0.68, u, v),
                along(k, w * 0.39, w * 0.50, u, v),
                along(k, -w * 0.46, w * 0.62, u, v),
            ]
        )
    )
    if kind in (1, 2, 4):
        sg = 1 if kind in (1, 4) else -1
        t = 0.51 + 0.10 * math.sin(seed)
        root = (ax + dx * t, ay + dy * t)
        reach = (abs(dx) * 0.27 + 10) * (1 if dx >= 0 else -1)
        tip = (root[0] + reach * 1.43, root[1] + dy * 0.21 + sg * 5)
        base.append(
            lens(root, (root[0] + reach * 0.55, root[1] + dy * 0.39), tip, w * 1.60)
        )
        if rich and kind == 2:
            base.append(
                strap(
                    (root[0] + reach * 0.66, root[1] + dy * 0.23),
                    (tip[0] + 3, tip[1] - 3),
                    (tip[0] + reach * 0.50, tip[1] + 9),
                    w * 0.55,
                    0.2,
                )
            )
    if kind in (1, 4):
        base.append(dry_ear(b, k, w, seed, rich))
    if rich and kind == 3:
        # Jagged break left by a stripped hollow culm.
        dx, dy = bx - kx, by - ky
        le = math.hypot(dx, dy) or 1
        base.append(
            poly(
                [
                    along(b, -4, -w * 0.19, dx / le, dy / le),
                    along(b, 4.6, -w * 0.17, dx / le, dy / le),
                    along(b, 0, w * 0.17, dx / le, dy / le),
                ]
            )
        )
    stalk = joined(base)
    holes = []
    if rich and w >= 3.2 and l > 27:
        holes.append(
            lens(
                along(a, l * 0.12, -w * 0.14, u, v),
                along(a, l * 0.42, -w * 0.13, u, v),
                along(a, l * 0.76, -w * 0.09, u, v),
                w * 0.18,
            )
        )
        holes.append(
            lens(
                along(k, -w * 0.51, -w * 0.36, u, v),
                along(k, -w * 0.29, 0, u, v),
                along(k, -w * 0.20, w * 0.38, u, v),
                w * 0.12,
            )
        )
    return cut(stalk, holes)


def clump(x, y, scale, count, seed, rich, width, variation):
    rng = random.Random(seed + variation)
    objs = []
    for j in range(count):
        x0 = x + rng.uniform(-19, 17) * scale
        y0 = y + rng.uniform(-4, 4) * scale
        rise = rng.uniform(15, 61) * scale
        run = rng.uniform(9, 68) * scale
        a = (x0, y0)
        k = (x0 + run, y0 - rise)
        b = (k[0] + run * 0.51, k[1] + rise * rng.uniform(-0.25, 0.34))
        w = rng.uniform(2.9, 5.3) * scale * width
        kind = rng.choice([0, 0, 3, 3, 1, 2, 4])
        objs.append(straw(a, k, b, w, kind, seed + j, rich))
    return joined(objs)


def scene(params, rich=True):
    camera = FieldCamera()
    leap = camera.profile(124.87913647593501, -17.87151084749763, 122, 1.2)
    rest = camera.profile(-283.96737968463543, -145.65294242613604, 10, 1.13)
    w = params["stalk_width"]
    var = params["planting_seed"] - 73
    # The original closed stock shapes, their holes, and their contacts stay independently editable.
    ranks = [outline(d) for d in (TOP, MID, NEAR, FORE)]
    if rich:
        from marks_field import rank_cuts, rank_stubble

        ranks = [cut(rank, rank_cuts(i)) for i, rank in enumerate(ranks)]
        ranks += rank_stubble(w, var)
    # A single intact bowed ear can be read against the open ground. Its
    # neighbours are threshed or snapped lower, giving the ear a clear interval.
    for i, (a, k, b, th, kind) in enumerate(
        [
            ((982, 348), (948, 291), (907, 305), 5.6, 4),
            ((968, 350), (950, 319), (930, 325), 4.2, 3),
            ((967, 353), (983, 292), (1004, 264), 4.7, 0),
            ((862, 381), (877, 344), (894, 337), 4.7, 3),
            ((854, 382), (862, 359), (869, 349), 3.4, 0),
        ]
    ):
        ranks.append(straw(a, k, b, th * w, kind, 41 + i, rich))
    field = joined(
        ranks
        + [clump(*c, rich, w, var) for c in BACK_GROUPS + FRONT_GROUPS]
        + [
            straw(a, k, b, th * w, kind, 18 + i, rich)
            for i, (a, k, b, th, kind) in enumerate(SHELTER)
        ]
    )
    # Foot endpoint is calculated in the selected camera. The node lies below the paw.
    calf = straw(
        (364, 456),
        (385, 372),
        (leap[0] * -178 + leap[4], leap[1] * -178 + leap[3] * 55 + leap[5]),
        5.9 * w,
        2,
        28,
        rich,
    )
    field = joined([field, calf])
    crouch = animal(False, rich).transform(*rest)
    flight = animal(True, rich).transform(*leap)
    veil = straw((97, 477), (123, 443), (146, 434), 3.8 * w, 0, 91, rich)
    return joined([field, crouch, flight, veil])
