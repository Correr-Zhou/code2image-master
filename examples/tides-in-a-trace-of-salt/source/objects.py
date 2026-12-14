"""Hand-constructed rolled survey sheet and conservator's tools."""

import numpy as np
from geometry import grid, vec, patch, unit, TAU


def drawn_roll(scene):
    # A continuous spiral opens at the bottom onto the sheet on the table.
    a, d, c, r, L = scene.axis, scene.side, scene.roll_o, scene.roll_r, scene.length
    turns = 3.73
    u, v = grid(69, 441)

    def surface(u, v, extra=0):
        angle = (1 - v) * TAU * turns
        # Faintly flattened by its own weight, with axial cockling and an offset
        # telescope at the exposed end of the unevenly rolled chart.
        phase = 0.33 + 0.67 * v
        rr = r * (
            phase
            + 0.017 * np.sin(2 * angle + 1.3)
            + 0.010 * np.sin(3 * angle + u * 2)
            + 0.007 * np.sin(5 * angle - 0.8 * u)
        )
        rr += extra
        spiral = 1 - v
        along = (
            (u - 0.5) * L
            + 0.105 * spiral
            + 0.025 * np.sin(angle - 0.4)
            + 0.009 * np.sin(4 * angle)
            + 0.003 * np.sin(19 * angle)
        )
        xx = rr * np.sin(angle)
        zz = r - rr * np.cos(angle) + 0.008
        zz = np.maximum(0.012, zz)
        return c + a * along[..., None] + d * xx[..., None] + vec(0, 0, zz - r)

    p = surface(u, v)
    scene.parts.append(patch(p, u, v, "scroll", turns=turns, length=L, radius=r))
    for sign in [0, 1]:
        t, s = grid(626, 3)
        ue = t * 0 + sign
        face = surface(ue, t)
        inner = surface(ue, t, -0.007)
        xyz = face * (1 - s[..., None]) + inner * s[..., None]
        scene.parts.append(patch(xyz, t, s, "paperedge", side=sign, turns=turns))
    # The first rolled sheet ends in a small, deep pocket, open on the right.
    # Opaque cylinder well inside the roll supplies the distant inner wall.
    u, v = grid(3, 53)
    angle = TAU * v
    rr = r * 0.32
    p = (
        c
        + a * ((u - 0.5) * L * 0.94)[..., None]
        + d * (rr * np.sin(angle))[..., None]
        + vec(0, 0, -rr * np.cos(angle))
    )
    scene.parts.append(patch(p, u, v, "scrollcore"))
    # The far side recedes across the page. Its outside surface remains visible
    # along the almost end-on outer turn, where the gaps admit light.


def turned_form(scene, anchor, direction, profile, name, radial=37):
    """Lathe several distinct materials around the axis of a brush or probe."""
    axis = unit(np.array(direction, dtype=float))
    side = unit(np.cross(axis, [0.0, 0.0, 1.0]))
    normal = unit(np.cross(side, axis))
    u, v = grid(len(profile), radial)
    dx, rr = np.array(profile).T
    c = np.array(anchor) + dx[:, None] * axis
    p = c[:, None, :] + rr[:, None, None] * (
        np.cos(TAU * v)[..., None] * side + np.sin(TAU * v)[..., None] * normal
    )
    scene.parts.append(patch(p, u, v, name, extent=dx[-1] - dx[0]))


def small_brush(scene):
    # One working group to the left, parallel marks of the chart fade beneath it.
    # The end is an actual tapered bundle in a crimped ferrule, on a turned shaft.
    axis = unit(np.array(scene.brush.get("direction", [0.255, 0.967, 0.010])))
    origin = np.array([*scene.brush.get("base", [-2.25, -1.74]), 0.0])
    z = scene.sheet_z(origin) + 0.049
    origin[2] = z
    turned_form(
        scene,
        origin,
        axis,
        [
            (0, 0.010),
            (0.031, 0.025),
            (0.105, 0.033),
            (0.35, 0.038),
            (0.98, 0.045),
            (1.27, 0.049),
            (1.36, 0.042),
        ],
        "wood",
    )
    turned_form(
        scene,
        origin,
        axis,
        [
            (1.303, 0.050),
            (1.313, 0.055),
            (1.335, 0.055),
            (1.344, 0.050),
            (1.39, 0.050),
            (1.399, 0.055),
            (1.41, 0.055),
            (1.419, 0.049),
            (1.61, 0.054),
            (1.658, 0.056),
            (1.668, 0.050),
        ],
        "ferrule",
    )
    u, v = grid(65, 36)
    angle = v * TAU
    side = unit(np.cross(axis, [0, 0, 1.0]))
    normal = unit(np.cross(side, axis))
    tip = (
        origin
        + axis * (1.63 + 0.44 * u)[..., None]
        + side * (0.039 * u**1.8)[..., None]
    )
    rr = (
        0.054
        * (1 + 0.4 * np.sin(1.15 * np.pi * u))
        * np.maximum(0, 1 - u**1.85) ** 0.69
    )
    tip += normal * (-0.028 * u)[..., None]
    p = tip + rr[..., None] * (
        np.cos(angle)[..., None] * side + np.sin(angle)[..., None] * normal
    )
    scene.parts.append(patch(p, u, v, "bristle"))


def formal_geometry(scene):
    drawn_roll(scene)
    small_brush(scene)
    return scene
