"""Formal drawing. Outline, depth and placement live in geometry.py; details below follow those anchors."""

import numpy as np
from geometry import Bird, build_bird, contour


def design():
    b = build_bird()
    details = Bird()
    # Trailing toes, briefly exposed below the warm belly. Separate ends curve back
    # toward the foot rather than forming long wader-like legs.
    for i, (x, y) in enumerate([(421, 337), (432, 340)]):
        details.path(
            "tarsus",
            "#bc642f",
            2,
            (x + 6, y - 8),
            [
                (x + 7, y - 4, x + 1, y + 3, x - 4, y + 4),
                (x - 8, y + 5, x - 12, y + 5, x - 17, y + 8),
                (x - 18, y + 6, x - 16, y + 3, x - 13, y + 2),
                (x - 10, y, x - 6, y, x - 5, y - 2),
                (x - 3, y - 6, x + 1, y - 8, x + 6, y - 8),
            ],
            (-1, 0.55),
        )
        details.path(
            "folded toe",
            "#dc8b49",
            2,
            (x - 5, y + 1),
            [
                (x - 11, y + 2, x - 16, y + 3, x - 21, y + 7),
                (x - 22, y + 8, x - 24, y + 7, x - 23, y + 6),
                (x - 20, y + 3, x - 11, y - 2, x - 5, y - 1),
            ],
            (-1, 0.4),
        )
    toe_parts = details.parts
    details = Bird()
    details.path(
        "ventral fin",
        "#a1b8ae",
        18,
        (634, 224),
        [(630, 221, 627, 220, 624, 219), (624, 224, 630, 231, 635, 232)],
        (0.78, 0.6),
    )
    details.path(
        "pectoral fin",
        "#c4cdbe",
        20.5,
        (644, 235),
        [
            (648, 232, 654, 228, 656, 221),
            (658, 228, 655, 235, 650, 238),
            (648, 238, 646, 236, 644, 235),
        ],
        (0.7, -0.7),
    )
    fins = details.parts
    palette = {
        "crown": "#155772",
        "ear": "#c16c2f",
        "cheek blue": "#207e92",
        "breast": "#de8b3e",
        "belly sunlight": "#eca856",
        "flank": "#a35732",
        "shoulder": "#258c9b",
        "wing arm": "#227791",
        "far wing mantle": "#336c7f",
        "fish": "#9eafb1",
        "fish flank": "#e0dfc9",
        "upper mandible": "#31444b",
        "eye ring": "#a39469",
        "caudal fin": "#98b4b1",
    }
    out = []
    for p in b.parts:
        n = p["name"]
        p["color"] = palette.get(n, p["color"])
        if n == "flank":
            out.extend(toe_parts)
        if n == "lower mandible":
            p["xy"] = contour(
                (561, 234.8),
                [
                    (578, 230, 612, 226, 637, 221),
                    (648, 220, 659, 217, 665, 215.7),
                    (649, 222.7, 607, 234.1, 565, 239.2),
                ],
            )
        if n == "upper mandible":
            p["xy"] = contour(
                (558, 225),
                [
                    (587, 222, 617, 218.7, 637, 216),
                    (649, 214.4, 658, 213.6, 667, 213),
                    (652, 217.8, 639, 220.5, 619, 224.6),
                    (598, 229.1, 576, 234.5, 561, 234.4),
                ],
            )
        if n == "fish":
            out.append(fins[0])
        if n == "fish eye":
            out.append(fins[1])
        out.append(p)
    return out


def anatomy_lines():
    # Needle-drawn local structure. Each set follows the named receiver's projection.
    return {
        "fish flank": [
            (
                "#607980",
                0.65,
                [
                    (634.7, 233.7),
                    (638.1, 236.1),
                    (644, 236),
                    (648.5, 232.7),
                    (650, 230.5),
                ],
            ),
            (
                "#f6edd4",
                0.85,
                [(635.7, 234.5), (639, 236.8), (644.3, 236.6), (648, 234.6)],
            ),
            ("#c5cdbe", 0.52, [(649, 245.9), (651, 245.1), (652.5, 244.1)]),
        ],
        "upper mandible": [
            (
                "#91a5a4",
                0.71,
                [
                    (564.1, 225.8),
                    (580, 224.9),
                    (600, 222.8),
                    (620, 219.7),
                    (638, 217.1),
                    (654.7, 214.9),
                ],
            ),
            ("#697a80", 0.49, [(567, 229.2), (590, 225.8), (609, 222.2)]),
            ("#1c333c", 0.65, [(566, 233.6), (584, 231.7), (605, 226.8), (623, 223)]),
        ],
        "lower mandible": [
            ("#c2a987", 0.63, [(565, 237.4), (580, 234.5), (602, 229.6), (626, 224.1)]),
        ],
        "caudal fin": [
            (
                "#d7ded1",
                0.68,
                [(618.8, 184.2), (623.6, 190.9), (630.7, 196.8), (633.7, 202)],
            ),
            ("#6c8792", 0.64, [(624.2, 187.8), (629.6, 193.8), (633.4, 199.6)]),
            ("#dce0cc", 0.59, [(641.6, 181.6), (638.9, 190.2), (635.2, 197.2)]),
        ],
        "pectoral fin": [
            ("#7f9699", 0.50, [(654.9, 226.7), (652.5, 231.6), (648, 235.7)]),
        ],
    }


def finished_design():
    """Softer, interleaved ends at the breast, mask and shoulder."""
    result = []
    for part in design():
        name = part["name"]
        if name in ("breast", "belly sunlight"):
            continue
        if name == "flank":
            part["name"] = "breast"
            part["color"] = "#da883c"
            part["direction"] = (-0.86, 0.64)
        if name == "bib":
            part["xy"] = contour(
                (492, 256),
                [
                    (510, 249, 535, 238, 558, 235),
                    (565, 235, 561, 247, 552, 256),
                    (544, 262, 535, 269, 528, 273),
                    (521, 276, 516, 280, 509, 281),
                    (509, 279, 505, 281, 501, 281),
                    (503, 279, 499, 280, 498, 280),
                    (500, 276, 497, 277, 496, 277),
                    (498, 273, 495, 273, 491, 273),
                    (495, 268, 492, 263, 492, 256),
                ],
            )
        if name == "eye stripe":
            part["xy"] = contour(
                (498, 233),
                [
                    (511, 221, 534, 214, 547, 217.8),
                    (555, 218, 565, 222.5, 570, 225.5),
                    (566, 230, 558, 231.3, 550, 230),
                    (543, 229, 535, 229.5, 526, 232),
                    (518, 233.5, 511, 237.3, 503, 238.2),
                    (508, 235, 509, 234, 511, 232.8),
                    (507, 233.7, 500, 236, 496, 236.3),
                    (499, 234.6, 499, 233.8, 498, 233),
                ],
            )
        result.append(part)
        if name == "shoulder":
            result.extend(lesser_coverts(part))
            extra = Bird()
            # Scapulars turn back down the body. Their staggered overlaps dissolve the end
            # of the continuous band into the mantle and short tailward back.
            quills = [
                ((459, 243), (437, 264), 1.1, 11.5, "#267d91"),
                ((466, 248), (441, 273), 1.6, 12.0, "#216b82"),
                ((470, 253), (447, 282), 0.1, 12.8, "#1b7086"),
                ((476, 254), (452, 288), 1.9, 12.4, "#24899a"),
                ((480, 254), (460, 289), 0.9, 13.0, "#2e91a0"),
                ((479, 247), (467, 284), 1.5, 10.4, "#2e9ba5"),
            ]
            for root, tip, bend, width, color in quills:
                extra.feather("scapular", color, 32, root, tip, bend, width, 0.51)
            result.extend(extra.parts)
    return result


def lesser_coverts(parent):
    """Short curved files on the outer part of the wing shoulder, following its curved edge."""
    poly = parent["xy"]
    a = np.array([322.0, 105.0])
    v = np.array([149.0, 170.0])
    d = v / np.linalg.norm(v)
    n = np.array([-d[1], d[0]])
    uv = np.c_[(poly - a) @ d, (poly - a) @ n]
    rng = np.random.default_rng(281)

    def interval(x):
        b = np.roll(uv, -1, axis=0)
        ids = (np.minimum(uv[:, 0], b[:, 0]) <= x) & (np.maximum(uv[:, 0], b[:, 0]) > x)
        if np.count_nonzero(ids) < 2:
            return None
        t = (x - uv[ids, 0]) / (b[ids, 0] - uv[ids, 0])
        y = uv[ids, 1] + (b[ids, 1] - uv[ids, 1]) * t
        return min(y), max(y)

    bb = Bird()
    for j, frac in enumerate([0.75, 0.46]):
        for s in np.arange(62 + 7 * j, 214, 8.5 if j else 9.6):
            bounds = interval(s)
            if bounds is None:
                continue
            lo, hi = bounds
            f = frac + rng.uniform(-0.047, 0.061)
            c = a + s * d + (lo + (hi - lo) * f) * n
            length = min((hi - lo) * 1.1, rng.uniform(10, 18) * (1.1 - j * 0.14))
            to = c + (-0.88 * d + 0.52 * n) * length
            c += 2 * d
            col = (
                ["#298495", "#32919f", "#238694", "#3296a2"]
                if not j
                else ["#32a3a8", "#349ba8", "#29909e"]
            )[int(rng.integers(4 if not j else 3))]
            bb.feather(
                "lesser covert",
                col,
                31,
                c,
                to,
                rng.uniform(0.5, 1.4),
                min(8.1, length * 0.53),
                0.54,
                glint=rng.uniform(0.34, 0.78),
            )
    return bb.parts
