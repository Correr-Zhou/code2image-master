"""Neck-end carving, string attachments, saddle and ebony fittings."""

import numpy as np
from cello import path3, curve


def finishing(c):
    m = c.m
    # The volute is a modeled transverse scroll. Each cheek rises as it winds
    # toward the eye; a swept channel articulates the spiral at normal size.
    m.part("scroll")
    theta = np.linspace(0, 2 * np.pi, 97)
    centre = np.array([0.0, 117.15, 14.45])

    def cheek(s, t, sgn):
        s, t = np.broadcast_arrays(s, t)
        radius = 3.15 * s
        # The eye is eccentric within the sweep of the outer turn. Two
        # declining terraces catch the raking light around each side.
        phase = 2 * np.pi * (1.6 * (1 - s)) - t
        relief = (0.5 + 0.5 * np.cos(phase)) ** 3
        x = sgn * (0.62 + 2.59 * (1 - s) ** 0.72 + 0.40 * relief)
        y = centre[1] + radius * np.cos(t) - 1.55 * (1 - s)
        z = centre[2] + radius * (0.94 + 0.06 * np.cos(t)) * np.sin(t) + 1.15 * (1 - s)
        return path3(x, y, z)

    m.part("scroll")
    for sgn in (-1, 1):
        g = cheek(np.linspace(0.008, 1, 76)[:, None], theta[None, :], sgn)
        m.surface(g)
        m.line(g[-1], "neck", 1.22, 0.91)
        for phase, weight in [(0, 1.65), (0.33, 0.82)]:
            radius = np.linspace(0.986, 0.125, 219)
            angle = 2 * np.pi * 1.6 * (1 - radius) + phase
            m.line(
                cheek(radius, angle, sgn), "rim" if phase == 0 else "neck", weight, 1.08
            )
        for k in range(0, 96, 12):
            m.line(g[:, k], "neck", 0.80, 0.75)
        for r in [0.105, 0.17]:
            m.line(cheek(r, theta, sgn), "rim" if r < 0.11 else "neck", 1.02, 1.0)
    u = np.linspace(-1, 1, 39)
    left = cheek(1, theta, -1)
    right = cheek(1, theta, 1)
    broad = left[None, :, :] + (right - left)[None, :, :] * (u[:, None, None] + 1) / 2
    flutes = -0.44 * np.sin(np.pi * u) ** 2
    broad[:, :, 1] += flutes[:, None] * np.cos(theta)
    broad[:, :, 2] += flutes[:, None] * np.sin(theta)
    m.surface(broad)
    for k in (0, 9, 19, 29, 38):
        m.line(broad[k], "neck", 1.08, 0.87)
    for k in range(0, 96, 12):
        m.line(broad[:, k], "neck", 0.78, 0.77)
    # A hollow, curved channel in the pegbox runs between the two cheeks.
    m.part("pegbox")
    t = np.linspace(0, 1, 61)
    y = 103.6 + 12.6 * t
    z = 19.9 - 6.4 * np.sin(t * np.pi * 0.71)
    x = 1.34 + 0.38 * t
    floor = np.stack([path3(-x, y, z - 2.25), path3(x, y, z - 2.25)])
    m.surface(floor)
    m.line(floor[0], "neck", 0.8, 0.76)
    m.line(floor[1], "neck", 0.8, 0.76)
    for k in range(5, 61, 7):
        m.line(floor[:, k], "neck", 0.78, 0.72)
    # The nut is a shallow radiused stop, perpendicular to the string group.
    m.part("nut")
    uv = np.linspace(-1, 1, 45)
    rows = [
        path3(1.66 * uv, y, 20.47 - 0.48 * uv**2 + h)
        for y, h in [(103.17, -0.2), (103.29, 0), (103.64, 0.016), (103.77, -0.18)]
    ]
    m.surface(np.array(rows))
    for i in [0, 1, 3]:
        m.line(rows[i], "seam", 1.02 if i == 1 else 0.77, 0.95)
    # Tailpiece fret, string balls sunk into keyholes, and colored silk binding.
    m.part("tailpiece")
    tw = np.linspace(-1, 1, 65)
    fret = np.array(
        [
            c.tail(t, tw) + [0, 0, z]
            for t, z in [(0.960, 0.03), (0.968, 0.16), (0.981, 0.18), (0.989, 0.04)]
        ]
    )
    m.surface(fret)
    m.line(fret[2], "seam", 1.14)
    m.line(fret[0], "neck", 0.82)
    for i, x in enumerate(np.linspace(-2.73, 2.73, 4)):
        # Each keyhole is an elliptical lip following the crown of the tailpiece.
        ang = np.linspace(0, 2 * np.pi, 43)
        t = 0.914 + 0.013 * np.sin(ang)
        u = (x * 0.98 + 0.19 * np.cos(ang)) / 3.42
        hole = c.tail(t, u) + [0, 0, 0.05]
        m.line(hole, "seam", 1.02, 0.86)
        term = c.tail(0.916, x * 0.98 / 3.42) + [0, 0, 0.08]
        j = c.tail(0.988, x / 3.45) + [0, 0, 0.11]
        m.line([term, j], "wire", 1.06)
        # Silk wraps and alternating peg windings explain how each line is held.
        b = c.string_contacts[i]
        axis = (b - j) / np.linalg.norm(b - j)
        v = np.cross(axis, [0, 0, 1])
        v /= np.linalg.norm(v)
        w = np.cross(axis, v)
        T = np.linspace(0, 1, 181)
        braid = (
            j
            + axis * T[:, None] * 1.65
            + 0.085
            * (
                v * np.cos(T[:, None] * np.pi * 32)
                + w * np.sin(T[:, None] * np.pi * 32)
            )
        )
        m.line(braid, "binding" + str(i), 1.10, 1)
        tpeg = 0.16 + i * 0.20
        centre = np.array(
            [0, 103.6 + 12.6 * tpeg, 19.3 - 6.4 * np.sin(tpeg * np.pi * 0.71)]
        )
        T = np.linspace(0, 1, 101)
        coil = centre + path3(
            -0.64 + 1.27 * T,
            0.416 * np.sin(T * 10 * np.pi),
            0.416 * np.cos(T * 10 * np.pi),
        )
        m.line(coil, "binding" + str(i), 0.90, 0.92)
    # Ebony saddle at the bottom block; the loop is carried above it.
    m.part("saddle")
    u = np.linspace(-1, 1, 37)
    rows = np.array(
        [
            path3(2.22 * u, y, z - 0.12 * u * u)
            for y, z in [
                (-0.38, c.rib + 0.05),
                (-0.24, c.rib + 0.58),
                (0.10, c.rib + 0.81),
                (0.42, c.rib + 0.48),
            ]
        ]
    )
    m.surface(rows)
    for r in rows:
        m.line(r, "fitting", 0.99, 0.96)
    for j in [0, 9, 18, 27, 36]:
        m.line(rows[:, j], "fitting", 0.83, 0.8)
    # A turned end-button, extending to a capped, telescoping spike.
    m.part("endpin")
    angle = np.linspace(0, 2 * np.pi, 49)
    rows = np.array(
        [
            path3(r * np.cos(angle), y, 5.8 + r * np.sin(angle))
            for y, r in [
                (-2.35, 0.52),
                (-2.25, 0.78),
                (-2.17, 0.86),
                (-1.94, 0.82),
                (-1.78, 1.08),
                (-1.54, 1.15),
                (-1.34, 0.94),
                (-1.18, 0.96),
                (-0.91, 1.28),
                (-0.66, 1.29),
                (-0.40, 1.18),
                (-0.03, 1.19),
            ]
        ]
    )
    m.surface(rows)
    for i, r in enumerate(rows):
        m.line(r, "neck" if i % 3 else "seam", 1.0 if i % 3 else 1.20)
    for k in range(0, 48, 6):
        m.line(rows[:, k], "fitting", 0.86)
    c.cylinder([0, -13.4, 5.8], [0, -12.55, 5.8], 0.35, "fitting", 0.86, 3)
