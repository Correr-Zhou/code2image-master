"""Gravity, droplet flight and linked disturbance at the awning's low points."""

import math
import numpy as np
from geometry import unit, tube


def rain(s, cfg):
    s.group = "rain and runoff"
    rng = np.random.default_rng(cfg["seed"])
    lip = cfg["lip"]
    eye = np.array(cfg["camera"][0])
    streak = s.material("91acb6", 0.29, kind=6)
    drip = s.material("bfd2d0", 0.16, 0.2, 0.34, kind=7)
    bead = s.material("afcacb", 0.16, 0.12, 0.59)
    lit_bead = s.material("ceded5", 0.19, 0.11, 0.23, emit=0.81)

    def blade(start, end, width, m):
        start, end = np.asarray(start), np.asarray(end)
        right = unit(np.cross(end - start, eye - start)) * width
        mid = start * 0.65 + end * 0.35
        s.face([start, mid + right, end, mid - right], m)

    # General rain is outside the roof and includes both near and distant intervals.
    for i in range(round(1080 * cfg["rain_density"])):
        x = rng.uniform(-5.9, 5.2)
        y = rng.uniform(0.06, 4.59)
        if -3.16 < x < 1.79 and y < lip + 0.025:
            continue
        z = rng.uniform(0.009, 3.67)
        length = rng.uniform(0.023, 0.121) * (1 + 0.19 * y)
        blade(
            [x, y, z],
            [x - 0.105 * length, y + 0.032 * length, z - length],
            rng.uniform(0.0007, 0.0021),
            streak,
        )
    left, right = -3.13, 1.76
    for i in range(9):
        x = left + (i + 0.5) * (right - left) / 9
        top = 2.28 - 0.127 - 0.087
        y = lip + 0.017 + 0.014 * np.sin(np.pi + 0.3 * i)
        for dx in [-0.008, 0.0005, 0.016]:
            h = rng.uniform(0.005, 0.014)
            s.orb((x + dx, y, top - h * 0.55), (0.0038, 0.0044, h), bead, 12)
        if i in (4, 5):
            # Adjacent bays drain at different rates. Surface tension holds a short neck
            # on the lip before the free drops accelerate and their intervals open.
            reach = 0.042 if i == 4 else 0.020
            thread = (
                [x, y, top + 0.005],
                [x + 0.001, y + 0.001, top - 0.008],
                [x + 0.003, y + 0.004, top - reach],
            )
            tube(s, thread, 0.0028 if i == 4 else 0.0022, bead, 8)
            for dz, r in (
                [(0.0, 0.0048), (0.052, 0.0058), (0.149, 0.0041), (0.31, 0.0030)]
                if i == 4
                else [(0.0, 0.0073), (0.102, 0.0061), (0.281, 0.0038)]
            ):
                pos = (x + 0.003 + dz * 0.009, y + 0.004 + dz * 0.013, top - reach - dz)
                s.orb(pos, (r, r * 0.91, r * (1.38 + 2 * dz)), bead, 16)
                s.orb(
                    (pos[0] + 0.002, pos[1] + r * 0.64, pos[2] + r * 0.48),
                    (r * 0.39, r * 0.28, r * 0.36),
                    lit_bead,
                    12,
                )
        endtime = math.sqrt(2 * (top - 0.005) / 9.81)
        wind = 0.020 + 0.011 * np.cos(i)
        # A train of drops separating as velocity increases under gravity.
        for t in np.arange(0.02, endtime, 0.043) + rng.uniform(-0.007, 0.007):
            if rng.uniform() < 0.21:
                continue
            z = top - 4.905 * t * t
            dx = 0.010 * t
            dy = wind * t
            speed = 9.81 * t
            h = 0.007 + 0.006 * speed
            blade(
                [x + dx, y + dy, z],
                [x + dx + 0.001, y + dy + 0.0006, z - h],
                rng.uniform(0.0014, 0.003),
                drip,
            )
        hit = np.array([x + 0.010 * endtime, y + wind * endtime, 0.003])
        for a in rng.uniform(0, 2 * np.pi, rng.integers(3, 7)):
            v = rng.uniform(0.27, 0.68)
            t = rng.uniform(0.01, v / 7)
            pos = hit + np.array(
                [0.28 * t * np.cos(a), 0.28 * t * np.sin(a), v * t - 4.905 * t * t]
            )
            s.orb(pos, (0.0026, 0.0026, 0.0037), bead, 8)
