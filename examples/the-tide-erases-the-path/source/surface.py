"""Ink the ground, push water across it, and pull the finished plate on paper."""

import numpy as np
from PIL import Image, ImageDraw
from marks import Grain, sat, ease, tint, press_feet, wave_wipe, foam_lace


def ground_ink(p):
    x, y, d, g = p.x, p.y, p.distance, p.grain
    rgb = np.empty((*x.shape, 3), dtype="float32")
    rgb[:] = p.colors["sand"]
    large = g(x * 0.65, y * 0.76, 1)
    rake = g(x * 3.4 + y * 4.9, y * 12.5 - 0.5 * x + 0.6 * large, 2)
    scuff = g(x * 14, y * 19, 3)
    tooth = g(p.u * 1200, p.v * 690, 6)
    warm = ease(0.42 + 0.29 * large + 0.11 * rake)
    tint(rgb, [192, 142, 94], warm * 0.68)
    tint(rgb, [234, 214, 170], sat(0.24 - 0.29 * large + 0.21 * rake + 0.10 * scuff))
    # Broad deposits crossing the sand, lapped and exposed before this tide.
    old_front = d + 0.53 + 0.21 * g(x * 1.14, y * 0.63, 4)
    damp = ease((old_front + 0.36 + scuff * 0.042) / 0.77)
    tint(rgb, p.colors["damp_sand"], damp * (0.66 + 0.11 * rake))
    # Streaks of differing sediment size collect with the previous run of water.
    run = (
        y + 0.16 * x + 0.24 * g(x * 0.77, y * 0.52, 9) + 0.040 * g(x * 3.7, y * 4.1, 10)
    )
    drag = g(x * 1.35, run * 18.6, 11) + 0.41 * g(x * 4.6, run * 47, 12)
    patches = sat(0.46 + 0.35 * g(x * 1.55, y * 2.1, 14))
    tint(rgb, [121, 110, 94], ease((drag - 0.19) * 1.2) * patches * 0.44)
    tint(rgb, [241, 219, 175], ease((-drag - 0.15) * 1.2) * patches * 0.50)
    # An incomplete narrow line where heavy grains stopped at an earlier tide.
    wrack = d + 0.41 + 0.156 * g(x * 1.2, y * 0.87, 15) + 0.05 * g(x * 5.4, y * 6.3, 16)
    grit = g(x * 150, y * 122, 18) + 0.55 * g(x * 51, y * 43, 19)
    strand = np.exp(-((wrack / (0.022 + 0.026 * sat(rake + 0.4))) ** 2))
    tint(rgb, [103, 93, 73], strand * sat(0.4 + grit) * patches * 0.63)
    dry = 1 - 0.76 * p.water_mask
    tint(
        rgb,
        [240, 217, 175],
        sat((0.55 * scuff + 0.72 * tooth - 0.19) * 0.62) * dry * 0.54,
    )
    tint(rgb, [115, 92, 69], ease(grit - 1.03) * dry * (0.16 + 0.17 * sat(large)))
    return rgb


def sand_grit(p, rgb):
    """Sparse angular shell grit and mica, grouped around lapping and drainage."""
    rng = np.random.default_rng(p.p["seed"] + 18)
    masks = [Image.new("L", (p.w, p.h)) for _ in range(3)]
    dr = [ImageDraw.Draw(m) for m in masks]
    for k in range(59):
        cx = rng.uniform(-4.3, 4.3)
        cy = rng.uniform(-1.65, 2) if k % 3 else p.front(cx) - rng.uniform(0.21, 0.67)
        width = rng.uniform(0.055, 0.33)
        for _ in range(rng.integers(9, 48)):
            x = cx + rng.normal(0, width)
            y = cy + rng.normal(0, width * 0.29)
            if y > p.front(x) + 0.025:
                continue
            a = rng.uniform(0, 2 * np.pi)
            size = min(0.026, 0.0018 + rng.exponential(0.0039))
            if rng.random() < 0.06:
                size *= 1.7
            mass = rng.uniform(0.22, 0.8)
            # Broken slivers have different facets, placement and footprint.
            uv = (
                np.array(
                    [
                        [-0.63, 0],
                        [-0.14, 0.49],
                        [0.61, 0.20],
                        [0.37, -0.32],
                        [-0.18, -0.42],
                    ]
                )
                * size
            )
            dx = uv[:, 0] * np.cos(a) - uv[:, 1] * mass * np.sin(a)
            dy = uv[:, 0] * np.sin(a) + uv[:, 1] * mass * np.cos(a)
            vv = p.project(x + dx, y + dy)
            if not (0 < vv[0, 0] < p.w and 0 < vv[0, 1] < p.h):
                continue
            n = int(rng.choice(3, p=[0.52, 0.33, 0.15]))
            dr[n].polygon(list(map(tuple, vv)), fill=int(rng.uniform(66, 201)))
            if size > 0.012:
                dr[1 if n == 0 else 0].line(list(map(tuple, vv[:2])), fill=133, width=1)
    for m, col in zip(masks, ([88, 77, 60], [248, 227, 185], [151, 112, 83])):
        tint(rgb, col, np.asarray(m, dtype="float32") / 255)


def moving_sheet(p, rgb):
    x, y, d, g = p.x, p.y, p.distance, p.grain
    positive = np.maximum(d, 0)
    # Attenuate the original impression through the wedge of brine. An
    # oblique ray travels farther through the water even at the same bed depth.
    cos_view = (p.cam.eye[2] + p.p["slope"] * y) / np.sqrt(
        (x - p.cam.eye[0]) ** 2
        + (y - p.cam.eye[1]) ** 2
        + (p.cam.eye[2] + p.p["slope"] * y) ** 2
    )
    optical_depth = p.p["slope"] * positive / np.maximum(0.40, cos_view)
    alpha = p.water_mask * (0.21 + 0.79 * (1 - np.exp(-21 * optical_depth)))
    ink = np.empty_like(rgb)
    ink[:] = p.colors["near_water"]
    distance = ease((positive + 0.05) / 4.2)
    tint(ink, p.colors["far_water"], distance**0.69)
    swath = g(x * 0.53 + y * 0.25, y * 0.89, 51)
    low = g(x * 0.62, y * 1.7, 52)
    # Irregular laminae of pigment. Their spacings shear through one another.
    phase = (
        y
        + 0.08 * x
        + 0.24 * g(x * 0.66, y * 0.32, 53)
        + 0.08 * g(x * 1.7, y * 0.79, 54)
    )
    reed = g(x * 0.74, phase * 6.4, 55) + 0.38 * g(x * 2.2, phase * 15, 56)
    tint(ink, [25, 52, 66], sat(0.11 + 0.19 * swath + 0.11 * low + 0.085 * reed))
    tint(
        ink,
        [192, 203, 178],
        sat(0.073 - 0.13 * swath - 0.12 * low - 0.075 * reed)
        * (0.75 + 0.20 * sat(positive)),
    )
    tint(rgb, ink, alpha)
    del ink
    # Broad cloth wipes with drawn spines. Keep an expanse of loaded ink
    # beyond the route; concentrate the longest light sweeps off to one side.
    silver = [196, 206, 189]
    slate = [80, 109, 122]
    deep = [26, 50, 64]
    gestures = [
        (-0.21, 0.70, [0.124, 0.142, 0.113, 0.096, 0.077], 0.027, silver, 0.55, 9),
        (
            -0.09,
            0.49,
            [0.108, 0.106, 0.11, 0.091, 0.080],
            0.005,
            [215, 217, 188],
            0.34,
            23,
        ),
        (0.36, 1.22, [0.130, 0.136, 0.100, 0.094, 0.125], 0.026, slate, 0.78, 32),
        (0.26, 1.18, [0.081, 0.064, 0.072, 0.058, 0.081], 0.012, deep, 0.64, 8),
        (
            -0.18,
            0.66,
            [0.227, 0.196, 0.208, 0.216, 0.183],
            0.038,
            [165, 185, 178],
            0.39,
            41,
        ),
        (
            -0.16,
            0.53,
            [0.225, 0.231, 0.219, 0.23, 0.206],
            0.014,
            [211, 215, 193],
            0.39,
            19,
        ),
        (
            0.48,
            1.23,
            [0.216, 0.196, 0.166, 0.192, 0.143],
            0.023,
            [145, 172, 165],
            0.57,
            12,
        ),
        (0.55, 1.20, [0.254, 0.246, 0.221, 0.239, 0.224], 0.017, deep, 0.45, 92),
        (
            -0.22,
            0.46,
            [0.337, 0.283, 0.276, 0.292, 0.285],
            0.034,
            [184, 200, 183],
            0.66,
            25,
        ),
        (
            -0.17,
            0.35,
            [0.342, 0.315, 0.32, 0.305, 0.312],
            0.014,
            [103, 138, 143],
            0.52,
            56,
        ),
        (0.02, 0.79, [0.352, 0.329, 0.352, 0.324, 0.298], 0.017, silver, 0.48, 15),
        (
            0.54,
            1.23,
            [0.333, 0.33, 0.303, 0.311, 0.266],
            0.022,
            [182, 194, 172],
            0.50,
            28,
        ),
        (
            0.12,
            0.95,
            [0.480, 0.444, 0.453, 0.416, 0.372],
            0.013,
            [207, 207, 181],
            0.39,
            14,
        ),
    ]
    for stroke in gestures:
        wave_wipe(p, rgb, stroke)
    # Fine broken drags follow local water movement in the transition film,
    # where a rag has picked up the undercolour of the beach.
    ripple = 0.58 * g(x * 2.9, phase * 13.7, 57) + 0.4 * g(x * 5.2, phase * 28.2, 58)
    shear = ease((ripple - 0.24) * 3.6) * (0.26 + 0.51 * sat(-0.25 + low))
    shallow = np.exp(-(((d - 0.52) / 1.7) ** 2)) * p.water_mask
    tint(rgb, [218, 214, 183], shear * shallow * 0.37)
    tint(rgb, [58, 92, 103], ease((-ripple - 0.37) * 3.1) * shallow * 0.18)
    # A returning shadow at the paper-thin advancing front, partly broken by bubbles.
    wash_mu = g(x * 7.9, y * 9.2, 23)
    hairline = np.exp(-(((d + 0.012 + 0.007 * wash_mu) / 0.014) ** 2))
    tint(rgb, [88, 93, 84], hairline * sat(0.32 + 0.23 * wash_mu) * 0.68)
    tongue = np.exp(-(((d - 0.042) / 0.102) ** 2))
    tint(rgb, [222, 220, 191], tongue * (0.29 + 0.14 * wash_mu))
    lace = foam_lace(p)
    tint(rgb, [247, 237, 205], lace * 0.89)
    rim = (np.exp(-(((d + 0.002) / 0.021) ** 2))) * sat(0.57 + 0.35 * wash_mu)
    tint(rgb, [244, 230, 198], rim * 0.79)


def transferred(p, rgb):
    g = p.grain
    u, v = p.u, p.v
    h, w = p.h, p.w
    rng = np.random.default_rng(p.p["seed"] + 99)
    small = rng.standard_normal((h, w), dtype="float32")
    mid = g(u * 364 + v * 9, v * 227 - u * 3, 100)
    pulp = g(u * 705, v * 450, 102)
    fiber = g(u * 475 + v * 117, v * 756 - u * 54, 103)
    roller = g(u * 12, v * 5, 104)
    # Compute the press contact on the paper; water-loaded ink prints more
    # continuously, with sparse pinholes. The thin ochre bed breaks at the tooth.
    wet = p.water_mask
    starved = ease(
        (small * 0.61 + mid * 0.53 + pulp * 0.49 + fiber * 0.17 - (0.61 + wet * 0.35))
        * 1.5
    )
    coverage = (1 - starved * (0.44 - 0.30 * wet)) * (
        0.952 + 0.020 * sat(roller) - 0.012 * mid
    )
    pressure = p.p["transfer_pressure"]
    coverage = sat(coverage * (0.80 + 0.22 * pressure))
    cloth = g(u * 61 + v * 4, v * 1480 + 2.7 * roller, 105)
    tint(
        rgb,
        [211, 213, 188],
        wet * ease((cloth + 0.27 * mid - 1.02) * 2) * (0.035 + 0.06 * sat(roller)),
    )
    # Plate perimeter. Minute missed corners, rolled ink and one pressed lip.
    px = np.minimum(u - p.mx, 1 - p.mx - u) * w
    py = np.minimum(v - p.my, 1 - p.my - v) * h
    jitter = (
        g(u * 85, v * 45, 109) * 1.5 + g(u * 330, v * 190, 108) * 0.91 + small * 0.50
    )
    edge = np.minimum(px, py) + jitter
    border = ease((edge + 0.7) / 1.7)
    bead = np.exp(-(((edge - 2.9) / 2.8) ** 2)) * sat(0.48 + 0.35 * mid + 0.20 * roller)
    tint(rgb, [67, 65, 58], bead * 0.51)
    lose = np.exp(-(((edge - 1.8) / 5.1) ** 2)) * ease((pulp + 0.36 * small - 0.15) * 2)
    coverage *= border * (1 - 0.86 * lose)
    paper = np.zeros_like(rgb) + p.paper
    grain = 0.97 * small + 0.98 * mid + 0.65 * pulp + 0.45 * roller
    paper += grain[..., None]
    # Ink is worked in reversed plate coordinates, and pressure-printed back.
    reverse_plate = rgb[:, ::-1, :]
    transfer = (reverse_plate - paper[:, ::-1, :]) * coverage[:, ::-1, None]
    return paper + transfer[:, ::-1, :]


def painting(p):
    p.grain = Grain(p.p["seed"])
    x, y, g = p.x, p.y, p.grain
    p.distance = (
        p.d
        + 0.040 * g(x * 5.8, y * 5.1, 40)
        + 0.018 * g(x * 19, y * 16.3, 42)
        + 0.009 * g(x * 52, y * 48, 43)
    )
    p.water_mask = ease((p.distance + 0.009) / 0.019)
    rgb = ground_ink(p)
    sand_grit(p, rgb)
    press_feet(p, rgb)
    moving_sheet(p, rgb)
    return transferred(p, rgb)
