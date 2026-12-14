from pen import *
from figure import (
    J,
    local,
    sole,
    seat,
    ax,
    edge,
    ink,
    gold,
    darkgold,
    shape,
    ii,
    leg,
    robes,
    body,
    hands,
)
from garden import blossom


def bead(x, y, r, c, goldedge=True):
    return ellipse(
        x, y, r, r * 1.04, c, "#89683f" if goldedge else "none", max(0.34, r * 0.17)
    ) + ellipse(x - r * 0.25, y - r * 0.32, r * 0.31, r * 0.28, "#f6e0ac")


def jewel(x, y, rx, ry, c, kind="oval"):
    v = ellipse(0, 0, rx + 1.5, ry + 1.5, "#bb9151", "#785c3e", 0.8)
    v += ellipse(0, 0, rx + 0.45, ry + 0.45, "none", "#f4d79a", 0.8)
    v += ellipse(0, 0, rx, ry, c, "#735f48", 0.7)
    v += ii(
        f"M{n(-rx*.61)} {n(-ry*.08)} Q{n(-rx*.55)} {n(-ry*.61)} {n(-rx*.04)} {n(-ry*.75)}",
        "#cddbba",
        max(0.46, rx * 0.22),
    )
    return at(v, x, y)


def almond(w, h, f, s):
    return shape(
        f"M0 0 C{n(-w)} {n(-h*.2)} {n(-w)} {n(-h*.6)} 0 {n(-h)} C{n(w)} {n(-h*.58)} {n(w)} {n(-h*.24)} 0 0Z",
        f,
        s,
        0.9,
    )


def halo():
    a = local((0, 274, -32))
    h = local((0, 149, -21))
    v = ""
    for rx, ry, c, s, w in [
        (157, 212, "#314d4c", "#bb9e68", 1.4),
        (154, 209, "#ce995f", "#753f3f", 0.8),
        (150, 205, url("aura"), "#ebbd78", 1.1),
        (144.5, 199.4, "none", "#d99a64", 0.7),
    ]:
        v += ellipse(*a, rx, ry, c, s, w)
    for i in range(116):
        t = 2 * pi * i / 116
        x = a[0] + 152.6 * cos(t)
        y = a[1] + 207.7 * sin(t)
        v += ellipse(x, y, 1.22, 0.99, "#f5ce86")
    # The aureole's ornament follows the circumference. Its quiet middle is retained.
    for i in range(40):
        t = 2 * pi * i / 40
        x = a[0] + 138 * cos(t)
        y = a[1] + 189 * sin(t)
        v += at(
            ii("M-5 1 Q-2 -2 0 -8 Q3 -2 6 0 M-4 3 Q-1 0 0 -2 Q2 0 4 2", "#c28356", 0.8),
            x,
            y,
            0.94,
            0.95,
            t * 180 / pi + 90,
        )
    hx, hy = h
    for r, c, s, w in [
        (102, "#6c6152", "#b89155", 1.65),
        (99.2, "#b38752", "#edc785", 1.1),
        (96, url("aureole"), "#926741", 1.1),
        (91, "none", "#f4d89f", 1.35),
        (87, "none", "#c49c60", 0.7),
    ]:
        v += ellipse(hx, hy, r, r, c, s, w)
    for i in range(100):
        t = 2 * pi * i / 100
        v += line(
            [
                (hx + 96.7 * cos(t), hy + 96.7 * sin(t)),
                (hx + 98.25 * cos(t), hy + 98.25 * sin(t)),
            ],
            "#f2cf8e",
            0.85,
        )
    # Fine engraved rays stop well before the skin silhouette.
    for i in range(76):
        t = 2 * pi * i / 76
        r1 = 66 + 3.5 * sin(i * 2.58)
        v += line(
            [
                (hx + r1 * cos(t), hy + r1 * sin(t)),
                (hx + 84.5 * cos(t), hy + 84.5 * sin(t)),
            ],
            "#c7a46f",
            0.53,
        )
    return group(v, id="nimbus")


def crown_lobe(sc, center):
    v = shape(
        "M-11 3 C-15 -1 -17 -9 -13 -14 Q-12 -9 -8 -9 C-11 -16 -7 -23 -3 -25 Q-2 -31 0 -33 Q3 -26 7 -22 Q12 -16 8 -9 Q13 -9 13 -15 C17 -10 16 -1 10 3 Q5 1 0 6 Q-5 1 -11 3Z",
        "#ba8b48",
        "#765438",
        1.05,
    )
    v += ii(
        "M-10 0 Q-17 -5 -13 -11 Q-11 -5 -6 -6 Q-9 -15 -4 -21 Q-6 -13 -2 -12 M11 0 Q16 -6 13 -10 Q11 -6 6 -6 Q9 -15 4 -21",
        "#f1d093",
        1.25,
    )
    v += shape("M0 1 Q-12 -9 0 -23 Q12 -10 0 1Z", gold, "#936f43", 1)
    v += shape(
        "M0 -2 Q-8 -10 0 -19 Q8 -11 0 -2Z",
        "#4c9694" if center else "#a64d49",
        "#7b664b",
        0.75,
    )
    v += ii("M-3 -7 Q-5 -12 -1 -16", "#bad1b3", 0.8)
    return group(v, f"scale({sc})")


def hairback():
    v = ""
    for sign in [-1, 1]:
        q = shape(
            "M16 154 Q31 152 33 169 C36 187 26 197 31 207 Q35 218 30 227 Q27 237 38 241 Q28 245 22 235 Q17 227 22 218 Q26 210 19 201 Q11 187 16 154Z",
            "#23373c",
            "#4b4940",
            1.15,
        )
        for i in range(4):
            q += ii(
                f"M{22+i*1.6} 162 Q36 179 {25+i} 200 Q{22+i} 209 {27+i} 217 Q{30+i*.35} 222 {25+i} 228 Q23 235 32 239",
                "#52605a",
                0.65,
            )
        v += group(q, f"scale({sign} 1)")
    return v


def head():
    v = shape(
        "M-25 -13 C-28 -32 -12 -43 3 -42 Q32 -41 31 -12 Q29 3 22 15 Q10 30 1 34 Q-13 32 -23 12Z",
        "#25353b",
        "#514a3d",
        1,
    )
    v += shape(
        "M-23 -14 Q-21 -24 -9 -25 Q-4 -24 0 -27 Q5 -22 10 -24 Q22 -23 25 -12 Q27 -2 24 10 C22 21 12 27 4 32 Q1 34 -4 32 C-17 26 -23 16 -24 7 Q-26 -4 -23 -14Z",
        url("flesh"),
        "#34584a",
        1.13,
    )
    # Opaque half-tones under the jaw, cheek and long nose. The lids carry the dark accents.
    v += path(
        "M-24 -7 Q-23 14 -13 22 Q-7 27 0 29 Q6 30 14 25 Q3 38 -5 31 Q-23 23 -25 5Z",
        "#4f916f",
    )
    v += path("M1 -11 Q-2 1 -2 8 Q-4 12 -7 12 Q-5 7 -4 0 Q-4 -8 -7 -10Z", "#589977")
    v += path("M1 -8 Q2 -1 1 8 Q2 10 5 10 Q2 12 -1 12 Q-2 7 0 -2Z", "#91c293")
    for sign in [-1, 1]:
        e = shape(
            "M3 -7 Q8 -12 15 -12.4 Q20 -12.9 23 -11 Q17 -12.2 12 -10.4 Q7 -7.5 3 -7Z",
            "#354f46",
            "none",
        )
        e += shape(
            "M4 1 Q10 -.5 17 -2 Q20 -3 22 -5 Q20 -1 17 1 Q11 4 4 1Z",
            "#d7ca9d",
            "#47634f",
            0.55,
        )
        e += path("M9 .2 Q12 -.1 14 -1 Q15 1 12 2 Q10 2 9 .2Z", "#344c44")
        e += ii("M4 1 Q10 .8 17 -2 Q20 -3 22 -5", "#33483e", 1.45)
        e += ii("M6 3 Q13 6 18 2", "#70a27a", 0.8)
        e += ii("M7 -.8 Q13 -6 18 -5", "#719f78", 0.75)
        e += ii("M14 9 Q19 6 21 4", "#91bb8a", 0.7)
        v += group(e, f"scale({sign} 1)")
    v += ii("M-6 11 Q-5 8 -3 10 M-3 12 Q0 13 2 12 M3 10 Q5 8 6 11", "#426d54", 0.92)
    v += shape(
        "M-8 18.2 Q-5 17 -2 16.4 Q-.7 16.1 .5 17.4 Q2 15.8 4.5 16.5 Q6 17.2 8 17.4 Q3 20 0 20 Q-4 20.7 -8 18.2Z",
        "#984f44",
        "#7c4e40",
        0.58,
    )
    v += shape(
        "M-7.5 18.4 Q-1 21 7.4 17.9 Q4 23 -1 22.7 Q-4 22.6 -7.5 18.4Z",
        "#bd7460",
        "#865849",
        0.45,
    ) + ii("M-2.6 21.7 Q0 22.1 2 21.2", "#dab18a", 0.76)
    v += ii("M-4 26 Q.5 27.5 5 24.9", "#78a67b", 0.75)
    v += ii("M-21 7 Q-19 13 -13 15 M13 15 Q20 11 22 6", "#92b78b", 0.78)
    v += bead(0, -12, 1.53, "#e2b96c") + ellipse(-0.3, -12.4, 0.43, 0.43, "#fff1c1")
    return at(v, 2, 183)


def hair_crown():
    v = shape(
        "M-15 146 Q-19 127 -16 116 Q-8 100 3 98 Q19 104 20 119 Q20 137 13 146Z",
        "#24333e",
        "#4c4b42",
        1.25,
    )
    for j in range(7):
        y = 109 + j * 4
        v += ii(
            f"M{n(-9-min(j,4)*1.22)} {y+8} Q-5 {y-5} {n(11+min(j,4)*1.54)} {y+1}",
            "#67726a",
            0.92,
        )
    v += shape(
        "M-13 127 Q3 132 20 123 L19 127 Q5 135 -14 130Z", "#b49458", "#7f6947", 0.7
    )
    v += at(crown_lobe(0.52, True), 3, 107)
    for i in [-2, 2, -1, 1, 0]:
        sc = 1 - abs(i) * 0.16
        v += at(crown_lobe(sc, i == 0), 2 + i * 11.5, 156 + abs(i) * 3.3, 1, 1, 15 * i)
    v += ii("M-27 164 Q-2 147 31 162", "#735b3d", 5) + ii(
        "M-27 164 Q-2 147 31 162", "#e1b36b", 3
    )
    for i in range(15):
        t = i / 14
        v += bead(-27 + 58 * t, 163 - 8.3 * sin(t * pi) - t, 1.28, "#dfb86d")
    for s in [-1, 1]:
        q = shape(
            "M26 164 Q35 154 39 148 Q42 157 37 165 Q44 165 47 161 Q44 173 30 178Z",
            "#b86150",
            "#7b4944",
            1,
        ) + ii("M27 172 Q33 166 37 157 M31 174 Q39 170 42 167", "#e4ad78", 0.85)
        v += group(q, f"translate(2 0) scale({s} 1)")
    return v


def earrings():
    v = ""
    for sign in [-1, 1]:
        x = 2 + sign * 29
        q = shape("M-4 -1 Q-6 -12 0 -14 Q8 -14 5 -3 Q4 5 0 6Z", url("flesh"), edge, 0.9)
        q += (
            ellipse(1, 13, 8.3, 11, "none", "#775c40", 4.5)
            + ellipse(1, 13, 8.3, 11, "none", "#dbb16a", 3.1)
            + ii("M-6 11 Q-8 18 -2 22", "#f3d496", 0.85)
        )
        q += (
            jewel(0, 1, 3.9, 4.6, "#41928a")
            + bead(0, 25, 2.8, "#d5a85e")
            + jewel(0, 31, 2.5, 4, "#ab5149")
        )
        v += at(q, x, 193, sign, 1)
    return v


def pendant(x, y, k, c):
    v = (
        almond(10, 18, "#ba9253", "#83603c")
        + at(almond(7.2, 13.5, c, "#eac68b"), 0, -2)
        + ii("M-2 -5 Q-5 -9 -1 -13", "#b9ceb3", 1)
        + bead(0, 1, 2, "#d3ad64")
    )
    return at(v, x, y, k, k, 180)


def garland():
    v = ""
    for height, width, yy in [(15, 22, 220), (31, 35, 224), (48, 43, 230)]:
        samples = []
        for i in range(65):
            t = i / 64
            x = -width + 2 * width * t
            y = yy + height * (1 - (2 * t - 1) ** 2)
            samples.append((x, y))
        v += line(samples, "#8a703f", 2.6) + line(samples, "#e7c583", 1.28)
        for i in range(1, 16):
            x, y = samples[i * 4]
            v += bead(
                x, y, 1.25 if height < 40 else 1.56, "#cfbc8a" if i % 3 else "#528a80"
            )
    v += (
        jewel(2, 238, 4.9, 6.8, "#b25b4e")
        + pendant(2, 241, 0.58, "#47958a")
        + jewel(3, 277, 5.2, 7.6, "#48948b")
        + pendant(3, 283, 0.62, "#af5948")
    )
    return v


def cuff(x, y, ang, w, kind=0):
    v = shape(
        f"M{n(-w)} -3.5 Q0 -1 {n(w)} -3 L{n(w-.4)} 3.5 Q0 6 {n(-w-.4)} 3Z",
        "#b88e4e",
        "#795f3e",
        1,
    )
    v += ii(
        f"M{n(-w)} -2 Q0 .3 {n(w)} -1.8 M{n(-w)} 2 Q0 4.4 {n(w)} 2", "#f0d491", 0.83
    )
    if kind:
        v += jewel(0, 0, 2.3, 2.7, "#b85a47")
    return at(v, x, y, 1, 1, ang)


def limb_details():
    v = ""
    # Layered gold bands cross the local axes rather than cutting arms square.
    v += cuff(-62, 271, 21, 10.9, 1) + cuff(-63, 276, 21, 10.4)
    v += at(almond(6, 12, gold, darkgold), -64, 270, 1, 1, 19) + jewel(
        -63, 265, 2, 3.6, "#42948d"
    )
    v += cuff(74.7, 278, -28, 9.2, 1) + cuff(77, 282.6, -28, 9.0)
    for x, y, a, w in [
        (-94, 376, 18, 6.6),
        (-96, 381, 18, 6.5),
        (49, 289, -70, 7.3),
        (53, 291, -70, 7),
    ]:
        v += cuff(x, y, a, w)
    v += cuff(-82, 553, -4, 8.1, 1) + cuff(-82, 560, -4, 7.9)
    v += cuff(31, 439, 68, 6.6, 1)
    v += ii(
        "M-56 246 Q-61 257 -62 267 M-78 328 Q-83 343 -85 356 M-72 330 Q-71 325 -71 321 M76 281 Q79 289 84 295 M52 294 Q67 299 77 305",
        "#8bb890",
        1.22,
    )
    v += ii("M-100 499 Q-97 520 -89 540 M-75 505 Q-77 529 -77 538", "#83b18a", 1.1)
    v += ii(
        "M-94 570 Q-99 576 -112 577 M-113 579 Q-115 581 -114 583 M-109 580 L-110 583 M-105 580 L-106 583 M-101 580 L-102 583 M-80 573 Q-78 576 -81 579",
        "#437d65",
        0.8,
    )
    v += ii(
        "M-38 429 Q-34 428 -29 435 M-34 432 Q-29 431 -25 437 M-28 434 Q-24 433 -20 439 M-22 427 Q-21 431 -18 431 M-10 444 Q1 447 8 445",
        "#487e63",
        0.88,
    )
    return v


def scarf():
    v = ""
    for sign in [-1, 1]:
        d = "M45 229 Q61 220 73 234 C95 258 85 300 113 336 C129 357 154 353 157 335 C160 326 153 319 147 325 Q151 309 164 315 C182 324 166 354 148 360 Q130 369 112 355 C93 343 88 328 81 306 Q90 335 104 363 C124 400 155 400 165 383 Q169 407 142 413 C105 415 85 370 74 343 Q60 308 64 274 Q67 245 50 239Z"
        q = shape(d, "#416d79", "#3d575a", 1.15)
        q += ii(
            "M49 230 C75 219 78 253 83 280 Q92 337 117 353 Q146 375 163 344 M88 333 Q112 409 156 400",
            "#d4ae6f",
            1.4,
        )
        q += ii(
            "M52 235 Q73 232 74 264 C77 311 94 365 117 389 Q134 408 151 405",
            "#82a39e",
            1.7,
        )
        v += group(q, f"scale({sign} 1)")
    return v


def cup(x, y, rx, ry):
    # Cup coordinates use a normalized 160 × 67 section. The same forms tighten around the foot.
    v = shape(
        "M-155 0 Q-151 37 -116 49 Q-75 67 0 69 Q77 66 118 48 Q149 35 156 0Z",
        "#a15a62",
        "#77494e",
        1.4,
    )
    for i in range(16):
        t = (i + 0.5) / 16
        u = (2 * t - 1) * 149
        hh = 33 + 24 * sin(pi * t)
        q = shape(
            f"M-16 -2 C-27 11 -22 23 -5 {n(hh-5)} Q0 {n(hh)} 3 {n(hh+4)} Q4 {n(hh-3)} 12 {n(hh-13)} Q28 15 16 -3Z",
            url("petal2"),
            "#89545a",
            1.2,
        )
        q += ii(f"M1 {n(hh-2)} Q-9 {n(hh*.49)} -2 2", "#e2a48c", 1.2)
        v += at(q, u, 10 + 7 * sin(pi * t), 1, 1, 24 * (2 * t - 1))
    for i in range(15):
        t = i / 14
        u = (2 * t - 1) * 146
        w = 9 + 12 * sin(pi * t)
        hh = 21 + 31 * sin(pi * t)
        cc = 5 * sin(i * 1.9)
        p = f"M{n(-w)} -2 Q{n(-w*1.19)} {n(hh*.25)} {n(-w*.70)} {n(hh*.61)} Q{n(-w*.2)} {n(hh*.89)} {n(cc)} {n(hh)} Q{n(cc+1)} {n(hh*.84)} {n(w*.6)} {n(hh*.61)} Q{n(w*1.16)} {n(hh*.27)} {n(w)} -2Z"
        q = shape(p, url("petal" if i % 4 else "pomegranatePetal"), "#92565a", 1.12)
        q += path(
            f"M{n(-w)} -1 Q{n(-w*.70)} {n(hh*.55)} {n(cc)} {n(hh)} Q{n(-w*.77)} {n(hh*.65)} {n(-w*.98)} {n(hh*.32)}Z",
            "#ba7275",
            opacity=".65",
        )
        q += ii(f"M{n(cc)} {n(hh-3)} Q{n(-w*.16)} {n(hh*.58)} 1 0", "#f4c7a1", 1.9)
        for si in [-1, 1]:
            q += ii(
                f"M{n(cc)} {n(hh-4)} Q{n(si*w*.68)} {n(hh*.53)} {n(si*w*.6)} 3",
                "#b76d71",
                0.8,
            )
        v += at(q, u, 6 + 4 * sin(pi * t), 1, 1, 28 * (2 * t - 1))
    v += (
        ellipse(0, -1, 163, 16, "#bd9865", "#896249", 1.35)
        + ellipse(0, -3, 160, 14.3, "#f1d9aa", "#f2cf92", 1.2)
        + ellipse(0, -4, 153, 11.3, "#e9cfa0", "#c2a276", 0.8)
    )
    for i in range(69):
        t = pi * (i + 0.3) / 69
        v += bead(160 * cos(t), -1.5 + 15.2 * sin(t), 1.74, "#d6aa69")
    return at(v, x, y, rx / 163, ry / 69)


def brocade():
    from figure import robes

    skirt = "M-38 357 Q-37 376 -73 386 Q-104 392 -109 413 Q-113 435 -105 464 Q-102 484 -94 495 Q-84 499 -76 489 Q-62 476 -54 468 Q-41 457 -20 458 Q35 465 83 449 Q124 447 125 428 Q124 404 91 391 Q59 376 36 354Z"
    cuffpiece = "M20 365 Q67 370 97 393 Q124 408 127 423 Q130 436 112 444 Q82 453 46 449 L35 432 Q66 423 72 414 Q58 402 27 397Z"
    folds = ""
    for d in [
        "M-43 377 C-68 386 -81 397 -80 423 Q-79 441 -87 463 Q-92 480 -90 490 Q-78 477 -72 457 C-58 430 -65 411 -58 397Z",
        "M-42 385 Q-61 410 -58 428 Q-54 438 -58 456 Q-44 438 -46 422 Q-50 407 -34 393Z",
        "M-18 377 Q-11 394 13 402 Q45 411 60 423 Q51 408 28 397 Q-1 383 -6 371Z",
        "M33 367 Q92 386 108 414 Q115 431 101 441 Q121 434 119 423 Q118 402 91 390Z",
        "M-52 455 Q-22 439 8 440 Q30 440 43 434 Q26 447 3 451Z",
    ]:
        folds += path(d, "#923c40", opacity=".78")
    for d in [
        "M-96 408 Q-86 387 -59 384",
        "M-96 427 Q-95 450 -100 466",
        "M-67 409 Q-72 420 -71 435 Q-71 445 -77 461",
        "M-41 391 Q-54 410 -52 424",
        "M-23 379 Q-14 391 3 399",
        "M13 376 Q51 388 64 400",
        "M73 391 Q104 409 107 422",
        "M-43 448 Q-27 437 -13 437",
    ]:
        folds += ii(d, "#db8969", 1.8)
    # Repeating woven sprays bend and compress with each side of the drape.
    spray = ii(
        "M-6 7 Q-4 1 1 -1 Q6 -4 4 -9 M-3 3 Q-8 3 -8 -2 Q-5 -3 -2 1 M.5 -1 Q.5 -6 -3 -7 Q-5 -4 -1 -1 M2 -2 Q5 -1 9 -6 Q6 -8 3 -4",
        "#e1ab71",
        0.94,
    ) + at(almond(2.3, 4.7, "#dfac72", "none"), 4, -7)
    motifs = ""
    for row in range(8):
        for col in range(15):
            x = -120 + col * 18 + (row % 2) * 8
            y = 363 + row * 18 + 4 * sin(col * 0.61)
            motifs += at(
                spray,
                x,
                y,
                0.53 + 0.15 * (0.5 + 0.5 * sin(col * 1.3)),
                0.68,
                -23 + 27 * sin(col * 0.7),
            )
    v = (
        '<defs><clipPath id="robeContour"><path d="'
        + skirt
        + '"/></clipPath><clipPath id="silkCuff"><path d="'
        + cuffpiece
        + '"/></clipPath></defs>'
    )
    v += shape(skirt, url("silk"), "#753b3c", 1.5) + group(
        folds + motifs, clip_path="url(#robeContour)"
    )
    v += ii(
        "M-107 451 Q-106 476 -95 492 Q-90 497 -78 486 L-58 464 Q-41 449 -20 453 Q12 458 37 451",
        "#7b5147",
        5.7,
    )
    v += ii(
        "M-107 450 Q-106 474 -94 490 Q-89 493 -78 483 L-59 462 Q-41 448 -19 451 Q10 456 36 448",
        "#e5bc80",
        2.2,
    )
    v += ii(
        "M-104 447 Q-103 474 -92 486 Q-88 487 -79 478 Q-53 445 -29 447", "#d09965", 1.15
    )
    # Keep original skin and cuff over the brocade in their local order.
    bodyparts = robes().split("/>")
    v += bodyparts[1] + "/>" + bodyparts[2] + "/>"
    v += group(folds + motifs, clip_path="url(#silkCuff)")
    v += shape(
        "M37 430 Q58 423 68 414 L75 418 Q67 430 42 439Z", "#d09a65", "#a06851", 0.9
    )
    v += ii(
        "M44 444 Q78 449 104 439 Q132 428 111 408 M34 369 Q71 380 92 395",
        "#e2ab76",
        1.7,
    )
    v += ii("M47 447 Q88 451 114 438 M39 432 L48 448", "#e7ba7c", 1.5)
    v += shape(
        "M-35 355 Q1 367 38 351 L43 360 Q2 378 -39 365Z", "#b69254", "#855b3d", 1.1
    )
    v += ii("M-36 357 Q1 370 39 354 M-37 363 Q1 376 42 358", "#eec785", 1.25)
    for j in range(17):
        t = j / 16
        v += bead(
            -35 + 73 * t,
            361 + 6 * sin(pi * t) - 3 * t,
            1.7,
            "#40867c" if j % 2 else "#deaf72",
        )
    v += jewel(2, 367, 5.9, 5.5, "#4e958b") + pendant(2, 371, 0.55, "#b5604d")
    return v


def sashwork():
    s = ""
    # Surface color follows the crossing sash and the exposed belly.
    s += ii("M-17 215 Q-3 223 13 216 M-11 221 Q1 226 11 221", "#40775f", 0.85)
    s += ii("M-25 278 Q-14 288 -3 284 M13 285 Q23 288 34 283", "#447e65", 1.03)
    s += ii(
        "M-17 304 Q-12 313 -17 330 M29 307 Q21 319 25 331 M-4 337 Q1 340 5 336",
        "#5a9975",
        1.15,
    )
    s += ii("M-3 338 Q0 334 2 337", "#3b785e", 1.38)
    s += ii("M-48 232 C-41 260 -7 282 36 294 M-53 252 Q-25 290 31 314", "#eac184", 1.7)
    for i in range(21):
        t = (i + 0.5) / 21
        x = -48 + 79 * t
        y = 247 + 58 * t + 4 * sin(pi * t)
        s += at(
            almond(2.2, 5.3, "#bc7950", "none")
            + ii("M-2.3 1 Q.7 -.2 2 -4", "#f3cd91", 0.65),
            x,
            y,
            0.79,
            0.95,
            42 - 27 * t,
        )
    return s


def heldflowers():
    v = ""
    for d in [
        "M-110 408 C-154 370 -148 330 -138 297 C-128 268 -122 251 -133 224",
        "M52 278 C56 267 52 260 57 251 C64 239 85 245 99 235 Q115 227 119 208",
    ]:
        v += ii(d, "#3a6452", 4) + ii(d, "#a0ac78", 1.8)
    for x, y, ang, k in [
        (-141, 310, -49, 0.74),
        (-134, 288, 39, 0.57),
        (-146, 347, -64, 0.59),
        (92, 239, 58, 0.59),
        (111, 227, -30, 0.40),
    ]:
        q = shape(
            "M0 0 Q-14 -3 -9 -17 Q-6 -24 0 -36 Q2 -28 7 -24 Q18 -9 0 0Z",
            "#5e8e71",
            "#3f695a",
            1.2,
        ) + ii("M0 0 Q-3 -16 0 -31 M-1 -10 L-7 -17 M-1 -15 L6 -22", "#a5b085", 0.9)
        v += at(q, x, y, k, k, ang)
    v += ii("M-132 280 Q-111 267 -111 250 M108 231 Q132 228 139 216", "#5d8164", 2)
    v += blossom(-112, 246, 0.48, 22, True, 0) + blossom(140, 214, 0.38, 35, True, 0)
    v += blossom(-133, 225, 1.04, -7, True) + blossom(119, 211, 1.06, 12, True)
    return v


def palms():
    v = hands()
    g = J["giving"][-1]
    h = J["holding"][-1]
    v += at(
        ii(
            "M-9 10 Q-5 7 -2 8 Q3 10 5 8 M-6 18 Q-3 14 2 13 M-6 10 Q-8 7 -7 4 M2 20 Q5 17 6 14",
            "#4c7c61",
            0.86,
        )
        + ii(
            "M-19 15 Q-17 16 -15 14 M-16 28 L-18.5 31 M-11 32 L-12 34.5 M-3 31 L-4.5 33.5",
            "#b4c69b",
            0.8,
        ),
        *g,
    )
    v += at(
        ii(
            "M-6 -10 Q-.5 -5 5 -7 M-3 1 Q2 -4 7 -4 M4 -15 Q6 -12 8 -12 M-10 -28 L-9 -25 M0 -34 L1 -31",
            "#518464",
            0.84,
        ),
        *h,
    )
    # Only the short segment between the index and opposed thumb is visible over the palm.
    v += at(
        ii("M6 -8 Q11 -13 12 -17", "#537756", 2.1)
        + ii("M6 -8 Q10 -13 11.6 -16.4", "#c3b27c", 0.75),
        *h,
    )
    return v


def figure():
    v = halo()
    v += group(scarf(), id="blue-silk-scarves")
    v += group(cup(*seat, 163, 70) + cup(*sole, 47, 24), id="two-lotus-seats")
    v += group(hairback() + leg(), id="pendant-leg-and-back-hair")
    v += group(brocade(), id="folded-leg-and-brocade")
    v += group(body() + sashwork(), id="torso-and-saffron-sash")
    v += group(heldflowers(), id="held-lotuses")
    v += group(palms() + limb_details() + garland(), id="mudras-and-ornaments")
    v += group(head() + hair_crown() + earrings(), id="face-crown-and-earrings")
    return group(v, f"translate({n(ax)} 0)", id="green-tara")
