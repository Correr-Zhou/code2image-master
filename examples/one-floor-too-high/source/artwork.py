"""One Floor Too High. Original vector illustration and fixed publication composition."""

from drawing import *
from interior import Stairwell
from characters import draw
from fittings import doors, sash, bicycle
import sys

pal = P["palette"]


class Apartment(Stairwell):
    def door(self, x, z, opened):
        grp(
            "resident-doorway" if opened else "upper-doorway",
            self.vertical(x, self.rear, z),
        )
        doors(opened)
        end()

    def wall_shadow(self, pts, front, back, color):
        # Parallel rays from the projecting sill/cornice to the vertical receiver.
        L = P["sun_ray"]
        t = (back - front) / L[1]
        self.projpoly([(x + L[0] * t, back, z + L[2] * t) for x, z in pts], color, "none")

    def backdrop(self):
        R = self.rear
        a, b, h = self.left, self.right, self.high
        grp("plaster-and-dado")
        box(0, 0, 1200, 675, pal["wall"], "none")
        # Fine high molding defines the ceiling of the double-height stair hall.
        self.projpoly(
            [(-18, R, 4.65), (18, R, 4.65), (18, R, 4.84), (-18, R, 4.84)],
            "#e1d1b3",
            "#9c9b82",
            0.9,
        )
        for z, col, w in [(4.62, "#c2b69b", 1), (4.68, "#f4e6c4", 2.6)]:
            self.projline([(-18, R, z), (18, R, z)], col, w)
        # A shallow return at the left and a small zone of shade below the window.
        self.projpoly(
            [(-4, R, 4.63), (-0.83, R, 4.63), (-0.83, R, 0), (-4, R, 0)],
            "#e5d6b9",
            "none",
        )
        self.projline([(-0.83, R, 4.63), (-0.83, R, 0)], "#b5b39a", 1.1)
        self.projpoly(
            [
                (-15, R, -5),
                (18, R, -5),
                (18, R, h + 0.97),
                (b, R, h + 0.97),
                (a, R, 0.97),
                (-15, R, 0.97),
            ],
            pal["dado"],
            "none",
        )
        for off, c, w in [
            (0.97, "#607e76", 1.5),
            (0.943, "#cad3b7", 2.8),
            (0.906, "#83a497", 1),
        ]:
            self.projline([(-15, R, off), (a, R, off), (b, R, h + off), (18, R, h + off)], c, w)
        # Skirting follows the wall side of each landing and the sawtooth on the ascending run.
        self.projpoly(
            [
                (-10, R, 0),
                (a, R, 0),
                (b, R, h),
                (17, R, h),
                (17, R, h + 0.13),
                (b, R, h + 0.13),
                (a, R, 0.13),
                (-10, R, 0.13),
            ],
            "#809e8e",
            "#738b79",
            1.05,
        )
        self.projline(
            [(-10, R, 0.13), (a, R, 0.13), (b, R, h + 0.13), (18, R, h + 0.13)],
            "#c2c7a7",
            2.3,
        )
        end()
        self.wall_shadow(
            [(-0.30, 2.64), (1.24, 2.64), (1.24, 2.55), (-0.30, 2.55)],
            R - 0.077,
            R,
            "#d8c7a7",
        )
        grp("arched-stair-window", self.vertical(0.46, R, 2.62))
        sash()
        end()
        # The lower bay is marked by a projecting cornice above the apartment's lintel.
        x = 1.29
        z = 2.31
        j = R - 0.105
        ray = P["sun_ray"]
        d = (R - j) / ray[1]
        self.projpoly(
            [
                (-5, R, z + 0.12),
                (x, R, z + 0.12),
                (x + d * ray[0], R, z + 0.12 + d * ray[2]),
                (x + d * ray[0], R, z + d * ray[2]),
                (-5, R, z + d * ray[2]),
            ],
            "#dfcfb0",
            "none",
        )
        self.projpoly(
            [(-10, R, z), (x, R, z), (x, j, z + 0.034), (-10, j, z + 0.034)],
            "#bab598",
            ink,
            1.15,
        )
        self.projpoly(
            [
                (-10, j, z + 0.034),
                (x, j, z + 0.034),
                (x, j, z + 0.15),
                (-10, j, z + 0.15),
            ],
            "#dfceb0",
            ink,
            1.2,
        )
        self.projpoly(
            [(x, R, z), (x, j, z + 0.034), (x, j, z + 0.15), (x, R, z + 0.13)],
            "#c2b496",
            ink,
            1.1,
        )
        self.projline([(-6, j, z + 0.105), (x, j, z + 0.105)], "#f5e3bd", 2.1)
        self.door(0.51, 0, True)
        self.door(b + 1.73, h, False)
        # Bell sits just before the door frame. The small round button remains separate from the hand.
        x = self.courier[0] + 0.506
        grp("doorbell", self.vertical(x, R, h + 1.606))
        path("M-3,-5 Q0,-7 3,-5 V4 Q0,6 -3,4 Z", "#c4a673", ink, 1.05)
        oval(0, -1, 1.8, 1.8, "#f9e7b6", ink, 0.8)
        oval(0, 3, 0.5, 0.45, "#6d6955", "none")
        end()
        # Opal glass wall lamp, on a short brass swan-neck.
        grp("stair-light", self.vertical(3.74, R, 3.65))
        path("M-2,12 Q4,10 6,14 L6,23 Q3,27 -1,23 Z", "#b7a17d", ink, 1.15)
        path("M2,18 Q-11,19 -10,6", "none", ink, 4.2)
        path("M2,18 Q-11,19 -10,6", "none", "#c3a77d", 2.1)
        path("M-16,4 Q-17,8 -13,10 Q-8,12 -4,7 L-4,4 Z", "#c2aa7c", ink, 1.15)
        path(
            "M-16,4 Q-24,0 -23,-9 Q-23,-21 -11,-22 Q1,-23 3,-12 Q6,-3 -4,4 Z",
            "#f8ebce",
            ink,
            1.25,
        )
        path("M-19,-11 Q-18,-17 -12,-18", "none", "#fff8e6", 1.75)
        line([(-16, 4), (-4, 4)], "#8d8b71", 1)
        end()

    def mat(self, x, y, z, w, d):
        grp(
            "threshold-mat-" + str(round(z)),
            self.plane((x, y, z), (0.01, 0, 0), (0, -0.01, 0)),
        )
        box(-w * 0.5, 0, w, d, "#a99271", ink, 1.05)
        box(-w * 0.5 + 2.5, 2.2, w - 5, d - 4.4, "none", "#756c59", 1.5)
        for i in range(6, int(d) - 4, 4):
            line([(-w * 0.5 + 4, i), (w * 0.5 - 4, i)], "#bfaa85", 1.5)
        for s in [-1, 1]:
            for q in range(3, int(w) - 3, 3):
                yy = d if s == 1 else 0
                line(
                    [(-w / 2 + q, yy), (-w / 2 + q + 0.7, yy + s * 1.5)],
                    "#796d57",
                    0.65,
                )
        end()

    def lower_floor(self):
        a, b, h = self.left, self.right, self.high
        r = self.rear
        self.projpoly([(-15, -9, 0), (18, -9, 0), (18, r, 0), (-15, r, 0)], "#e3c6a2")
        # Small clipped corners and square insets repeat on a single horizontal tile grid.
        grp("hall-tiles")
        s = 0.55
        corner = 0.055
        for i in range(-5, 21):
            for j in range(0, 13):
                x = i * s + 0.07
                y = r - j * s
                if y > r + 0.001:
                    continue
                col = ("#d3b594", "#d8bb98", "#d8be9d", "#cfb492")[(i + 2 * j) % 4]
                self.projpoly(
                    [
                        (x + corner, y, 0),
                        (x + s - corner, y, 0),
                        (x + s, y - corner, 0),
                        (x + s, y - s + corner, 0),
                        (x + s - corner, y - s, 0),
                        (x + corner, y - s, 0),
                        (x, y - s + corner, 0),
                        (x, y - corner, 0),
                    ],
                    col,
                    "#b29e84",
                    0.69,
                )
                self.projpoly(
                    [
                        (x, y - corner, 0),
                        (x + corner, y, 0),
                        (x, y + corner, 0),
                        (x - corner, y, 0),
                    ],
                    "#8f9481",
                    "none",
                )
        end()
        # Lower passage remains visibly continuous behind the open iron stair.
        self.projpoly(
            [(a, r, 0), (b, r, h - 0.22), (18, r, h - 0.22), (18, r, 0)],
            "#bdc2ad",
            "none",
        )
        self.projpoly(
            [(a + 0.25, r, 0), (18, r, 0), (18, r, 0.145), (a + 0.25, r, 0.145)],
            "#9ba797",
            "#7b8b7c",
            0.95,
        )
        self.projline([(a + 0.31, r, 0.16), (18, r, 0.16)], "#d7d3b8", 1.5)
        self.mat(0.51, r - 0.02, 0.006, 109, 51)
        # The service pipes share vertical collars and turn into the wall beneath the stringer.
        grp("service-risers", self.vertical(8.42, r, 0.04))
        for x, w in [(0, 6.2), (11, 4.8)]:
            path(
                f"M{x},0 V-192 Q{x},-198 {x+5},-199 L{x+18},-202",
                "none",
                "#808f80",
                w + 1.7,
            )
            path(f"M{x},0 V-192 Q{x},-198 {x+5},-199 L{x+18},-202", "none", "#abb2a0", w)
            for y in [-23, -92, -163]:
                box(x - w * 0.65, y, w * 1.3, 3.6, "#b9b9a1", "#788775", 0.7)
        end()
        # Louvred vent, set low behind the parked bicycle.
        grp("vent", self.vertical(4.62, r, 0.25))
        box(-24, -16, 48, 19, "#a5af9d", "#7f8a7c", 1.0)
        box(-21, -13, 42, 13, "#828f80", "#8e9a88", 0.8)
        for y in [-10, -7, -4]:
            line([(-18, y), (18, y)], "#c2c4ab", 1.25)
        end()
        bx, by = 5.53, 0.70
        for off in [0, 1.13]:
            self.projpoly(
                [
                    (
                        bx + off + 0.17 * cos(tau * i / 24),
                        by + 0.06 * sin(tau * i / 24),
                        0.002,
                    )
                    for i in range(24)
                ],
                "#b1a487",
                "none",
            )
        grp("parked-bicycle", self.vertical(bx, by, 0.012))
        bicycle()
        end()

    def court(self, i):
        x = self.left + i * self.run
        z = (i + 1) * self.rise
        return x, z

    def steps(self):
        r, f = self.rear, self.front
        a, b, h = self.left, self.right, self.high
        grp("stair-flight")
        self.projpoly([(a, f, 0), (b, f, h), (b, r, h), (a, r, 0)], "#d6c19e", ink, 1.2)
        for i in reversed(range(self.count)):
            x, z = self.court(i)
            e = x + self.run
            self.projpoly(
                [(x, r, z), (x, f, z), (x, f, z - self.rise), (x, r, z - self.rise)],
                ("#c6a586", "#c7a789", "#caae8f")[i % 3],
                ink,
                1.08,
            )
            self.projpoly([(x, r, z), (e, r, z), (e, f, z), (x, f, z)], "#ebd3ae", ink, 1.05)
            # Restrict the short shadow of the ironwork to its receiving tread.
            verts = [self.p(*p) for p in [(x, r, z), (e, r, z), (e, f, z), (x, f, z)]]
            parts.append(
                f'<defs><clipPath id="tread-{i}"><polygon points="'
                + " ".join(xy(p) for p in verts)
                + '"/></clipPath></defs><g clip-path="url(#tread-'
                + str(i)
                + ')">'
            )
            L = P["sun_ray"]
            y = f - 0.075

            def cast(xx, zz):
                d = zz - z
                return (xx + L[0] * d, y + L[1] * d, z + 0.001)

            long = [cast(a, 0.77), cast(b, h + 0.77)]
            self.projline(long, "#c7b798", 5.3)
            for j in range(max(0, i - 4), i + 1, 1):
                xx = a + j * self.run
                self.projline(
                    [cast(xx, max(z, j * self.rise)), cast(xx, j * self.rise + 0.77)],
                    "#bfb397",
                    2.1,
                )
            end()
            # Limestone bullnose, fillet and timber-colored ends.
            self.projpoly(
                [
                    (x - 0.014, r, z + 0.006),
                    (x + 0.022, r, z + 0.006),
                    (x + 0.022, f - 0.018, z + 0.006),
                    (x - 0.014, f - 0.018, z + 0.006),
                ],
                "#f3dfb9",
                ink,
                0.78,
            )
            self.projpoly(
                [
                    (x - 0.014, r, z + 0.006),
                    (x - 0.014, f - 0.018, z + 0.006),
                    (x - 0.014, f - 0.018, z - 0.026),
                    (x - 0.014, r, z - 0.026),
                ],
                "#dfc19c",
                ink,
                0.78,
            )
            self.projpoly(
                [
                    (x - 0.014, f - 0.018, z + 0.006),
                    (e, f - 0.018, z + 0.006),
                    (e, f - 0.018, z - 0.04),
                    (x - 0.014, f - 0.018, z - 0.04),
                ],
                "#d5b894",
                ink,
                0.86,
            )
            self.projpoly(
                [
                    (x, f, z - 0.04),
                    (e, f, z - 0.04),
                    (e, f, z - self.rise - 0.01),
                    (x, f, z - self.rise - 0.01),
                ],
                "#c7ad8c",
                ink,
                1,
            )
        # The solid side board follows its continuous lower re-entrant edge.
        self.projpoly(
            [
                (a - 0.05, f - 0.03, 0.025),
                (b, f - 0.03, h),
                (17, f - 0.03, h),
                (17, f - 0.03, h - 0.195),
                (b, f - 0.03, h - 0.195),
                (a - 0.05, f - 0.03, -0.17),
            ],
            "#c6af8f",
            ink,
            1.25,
        )
        self.projline(
            [
                (a - 0.045, f - 0.036, -0.135),
                (b, f - 0.036, h - 0.157),
                (17, f - 0.036, h - 0.157),
            ],
            "#e8d1ad",
            2.5,
        )
        self.projline(
            [
                (a - 0.045, f - 0.036, -0.164),
                (b, f - 0.036, h - 0.19),
                (17, f - 0.036, h - 0.19),
            ],
            "#8e8875",
            1,
        )
        self.projpoly([(b, r, h), (18, r, h), (18, f, h), (b, f, h)], "#dfc6a2", ink, 1.15)
        for y in [0.18, 0.84]:
            self.projline([(b, y, h), (11, y, h)], "#b8a88e", 0.85)
        for x in [6.75, 7.76, 8.77]:
            self.projline([(x, r, h), (x, f, h)], "#b8a88e", 0.85)
        self.mat(b + 1.73, r - 0.025, h + 0.006, 109, 57)
        end()

    def rail(self):
        f = self.front - 0.078
        a = self.left
        b = self.right
        h = self.high
        grp("iron-and-oak-balustrade")

        def post(x, z0, z1, newel):
            xx, yy = self.p(x, f, z0)
            s = self.scale * 0.01
            H = (z1 - z0) * 100
            grp(
                "post-" + fmt(x),
                f"translate({fmt(xx)} {fmt(yy)}) scale({fmt(s)} {fmt(s*self.ce)})",
            )
            col = pal["iron"]
            if newel:
                pts = [
                    (-4.4, 0),
                    (-4.4, -3),
                    (-3, -4),
                    (-2.5, -11),
                    (-3.5, -13),
                    (-2.6, -16),
                    (-2.2, -H + 22),
                    (-3.5, -H + 18),
                    (-3.5, -H + 14),
                    (-2.8, -H + 13),
                    (-2.7, -H + 6),
                    (-4.3, -H + 4),
                    (-3.4, -H),
                ]
                poly(pts + [(-x, y) for x, y in reversed(pts)], col, ink, 1.1)
                for y, w in [(-3, 8), (-12, 6), (-H + 15, 7), (-H + 4, 7)]:
                    line([(-w / 2, y), (w / 2, y)], "#9da99b", 1.1)
            else:
                pts = [
                    (-1.55, 0),
                    (-1.55, -11),
                    (-2.1, -15),
                    (-1.35, -20),
                    (-1.25, -H * 0.47),
                    (-2.55, -H * 0.55),
                    (-1.25, -H * 0.63),
                    (-1.25, -H),
                ]
                poly(pts + [(-x, y) for x, y in reversed(pts)], "#627e77", ink, 0.88)
                box(-2.3, -H * 0.55, 4.6, 1.9, "#9ba794", ink, 0.62)
            end()

        # Lower guard rod at an offset from the stair pitch, visible through the balusters.
        p = [(a, f, 0.24), (b, f, h + 0.24), (14, f, h + 0.24)]
        self.projline(p, "#516b65", 2.35)
        for i in range(1, self.count):
            x = a + i * self.run
            z = i * self.rise
            post(x, z + 0.026, z + 0.775, False)
        for i in range(1, 8):
            post(b + i * 0.70, h, h + 0.775, i % 2 == 0)
        post(a, 0.015, 0.79, True)
        post(b, h - 0.004, h + 0.79, True)
        # The handrail rounds over into the horizontal landing. Continue both contours through the bend.
        pts = [
            (a - 0.095, f, 0.745),
            (a - 0.045, f, 0.755),
            (b - 0.035, f, h + 0.765),
            (b + 0.025, f, h + 0.782),
            (15, f, h + 0.782),
        ]
        self.projline(pts, ink, 8.7)
        self.projline(pts, pal["oak"], 6.2)
        self.projline([(x, y, z + 0.011) for x, y, z in pts], "#d7ac79", 1.35)
        # A turned cap on the lower newel, beyond the handrail end.
        xx, yy = self.p(a - 0.088, f, 0.756)
        oval(xx, yy - 1, 4.7, 4.65, "#b88a60", ink, 1.1)
        end()


if __name__ == "__main__":
    Apartment(P["camera"]).render(
        sys.argv[1] if len(sys.argv) > 1 else "one-floor-too-high.svg", draw
    )
