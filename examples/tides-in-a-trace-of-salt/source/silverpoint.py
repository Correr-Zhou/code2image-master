"""Silver-line drawing on a fine chalk and bone ground.

The fields below draw individual bent, broken strokes in each surface's
own coordinates. The illumination guide sets their weight and their spacing.
"""

import numpy as np
import cv2
from geometry import TAU, smoothstep


def hash01(x):
    n = np.sin(x * 127.1 + 311.7) * 43758.5453123
    return n - np.floor(n)


def gauss(x):
    return np.exp(-np.minimum(60.0, x * x))


def penrun(across, along, interval, width, salt=0):
    """Finite tipped lines with independent starts, small drifts and faint tails."""
    b = across / interval
    drift = 0.105 * np.sin(along * 16.1 + across * 12 + salt) + 0.055 * np.sin(
        along * 53 + across * 42 + 0.83 * salt
    )
    row = np.floor(b + drift + 0.5)
    r = hash01(row.astype(np.float64) + salt * 2.7).astype("f")
    y = b + drift - row + 0.26 * (r - 0.5) + 0.045 * np.sin(along * 83 + row * 1.48)
    phase = along * (2.1 + 1.95 * r) + r * 17
    piece = phase - np.floor(phase)
    end = 0.72 + 0.28 * np.sin(r * 31.2) ** 2
    taper = 0.22 + 0.78 * smoothstep(piece * 11) * smoothstep((end - piece) * 12)
    return gauss(y / (width * (0.78 + 0.38 * r))) * taper * (0.69 + 0.31 * r)


def band(x, gap, width):
    t = x / gap
    return gauss((t - np.floor(t + 0.5)) / (width / gap))


def fine_line(x, w):
    return gauss(x / w)


def cap(x):
    return np.clip(x, 0, 1)


def chart_engraving(u, v):
    """Incomplete hydrographic construction. Original coast and sounding contours."""
    # Engraving is rubbed away down the center fold.
    wear = 0.67 + 0.19 * np.sin(13 * u + 11 * v) + 0.14 * np.sin(34 * v - 12 * u)
    frame = (fine_line(u - 0.038, 0.00053) + fine_line(u - 0.963, 0.00055)) * (
        (v > 0.055) & (v < 0.939)
    )
    frame += (
        fine_line(v - 0.055, 0.00077)
        + fine_line(v - 0.939, 0.0012)
        + 0.6 * fine_line(v - 0.925, 0.00075)
    ) * ((u > 0.038) & (u < 0.963))
    x, y = (u - 0.56) * 1.7, (v - 0.36)
    radius = np.sqrt((x * 0.88) ** 2 + (y * 1.1) ** 2)
    theta = np.arctan2(y * 1.1, x * 0.88)
    contour = (
        radius
        + 0.079 * np.sin(theta * 3 + 0.7)
        + 0.039 * np.sin(7 * theta + radius * 2)
        + 0.018 * np.sin(theta * 15 + 1.2)
        + 0.010 * np.sin(theta * 31)
    )
    water = (u > 0.048) & (u < 0.954) & (v > 0.066) & (v < 0.914)
    # A small bank, the contours diverging at its western end.
    line = np.zeros_like(u)
    for j, level in enumerate((0.117, 0.132, 0.160, 0.196, 0.249, 0.317)):
        f = (
            contour
            - level
            + 0.010 * j * np.sin(2 * theta + 1)
            + 0.003 * j * np.sin(8 * theta)
        )
        line += fine_line(f, 0.0014 if j < 2 else 0.0010) * (0.98 - 0.079 * j)
    shore = (contour < 0.126) & (contour > 0.104)
    line += (
        0.46
        * band((x * 0.95 + y * 0.33) + 0.02 * np.sin(15 * y), 0.009, 0.0012)
        * shore
    )
    # Compass construction arcs, pricks, intermittent centrelines and divisions.
    xx = (u - 0.20) * 1.7
    yy = v - 0.735
    rho = np.sqrt(xx * xx + yy * yy)
    arc = (rho < 0.257) & (u < 0.378)
    rule = (
        0.65 * fine_line(rho - 0.185, 0.00105)
        + 0.55 * fine_line(rho - 0.193, 0.0008)
        + 0.55 * fine_line(rho - 0.249, 0.001)
    )
    rule += 0.55 * fine_line(yy + 0.29 * xx, 0.00085) * (np.sin(142 * xx) > -0.43)
    rule += 0.45 * fine_line(xx - 0.30 * yy, 0.0009)
    rule += (
        0.57
        * band(np.arctan2(yy, xx), np.pi / 30, 0.0045)
        * (rho < 0.211)
        * (rho > 0.191)
    )
    frame += 0.55 * band(u - 0.038, 0.028, 0.0008) * (v > 0.918) * (v < 0.941)
    return (0.197 * frame + 0.246 * (line + 0.8 * rule * arc) * water) * wear


def shell_tone(p, u, v, b, face, shade, occ, sx, sy):
    i = p.data["i"]
    r = p.data["r"]
    length = r * p.data["span"]
    adult = p.data["last"]
    # Septa turn from ivory cut faces to steep, sheltered nacre. Direction of
    # each run follows the lap of the cup, with a second family low in the cup.
    wav = np.sin(np.pi * u)
    ridge = np.sin(np.pi * v)
    if adult:
        bend = (
            v
            + 0.16 * np.sin(np.pi * u + 0.6 * v)
            - 0.13 * u
            + 0.065 * np.sin(6 * u + 3 * v)
        )
        across = r * 0.70 * bend
        along = length * (u + 0.12 * np.sin(v * 3.1))
        gy = (u - 0.08 * np.cos(np.pi * v) - 0.027 * np.sin(11 * v + 7 * u)) * length
        gx = (v + 0.11 * u) * r * 0.77
    else:
        across = (
            u + 0.26 * ridge + 0.045 * np.sin(8 * v + i * 0.76) + 0.22 * (1 - v) ** 2
        ) * length
        along = (v + 0.16 * wav) * r * 0.72
        gy = (v + 0.13 * wav - 0.09 * u + 0.02 * np.sin(11 * u + i * 0.7)) * r * 0.71
        gx = (u + 0.12 * v) * length
    line = penrun(across, along, 0.0137, 0.19, i * 0.861)
    scribble = penrun(
        across + 0.008 * np.sin(along * 17 + 0.6 * i), along, 0.0391, 0.074, 11.7 + i
    )
    cross = penrun(gy + 0.13 * gx, gx, 0.0131, 0.17, 15.3 + i * 0.49)
    # Lightest planes hold large reserves of prepared paper.
    turn = cap(0.16 + 0.63 * shade + 0.46 * occ + 0.13 * (1 - face))
    if adult:
        turn = cap(0.07 + 0.65 * shade + 0.48 * occ + 0.18 * (1 - v) ** 1.8)
    else:
        turn = cap(turn + 0.09 * (1 - v) ** 2 + 0.04 * np.sin(np.pi * u))
    back = cap((turn - 0.36) * 1.9)
    value = (
        0.012
        + 0.267 * turn
        + line * (0.045 + 0.155 * turn)
        + cross * (0.018 + 0.158 * back) * turn
        + scribble * 0.102 * turn
    )
    # Lamellae catch less material than their undercut edges. Growth arrests
    # are sparse and unevenly spaced, especially in the mature body chamber.
    q = (
        p.data["q"]
        + p.data["span"] * u
        + 0.29 * np.sin(np.pi * v)
        - 0.45 * (1 - v) ** 2
    )
    if adult:
        fol = (
            u
            + 0.117 * np.cos(v * 3.4)
            - 0.068 * np.sin(9 * v + 1.9 * u)
            + 0.012 * np.sin(18 * v + 3 * u)
        )
        deposits = 0.42 + 0.32 * np.sin(v * 8 + u * 3) + 0.23 * np.sin(16 * u - 8 * v)
        fam = penrun(fol * r, v * r, 0.034, 0.091, 16.8)
        value += fam * (0.105 + 0.12 * deposits) * (0.47 + 0.53 * turn)
        scars = np.zeros_like(u)
        for j, level in enumerate(
            [
                0.156,
                0.162,
                0.289,
                0.463,
                0.479,
                0.610,
                0.635,
                0.775,
                0.783,
                0.851,
                0.943,
            ]
        ):
            d = (fol - level) * r
            envelope = cap(
                0.5 + 0.68 * np.sin(v * 7.8 + j * 4.57) + 0.24 * np.cos(v * 27 + j)
            )
            scars += (
                fine_line(d, 0.0021) * 0.20 - fine_line(d + 0.0037, 0.0019) * 0.075
            ) * envelope
        value += scars
        # Tiny, curved, randomly interrupted parallel scores on the inner lip.
        value += (
            0.12
            * penrun(
                (1 - v) ** 1.1 * r - 0.04 * np.sin(u * 7), u * length, 0.023, 0.11, 81
            )
            * smoothstep((v - 0.65) * 4)
        )
    else:
        # A narrow light septal blade, with a shadow on its concave face.
        lip = np.clip((0.018 + (i % 3) * 0.002) / max(0.6, r), 0.010, 0.032)
        reserve = gauss((1 - u) / lip)
        seam = gauss((u - 0.018) / 0.014) + 0.5 * gauss((1 - u - 0.029) / 0.011)
        rootshade = (
            0.14 * (1 - u) ** 1.75 * ridge**0.57
            + 0.18 * gauss((u - 0.17) / 0.15) * ridge**0.53
        )
        value += rootshade
        reserve = np.maximum(
            reserve, gauss(u / (0.021 + 0.008 * np.sin(v * 5 + i) ** 2))
        )
        value *= 1 - 0.91 * reserve
        value += 0.24 * seam * (0.45 + 0.55 * ridge) + 0.095 * np.exp(-v * 17)
        # Low collars of the segmented siphuncle emerge at unequal intervals.
        c = 0.42 + 0.032 * np.sin(i * 2.7)
        du = (u - 0.17) / 0.104
        dv = (v - c) / 0.026
        radius = np.sqrt((du - 0.49 * dv) ** 2 + dv * dv)
        visible = 0.42 + 0.51 * max(0, np.cos(i * 0.78))
        value += visible * (
            0.19 * gauss(radius / 0.79)
            + 0.18 * gauss((radius - 1.17) / 0.27)
            - 0.15 * gauss((radius - 1.59) / 0.34)
        )
        # Crossgrain scouring is localized to the dense, older half of a cell.
        value += (
            0.077
            * penrun(
                v * r * 0.69 + 0.08 * np.sin(u * 3) * length,
                u * length,
                0.029,
                0.13,
                43 + i,
            )
            * (0.3 + 0.7 * (1 - u))
        )
    value += 0.12 * gauss((v - 0.981) / 0.011) * (0.5 + 0.5 * turn)
    return value


def surface_tone(p, u, v, b, face, occ, sx, sy):
    kind = p.kind
    shade = cap((0.92 - b) * 0.65)
    if kind == "shell":
        return shell_tone(p, u, v, b, face, shade, occ, sx, sy)
    if kind in ("rim", "flank"):
        q = p.data["start"] * (1 - u)
        if kind == "rim":
            return (
                0.026
                + 0.125 * v**2
                + 0.29 * fine_line(v - 0.94, 0.13)
                + 0.079 * penrun(q * 0.8, v * 0.04, 0.016, 0.14, 7)
            )
        stripes = (
            cap(
                0.34
                + 1.13
                * np.cos(
                    q * 26
                    + 0.54 * np.sin(4 * q)
                    + 1.9 * v
                    + 1.2 * np.sin(3 * v + q * 2)
                )
            )
            ** 1.8
        )
        return (
            0.09
            + 0.18 * shade
            + 0.21 * occ
            + 0.15 * stripes
            + 0.21
            * penrun((q + 0.027 * np.cos(v * 4 + q)) * 0.95, v * 0.21, 0.015, 0.17, 43)
            + 0.18 * fine_line(v - 0.04, 0.09)
        )
    if kind in ("wrack", "stipe"):
        j = p.data["j"]
        if kind == "stipe":
            return (
                0.38
                + 0.18 * shade
                + 0.14 * occ
                + 0.22
                * penrun(v * 0.092 + 0.011 * np.sin(11 * u), u * 3.9, 0.014, 0.21, 114)
            )
        fold = cap(
            0.30 + 0.58 * np.sin(TAU * v + 0.9 * np.sin(u * 11 + j)) + 0.3 * shade
        )
        run = penrun(
            (v + 0.11 * np.sin(5 * u + v + j)) * ((0.123 if j else 0.093)),
            u * (0.4 if j else 3.7),
            0.0095,
            0.17,
            13 + j,
        )
        mid = 0.15 * fine_line(v - 0.49 - 0.057 * np.sin(13 * u + j), 0.046)
        if j == 2:
            return 0.170 + 0.10 * fold + 0.07 * occ + 0.15 * run + 0.048 * mid
        return (
            0.22
            + 0.26 * fold
            + 0.17 * occ
            + 0.24 * run
            + 0.081 * np.cos(v * 19 + 1.2 * np.sin(13 * u + j))
            + mid
            + 0.10 * gauss(np.minimum(v, 1 - v) / 0.05)
        )
    if kind == "chart":
        fold = u - 0.46 - 0.003 * np.sin(v * 4)
        paper = (
            0.026
            + 0.018 * np.sin(u * 3.2 + v * 4) ** 2
            + 0.028 * gauss((v - 0.93) / 0.13)
        )
        fiber = penrun(
            v * 2.9 + 0.06 * u + 0.002 * np.sin(27 * u), u * 4.5, 0.011, 0.13, 72
        )
        shadow = occ * (
            0.145
            + 0.24 * penrun(sy * 0.86 + 0.46 * sx, sx - 0.48 * sy, 0.013, 0.19, 42)
            + 0.13 * fiber
        )
        folded = (
            0.033 * gauss((fold + 0.005) / 0.007)
            - 0.03 * gauss((fold - 0.006) / 0.009)
            + 0.052 * fine_line(fold, 0.0011)
        ) * cap(0.7 + 0.42 * np.sin(v * 9))
        return (
            paper
            + shadow
            + chart_engraving(u, v)
            + fiber * (0.02 + 0.025 * v)
            + folded
            + 0.084 * fine_line(v - 0.998, 0.0023)
        )
    if kind == "scroll":
        turns = p.data["turns"]
        ang = (1 - v) * TAU * turns
        radius = p.data["radius"] * (0.33 + 0.67 * v)
        a = u * p.data["length"]
        circular = ang * radius + 0.035 * np.sin(u * 6 + ang * 0.3)
        under = cap(shade * 0.74 + 0.48 * occ)
        first = penrun(circular + 0.12 * a, a, 0.014, 0.17, 19.4)
        second = penrun(a + 0.20 * circular, circular, 0.0125, 0.14, 9.8)
        dark = (
            0.036
            + 0.205 * under
            + first * (0.064 + 0.28 * under)
            + second * (0.025 + 0.12 * under) * under
        )
        dark += 0.016 * np.sin(ang * 2.22 + 0.3 * a) + 0.07 * (1 - v) ** 2
        # The inked ruling returns around the back of the rolled sheet.
        dark += (
            0.10
            * (
                fine_line(u - 0.953, 0.00069)
                + 0.70 * fine_line(u - 0.941, 0.00049)
                + 0.5 * fine_line(u - 0.094, 0.00062)
            )
            * (0.63 + 0.37 * np.sin(ang + u))
        )
        dark += (
            0.12
            * chart_engraving(u, (ang / 4.6 + 0.15) % 1)
            * smoothstep((v - 0.74) * 10)
        )
        inner = 1 - smoothstep((v - 0.60) / 0.19)
        dark += inner * (0.203 + 0.112 * occ + 0.12 * first)
        dark += 0.053 * fine_line(u - 0.989, 0.007) + 0.42 * fine_line(
            u - 0.9997, 0.0010
        )
        dark -= 0.080 * fine_line(u - 0.9976, 0.00065)
        dark += (
            inner
            * 0.064
            * penrun(a * 0.41 - circular, circular * 0.3 + a, 0.012, 0.17, 46)
        )
        return dark
    if kind == "paperedge":
        return (
            0.020
            + 0.035 * v
            + 0.22 * fine_line(v - 0.96, 0.091)
            + 0.028 * np.cos(u * 141) ** 6
            + 0.08 * occ
        )
    if kind == "scrollcore":
        return (
            0.34
            + 0.15 * shade
            + 0.18 * occ
            + 0.21 * penrun(v * 1.2 + 0.13 * u, u * 4, 0.012, 0.21, 8.8)
        )
    if kind == "wood":
        grain = (v + 0.012 * np.sin(8 * u) + 0.011 * np.sin(21 * u + v * 5)) * 0.245
        return (
            0.20
            + 0.21 * shade
            + 0.11 * occ
            + 0.17 * penrun(grain, u * 1.36, 0.014, 0.18, 30)
            + 0.08 * np.cos(v * TAU * 3 + 0.25 * u)
        )
    if kind == "ferrule":
        return (
            0.095
            + 0.14 * shade
            + 0.26 * occ
            + 0.28 * gauss((v - 0.26) / 0.07)
            + 0.20 * gauss((v - 0.58) / 0.10)
            + 0.17 * penrun(v * 0.30, u * 0.37, 0.010, 0.17, 69)
        )
    if kind == "bristle":
        return (
            0.16
            + 0.24 * shade
            + 0.17 * occ
            + 0.095 * (1 - u)
            + 0.32
            * penrun(
                (v + 0.13 * u**2 + 0.023 * np.sin(7 * u + 4 * v)) * 0.33,
                u * 0.44,
                0.0075,
                0.19,
                77,
            )
        )
    return shade * 0.30


def paper_ground(h, w, seed):
    rng = np.random.default_rng(seed)

    def cloud(p):
        tile = rng.normal(0, 1, (max(4, round(h / p)), max(4, round(w / p)))).astype(
            "f"
        )
        return cv2.resize(tile, (w, h), interpolation=cv2.INTER_CUBIC)

    x = np.arange(w, dtype="f") / w
    y = np.arange(h, dtype="f")[:, None] / h
    ground = (
        0.012 + 0.010 * cloud(w / 8) + 0.005 * cloud(w / 51) + 0.006 * cloud(w / 417)
    )
    fine = rng.standard_normal((h, w), dtype=np.float32)
    ground += 0.010 * fine
    ground += 0.010 * (x - 0.25) ** 2 + 0.010 * (y - 0.41) ** 2
    return ground, fine


def tide_marks(x, y):
    # Rings left by the evaporation of a few overlapping drops under the specimen.
    result = np.zeros_like(x)
    for j, (cx, cy, ax, ay, angle) in enumerate(
        [
            (0.48, -2.40, 0.80, 0.40, -0.29),
            (0.57, -2.48, 0.61, 0.31, -0.30),
            (-1.17, -2.05, 0.57, 0.23, 0.20),
            (0.99, -2.74, 0.28, 0.13, 0.30),
            (1.96, 0.93, 0.31, 0.16, -0.47),
        ]
    ):
        co = np.cos(angle)
        si = np.sin(angle)
        dx = x - cx
        dy = y - cy
        px = (co * dx + si * dy) / ax
        py = (-si * dx + co * dy) / ay
        a = np.arctan2(py, px)
        r = np.sqrt(px * px + py * py)
        edge = (
            1
            + 0.081 * np.sin(3 * a + 0.5 * j)
            + 0.045 * np.sin(7 * a)
            + 0.022 * np.sin(11 * a + j)
            + 0.011 * np.sin(29 * a)
            + 0.009 * np.cos(49 * a + 7 * j)
        )
        d = (r - edge) * ay
        broken = cap(
            0.17
            + 1.36 * np.cos(2 * a + j) * np.sin(3 * a + 0.3)
            + 0.32 * np.sin(13 * a)
            + 0.22 * np.sin(37 * a)
        )
        result += broken * (
            0.147 * gauss(d / 0.0045)
            + 0.047 * gauss((d + 0.009) / 0.012)
            - 0.045 * gauss((d - 0.009) / 0.005)
        )
    return result


def bench_tone(x, y, shadow):
    # Very worn close-grained board. Broken scratches lie on its horizontal
    # plane, while the drawing ground remains a continuous sheet of chalk.
    broad = (
        0.015
        + 0.010 * np.sin(2 * y + 0.1 * x)
        + 0.009 * np.sin(y * 7 + 0.12 * np.sin(x))
    )
    grain = penrun(
        y + 0.057 * np.sin(x * 0.8 + y * 0.71) + x * 0.026, x, 0.044, 0.068, 37
    )
    patches = 0.16 + 0.65 * cap(
        0.36 + 0.76 * np.sin(0.91 * x - 0.34 * y) * np.sin(1.62 * y + 0.55 * x)
    )
    grain *= 0.119 * patches * cap(1.20 - 0.23 * np.abs(y + 0.8))
    first = penrun(0.85 * y + 0.19 * x + 0.026 * np.sin(0.8 * x), x, -0.014, 0.18, 42)
    return (
        broad
        + grain
        + shadow
        * (0.135 + 0.24 * first + 0.10 * penrun(0.35 * y - 0.9 * x, y, 0.015, 0.19, 35))
    )
