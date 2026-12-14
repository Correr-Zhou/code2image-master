"""Shell pieces, their local cut directions and their directional reflected color."""

import numpy as np


def noise(x, y, seed):
    """Continuous value noise; absolute coordinates keep the plate independent of its crop."""

    def corner(a, b):
        m = np.sin(a * 127.1 + b * 311.7 + seed * 13.51) * 43758.5453
        return 2 * (m - np.floor(m)) - 1

    ix = np.floor(x)
    iy = np.floor(y)
    x = x - ix
    y = y - iy
    x = x * x * (3 - 2 * x)
    y = y * y * (3 - 2 * y)
    return ((1 - x) * corner(ix, iy) + x * corner(ix + 1, iy)) * (1 - y) + (
        (1 - x) * corner(ix, iy + 1) + x * corner(ix + 1, iy + 1)
    ) * y


def shell(u, v, px, py, length, width, angle, bend, value, key, settings):
    """u,v follow the heel, rim and local bend of this specific tepal."""
    phi = key * 1.53 + settings["seed"] * 0.00016
    warp = noise(u * 3, v * 1.1, key) + 0.33 * noise(u * 12, v * 3.5, key + 7)
    # Narrow side sectors describe the returned edge; one long asymmetric
    # join divides the broad blade. The last cut can cross only a side sector.
    front = 0.04 + 0.37 * np.sin(u * 2.35 + phi * 0.27) + 0.09 * u * u + 0.016 * warp
    edge = -0.67 + 0.25 * np.cos(u * 3.1 + phi * 0.29) + 0.09 * u + 0.009 * warp
    seam1 = v - front
    seam2 = v - edge
    sector = (seam1 > 0).astype(float) - (seam2 < 0).astype(float)
    nick = u - (0.69 + 0.065 * np.sin(2.5 * v + phi))
    with_nick = (sector == (-1 if key % 2 else 1)) & (length > 105) & (key % 3 != 1)
    # On the outward-turning foreground petal a shallow diagonal lap
    # reaches across the broad middle face and ends at the pre-existing cuts.
    cross = u - (0.60 + 0.19 * v + 0.08 * np.sin(v * 3.4 + 0.9) + 0.015 * warp)
    cross_region = (key == 9) & (sector == 0) & (length > 128)
    segment = (nick > 0) * with_nick + ((cross > 0) & cross_region) * 0.48
    axial = u + 0.055 * np.sin(v * 2.7 + phi) + 0.08 * v
    localkey = phi + 0.78 * sector + 1.6 * segment
    field = (0.62 + 0.15 * np.sin(localkey)) * v + (0.52 + 0.26 * np.cos(localkey)) * u
    field += (
        0.16 * np.sin(u * 3.5 + v * 0.8 + localkey)
        + 0.08 * np.sin(u * 7.8 + localkey)
        + 0.095 * warp
    )
    # A meandering local relief yields pools and islands in the mineral,
    # with the largest tide marks breaking into irregular shelves.
    reef = noise(u * 6.3 + 0.22 * v, v * 3.5 + u * 0.7, key + 39)
    contour = noise(u * 13.4 + v * 1.8, v * 6.8 + u * 0.8, key + 43)
    field += 0.13 * reef + 0.041 * contour
    agate = field * 8.6 + 0.54 * np.sin(u * 5 + phi) + localkey
    # Small steps in the growth front and wavering leaflets modulate the
    # continuous layers. Both stops at a cut are computed in the piece's coordinates.
    debris = noise(u * 8 + v * 0.9, v * 5.4, key + 5)
    flakes = noise(axial * 37, v * 13, key + 27)
    striation = field * 73 + warp * 1.5 + 0.26 * np.sin(15 * u + phi) + 0.25 * debris
    grain = np.cos(striation * 2.5 + flakes * 0.50)
    terrace = np.tanh(2.7 * np.sin(agate * 2.15 + 0.54 * debris))
    wave = np.sin(agate + 0.18 * debris)
    fine = np.sin(striation + noise(u * 40, v * 11, key + 13) * 0.4)
    firstlight = 0.5 + 0.5 * np.cos(agate * 1.38 - 0.7)
    # Brightness of the shell face under a single oblique illumination.
    theta = np.radians(angle)
    nx = 0.23 * np.sin(v * 2.1 + 0.25 * warp) + 0.14 * sector
    ny = 0.13 * np.cos(u * 2.6 + localkey)
    projected = nx * np.cos(theta - 0.80) + ny * np.sin(theta - 0.80)
    face = 187 + 29 * u + 13 * np.cos(3.4 * v + phi * 0.53) + 25 * projected
    shelf = np.clip((reef * 0.70 + contour * 0.39 + 0.23) / 0.67, 0, 1)
    layer = field * 27 + reef * 2.0 + 0.58 * contour + 0.22 * flakes
    fract = layer - np.floor(layer)
    ledge = np.exp(-(((fract - 0.12) / 0.12) ** 2))
    line = np.exp(-(((fract - 0.33) / 0.078) ** 2))
    mineral = (16 * ledge - 19 * line + 4 * flakes + 5 * grain) * (0.25 + 0.95 * shelf)
    figure = face + (
        19 * wave
        + 10 * terrace
        + 9 * debris
        + 4 * fine
        + 3 * grain
        + 2.4 * flakes
        + mineral
    )
    figure -= 11 * (0.28 + 0.72 * shelf)
    figure += (sector == -1) * (-12 + 5 * np.cos(phi)) + (segment != 0) * 7
    # The nacre's pink/cyan-violet phase changes with the local orientation
    # of each lamella. Some of the shell is neutral cream at normal incidence.
    phase = (
        agate * 0.76
        + 0.50 * reef
        + 0.34 * terrace
        + 1.72 * np.sin(localkey)
        + projected * 3.5
    )
    flash = (
        1.28
        * settings["shellFlash"]
        * (0.65 + 0.34 * np.cos(agate * 0.62 + phi))
        * (0.94 + 0.18 * terrace)
    )
    rgb = (
        np.stack(
            (
                figure + flash * (34 * np.cos(phase) + 13) + 6,
                figure + flash * (27 * np.cos(phase + 2.18) + 12),
                figure + flash * (31 * np.cos(phase - 2.06) + 18),
            ),
            axis=-1,
        )
        * value
    )
    # Deep prismatic streak followed by a short glancing highlight.
    trench = np.exp(-(((np.sin(agate * 1.34 + 0.45 * debris) + 0.10) / 0.18) ** 2))
    # Isolated colored luster reverses across a growth edge. Silver remains
    # between the islands and at the brightest areas of the mother-of-pearl.
    tidal = ledge * shelf
    rgb += tidal[..., None] * np.stack(
        [
            10 + 10 * np.cos(phase),
            10 + 14 * np.cos(phase + 2.2),
            15 + 13 * np.cos(phase - 2.1),
        ],
        axis=-1,
    )
    rgb -= trench[..., None] * np.array([10, 9, 6])
    pearl = np.maximum(0, firstlight - 0.6) * (0.42 + 0.58 * (fine * 0.5 + 0.5))
    rgb += pearl[..., None] * np.array([15, 19, 19])
    # The heel contains the warmer hinge of the cut shell.
    hinge = np.maximum(0, 1 - 3.5 * u) ** 1.6
    rgb += hinge[..., None] * np.array([6, -11, -10])
    # Lacquer between plates is hairline at delivery size. A pale cut edge
    # catches on just one bank of the kerf, fading into the surrounding shell.
    measure = np.minimum(np.abs(seam1), np.abs(seam2)) * width
    measure = np.minimum(measure, np.where(with_nick, np.abs(nick) * length, 1e5))
    measure = np.minimum(measure, np.where(cross_region, np.abs(cross) * length, 1e5))
    kerf = settings["seamWidth"] * (0.66 + 0.18 * (1 + np.sin(u * 8 + key)))
    edge_glint = np.exp(-(((measure - kerf * 1.65) / 0.48) ** 2))
    rgb += edge_glint[..., None] * np.array([16, 15, 11])
    opacity = np.clip((kerf + 0.22 - measure) / 0.78, 0, 1) * 0.94
    rgb = rgb * (1 - opacity[..., None]) + np.array([19, 25, 27]) * opacity[..., None]
    # Compress the highlights instead of clipping textured ivory to white.
    rgb = np.where(
        rgb > 234, 234 + 20 * (1 - np.exp(-np.maximum(rgb - 234, 0) / 27)), rgb
    )
    return np.uint8(np.clip(rgb, 0, 255))
