"""Generate the original vector master from the selected orthographic study."""

import math, random, sys
from pathlib import Path
from contour import (
    HIND_FAR,
    FORE_FAR,
    HIND,
    LIFT,
    TORSO,
    TAIL,
    EAR,
    HEAD,
    ANT,
    ANT2,
    path,
)
from geometry import Camera, SELECTED_CAMERA, band, poly, stream, resting_ledge

INK = "#4f3330"
BONE = "#e0c7a7"
FAR = "#c1a78e"
cam = Camera(SELECTED_CAMERA)


def part(d, fill):
    return path(d, fill)


def stroke(d, col, width=1):
    return path(d, "none", col, width)


def group(name, content):
    return '<g id="' + name + '">' + content + "</g>"


def as_ellipse(x, y, rx, ry, color, rotate=0):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" transform="rotate({rotate:.1f} {x:.2f} {y:.2f})" fill="{color}"/>'


def profile(detail):
    far = "".join(path(d, FAR, INK, 1.05) for d in (HIND_FAR, FORE_FAR))
    far += path(ANT2, "#ae876c", INK, 1)
    far += part(
        "M110 302 Q114 302 117 304 L123 309 L116 310 L111 308Z", "#694f46"
    ) + part("M214 300 Q218 301 223 304 L227 309 L220 310 L216 307Z", "#6a5147")
    far += part("M106 230 Q112 219 113 216 Q117 220 113 230 L102 246Z", "#ae8b71")
    far += stroke("M195 13 Q220 19 232 38", "#d5b198", 1) if detail else ""
    nearshapes = [TAIL, HIND, LIFT, TORSO, ANT, EAR, HEAD]
    near = "".join(path(d, BONE, INK, 1.38) for d in nearshapes) + "".join(
        path(d, BONE) for d in nearshapes
    )
    # The dark outline is continuous around the complete silhouette. Internal brush lines taper independently.
    inner = [
        (
            "M180 42 Q195 44 213 58 Q197 52 192 50 Q201 57 214 59 Q196 60 180 42Z",
            "#a57968",
        ),
        ("M211 75 Q208 68 217 60 Q213 67 215 73Z", "#b4947e"),
        ("M245 69 Q251 65 257 69 Q255 74 252 75 Q248 74 245 69Z", "#51332f"),
        ("M243 67 Q249 62 255 66 Q249 65 245 68Z", "#9a715b"),
        ("M280 101 Q286 99 291 103 Q294 107 290 112 Q285 111 284 107Z", "#62463b"),
        (
            "M257 102 Q269 108 280 110 Q283 111 287 110 Q285 114 280 113 L268 109Z",
            "#9d735f",
        ),
        (
            "M241 94 Q235 91 229 95 Q220 101 216 99 Q222 98 226 93 Q230 88 236 89Z",
            "#b5987a",
        ),
        (
            "M216 104 Q212 120 210 140 Q207 158 198 167 Q205 156 205 140 Q206 122 216 104Z",
            "#bd9d80",
        ),
        (
            "M64 172 Q72 165 84 164 Q76 165 69 173 Q63 181 64 187 Q61 183 64 172Z",
            "#f0d8b6",
        ),
        (
            "M66 201 Q68 211 78 216 Q86 219 94 217 Q87 222 79 220 Q70 218 66 211Z",
            "#bb9a7e",
        ),
        (
            "M109 204 Q127 206 142 202 Q126 212 110 213Q103 214 95 216 Q103 210 109 204Z",
            "#d2ae8c",
        ),
        (
            "M205 178 Q218 186 216 205 Q211 216 221 222 Q214 221 210 217 Q207 214 210 205 Q212 189 205 178Z",
            "#c2a080",
        ),
        (
            "M260 231 Q266 232 267 237 Q264 244 255 249 Q260 244 263 238 Q264 235 260 231Z",
            "#b69a7f",
        ),
        (
            "M69 235 Q66 242 57 249 Q69 244 80 234 Q72 246 62 250 L53 258 Q52 255 57 250Z",
            "#c5a485",
        ),
        ("M48 302 Q51 305 56 305 L60 310 L49 310 L47 307Z", "#745246"),
        (
            "M236 267 Q238 271 243 269 Q244 273 242 276 L237 275 Q235 271 236 267Z",
            "#725143",
        ),
        ("M93 12 Q125 12 145 16 L155 18 Q129 15 113 12Z", "#b89877"),
    ]
    near += "".join(part(d, f) for d, f in inner[:-1])
    near += part("M249 69 Q253 68 254 69 Q254 71 251 72Z", "#e7caa2")
    if detail:
        near += flank()
        lines = [
            ("M80 161 Q107 157 122 164", "#e9d1ab", 1.8),
            ("M193 169 Q206 157 209 143", "#a88d79", 0.7),
            ("M233 53 Q222 33 206 28", "#a1846e", 0.82),
            ("M153 15 Q165 15 177 18", "#a58564", 0.67),
            ("M241 77 Q245 79 251 76", "#ac8370", 0.8),
            ("M271 97 Q277 101 280 104", "#c1a387", 0.8),
            ("M55 299 L53 306", "#b39777", 0.77),
            ("M239 263 L239 271", "#ae9176", 0.7),
            ("M199 160 Q195 165 193 165", "#ae8d76", 0.8),
        ]
        near += "".join(stroke(d, c, w) for d, c, w in lines)
    return group(
        "far-limbs", '<g transform="' + cam.matrix(9) + '">' + far + "</g>"
    ) + group("animal", '<g transform="' + cam.matrix(-3) + '">' + near + "</g>")


def flank():
    r = random.Random(2357)
    d = ""
    # Broken necklaces of mineral dapples, bending up the withers from the hindquarter.
    bands = [
        [(70, 176), (77, 169), (89, 166), (102, 165), (111, 168)],
        [
            (68, 189),
            (79, 186),
            (86, 181),
            (95, 177),
            (104, 177),
            (116, 176),
            (128, 177),
        ],
        [
            (77, 201),
            (90, 197),
            (98, 189),
            (108, 185),
            (119, 188),
            (131, 185),
            (142, 179),
        ],
        [
            (94, 207),
            (106, 203),
            (120, 198),
            (138, 193),
            (152, 186),
            (164, 181),
            (177, 170),
        ],
        [(149, 198), (164, 192), (177, 185), (186, 174), (192, 163), (201, 151)],
        [(179, 195), (193, 185), (200, 172), (208, 153), (214, 129)],
        [(213, 113), (221, 102), (222, 119), (215, 141)],
    ]
    cols = [
        "#997253",
        "#6d8075",
        "#a57860",
        "#998c73",
        "#b39573",
        "#8c715d",
        "#b58360",
        "#9da18b",
        "#6c6a64",
    ]
    for j, b in enumerate(bands):
        for i, (x, y) in enumerate(b):
            x += r.uniform(-1, 1)
            y += r.uniform(-1.6, 1.6)
            a = r.uniform(1.6, 3.8) * (1.0 if x < 193 else 0.66)
            col = r.choice(cols)
            d += (
                f'<g transform="translate({x:.2f} {y:.2f}) rotate({r.uniform(-36,24):.2f}) scale({a:.3f})">'
                + part(
                    "M-.83 -.55 Q-.27 -1.07 .42 -.89 Q.86 -.66 .72 -.25 L.96 .34 Q.58 .97 -.05 1.02 Q-.72 .87 -.87 .49 Q-1.12 -.02 -.83 -.55Z",
                    col,
                )
            )
            if (i + j) % 3 == 0:
                d += part(
                    "M-.48 -.34 Q.01 -.64 .2 -.43 Q.47 -.15 .22 .08 Q-.02 .31 -.39 .05Z",
                    "#dfc6a0",
                )
            d += "</g>"
            if i % 3 == 0:
                d += as_ellipse(x + 3.5, y - 4, 1.2, 1.1, "#b79c79")
    for i in range(128):
        x = r.uniform(62, 226)
        y = r.uniform(104, 217)
        inside = (
            ((x - 132) / 75) ** 2 + ((y - 184) / 22) ** 2 < 1
            or ((x - 180) / 24) ** 2 + ((y - 177) / 25) ** 2 < 1
            or (205 < x < 226 and 116 < y < 169)
        )
        if not inside:
            continue
        size = r.uniform(0.45, 1.30)
        d += as_ellipse(
            x,
            y,
            size,
            size * r.uniform(0.58, 1.2),
            r.choice(["#b59e83", "#b29d81", "#b89578", "#9da18b"]),
            r.uniform(-65, 65),
        )
    # Minute broken contour at the haunch, chest and forearm; no complete enclosing line.
    for line, col, w in [
        ("M57 186 Q57 199 65 206", "#aa876e", 0.85),
        ("M97 213 Q105 209 109 206", "#baa080", 0.8),
        ("M191 205 Q196 204 201 208", "#ae8b70", 0.78),
        ("M224 228 Q243 234 251 233", "#b89a7c", 0.79),
        ("M189 244 Q191 252 198 262", "#a78b73", 0.75),
    ]:
        d += stroke(line, col, w)
    return d


def rock_group():
    # Every peak has its own brush silhouette and length of apron; some overlap others.
    distant = [
        (
            "M684 194 Q718 181 731 165 Q737 158 748 155 Q758 145 770 121 L778 116 L778 129 Q779 144 791 154 Q811 176 833 180 Q755 175 684 194Z",
            "#6f4e50",
        ),
        (
            "M731 178 Q759 163 765 143 L774 130 Q775 147 786 154 Q778 151 776 143 Q768 157 764 159 Q755 171 731 178Z",
            "#98766c",
        ),
        (
            "M752 181 Q779 168 790 147 L805 125 Q813 113 817 97 Q819 88 826 89 Q827 102 834 113 L835 123 L841 132 Q849 147 863 149 Q881 154 910 156 Q833 160 752 181Z",
            "#678277",
        ),
        (
            "M791 162 Q805 145 811 125 L819 105 L823 98 Q823 112 828 118 L824 121 L820 116 Q819 130 810 141 Q806 151 791 162Z",
            "#819382",
        ),
        (
            "M825 151 Q833 142 836 136 Q838 126 839 123 L845 137 L854 145 Q844 143 838 137Z",
            "#5c776c",
        ),
        (
            "M825 167 Q844 155 851 142 Q859 127 864 122 Q867 116 869 109 Q873 106 875 116 L881 132 Q892 148 916 150 L932 152 Q869 153 825 167Z",
            "#bb9d80",
        ),
        (
            "M852 153 Q865 137 869 121 Q871 115 872 116 L873 127 L879 137 Q872 132 871 128 Q869 139 862 144Z",
            "#d1b498",
        ),
        ("M671 199 Q717 185 750 180 Q776 177 783 175 Q760 182 737 184Z", "#a67461"),
    ]
    near = [
        (
            "M-32 542 Q18 528 35 510 Q48 498 55 485 Q61 477 67 478 Q72 467 76 452 Q78 447 82 454 L84 463 Q90 465 92 478 L99 487 Q111 506 126 511 L154 523 L186 536 L198 549Z",
            "#685653",
        ),
        (
            "M14 540 Q45 516 54 500 L67 486 Q71 479 77 461 Q79 481 85 488 Q80 487 77 480 Q75 491 65 501 Q62 506 57 504 Q49 517 36 523Z",
            "#846c60",
        ),
        (
            "M59 538 Q86 526 102 510 Q111 504 117 494 L126 487 Q132 479 136 469 Q140 469 142 483 L147 492 Q153 501 163 506 L176 510 Q187 516 202 518 L220 529 L243 534 Q162 530 112 545Z",
            "#a47e65",
        ),
        (
            "M100 531 Q121 516 132 488 L136 480 L139 494 L147 503 Q142 503 138 496 Q137 509 125 513Z",
            "#b99679",
        ),
        (
            "M134 545 Q153 536 160 525 L171 511 Q177 505 181 491 Q183 484 187 490 L190 504 L201 515 Q212 520 224 524 L247 532 L258 538Z",
            "#c6a786",
        ),
        (
            "M162 537 Q178 521 182 501 L185 496 L187 507 L192 511 Q188 511 185 508 Q182 521 176 526Z",
            "#d2b499",
        ),
        ("M905 332 Q926 319 941 297 Q949 287 957 275 L969 247 L980 335Z", "#5a5050"),
        ("M928 326 Q945 311 956 295 L967 275 L968 289 Q962 307 950 313Z", "#7d7162"),
        ("M-19 339 L-6 324 L0 298 L7 310 L12 328 Q17 337 32 344Z", "#9e7b65"),
    ]
    return group("mineral-outcrops", "".join(part(d, c) for d, c in distant + near))


def flow_marks(detail):
    d = ""
    # Parametric boundary-adapted strokes. Variation in flux fraction forms a lifting curl
    # then a long, slowly tapering release as the pool opens up.
    strokes = [
        (-550, -83, 0.18, 0.011, -0.025),
        (-420, 10, 0.36, 0.019, 0.052),
        (-440, -72, 0.55, 0.012, 0.03),
        (-240, 47, 0.69, 0.026, -0.063),
        (-93, 173, 0.38, 0.028, 0.048),
        (39, 269, 0.20, 0.019, 0.05),
        (54, 289, 0.28, 0.011, 0.052),
        (58, 331, 0.57, 0.026, -0.104),
        (85, 332, 0.64, 0.013, -0.10),
        (100, 285, 0.79, 0.011, -0.045),
        (232, 474, 0.18, 0.019, 0.028),
        (330, 495, 0.29, 0.013, -0.054),
        (287, 664, 0.45, 0.027, -0.05),
        (348, 647, 0.50, 0.009, -0.037),
        (266, 707, 0.78, 0.023, -0.084),
        (431, 721, 0.84, 0.012, -0.061),
    ]
    pal = ["#8d9c87", "#44736d", "#b1ac8c", "#748e7b", "#9ca58a", "#4c7770"]
    for i, (a, b, f, t, bend) in enumerate(strokes):
        xx = [a + (b - a) * n / 90 for n in range(91)]

        def guide(x, side):
            u = (x - a) / (b - a)
            s = math.sin(math.pi * u)
            v = (
                f
                + bend * math.sin(2.1 * math.pi * u) * s
                + side * t * (s**0.71) * (1 + 0.35 * math.sin(math.pi * u - 1))
            )
            return cam.proj(x, stream(x, v))

        d += poly(
            [guide(x, 1) for x in xx] + [guide(x, -1) for x in xx[::-1]], pal[i % 6]
        )
    if detail:
        # Two opposing stems of an eddy, tied to the widening of the river near x=130.
        echo = [
            (
                "M443 385 C464 365 491 344 516 337 C527 334 532 337 527 342 C517 351 499 353 490 351 C499 353 512 347 517 342 C502 343 475 361 443 385Z",
                "#466f69",
            ),
            ("M458 378 C481 357 497 348 508 346 C495 350 478 362 458 378Z", "#96a38b"),
            (
                "M547 356 C584 345 624 321 655 310 C682 300 703 299 714 303 C699 302 681 306 657 315 C623 329 593 348 547 356Z",
                "#739184",
            ),
            (
                "M739 393 Q756 387 788 383 Q817 377 827 371 Q819 379 789 386 Q755 392 739 393Z",
                "#92a28a",
            ),
        ]
        d += "".join(part(p, c) for p, c in echo)
    return group("currents", d)


def paint(detail):
    river = (
        poly(band(cam, -0.018, 1.04), "#a67e67")
        + poly(band(cam, 0, 1), "#64887f")
        + poly(band(cam, 0.023, 0.044), "#91a08a")
        + poly(band(cam, 0.943, 0.960), "#517970")
    )
    layers = [
        '<rect width="960" height="540" fill="#914f47"/>',
        group("channel-pigment", river),
        flow_marks(detail),
    ]
    # Low broken strata issue from the ledge, with the contact edge kept uninterrupted.
    strata = [
        (
            "M-24 393 Q61 396 131 394 Q181 391 237 385 Q200 395 168 399 Q122 405 99 404 Q33 401 -24 411Z",
            "#af7e62",
        ),
        (
            "M-16 405 Q41 403 82 407 Q123 409 159 404 Q113 415 73 414 Q19 410 -16 416Z",
            "#a1725d",
        ),
        ("M-20 422 Q68 419 114 417 Q60 426 -20 432Z", "#986d5d"),
    ]
    layers.append(
        group(
            "shore-strata", "".join(part(p, c) for p, c in strata) + resting_ledge(cam)
        )
    )
    dune = [
        (
            "M629 207 Q703 198 754 177 Q804 159 869 153 Q926 148 960 137 L960 147 Q924 155 874 158 Q805 165 754 183 Q700 203 629 207Z",
            "#996455",
        ),
        (
            "M695 197 Q739 186 768 175 Q814 160 862 157 Q805 165 766 179 Q731 191 695 197Z",
            "#ac826b",
        ),
        (
            "M-8 332 Q34 338 70 346 Q80 347 94 347 Q69 352 40 344 Q19 340 -8 340Z",
            "#9e715e",
        ),
    ]
    layers.append(
        group("distant-earth", "".join(part(d, c) for d, c in dune)) + rock_group()
    )
    # Faded narrow frieze edge grounds the large oxide passage; discontinuities are authored.
    layers.append(
        group(
            "register-edge",
            "".join(
                part(p, c)
                for p, c in [
                    (
                        "M0 0 H960 V3 Q837 6 774 6 Q681 4 594 5 L401 4 Q267 6 150 5 Q81 4 0 8Z",
                        "#77534f",
                    ),
                    ("M1 6 Q57 6 146 7 L215 6 Q143 10 90 9 Q34 8 0 11Z", "#ad836b"),
                    ("M579 5 Q652 4 744 6 Q703 8 601 7Z", "#ad886e"),
                    ("M844 4 Q897 2 960 4 L960 7 Q896 6 844 7Z", "#c19b7f"),
                ]
            ),
        )
    )
    layers.append(profile(detail))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 960 540">'
        + "".join(layers)
        + "</svg>"
    )


if __name__ == "__main__":
    p = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("painting.svg")
    )
    p.write_text(paint("--construction" not in sys.argv))
