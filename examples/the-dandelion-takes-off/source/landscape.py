"""The receding meadow, takeoff bank, and wind across the sky."""

from geometry import *


def sky():
    gradient = (
        '<defs><linearGradient id="evening-sky" x1="0" y1="0" x2="0.12" y2="1" gradientUnits="objectBoundingBox">'
        + "".join(
            f'<stop offset="{pos}" stop-color="{P[key]}"/>'
            for pos, key in [("0", "skyTop"), (".47", "skyMiddle"), ("1", "skyHorizon")]
        )
        + "</linearGradient></defs>"
    )
    shapes = [gradient, path("M0 0H1000V563H0Z", "url(#evening-sky)")]
    for d, color in [
        (
            "M-30 245 Q35 240 73 226 Q109 214 140 214 C100 217 86 237 32 242 Q68 240 80 237 Q38 252 -30 255Z",
            "#a19fcb",
        ),
        ("M-15 260 Q46 252 67 247 Q50 254 -15 265Z", "#b1abcF"),
        (
            "M242 139 C291 134 310 127 342 120 Q363 117 377 109 Q350 124 317 130 Q274 140 242 139Z",
            "#9390c4",
        ),
        (
            "M763 220 Q827 204 854 189 C869 180 888 178 903 171 Q884 184 866 188 Q889 185 900 182 Q849 207 802 213Z",
            "#a3a0cd",
        ),
        ("M820 207 Q881 191 907 178 Q883 193 854 202Z", "#b2abce"),
        (
            "M786 327 Q825 321 840 313 Q864 300 901 299 Q922 299 944 288 Q954 282 977 284 L1005 278 V295 Q966 303 913 305 Q897 310 878 311 Q852 315 835 321Z",
            "#b8adca",
        ),
        ("M-20 353 Q30 344 60 343 Q90 341 103 337 Q70 349 -20 359Z", "#c1b0c7"),
    ]:
        shapes.append(path(d, color))
    return group("evening-air", shapes)


def distance(c):
    l1 = [
        path(
            "M-350 430 Q-40 410 134 425 Q272 440 403 425 Q545 408 657 419 Q758 423 854 398 Q930 383 981 381 Q1103 362 1330 384V680H-350Z",
            P["far"],
        )
    ]
    l2 = [
        path(
            "M-350 466 Q-80 425 108 444 Q236 466 363 451 Q534 432 666 443 Q821 462 950 422 Q1088 382 1330 439V680H-350Z",
            P["middle"],
        )
    ]
    for d in [
        "M554 444 Q611 440 674 447 Q628 445 583 448Z",
        "M720 450 Q773 454 818 447 Q776 458 720 453Z",
        "M881 439 Q927 426 950 425 Q919 438 881 440Z",
    ]:
        l2.append(path(d, "#8f92a9"))
    return [
        group("distant-lowlands", l1, c.plane(-140)),
        group("next-pasture", l2, c.plane(-58)),
    ]


def oat(x, y, h, lean, color, lit):
    """A bowed grass rachis and its staggered bracts, in the bank plane."""
    pts = []
    for i in range(18):
        t = i / 17
        pts.append((x + lean * t * t, y - h * t))
    parts = [pline(pts, "none", color, max(0.95, h / 50))]
    for i in range(5, 12):
        t = 0.52 + (i - 5) * 0.064
        px = x + lean * t * t
        py = y - h * t
        for side in (-1, 1):
            size = (1.1 - abs(t - 0.65)) * 0.16 * h
            dx = size * (0.45 + side * 0.49)
            dy = -size * (0.48 if side == 1 else 0.85)
            parts.append(
                path(
                    f"M{N(px)} {N(py)} q{N(dx*.6-2)} {N(dy*.37)} {N(dx)} {N(dy)} q{N(1.4-dx*.18)} {N(-dy*.63)} {N(-dx)} {N(-dy)}Z",
                    lit if side == -1 and i % 2 == 0 else color,
                )
            )
    return "".join(parts)


def hillside(c, sun):
    bank = "M-350 382 C-181 348 -90 334 34 349 C137 361 197 399 271 422 C373 454 463 469 569 482 C794 507 949 489 1310 430 L1310 700H-350Z"
    turf = "M-350 389 C-103 349 58 346 156 398 C267 457 433 487 576 493 C742 500 906 474 1005 448 Q1150 418 1340 431 V680H-350Z"
    l = [path(bank, "#8288a4"), path(turf, P["field"])]
    for d, col in [
        (
            "M-40 398 Q42 384 130 411 Q206 432 260 451 Q165 431 93 419 Q47 408 -40 413Z",
            "#576483",
        ),
        (
            "M8 458 Q89 450 178 470 Q263 490 319 500 Q224 492 122 474 Q75 466 8 469Z",
            "#556381",
        ),
        ("M332 471 Q383 470 437 483 Q399 481 342 473Z", "#7e89a3"),
        ("M458 510 Q504 507 553 513 Q498 512 458 514Z", "#616f8c"),
        ("M771 518 Q848 498 917 493 Q857 504 789 519Z", "#66728d"),
    ]:
        l.append(path(d, col))
    # Deflected incoming light projected to the local ground plane under the ghost.
    height = 475 - 307
    sx = 392 + height * sun[0] / sun[1]
    sz = 38 + height * sun[2] / sun[1]
    ss = c.at(sx, 478, sz)
    minor = [ellipse(*ss, 39 * c.s, 3.0 * c.s, "#68738d", rot=5)]
    grass = [
        bank_tuft(x, y, s, (P["field"], "#a7a4b1"))
        for x, y, s in [
            (37, 355, 0.77),
            (87, 370, 0.86),
            (143, 391, 1.05),
            (166, 400, 0.54),
            (194, 410, 0.45),
            (278, 439, 0.34),
        ]
    ]
    grass += [
        oat(99, 374, 39, 22, "#566282", "#aaa9b9"),
        oat(141, 389, 41, 17, "#52617e", "#bdafb7"),
        oat(153, 397, 28, 16, "#6b7794", "#b8aab2"),
    ]
    rng = random.Random(118)
    for x, y, s in [
        (57, 391, 0.8),
        (117, 424, 0.8),
        (169, 441, 0.72),
        (251, 453, 0.45),
        (340, 482, 0.62),
        (508, 489, 0.42),
        (752, 510, 0.7),
        (886, 494, 0.56),
    ]:
        for j in range(rng.randrange(2, 5)):
            xx = x + rng.uniform(-13, 13) * s
            yy = y + rng.uniform(-3, 3)
            h = rng.uniform(6, 16) * s
            grass.append(
                path(
                    blade(xx, yy, h * rng.uniform(0.5, 1.5), h, 2.2 * s, 0.6), "#8390aa"
                )
            )
    return [
        group("takeoff-bank", l, c.plane(16)),
        *minor,
        group("bent-grass-on-crest", grass, c.plane(16)),
    ]


def close_grass(c):
    rng = random.Random(516)
    l = []
    for side, d, clusters in [
        (
            "left",
            "M-300 469 C-176 455 -30 469 43 494 Q146 527 328 591 L328 700H-300Z",
            [
                (-10, 489, 1.25),
                (42, 499, 1),
                (78, 512, 0.74),
                (119, 525, 0.63),
                (169, 543, 0.59),
                (211, 562, 0.48),
            ],
        ),
        (
            "right",
            "M661 611 Q734 566 823 549 Q912 532 964 494 Q1050 454 1260 467 V700H661Z",
            [
                (762, 571, 0.55),
                (842, 547, 0.76),
                (887, 532, 0.91),
                (931, 514, 1.15),
                (975, 501, 1.28),
            ],
        ),
    ]:
        a = [path(d, P["near"])]
        for x, y, s in clusters:
            for i in range(12):
                xx = x + rng.uniform(-16, 16) * s
                yy = y + rng.uniform(-3, 4) * s
                h = rng.uniform(13, 50) * s
                dx = h * rng.uniform(-0.25, 1.47)
                a.append(
                    path(
                        blade(xx, yy, dx, h, rng.uniform(4, 9) * s, 2.7 * s), P["near"]
                    )
                )
                if i % 4 == 1:
                    a.append(
                        path(
                            blade(xx, yy, dx * 0.78, h * 0.83, 1.3 * s, 0.42 * s),
                            "#546484",
                        )
                    )
        if side == "right":
            a.extend(
                [
                    oat(916, 520, 75, 22, P["near"], "#646f8a"),
                    oat(926, 516, 57, 37, P["near"], "#78839c"),
                ]
            )
        l.append(group(side + "-near-grass", a, c.plane(48)))
    return l
