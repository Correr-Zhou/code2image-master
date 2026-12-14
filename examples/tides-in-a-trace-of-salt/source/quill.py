"""Projected silver strokes. The marks turn on each chamber, but a drawn line
has the width of the metal point even on a foreshortened surface."""

import numpy as np
from numba import njit
from geometry import TAU


@njit(cache=False)
def deposit(curves, params, levels, widths, object_id, ids, field, marks):
    H, W = ids.shape
    for row in range(curves.shape[0]):
        for k in range(curves.shape[1] - 1):
            ax, ay, z = curves[row, k]
            bx, by, z = curves[row, k + 1]
            u0, v0 = params[row, k]
            u1, v1 = params[row, k + 1]
            if min(u0, u1, v0, v1) < 0 or max(u0, u1, v0, v1) > 1:
                continue
            dx, dy = bx - ax, by - ay
            length = dx * dx + dy * dy
            if length < 0.0001:
                continue
            rad = widths[row] * 0.5
            reach = rad + 1.0
            for y in range(
                max(0, int(ay if ay < by else by) - 2),
                min(H, int(max(by, ay) + reach) + 1),
            ):
                for x in range(
                    max(0, int(ax if ax < bx else bx) - 2),
                    min(W, int(max(bx, ax) + reach) + 1),
                ):
                    if ids[y, x] != object_id:
                        continue
                    t = max(
                        0.0,
                        min(1.0, ((x + 0.5 - ax) * dx + (y + 0.5 - ay) * dy) / length),
                    )
                    du, dv = (
                        u0 + t * (u1 - u0) - field[y, x, 0],
                        v0 + t * (v1 - v0) - field[y, x, 1],
                    )
                    if abs(du) > 0.073 or abs(dv) > 0.045:
                        continue
                    dd = (
                        (x + 0.5 - ax - dx * t) ** 2 + (y + 0.5 - ay - dy * t) ** 2
                    ) ** 0.5
                    area = max(0.0, min(1.0, rad + 0.52 - dd))
                    tip = min(
                        1.0,
                        (k + t + 0.2) * 0.42,
                        (curves.shape[1] - 0.7 - k - t) * 0.42,
                    )
                    value = area * levels[row] * (0.29 + 0.71 * tip)
                    if value > marks[y, x]:
                        marks[y, x] = value


def chamber_strokes(scene, ids, field, shadow, seed):
    h, w = ids.shape
    pen = np.zeros((h, w), "f")
    rng = np.random.default_rng(seed + 3009)
    s = scene.shell
    for i, p in enumerate(scene.parts):
        if p.kind != "shell":
            continue
        r = p.data["r"]
        length = p.data["span"] * r
        # Interrupted runs echo the curve of a septum near its root, then fan
        # more gently over the nacre. Families overlap only on the recessed side.
        for family in range(2):
            count = max(
                18,
                int(
                    1.34
                    * length
                    * w
                    / scene.camera.width
                    / (3.8 if not family else 5.3)
                ),
            )
            rows = 4
            level = np.repeat(
                (np.arange(count) + rng.uniform(-0.27, 0.27, count)) / count, rows
            )
            start = np.tile(np.arange(rows) / rows, count) + rng.uniform(
                -0.16, 0.13, count * rows
            )
            distance = rng.uniform(0.15, 0.46, count * rows)
            if family:
                distance *= 0.69
            k = np.linspace(0, 1, 23)[None, :]
            t = start[:, None] + distance[:, None] * k
            phi = rng.uniform(0, TAU, (len(level), 1))
            age = s.bounds[i]
            sweep = (
                0.115 * np.sin(np.pi * t + 0.37 * level[:, None])
                - 0.09 * t**2
                + 0.019 * np.sin(7 * t + age * 0.64)
                + 0.005 * np.sin(19 * t + phi) * np.sin(np.pi * k)
            )
            if family:
                u = (
                    level[:, None]
                    + 0.32 * t
                    - 0.18
                    - sweep * 0.54
                    + 0.018 * np.sin(6 * t + age)
                )
                v = t
            elif p.data["last"]:
                # Long growth-wise marks in the adult cup; short tongues of
                # silver taper across the broad, intact light on its rim.
                u = t
                v = (
                    level[:, None]
                    - 0.095 * np.sin(3.5 * t + level[:, None] * 2)
                    + 0.074 * t
                    + 0.035 * np.sin(6 * t + 2 * level[:, None])
                )
            else:
                u = level[:, None] + sweep - 0.094
                v = t
            geom = s.surface(i, np.clip(u, 0, 1), np.clip(v, 0, 1))
            xy = scene.camera.project(geom, w, h)
            intensity = rng.uniform(0.28, 0.63, len(level))
            if family:
                intensity *= 0.71
            # Keep the metal point at the same gauge as the view widens.
            pixels_per_unit = w / scene.camera.width
            widths = rng.uniform(0.61, 1.06, len(level)) * pixels_per_unit / 360
            deposit(
                xy, np.stack([u, v], axis=-1), intensity, widths, i, ids, field, pen
            )
    mask = pen > 0
    b = field[..., 2][mask]
    dark = np.clip(
        0.29 + 0.69 * np.maximum(0, 0.95 - b) + 0.74 * shadow[mask], 0.21, 1.24
    )
    pen[mask] *= dark
    return pen
