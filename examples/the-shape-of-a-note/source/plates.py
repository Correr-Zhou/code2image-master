"""Arched plate surfaces, through-cut acoustic apertures, bent ribs and edge inlays."""

import numpy as np
from scipy.spatial import Delaunay
from scipy.ndimage import gaussian_filter1d
from bridge import curves, inside
from cello import path3


# The right f-hole. The two pointed nicks on the waist locate the bridge line.
def aperture():
    return curves(
        (7.91, 42.41),
        [
            ((6.86, 42.64), (6.63, 43.68), (7.38, 44.26)),
            ((8.23, 44.95), (9.24, 44.23), (9.16, 43.15)),
            ((9.28, 42.48), (9.12, 41.77), (9.13, 40.71)),
            ((9.03, 38.48), (9.63, 36.12), (10.31, 34.88)),
            ((10.57, 34.89), (10.96, 35.12), (11.38, 35.19)),
            ((11.12, 34.86), (10.88, 34.47), (10.56, 34.19)),
            ((11.18, 32.24), (11.20, 29.54), (12.77, 28.22)),
            ((12.77, 28.89), (13.64, 29.56), (14.30, 29.08)),
            ((15.25, 28.39), (14.78, 27.28), (13.78, 27.14)),
            ((12.16, 26.91), (11.43, 28.13), (10.96, 29.06)),
            ((10.37, 30.21), (10.02, 32.01), (9.59, 33.63)),
            ((9.21, 33.57), (8.84, 33.36), (8.62, 33.32)),
            ((8.89, 33.71), (9.22, 34.03), (9.41, 34.27)),
            ((8.74, 36.44), (8.46, 38.39), (8.52, 40.30)),
            ((8.55, 41.68), (8.81, 42.95), (8.55, 43.42)),
            ((8.48, 43.00), (8.43, 42.54), (7.91, 42.41)),
        ],
        12,
    )[:-1]


def in_holes(points, holes):
    mask = np.zeros(len(points), bool)
    for hole in holes:
        lo, hi = hole.min(axis=0), hole.max(axis=0)
        local = np.all((points[:, :2] >= lo) & (points[:, :2] <= hi), axis=1)
        if np.any(local):
            mask[local] |= inside(points[local, :2], hole)
    return mask


def split_indices(mask):
    indices = np.flatnonzero(mask)
    return np.split(indices, np.where(np.diff(indices) > 1)[0] + 1)


def build_plates(c, p):
    m = c.m
    ss = np.linspace(0.00002, 0.99998, 321)
    # Include corner stations exactly, retaining the fine notch in each C bout.
    ss = np.unique(np.r_[ss, c.s[::60]])
    half = np.array(c.edge(ss))
    xy = np.vstack([half, half[-2:0:-1] * [-1, 1]])
    holes = [aperture() * [side, 1] for side in (-1, 1)]

    def plate_line(points, role, width, value=1.0, ghost=0.0, back=False):
        keep = inside(points[:, :2], xy)
        if not back:
            keep &= ~in_holes(points, holes)
        for ids in split_indices(keep):
            if len(ids) > 1:
                m.line(points[ids], role, width, value, ghost)

    for back in (True, False):
        m.part("back" if back else "plate")
        grid = c.plate(ss[:, None], np.linspace(-1, 1, 85)[None, :], back)
        if back:
            m.surface(grid)
        else:
            # Retriangulate with the two aperture rims as sampled boundaries.
            vertices = grid.reshape(-1, 3)
            vertices = vertices[~in_holes(vertices, holes)]
            borders = [c.at(h[:, 0], h[:, 1]) for h in holes]
            vertices = np.unique(np.round(np.vstack([vertices, *borders]), 8), axis=0)
            tri = Delaunay(vertices[:, :2]).simplices
            centres = vertices[tri].mean(axis=1)
            ok = inside(centres[:, :2], xy) & ~in_holes(centres, holes)
            m.face(vertices[tri[ok]])
        # Transverse courses are biased toward each round end to follow its turn.
        count = 26 if back else p["plate_cross_courses"]
        ss_cross = np.linspace(0.012, 0.988, count)
        for k, s in enumerate(ss_cross):
            u = np.linspace(-1.0, 1.0, 281)
            # Occasionally a stronger transverse section punctuates the fine net.
            major = k % 5 == 2
            plate_line(
                c.plate(s, u, back),
                "back" if back else "cross",
                1.27 if major else 0.92,
                0.99 if major else 0.85,
                0.50 if back and major else 0.11 if back else 0.04,
                back,
            )
        # A smooth longitudinal family crosses the corner stations just once.
        # Each course is clipped against the actual violin outline. At a corner
        # the rib can turn back before a meridian reaches the nominal edge.
        extent = np.linspace(-1.20, 1.20, 21 if back else p["plate_long_courses"])
        ylong = np.linspace(0.018, 75.382, 1101)
        widths = np.zeros_like(ylong)
        for a, b in zip(half[:-1], half[1:]):
            if abs(b[1] - a[1]) < 1e-8:
                continue
            take = (ylong >= min(a[1], b[1])) & (ylong <= max(a[1], b[1]))
            widths[take] = np.maximum(
                widths[take],
                a[0] + (b[0] - a[0]) * (ylong[take] - a[1]) / (b[1] - a[1]),
            )
        soft = gaussian_filter1d(widths, 17, mode="nearest")
        for k, v in enumerate(extent):
            x = v * (0.57 * soft + 7.0)
            pp = c.at(x, ylong)
            if back:
                pp[:, 2] = -0.30 - 0.82 * (pp[:, 2] - (c.rib + 0.25))
            for ids in split_indices(np.abs(x) < widths):
                if len(ids) < 2:
                    continue
                plate_line(
                    pp[ids],
                    "back" if back else "plate",
                    1.04 if k % 4 == 0 else 0.79,
                    1.0 if k % 4 == 0 else 0.88,
                    0.22 if back and k % 4 == 0 else 0,
                    back,
                )
        rim = np.vstack([c.plate(ss, 1.0, back), c.plate(ss[-2:0:-1], -1.0, back)])
        rim = np.vstack([rim, rim[0]])
        # A narrow modeled half-round ledge joins the overhanging plate to the rib.
        tangent = np.roll(rim[:, :2], -1, axis=0) - np.roll(rim[:, :2], 1, axis=0)
        tangent /= np.maximum(1e-6, np.linalg.norm(tangent, axis=1, keepdims=True))
        outward = np.column_stack([tangent[:, 1], -tangent[:, 0]])
        outward[-1] = outward[0] = (outward[-2] + outward[1]) * 0.5
        profile = [
            (-0.035, 0.02),
            (0.061, -0.05),
            (0.072, -0.15),
            (0.00, -0.26),
            (-0.24, -0.29),
        ]
        rings = []
        for r, z in profile:
            rings.append(
                rim
                + np.column_stack(
                    [outward * r, np.full(len(rim), z * (-1 if back else 1))]
                )
            )
        m.surface(np.array(rings))
        for i in [0, 2, 4]:
            m.line(
                rings[i],
                "seam" if back else "rim" if i == 0 else "plate",
                [1.90, 0, 1.06, 0, 0.85][i],
                1 - 0.105 * i,
                0.46 if i == 0 else 0.15,
            )
        # Purfling twins sit at a constant normal inset from the outline.
        for inset in (0.44, 0.61):
            pts = rim[:, :2] - inset * outward
            V = c.at(pts[:, 0], pts[:, 1])
            if back:
                V[:, 2] = -0.3 - 0.82 * (V[:, 2] - (c.rib + 0.25))
            m.line(
                V,
                "back" if back else "rim",
                1.12 if inset < 0.5 else 0.79,
                0.96 if inset < 0.5 else 0.80,
                0.13,
            )
    # Visible cut walls show the top's thickness and give each hole a dark return.
    m.part("aperture")
    for hole in holes:
        pxy = np.vstack([hole, hole[0]])
        hi = c.at(pxy[:, 0], pxy[:, 1])
        low = hi - [0, 0, 0.38]
        m.surface(np.array([low, hi]))
        m.line(hi, "hole", 1.72, 1.07)
        m.line(low, "neck", 0.94, 0.72)
        for i in range(0, len(hole), 10):
            m.line([low[i], hi[i]], "hole", 0.72, 0.78)
    m.part("rib")
    xy = np.vstack([xy, xy[0]])

    def ring(t):
        # Mid-rib slight inward curvature between the linings.
        k = 1 - 0.010 * np.sin(np.pi * t)
        return path3(
            xy[:, 0] * 0.983 * k,
            37.7 + (xy[:, 1] - 37.7) * 0.992 * k,
            0.06 + (c.rib - 0.1) * t,
        )

    g = np.array([ring(z) for z in np.linspace(0, 1, 16)])
    m.surface(g)
    for i, z in enumerate(np.linspace(0, 1, 14)):
        main = i % 4 == 0 or i == 13
        m.line(
            ring(z),
            "seam" if i in (0, 13) else "side",
            1.25 if main else 0.79,
            0.95 if main else 0.82,
            0.48 if main else 0.04,
        )
    station = np.r_[0, np.linalg.norm(np.diff(xy, axis=0), axis=1).cumsum()]
    for k, d in enumerate(np.linspace(0, station[-1], 112, endpoint=False)):
        j = int(np.argmin(abs(station - d)))
        m.line(
            g[:, j],
            "side",
            1.05 if k % 4 == 0 else 0.82,
            0.98 if k % 4 == 0 else 0.82,
            0.31 if k % 4 == 0 else 0.06,
        )

    # At a C-bout tip the silhouettes of all horizontal sections coincide
    # on one delicate upright. Keep its real seam and its view-dependent turn.
    for target in [(15.5, 32.8), (14.75, 46.5)]:
        for side in (-1, 1):
            j = int(
                np.argmin(np.linalg.norm(xy - np.array(target) * [side, 1], axis=1))
            )
            m.line(g[:, j], "seam", 1.34, 0.92, 0.31)
    yaw, pitch = np.deg2rad([p["camera"]["yaw"], p["camera"]["pitch"]])
    eye = np.array(
        [np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)]
    )
    eye = eye * p["camera"]["distance_cm"] + [0, 48, 5]
    for a, b in zip(g[:-1], g[1:]):
        normal = np.cross(a[1:] - a[:-1], b[:-1] - a[:-1])
        front = np.sum(normal * (eye - (a[:-1] + a[1:] + b[:-1]) / 3), axis=1) > 0
        for j in np.flatnonzero(front != np.roll(front, 1)):
            m.line([a[j], b[j]], "side", 1.32, 1.06)
