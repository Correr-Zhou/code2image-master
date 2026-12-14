"""Shelter at 03:10. Shared world-space assembly in metres. The street is +Y."""

import numpy as np

from geometry import Scene
from courier import courier
from shop import canopy, door, lamp, pipe_and_planter, roll_shutter
from weather import rain


def build(cfg):
    s = Scene()
    M = s.material
    m = dict(
        wall=M("b1a58e", 0.91, kind=2),
        skirt=M("78807d", 0.84, kind=2),
        slat=M("527575", 0.53, 0.24, 0.056, kind=8),
        rail=M("304347", 0.54, 0.34, 0.085),
        metal=M("5a6b68", 0.46, 0.53, 0.106),
        dark=M("253b3e", 0.63, 0.18, 0.05),
        brass=M("ac956e", 0.48, 0.52, 0.13),
        alloy=M("c5c0ae", 0.45, 0.53, 0.15),
        door=M("4a6360", 0.65, kind=8),
        glass=M("253b42", 0.285, 0.29, 0.53, kind=9),
        canvas=M("507e78", 0.93, kind=3),
        selvedge=M("73958b", 0.91, kind=3),
        binding=M("bdb79c", 0.93, kind=3),
        hem=M("6a8b81", 0.89, kind=3),
        pipe=M("546f70", 0.61, 0.32, 0.13, kind=8),
        opal=M("f6cf95", 0.6, emit=1.22, kind=10),
    )
    s.group = "street"
    s.box((0, 0, -0.075), (100, 100, 0.15), M("78817f", 0.89, kind=1))
    s.group = "mineral facade"
    s.box((0, -0.35, 2), (36, 0.50, 5), m["wall"])
    # Stone base course. Thin mortared joints follow the continuous shop wall.
    for x in np.arange(-9.9, 9.91, 0.89):
        s.rounded((x, -0.028, 0.095), (0.884, 0.18, 0.19), m["skirt"], 0.005, 0.004, 2)
    roll_shutter(s, m)
    door(s, m)
    canopy(s, cfg, m)
    lamp(s, m)
    pipe_and_planter(s, m)
    courier(s, cfg)
    rain(s, cfg)
    warm = np.array([2.62, 1.62, 0.81]) * cfg["lamp_strength"]
    s.lights = [
        [[0.59, 0.98, 1.64], [0.61, 0.52, 0.56], warm],
        [
            [0.984, 0.242, 1.53],
            [0.165, 0.10, 0.25],
            np.array([0.27, 0.13, 0.045]) * cfg["lamp_strength"],
        ],
        [[-3.8, 4.8, 5.3], [3.1, 2.1, 1.1], [3.8, 7.6, 13.0]],
        [[3.85, 4.9, 3.1], [3.0, 1.75, 1.12], [1.63, 2.90, 3.88]],
    ]
    return s
