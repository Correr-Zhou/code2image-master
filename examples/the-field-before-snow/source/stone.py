"""Individual bedded and coping stones laid along the curved double-faced wall."""

import math
import random
import numpy as np
from geometry import wall_x, wall_height, wall_spans
from plate import blend


def masonry(plate, cam, near, seed, detail=True):
    rng = random.Random(seed + int(near) * 335)
    ya, yb = wall_spans()[0 if near else 1]
    if near:
        yb -= 0.13

    def pos(y, s, z):
        # A little batter in the wall as it rises.
        return (wall_x(y) + s * (1.13 - 0.18 * z), y, wall_height(y) * z)

    def surface(world_points, col):
        plate.poly(cam.project(world_points), col)

    # Dark core only in the interstices.
    for y in np.arange(ya, yb, 0.16)[::-1]:
        e = min(y + 0.168, yb)
        surface(
            [
                pos(t, s, z)
                for t, s, z in [
                    (y, -0.205, 0),
                    (e, -0.205, 0),
                    (e, -0.205, 0.91),
                    (y, -0.205, 0.91),
                ]
            ],
            (91, 98, 93),
        )
    stones = []
    for row, (bottom, top, typical) in enumerate(
        [
            (0, 0.21, 0.71),
            (0.20, 0.43, 0.61),
            (0.42, 0.62, 0.75),
            (0.61, 0.79, 0.72),
            (0.78, 1.00, 0.39),
        ]
    ):
        y = ya

        def bed(t, z):
            return (
                z
                + 0.032 * math.sin(4 * t + z * 3)
                + 0.025 * math.sin(8.7 * t + z * 2)
                + 0.018 * math.sin(2.8 * t - z * 3)
            )

        while y < yb - 0.008:
            length = typical * rng.uniform(0.56, 1.57)
            e = min(yb, y + length)
            if yb - e < 0.19:
                e = yb
            width = rng.uniform(0.196, 0.248)
            cap = row == 4
            y0, y1 = y + 0.004, e - 0.004
            lower = bottom + rng.uniform(-0.009, 0.012)
            upper = top + rng.uniform(-0.015, 0.025)
            if cap:
                upper += rng.uniform(-0.06, 0.06)
            if cap and near and abs(e - yb) < 0.006:
                upper += 0.175
            corners = [
                (y0, bed(y0, lower) + 0.036),
                (y0 + rng.uniform(0.015, 0.05), bed(y0, upper) - 0.034),
                (y0 + (e - y) * 0.18, bed(y0, upper)),
                (e - (e - y) * 0.18, bed(e, upper) + 0.009),
                (y1, bed(e, upper) - 0.036),
                (y1, bed(e, lower) + 0.026),
                (e - (e - y) * 0.23, bed(e, lower)),
                (y0 + (e - y) * 0.15, bed(y0, lower) - 0.009),
            ]
            side = [pos(t, -width, z) for t, z in corners]
            outer = [pos(t, width, z + 0.012) for t, z in corners]
            if cap and near and abs(e - yb) < 0.006:
                # Highest at the inner back corner. Pitch the same cap down
                # toward both the camera and the far side of the wall.
                for facepts, drop in ((side, 0.0), (outer, 0.245)):
                    for ix in (1, 2, 3, 4):
                        a, b, c = facepts[ix]
                        along = np.clip((e - corners[ix][0]) / (e - y), 0, 1)
                        dz = 0.235 * along + drop
                        facepts[ix] = (a, b, max(wall_height(b) * (lower + 0.075), c - dz))
            polygons = [
                (side, "face"),
                (
                    [side[1], side[2], side[3], side[4], outer[4], outer[3], outer[2], outer[1]],
                    "top",
                ),
                ([side[0], side[1], outer[1], outer[0]], "end"),
            ]
            if not near and abs(y - ya) < 0.006:
                polygons.append(([side[0], side[1], side[2], outer[2], outer[1], outer[0]], "end"))
            tone = rng.choice(
                [
                    (136, 143, 132),
                    (153, 155, 140),
                    (124, 137, 135),
                    (150, 146, 129),
                    (162, 156, 137),
                    (122, 126, 119),
                    (146, 151, 141),
                ]
            )
            if y > 5:
                tone = blend(tone, (168, 171, 150), min(0.65, (y - 5) / 25))
            faces = sorted(
                polygons, key=lambda t: -np.mean((np.array(t[0]) - cam.eye) @ cam.forward)
            )
            distance = np.mean((np.array(side) - cam.eye) @ cam.forward)
            stones.append((distance, row, faces, tone, corners, width, rng.randrange(1 << 24)))
            y = e
    for depth, row, faces, tone, corners, width, subseed in sorted(
        stones, key=lambda t: (-t[0], t[1])
    ):
        rr = random.Random(subseed)
        for pts, face in faces:
            c = (
                tone
                if face == "face"
                else (
                    blend(tone, (215, 208, 179), 0.40)
                    if face == "top"
                    else blend(tone, (71, 80, 80), 0.18)
                )
            )
            surface(pts, c)
            if not detail or face != "face":
                continue
            t0, t1 = corners[0][0], corners[5][0]
            z0 = corners[6][1]
            z1 = corners[2][1]
            # Slate cleavage, a rubbed lip, cracks and occasional islands of lichen.
            for j in range(rr.randint(8, 26)):
                u = rr.uniform(0.06, 0.84)
                v = rr.uniform(0.18, 0.81)
                nd = rr.uniform(0.025, 0.19)
                t = t0 + (t1 - t0) * u
                z = z0 + (z1 - z0) * v
                pt = [
                    pos(t, -width, z),
                    pos(t + nd * (t1 - t0), -width, z + rr.uniform(-0.011, 0.013)),
                ]
                plate.line(
                    cam.project(pt),
                    blend(c, rr.choice([(78, 88, 86), (220, 209, 175)]), rr.uniform(0.12, 0.50)),
                    rr.uniform(0.35, 1.25) * min(1.4, 16 / depth),
                )
            # The broken, sheltered underside gives the rubble a bearing edge.
            if rr.random() < 0.82:
                u = rr.uniform(0.13, 0.51)
                p0 = pos(t0 + (t1 - t0) * u, -width, z0 + 0.010)
                p1 = pos(t0 + (t1 - t0) * min(0.83, u + 0.22), -width, z0 + 0.007)
                plate.brush(
                    cam.project([p0, p1]),
                    [rr.uniform(0.85, 1.7), 0.21],
                    blend(c, (55, 68, 70), 0.55),
                )
            if rr.random() < 0.42:
                tt = t0 + (t1 - t0) * rr.uniform(0.32, 0.68)
                zz = z0 + (z1 - z0) * rr.uniform(0.28, 0.64)
                line = [
                    pos(tt, -width, zz),
                    pos(tt + 0.07 * (t1 - t0), -width, zz + 0.012),
                    pos(tt + 0.12 * (t1 - t0), -width, zz + 0.010),
                    pos(tt + 0.20 * (t1 - t0), -width, zz + 0.032),
                ]
                plate.brush(
                    cam.project(line), [0.32, 0.78, 0.63, 0.13], blend(c, (62, 74, 72), 0.48)
                )
            if rr.random() < 0.46:
                lp = [pos(t, -width, z - 0.012) for t, z in corners[1:4]]
                plate.line(
                    cam.project(lp), blend(c, (223, 222, 192), 0.52), max(0.46, 0.92 * 15 / depth)
                )
