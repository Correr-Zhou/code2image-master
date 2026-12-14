from pen import *
from math import exp
from random import Random


def defs(p):
    return "".join(
        [
            grad(
                "pomegranatePetal",
                [("0", "#edd0a2"), (".38", "#e4ae86"), ("1", "#c67e73")],
            ),
            grad(
                "sky",
                [
                    ("0", p["night"]),
                    (".42", "#30536b"),
                    (".83", p["horizon"]),
                    ("1", "#a1b8a1"),
                ],
            ),
            grad(
                "lake", [("0", "#97b6a5"), (".26", p["water"]), ("1", p["waterDeep"])]
            ),
            grad(
                "cliff",
                [
                    ("0", "#89ada0"),
                    (".26", "#59968a"),
                    (".82", "#346b68"),
                    ("1", "#4c7467"),
                ],
            ),
            grad("rockface", [("0", "#759a95"), (".42", "#4e807d"), ("1", "#315967")]),
            grad("hill", [("0", "#73917c"), (".55", "#507b69"), ("1", "#325e57")]),
            grad("leaf", [("0", "#a4ae7b"), (".5", "#709176"), ("1", "#38685c")]),
            grad("leafcool", [("0", "#80a49a"), (".6", "#5b8a83"), ("1", "#325d61")]),
            grad("cloud", [("0", "#d2be97"), (".44", "#c6b399"), ("1", "#9c9e97")]),
            grad("mistcloud", [("0", "#a0aca6"), ("1", "#718f92")]),
            grad("blush", [("0", "#edc6a3"), (".42", "#de998b"), ("1", "#a55b66")]),
            grad("blueLotus", [("0", "#d7cfce"), (".4", "#b5b9d1"), ("1", "#767b9a")]),
        ]
    )


def l(d, c, w=1, opacity=1):
    return path(d, s=c, w=w, opacity=opacity)


def fill(d, c, s="none", w=1):
    return path(d, c, s, w)


# Cloud lobes are drawn as interpenetrating vapour, with tapered tails and self-returning scrolls.
def cloud(x, y, k, mirror=False, far=False, style=0):
    col = url("mistcloud" if far else "cloud")
    dark = "#72848a" if far else "#827e78"
    hi = "#afbab0" if far else "#e5cd9e"
    ext = "M-101 12 C-87 10 -83 7 -80 4 Q-75 -3 -66 -1 C-65 -9 -55 -12 -48 -9 C-43 -21 -30 -23 -19 -16 C-17 -37 1 -41 13 -31 Q23 -25 22 -15 C34 -26 51 -18 51 -8 Q63 -12 71 -6 C80 3 92 -5 104 -9 C95 5 84 11 67 11 Q53 12 46 18 Q34 26 18 19 Q9 30 -5 26 Q-17 22 -32 29 C-55 38 -79 36 -100 44 C-85 33 -65 28 -47 26 C-38 24 -37 19 -42 17 Q-48 13 -59 17 Q-76 23 -101 19 Q-113 17 -125 22 Q-114 13 -101 12Z"
    v = fill(ext, col, dark, 1.1)
    curves = [
        "M-98 16 Q-79 14 -74 7 Q-69 1 -61 4 Q-52 9 -50 2 Q-48 -4 -54 -5",
        "M-61 -1 Q-56 -8 -46 -6 Q-41 -13 -33 -14 Q-20 -15 -19 -6 C-18 3 -32 3 -29 -4 Q-26 -9 -22 -4",
        "M-16 -17 C-9 -30 8 -32 15 -22 C20 -13 12 -7 6 -10 Q0 -14 5 -17 Q9 -19 10 -15",
        "M-20 -1 Q-13 1 -9 7 Q-3 19 9 15 Q18 12 13 7 Q10 3 8 7",
        "M22 -12 Q33 -21 43 -12 Q51 -4 43 2 Q36 7 30 2 Q26 -3 32 -5 Q36 -6 37 -3",
        "M47 12 C55 3 63 4 69 6 Q78 9 91 2",
        "M-67 30 Q-50 24 -32 22 Q-18 22 -17 15 Q-16 9 -22 8",
    ]
    for d in curves:
        v += l(d, dark, 1)
    for d in [
        "M-47 -8 Q-41 -18 -32 -18",
        "M-14 -23 Q-4 -40 12 -28",
        "M25 -16 Q37 -23 48 -12",
        "M-82 8 Q-77 2 -69 2",
        "M-65 33 Q-49 28 -32 26",
    ]:
        v += l(d, hi, 1.05)
    v += l(
        "M-93 37 Q-117 46 -136 42 Q-150 38 -162 45 M-72 23 Q-86 28 -107 24 Q-122 21 -141 31",
        hi,
        0.8,
        0.8,
    )
    return at(
        v, x, y, -k if mirror else k, k * (0.75 if style else 0.93), -4 if mirror else 0
    )


def ridge(xs, base, color, stroke):
    return fill(
        "M"
        + " L".join(xy(p) for p in xs)
        + f" L{xs[-1][0]} {base} L{xs[0][0]} {base}Z",
        color,
        stroke,
        1,
    )


def distant():
    v = ""
    for off, scale in [(-102, 0.91), (273, 0.69), (590, 0.87), (946, 0.79)]:
        coords = [
            (-65, 339),
            (-20, 302),
            (11, 303),
            (45, 275),
            (62, 277),
            (95, 239),
            (108, 247),
            (125, 232),
            (164, 265),
            (178, 256),
            (215, 292),
            (233, 288),
            (268, 314),
            (309, 281),
            (347, 289),
            (410, 350),
        ]
        pts = [(off + x * scale, 350 + (y - 350) * scale) for x, y in coords]
        v += ridge(pts, 520, "#6d9394", "#829f99")
        for j in [3, 5, 7, 9, 13]:
            x, y = pts[j]
            v += fill(
                f"M{xy((x,y))} q-15 28 -28 39 l-9 20 33 -32 6 -6 12 7 11 2Z", "#8ba59c"
            )
    return v


def cliff(x, y, k, h, mirror, seed):
    # A group of folded blue-green spurs. Each has a cool flank, warm cap and carved gullies.
    rng = Random(seed)
    v = ""
    outline = "M-79 177 Q-73 143 -53 119 L-51 99 -39 78 -38 58 -28 42 -23 28 -14 27 -10 12 -2 0 7 4 12 18 24 22 30 38 29 51 39 59 44 79 56 84 61 108 75 118 Q80 140 99 165 L112 197 -92 199Z"
    v += fill(outline, url("cliff"), "#486f70", 1.35)
    v += fill(
        "M-2 0 Q5 24 -5 43 L-8 62 -16 73 -16 100 -31 133 -36 162 -55 187 53 180 70 153 39 122 31 95 13 78 15 57 11 40 16 31 12 18 7 4Z",
        url("rockface"),
    )
    v += fill(
        "M-39 78 L-37 59 -27 45 -22 29 -14 28 -10 12 -2 0 Q-2 19 -11 34 L-12 51 -25 72 -29 95 -40 109Z",
        "#92b5a1",
    )
    v += fill(
        "M29 50 L39 60 43 79 55 85 62 108 74 117 85 141 72 132 59 119 54 105 45 102 39 87 27 78Z",
        "#739e92",
    )
    for d in [
        "M-74 158 Q-65 136 -52 129 L-44 112 -39 111 -31 94 -27 72 -12 51 -10 32",
        "M-38 165 Q-29 129 -18 111 L-17 90 -9 72 -9 58 -2 50 3 29",
        "M-28 168 L-18 142 -11 134 0 108 -1 85 11 66 9 48",
        "M-9 152 Q1 130 1 111 L12 92 17 68 15 49",
        "M22 153 Q12 142 15 124 L24 109 21 92 29 78 28 64",
        "M76 152 L60 131 55 115 45 109 39 95",
        "M-67 136 L-58 115 -58 104 -46 89 -40 70",
    ]:
        v += l(d, "#446e70", 1)
    for i in range(45):
        t = rng.uniform(0, 1)
        cy = 30 + 145 * t
        cx = rng.uniform(-0.36, 0.39) * (cy + 12) - 5
        z = rng.uniform(5, 18)
        v += l(
            f"M{n(cx)} {n(cy)} q-1 {n(z*.4)} -4 {n(z*.7)} l-2 {n(z*.3)}",
            "#8eb0a0",
            0.65,
            0.7,
        )
    return at(v, x, y, -k if mirror else k, h)


def rockgroup(x, y, sc, side, seed):
    rng = Random(seed)
    v = ""
    for dx, dy, k, m in [
        (-4, -40, 1.05, 1.1),
        (103, 3, 0.72, 0.83),
        (-98, 10, 0.83, 0.8),
        (57, 42, 0.67, 0.69),
        (-56, 54, 0.52, 0.54),
    ]:
        v += cliff(
            x + side * dx * sc,
            y + dy * sc,
            k * sc * (1 + 0.07 * sin(dx)),
            m * sc * (1 + 0.08 * cos(seed + dy)),
            side < 0,
            rng.randrange(10000),
        )
    return v


def pine(x, y, k, flip, seed):
    rng = Random(seed)
    v = l("M0 2 C-2 -14 5 -20 3 -36 Q0 -48 4 -61", "#685849", 3.4)
    for j in range(7):
        t = j / 7
        by = -10 - 6.6 * j
        side = 1 if j % 2 else -1
        bx = (24 * (1 - t) + 4) * side
        v += l(f"M2 {n(by)} Q{n(.54*bx)} {n(by+2)} {n(bx)} {n(by-9)}", "#685849", 1.8)
        for it in range(3):
            q = bx + rng.uniform(-7, 6) * (1 - t * 0.6)
            b = by - 9 - rng.uniform(-1, 5)
            v += at(
                fill(
                    "M-12 2 Q-13 -1 -9 -3 L-10 -5 -7 -4 Q-6 -9 -3 -6 L0 -10 2 -6 5 -8 7 -5 Q13 -6 13 -2 L16 0 Q8 3 3 1 Q-4 4 -12 2Z",
                    "#416759",
                    "#48675a",
                    0.45,
                )
                + l(
                    "M-8 -2 Q-5 -6 -1 -5 M2 -5 L5 -6 M6 -3 Q10 -4 11 -3", "#8d9b73", 0.8
                ),
                q,
                b,
                1 - t * 0.53,
            )
    return at(v, x, y, -k if flip else k, k)


def watermarks():
    rng = Random(691)
    v = ""
    for j in range(510):
        y = rng.uniform(444, 721)
        x = rng.uniform(-14, 1280)
        w = rng.uniform(4, 41) * (0.41 + (y - 430) / 186)
        h = rng.uniform(0.3, 1.9)
        v += l(
            f"M{n(x)} {n(y)} q{n(w*.33)} {n(-h)} {n(w*.62)} {n(-h*.2)} t{n(w*.38)} {n(-h*.48)}",
            rng.choice(["#bad0b4", "#99b6a3", "#d0c19a", "#366971"]),
            rng.uniform(0.38, 1),
            rng.uniform(0.36, 0.73),
        )
    return v


def bank(x, y, sc, mirror, seed):
    v = fill(
        "M-35 -44 Q28 -65 112 -62 Q178 -57 222 -39 Q259 -19 339 -11 Q367 -8 346 1 Q314 12 283 16 Q258 22 269 29 Q280 41 232 45 Q158 53 119 65 Q65 86 -35 68Z",
        url("hill"),
        "#6c8d78",
        1.5,
    )
    for d in [
        "M-32 61 Q62 84 120 59 Q161 45 222 40 Q267 40 252 29 Q244 20 273 12 Q313 8 343 -2",
        "M-30 65 Q57 88 125 63 Q167 50 226 45",
        "M-22 -37 Q35 -54 87 -52 M132 -48 Q177 -48 214 -31",
        "M12 19 Q43 6 68 10 Q94 13 120 3 M122 33 Q163 17 190 21 Q217 24 243 14",
    ]:
        v += l(d, "#9da988", 1.1, 0.82)
    rng = Random(seed)
    for i in range(130):
        xx = rng.uniform(3, 248)
        yy = rng.uniform(-20, 30)
        v += l(f"M{n(xx)} {n(yy)} q2 -4 5 -4 m-2 4 q2 -2 5 -2", "#a8ac84", 0.7, 0.73)
    return at(v, x, y, -sc if mirror else sc, sc)


def poolstems():
    v = fill(
        "M647 498 C651 545 642 575 629 603 C616 629 610 646 604 656 Q597 657 595 652 C601 623 616 592 625 560 Q635 525 628 501Z",
        "#618774",
        "#486e64",
        1.4,
    )
    v += l("M639 519 C643 554 627 592 618 613 Q608 633 604 646", "#93ac87", 1.3)
    v += fill(
        "M547 599 C547 634 563 642 601 649 L599 656 C562 649 539 638 541 599Z",
        "#69886e",
        "#466c61",
        1,
    )
    for x, y in [(598, 656), (552, 598)]:
        v += l(
            f"M{x-48} {y} q13 4 38 3 t51 -3 M{x-23} {y+7} q24 3 43 -1", "#b9c4a5", 1.2
        )
    return v


def landscape(p):
    v = fill("M0 0H1280V720H0Z", url("sky"))
    v += distant()
    v += cloud(110, 232, 1.07, False, True) + cloud(1113, 242, 0.93, True, True, 1)
    v += rockgroup(164, 254, 1.07, 1, 22) + rockgroup(1111, 248, 1.01, -1, 93)
    v += fill(
        "M-20 419 Q111 389 208 415 Q308 441 382 413 Q443 394 514 422 Q595 444 671 427 Q776 382 852 405 Q967 438 1051 403 Q1161 375 1300 410 V591 H-20Z",
        url("hill"),
        "#6e9480",
        1.2,
    )
    for x, y, k, flip, s in [
        (85, 420, 0.88, False, 1),
        (113, 418, 0.6, True, 22),
        (254, 425, 0.52, False, 3),
        (314, 427, 0.46, True, 9),
        (385, 416, 0.36, True, 21),
        (1026, 423, 0.59, True, 7),
        (1143, 405, 0.73, True, 27),
        (1171, 405, 1.1, True, 8),
        (1202, 402, 0.56, False, 3),
    ]:
        v += pine(x, y, k, flip, s)
    v += fill(
        "M-10 481 Q142 451 229 468 Q334 491 443 468 Q551 446 657 454 Q757 438 859 454 Q979 476 1096 459 Q1209 440 1290 445V730H-10Z",
        url("lake"),
        "#819f91",
        1.2,
    )
    v += watermarks()
    v += bank(-25, 469, 1.16, False, 37) + bank(1300, 467, 1.02, True, 147)
    # Distant waterfalls fall through the ledges and widen on their landing.
    for x, y, k in [(244, 380, 0.73), (1051, 379, 0.58)]:
        v += at(
            l("M-20 -17 Q-14 -16 -12 -9 Q-10 -4 1 0", "#86aaa1", 3.5)
            + l("M-20 -17 Q-14 -16 -12 -9 Q-10 -4 1 0", "#bdc9b1", 0.85)
            + fill(
                "M-12 77 Q-9 87 6 86 Q18 90 5 94 Q-22 99 -6 105 Q23 109 9 118 Q-9 126 -8 131 Q1 125 16 121 Q33 113 13 106 Q-10 102 9 97 Q33 89 14 83 Q8 82 9 77Z",
                "#83a79b",
            )
            + l("M0 98 Q-15 103 1 106 Q30 110 16 119", "#b7c5ab", 1.05),
            x,
            y,
            k,
        )
        v += at(
            fill(
                "M-4 0 Q1 11 -2 23 Q-7 41 -5 54 C-6 67 -9 72 -13 77 Q-1 83 13 76 Q6 67 5 54 C1 37 9 19 5 0Z",
                "#a5c0b0",
                "#739e95",
                0.9,
            )
            + l("M0 1 Q4 11 1 26 C-6 49 1 59 -8 74 M4 20 Q1 43 2 60", "#d1d5b7", 1.1)
            + l(
                "M-21 77 Q-13 73 -6 76 Q-1 70 4 74 Q11 71 17 78 M-20 80 Q-5 83 19 80",
                "#c1ccae",
                1.4,
            ),
            x,
            y,
            k,
        )
    v += poolstems()
    # High, widely spaced cloud ribbons leave a breathing space over the crown.
    v += (
        cloud(54, 87, 1.2, False)
        + cloud(253, 109, 0.82, True, False, 1)
        + cloud(340, 174, 0.65, False, True)
    )
    v += (
        cloud(1236, 64, 1.33, True)
        + cloud(1027, 124, 0.94, True)
        + cloud(921, 182, 0.60, True, True)
    )
    return group(v, id="mountains-water-and-clouds")
