from pen import *
from construction import pose, project, cams

cam = cams[3]
# Local skin contours are drawn around the selected projection. World contacts drive the local frame.
ax, ay = project((0, 0, 0), cam)
J = {
    k: [(p[0] - ax, p[1]) for p in [project(a, cam) for a in seq]]
    for k, seq in pose().items()
}


def local(p):
    x, y = project(p, cam)
    return x - ax, y


seat = local((0, 419, 43))
sole = local((-105, 540, 104))
ink = "#473a38"
edge = "#355448"
redink = "#6c3939"
gold = "#e6bf78"
darkgold = "#88643e"
jade = "#439b91"
lac = "#ae4742"


def shape(d, col, edge=ink, w=1.2):
    return path(d, col, edge, w)


def ii(d, c, w=1):
    return path(d, s=c, w=w)


def paintdefs(p):
    global gold
    gold = p["gold"]
    return "".join(
        [
            rad(
                "flesh",
                [("0", p["skinLight"]), (".62", p["skinMid"]), ("1", p["skinShade"])],
                ".42",
                ".43",
                ".8",
            ),
            grad(
                "shank",
                [
                    ("0", "#447c64"),
                    (".32", "#79b58c"),
                    (".6", "#69aa80"),
                    ("1", "#3f7e6c"),
                ],
                False,
            ),
            rad(
                "silk",
                [("0", "#dc7653"), (".44", p["vermilion"]), ("1", p["robeShade"])],
                ".32",
                ".14",
                ".9",
            ),
            grad("aureole", [("0", "#c69860"), (".42", "#efd29a"), ("1", "#d9af71")]),
            rad("aura", [("0", "#a65b45"), (".7", "#a05042"), ("1", "#793f40")]),
            grad(
                "petal",
                [
                    ("0", "#f0c8a2"),
                    (".26", "#e7a68e"),
                    (".72", "#cc7a75"),
                    ("1", "#a7545c"),
                ],
            ),
            grad("petal2", [("0", "#d7957f"), (".5", "#d58679"), ("1", "#a4555f")]),
            grad(
                "chestSash",
                [
                    ("0", "#eab771"),
                    (".38", "#ce9054"),
                    (".65", "#e9bb7b"),
                    ("1", "#ac663f"),
                ],
            ),
        ]
    )


def leg():
    a, b, c = J["pendant"]
    sx, sy = sole
    return shape(
        f"M{xy(a)} C-61 388 -115 395 -119 422 C-121 446 -111 468 -108 487 C-106 508 -94 536 -91 553 Q-88 563 -90 568 Q-95 573 -105 574 L-117 578 Q-123 583 -114 584 L-91 584 Q-74 586 -73 576 Q-73 572 -75 566 C-80 547 -74 521 -74 501 C-73 476 -79 452 -77 442 Q-67 423 -42 424Z",
        url("shank"),
        edge,
        1.4,
    )


def robes():
    v = shape(
        "M-38 357 Q-37 376 -73 386 Q-104 392 -109 413 Q-113 435 -105 464 Q-102 484 -94 495 Q-84 499 -76 489 Q-62 476 -54 468 Q-41 457 -20 458 Q35 465 83 449 Q124 447 125 428 Q124 404 91 391 Q59 376 36 354Z",
        url("silk"),
        redink,
        1.5,
    )
    v += shape(
        "M54 421 Q40 423 25 433 Q17 436 9 435 C-2 433 -13 431 -20 426 Q-24 422 -28 423 Q-31 425 -26 431 Q-40 423 -42 429 Q-41 436 -27 444 Q-20 450 -10 449 Q2 449 11 452 Q17 454 25 449 Q33 444 54 441Z",
        url("flesh"),
        edge,
        1.05,
    )
    v += shape(
        "M20 365 Q67 370 97 393 Q124 408 127 423 Q130 436 112 444 Q82 453 46 449 L35 432 Q66 423 72 414 Q58 402 27 397Z",
        url("silk"),
        redink,
        1.4,
    )
    return v


def body():
    # The giving shoulder and arm share an uninterrupted contour with the torso.
    d = "M-13 201 Q-12 215 -16 222 C-23 230 -44 225 -53 234 C-62 243 -59 256 -64 274 Q-72 296 -84 321 C-88 334 -91 354 -99 377 L-102 387 L-90 394 Q-76 358 -65 337 Q-61 331 -60 323 C-53 305 -41 283 -34 262 C-30 276 -19 295 -21 321 Q-23 341 -36 357 Q-19 373 5 371 Q26 369 40 357 Q30 335 32 316 Q35 291 52 270 Q65 293 76 309 Q85 322 95 315 Q100 310 95 302 C83 282 75 263 67 245 Q59 228 43 227 Q24 226 18 222 Q13 216 14 201Z"
    v = shape(d, url("flesh"), edge, 1.5)
    v += shape(
        "M-48 230 C-42 258 -13 280 38 292 Q37 302 32 318 Q-24 300 -55 256 Q-56 241 -48 230Z",
        url("chestSash"),
        darkgold,
        1.2,
    )
    # Near forearm crosses the upper arm and joins the raised hand at the heart.
    v += shape(
        "M95 304 Q98 308 97 312 Q94 318 87 317 Q72 313 60 305 Q50 300 38 297 L39 283 Q53 288 67 291 Q82 296 91 302Z",
        url("flesh"),
        edge,
        1.1,
    )
    return v


def hands():
    v = at(
        shape(
            "M-5 -7 Q-8 -1 -10 4 Q-14 9 -21 13 Q-24 16 -21 18 Q-18 20 -11 14 Q-15 25 -19 28 Q-22 32 -19 33 Q-16 35 -10 29 L-5 21 Q-10 31 -13 34 Q-15 38 -11 37 Q-4 33 1 21 Q-1 29 -5 33 Q-7 37 -3 36 Q2 34 6 25 Q5 29 4 31 Q3 34 6 32 Q12 25 13 15 Q15 7 10 0 L6 -5Z",
            url("flesh"),
            edge,
            1.05,
        ),
        *J["giving"][-1],
    )
    v += at(
        shape(
            "M-4 8 C-6 6 -10 2 -11 -5 Q-14 -12 -18 -19 Q-20 -23 -18 -24 Q-16 -25 -14 -22 L-7 -12 Q-9 -22 -12 -30 Q-14 -35 -11 -36 Q-8 -37 -6 -31 L0 -17 Q1 -19 -2 -33 Q-3 -40 0 -40 Q3 -40 4 -33 L7 -18 Q9 -23 13 -23 Q17 -23 16 -20 Q16 -17 13 -15 Q10 -11 10 -8 Q15 -10 18 -17 Q21 -23 23 -21 Q25 -19 21 -12 Q18 -4 12 1 L6 8Z",
            url("flesh"),
            edge,
            1.05,
        ),
        *J["holding"][-1],
    )
    return v
