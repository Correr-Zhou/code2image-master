from pen import *
from landscape import l, fill
from random import Random


def pad(x, y, k, angle, phase=0):
    # A floating lamina is round in plan and deeply split at the petiole.
    v = fill(
        "M-1 4 L-35 19 C-60 13 -61 0 -49 -9 Q-39 -21 -21 -19 C-11 -27 6 -25 15 -20 Q37 -24 49 -12 Q68 -4 56 8 Q46 24 27 21 Q7 29 -17 22Z",
        url("leafcool"),
        "#3f6b63",
        1.3,
    )
    for xx, yy in [
        (-49, 3),
        (-44, -10),
        (-23, -15),
        (0, -18),
        (19, -16),
        (44, -12),
        (52, 1),
        (39, 15),
        (16, 20),
        (-6, 19),
    ]:
        v += l(f"M-1 4 Q{n(xx*.45)} {n(yy*.33+2)} {xx} {yy}", "#a2b39a", 0.8)
    v += l(
        "M-53 -3 Q-50 -11 -39 -15 M-18 -20 Q-3 -26 11 -20 M19 22 Q33 23 41 18",
        "#b3bc9c",
        1,
    )
    return at(v, x, y, k, k * 0.77, angle)


def leaf(x, y, sc, angle, flip=1):
    v = fill(
        "M0 0 C-14 -4 -21 -13 -25 -22 Q-34 -28 -31 -39 Q-26 -43 -30 -50 Q-33 -59 -21 -61 Q-15 -64 -16 -71 Q-12 -77 -5 -73 Q5 -84 14 -80 Q17 -67 29 -64 Q40 -61 34 -51 Q42 -39 33 -33 Q33 -20 19 -15 Q13 -6 0 0Z",
        url("leaf"),
        "#3f635a",
        1.3,
    )
    v += l("M0 1 Q-10 -25 -3 -45 T13 -77", "#b7b489", 1.8)
    for i in range(5):
        y1 = -7 - 10.7 * i
        left = -21 - i * 1.4 + max(0, i - 2) * 4
        v += l(
            f"M-3 {n(y1)} Q{n(left*.66)} {n(y1-1)} {n(left)} {n(y1-13)} M-4 {n(y1-2)} Q17 {n(y1-7)} {n(23+i*1.9)} {n(y1-20)}",
            "#a6ad83",
            0.95,
        )
    v += l(
        "M-24 -25 Q-32 -32 -29 -37 M-27 -52 Q-31 -57 -23 -59 M1 -73 Q7 -80 13 -79",
        "#c0bf91",
        1,
    )
    return at(v, x, y, sc * flip, sc, angle)


def petal(w, h, col="blush", ang=0, flare=0):
    d = f"M0 3 C{n(-w*.93)} {n(-h*.11)} {n(-w*.78)} {n(-h*.69)} {n(flare)} {n(-h)} C{n(w*.35+flare)} {n(-h*.73)} {n(w*.87)} {n(-h*.5)} {n(w*.64)} {n(-h*.24)} Q{n(w*.4)} 0 0 3Z"
    ink = "#735564" if col == "blush" else "#555c7a"
    v = fill(d, url(col), ink, 1.05)
    v += l(
        f"M0 0 Q{n(-w*.22)} {n(-h*.44)} {n(flare)} {n(-h*.92)}",
        ("#e6b6a0" if col == "blush" else "#e1d5c4"),
        1.1,
    )
    for sign in [-1, 1]:
        v += l(
            f"M{n(sign*w*.17)} {n(-h*.16)} Q{n(sign*w*.42)} {n(-h*.43)} {n(sign*w*.27+flare*.7)} {n(-h*.72)}",
            ink,
            0.53,
            0.70,
        )
    return group(v, f"rotate({ang})")


def blossom(x, y, sc, angle, blue=False, stage=1):
    col = "blueLotus" if blue else "blush"
    v = ""
    if stage == 0:
        for a, h in [(-20, 30), (18, 33), (0, 38)]:
            v += petal(15, h, col, a, 2)
    else:
        for a, h, w, fl in [
            (-58, 36, 16, -2),
            (53, 35, 17, 3),
            (-34, 40, 16, -3),
            (28, 43, 17, 3),
            (2, 44, 17, 1),
            (-77, 32, 15, -5),
            (70, 33, 16, 5),
            (-43, 33, 18, -3),
            (39, 32, 18, 3),
        ]:
            v += petal(w, h, col, a, fl)
        v += ellipse(0, -8, 12, 5, "#d7ac62", "#856447", 0.8)
        for i in range(11):
            dx = 10 * cos(i * 2.4)
            dy = -9 - 3 * sin(i * 2.4)
            v += l(f"M{n(dx*.6)} -4 L{n(dx)} {n(dy-3)}", "#b6894d", 0.8) + ellipse(
                dx, dy - 3, 1.3, 1.4, "#e6c98a"
            )
        for a, h in [(-77, 23), (74, 22), (-41, 22), (36, 21)]:
            v += petal(14, h, col, a)
        v += petal(15, 19, col, 1)
    v += fill(
        "M-15 -4 Q-9 5 -3 6 L0 10 Q4 6 7 5 Q12 3 15 -4 Q6 0 2 -3 L0 0 -3 -4 Q-6 -1 -15 -4Z",
        "#719274",
        "#476b60",
        0.8,
    )
    return at(v, x, y, sc, sc, angle)


def plant(x, y, k, mirror, variant):
    # Several generations share each root; stems terminate at the exact blossom or leaf base.
    rng = Random(variant)
    v = ""
    sgn = -1 if mirror else 1
    stems = [
        (-70, -42, 0.72, -38, "leaf"),
        (-29, -78, 0.87, -21, "flower"),
        (38, -43, 0.68, 30, "leaf"),
        (82, -26, 0.81, 43, "leaf"),
        (20, -71, 0.67, 13, "bud"),
    ]
    if variant % 2:
        stems = [
            (-56, -33, 0.77, -43, "leaf"),
            (-75, -72, 0.62, -20, "bud"),
            (19, -95, 0.97, 12, "flower"),
            (57, -27, 0.94, 42, "leaf"),
        ]
    for i, (dx, dy, sz, angle, t) in enumerate(stems):
        cx = dx * 0.22 + rng.uniform(-8, 7)
        cur = f"M0 0 Q{n(cx)} {n(dy*.1)} {n(dx*.58)} {n(dy*.46)} T{dx} {dy}"
        v += l(cur, "#3e6b5e", 3.4) + l(cur, "#a4a477", 1.25)
        if t == "leaf":
            v += leaf(dx, dy, sz, angle, 1 if i % 2 else -1)
        else:
            v += blossom(dx, dy, sz, angle, variant % 5 == 0, 0 if t == "bud" else 1)
    v += l("M-26 0 Q1 5 27 0 M-16 6 Q-2 8 13 5", "#b6bda0", 1.2)
    return at(v, x, y, sgn * k, k)


def reed(x, y, k, flip, seed):
    rng = Random(seed)
    v = ""
    for i in range(10):
        dx = rng.uniform(-28, 30)
        dy = rng.uniform(-69, -10)
        v += fill(
            f"M0 0 Q{n(dx*.65)} {n(dy*.6)} {n(dx)} {n(dy)} Q{n(dx*.65-6)} {n(dy*.64)} 0 0Z",
            rng.choice(["#648574", "#96a180", "#4c7568"]),
            "#587e70",
            0.5,
        )
    return at(v, x, y, -k if flip else k, k)


def waterbird(x, y, k, reverse):
    v = l("M-24 3 Q-16 7 0 7 Q13 7 23 4 M-18 10 Q-10 12 0 11", "#bbbf9d", 1)
    v += fill(
        "M-24 -8 Q-17 -8 -12 -7 Q-9 -12 1 -9 Q9 -8 10 -10 Q6 -18 12 -22 Q19 -24 21 -17 Q21 -12 17 -10 Q19 -4 14 0 Q5 8 -10 3 Q-17 2 -24 -8Z",
        "#cfbf98",
        "#616f66",
        1,
    )
    v += fill(
        "M-21 -6 Q-12 -9 0 -6 Q7 -4 10 -3 Q7 3 -2 3 Q-13 1 -21 -6Z",
        "#708b82",
        "#646f60",
        0.75,
    )
    v += fill("M20 -17 L28 -15 20 -13Z", "#ba8b5e", "#746951", 0.6) + ellipse(
        17, -17, 1, 1.1, "#3a4646"
    )
    for i in range(4):
        v += l(f"M{-17+i*4} {-5+i*.3} q4 4 9 4", "#b6ae8c", 0.65)
    return at(v, x, y, -k if reverse else k, k)


def garden():
    v = ""
    # Unequal banks step down to broad foreground leaves; the calf is silhouetted against open water.
    for x, y, k, fl, sd in [
        (16, 494, 0.67, False, 8),
        (100, 505, 0.65, False, 21),
        (190, 493, 0.43, True, 33),
        (282, 491, 0.33, True, 6),
        (1020, 491, 0.40, False, 10),
        (1120, 496, 0.63, True, 20),
        (1248, 496, 0.71, True, 26),
    ]:
        v += reed(x - 14, y, k * 1.4, fl, sd) + plant(x, y, k, fl, sd)
    for x, y, k, a in [
        (18, 620, 0.67, -11),
        (123, 589, 0.49, 7),
        (272, 627, 0.63, -8),
        (361, 645, 0.48, 6),
        (880, 622, 0.46, -4),
        (958, 652, 0.66, 6),
        (1218, 608, 0.62, 2),
        (1272, 628, 0.95, -12),
    ]:
        v += pad(x, y, k, a)
    v += waterbird(939, 550, 0.71, True) + waterbird(984, 558, 0.57, True)
    for x, y, k, flip, sd in [
        (34, 740, 1.42, False, 9),
        (147, 725, 1.17, True, 32),
        (273, 712, 0.75, False, 29),
        (375, 692, 0.55, True, 16),
        (1174, 738, 1.18, True, 20),
        (1264, 700, 0.99, False, 43),
        (1024, 704, 0.74, False, 31),
    ]:
        v += reed(x + 36, y, k, flip, sd) + plant(x, y, k, flip, sd)
    for x, y, k, a in [
        (60, 710, 1.08, -4),
        (236, 717, 1.18, 6),
        (336, 705, 0.92, -4),
        (1000, 713, 0.97, 2),
        (1134, 715, 1.28, 6),
        (1235, 707, 0.9, -3),
    ]:
        v += pad(x, y, k, a)
    return group(v, id="lotus-garden")
