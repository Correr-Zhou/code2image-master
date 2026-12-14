"""Seeded graphite deposits. All textures are drawn procedurally at output size."""

from drawing import *


class Pencil(Drawing):
    def __init__(self, view, scale, settings, detail=True):
        super().__init__(view, (settings["width"], settings["height"]), scale, settings["seed"], detail)
        self.settings = settings
        rng = self.rng

        def cloud(cell):
            a = rng.normal(
                0,
                1,
                (
                    max(3, int(self.h / (cell * scale))) + 2,
                    max(3, int(self.w / (cell * scale))) + 2,
                ),
            ).astype("float32")
            return cv2.resize(a, (self.w, self.h), interpolation=cv2.INTER_CUBIC)

        self.large = cloud(82)
        self.medium = cloud(19)
        self.small = cloud(3.4)
        self.grit = rng.normal(0, 1, (self.h, self.w)).astype("float32")

    def stroke(self, p, col, width=1, curve=True, closed=False):
        q = smooth(p, closed, 5) if curve else np.asarray(p, float)
        if len(q) < 2:
            return
        if not self.formal:
            return super().stroke(q, col, width, False, closed)
        # Long contour strokes breathe at the scale of a wrist movement.
        jitter = self.rng.uniform(-0.25, 0.25, q.shape)
        q = q + jitter * min(width, 2.0)
        super().stroke(q, col, width, False, closed)

    def deposit(self, q, c, mat, angle, depth):
        s = self.scale
        xy = q * s
        x = max(0, int(xy[:, 0].min() - 3))
        y = max(0, int(xy[:, 1].min() - 3))
        X = min(self.w, int(xy[:, 0].max() + 4))
        Y = min(self.h, int(xy[:, 1].max() + 4))
        if x >= X or y >= Y:
            return
        mask = np.zeros((Y - y, X - x), np.uint8)
        cv2.fillPoly(
            mask, [np.round((xy - [x, y]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4
        )
        if min(mask.shape) < 2:
            return
        v, u = np.mgrid[y:Y, x:X].astype("float32") / s
        sl = np.s_[y:Y, x:X]
        lo = self.large[sl]
        mi = self.medium[sl]
        hi = self.small[sl]
        grain = self.grit[sl]
        dist = cv2.distanceTransform((mask > 127).astype("uint8"), cv2.DIST_L2, 3) / s
        radius = min(26, max(1.4, dist.max() * 0.85))
        if mat in ("wall", "wood", "floor", "metal", "flat"):
            shade = (u - u.mean()) / (max(6, np.ptp(u))) * 5 + (v - v.mean()) / (
                max(6, np.ptp(v))
            ) * 6
            if mat == "wall":
                shade = (
                    shade
                    + 11 * np.cos(u / 147 + v / 365)
                    - 10 * np.cos((v - u * 0.45) / 185)
                )
            if mat == "wood":
                shade = shade + 3 * np.sin(v * 1.3 + np.sin(u * 0.04) * 1.2)
        else:
            height = radius * np.sin(np.minimum(1, dist / radius) * pi / 2)
            dx = cv2.Sobel(height, cv2.CV_32F, 1, 0, ksize=3) * s / 8
            dy = cv2.Sobel(height, cv2.CV_32F, 0, 1, ksize=3) * s / 8
            # Front, upward and left-facing planes retain paper.
            light = np.asarray(self.settings["light_position"], float)
            lateral = unit(V(light[0] - 640, light[1] - 450))
            shade = -depth * (dx * lateral[0] + dy * lateral[1]) * 0.93
            shade += 4 * np.sin(u * 0.045 + v * 0.038) + 2.4 * mi
        tone = c + shade + lo * 4.6 + mi * (3.8 if mat != "hair" else 6.3) + hi * 2.9
        if mat == "wall":
            # A softly rubbed pool of light leaves the four hands a quiet ground.
            bx, by = self.settings["handoff_at_bone"]
            lightpool = np.exp(-(((u - bx) / 246) ** 2) - ((v - by - 16) / 209) ** 2)
            tone += 19 * lightpool + 5 * np.sin((u * 0.34 + v) * 0.022 + lo * 0.66)
        else:
            lightpool = 0.0
        a = np.deg2rad(angle + self.rng.uniform(-7, 7))
        normal = -u * sin(a) + v * cos(a)
        along = u * cos(a) + v * sin(a)
        bend = lo * 4.6 + mi * 1.0 + hi * 0.14 + np.sin(along * 0.027 + mi) * 1.05
        phase = self.rng.uniform(0, 2 * pi)
        wave = (np.sin((normal + bend) * 2.77 + phase) * 0.5 + 0.5) ** 5
        accents = np.clip((235 - tone) / 105, 0, 1.6)
        # The point skips across paper tooth; marks fall away between pencil passes.
        envelope = np.clip(
            0.55 + 0.43 * mi + 0.24 * lo + 0.32 * np.sin(along * 0.095 + mi * 1.3),
            0,
            1.20,
        )
        if mat == "wall":
            envelope *= 0.77 - 0.53 * lightpool
        traces = (wave - 0.16) * (5 + 14 * accents) * envelope
        cross2 = u * 0.66 + v * 0.75
        traces += (
            ((0.5 + 0.5 * np.sin(2.35 * (cross2 + mi * 1.5))) ** 8 - 0.12)
            * np.clip(169 - tone, 0, 65)
            * 0.25
            * envelope
        )
        tone = tone - traces + grain * (2.9 + accents * 1.9)
        # Finite runs of individual marks. A bundle shifts its slant slightly
        # at each change of plane, with spaces for the side of the lead to blend.
        area = (Y - y) * (X - x) / (s * s)
        n_bundles = int(area / (380 if mat in ("wall", "floor") else 115))
        if n_bundles:
            layer = np.zeros_like(mask)
            rng = self.rng
            for _ in range(n_bundles):
                xx = rng.uniform(0, X - x)
                yy = rng.uniform(0, Y - y)
                if mask[min(int(yy), Y - y - 1), min(int(xx), X - x - 1)] < 120:
                    continue
                alpha = a + rng.normal(0, 0.17 if mat == "wall" else 0.21)
                ux, uy = cos(alpha), sin(alpha)
                vx, vy = -uy, ux
                length = rng.uniform(9, 58 if mat == "wall" else 26) * s
                if mat == "floor":
                    length *= 1.8
                bend_by = rng.normal(0, 0.5) * s
                for i in range(rng.integers(3, 9)):
                    drift = i * s * rng.uniform(1.0, 2.4)
                    off = rng.normal(0, 2.1) * s
                    X0 = xx + vx * drift + ux * off
                    Y0 = yy + vy * drift + uy * off
                    h = length * rng.uniform(0.60, 1.15)
                    Q = np.array(
                        [
                            [X0, Y0],
                            [
                                X0 + ux * h * 0.53 + vx * bend_by,
                                Y0 + uy * h * 0.53 + vy * bend_by,
                            ],
                            [X0 + ux * h, Y0 + uy * h],
                        ]
                    )
                    cv2.polylines(
                        layer,
                        [np.int32(np.round(Q * 16))],
                        False,
                        int(rng.integers(44, 154)),
                        max(1, int(0.48 * s)),
                        cv2.LINE_AA,
                        4,
                    )
            strength = 7 + accents * 15
            if mat == "wall":
                strength *= 1 - 0.70 * lightpool
            tone -= layer / 255 * strength
        self.img[sl] = np.where(
            mask > 128, np.clip(tone, 15, 247), self.img[sl]
        ).astype("uint8")

    def finish(self, path):
        # Paper showing through heavy deposits and irregular, lightly dragged edges.
        s = self.scale
        v, u = np.mgrid[: self.h, : self.w].astype("float32") / s
        margin = np.minimum.reduce([u, self.w / s - u, v, self.h / s - v])
        wear = margin + (
            self.large * 11 + self.medium * 3.5 + self.small * 1.8 + self.grit * 0.7
        )
        fade = np.clip((wear - 6) / 44, 0, 1)
        # Ease the pressure at the sheet edge, retaining graphite across the full field.
        fade = 0.76 + 0.24 * fade * fade * (3 - 2 * fade)
        dep = (
            (250 - self.img.astype("float32")) * fade * self.settings["pencil_pressure"]
        )
        grain = self.settings["paper_grain"]
        dep *= np.clip(
            0.984 + grain * (self.grit * 0.052 + self.small * 0.017), 0.63, 1.24
        )
        raw = np.array(self.settings["paper_rgb"], dtype=float)
        # Graphite neutralizes the cream of the uncovered paper.
        rgb = (
            raw[None, None, :]
            - (dep[:, :, None] * np.array([1, 0.984, 0.946]))
            + grain * (self.grit * 1.42 + self.large * 1.3)[:, :, None]
        )
        Image.fromarray(np.uint8(np.clip(rgb, 0, 255))).save(path)
