"""Small editable mesh drawing vocabulary, in metres. Triangle depth is perspective correct."""

import math
import numpy as np
from numba import njit

TAU = math.tau


def unit(v):
    v = np.asarray(v, float)
    return v / max(1e-12, np.linalg.norm(v))


def ik(root, end, hint, upper, lower):
    root, end, hint = map(lambda p: np.asarray(p, float), (root, end, hint))
    v = unit(end - root)
    d = np.linalg.norm(end - root)
    if d > upper + lower + 0.0001 or d < abs(upper - lower):
        raise ValueError(f"Unreachable joint {d:.3f} for {upper}, {lower}")
    along = (upper**2 - lower**2 + d * d) / (2 * d)
    pole = unit(hint - root - v * np.dot(hint - root, v))
    return root + along * v + math.sqrt(max(0, upper**2 - along**2)) * pole


class Mesh:
    def __init__(self):
        self.vertices = []
        self.tone = []
        self.faces = []
        self.kind = []
        self.light = unit([0.97, -0.65, 1])

    def add(self, verts, faces, tone, kind=0):
        verts = np.asarray(verts, float)
        offset = len(self.vertices)
        self.vertices.extend(verts)
        self.tone.extend(np.broadcast_to(tone, len(verts)))
        self.faces.extend(offset + np.asarray(faces, int))
        self.kind.extend([kind] * len(faces))

    def quad(self, p, tone, kind=0):
        self.add(p, [[0, 1, 2], [0, 2, 3]], tone, kind)

    def grid(self, points, tones, kind=0):
        pts = np.asarray(points, float)
        rows, cols = pts.shape[:2]
        ul = (np.arange(rows - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
        f = np.concatenate(
            [
                np.stack([ul, ul + 1, ul + cols + 1], axis=1),
                np.stack([ul, ul + cols + 1, ul + cols], axis=1),
            ]
        )
        self.add(pts.reshape(-1, 3), f, np.broadcast_to(tones, (rows, cols)).ravel(), kind)


def ringpoint(angle, r, z):
    return np.stack(
        [r * np.sin(angle), r * np.cos(angle), np.broadcast_to(z, np.shape(angle))], axis=-1
    )


class Camera:
    def __init__(self, p, w, h):
        self.eye = np.array(p["eye"], float)
        fwd = unit(np.array(p["target"]) - self.eye)
        right = unit(np.cross(fwd, [0, 0, 1]))
        up = unit(np.cross(right, fwd))
        roll = math.radians(p.get("roll", 0))
        self.axes = np.stack(
            [
                right * math.cos(roll) + up * math.sin(roll),
                up * math.cos(roll) - right * math.sin(roll),
                fwd,
            ]
        )
        self.w = w
        self.h = h
        self.f = w / (2 * math.tan(math.radians(p["fov"]) / 2))

    def project(self, pts):
        view = (np.asarray(pts) - self.eye) @ self.axes.T
        z = view[:, 2]
        return np.column_stack(
            [
                self.w / 2 + self.f * view[:, 0] / np.maximum(0.015, z),
                self.h / 2 - self.f * view[:, 1] / np.maximum(0.015, z),
                z,
            ]
        )


@njit(cache=False)
def raster(v, pos, val, faces, kinds, w, h, formal):
    zbuf = np.zeros((h, w), np.float32)
    col = np.full((h, w), 28.0, np.float32)
    mask = np.zeros((h, w), np.int16)
    for n in range(len(faces)):
        i, j, k = faces[n]
        a, b, c = v[i], v[j], v[k]
        if min(a[2], b[2], c[2]) < 0.045:
            continue
        x0 = max(0, int(math.floor(min(a[0], b[0], c[0]))))
        x1 = min(w - 1, int(math.ceil(max(a[0], b[0], c[0]))))
        y0 = max(0, int(math.floor(min(a[1], b[1], c[1]))))
        y1 = min(h - 1, int(math.ceil(max(a[1], b[1], c[1]))))
        if x1 < x0 or y1 < y0:
            continue
        den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-9:
            continue
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                u = ((b[1] - c[1]) * (x + 0.5 - c[0]) + (c[0] - b[0]) * (y + 0.5 - c[1])) / den
                t = ((c[1] - a[1]) * (x + 0.5 - c[0]) + (a[0] - c[0]) * (y + 0.5 - c[1])) / den
                s = 1.0 - u - t
                if min(u, t, s) < -1e-7:
                    continue
                u /= a[2]
                t /= b[2]
                s /= c[2]
                inv = u + t + s
                if inv < zbuf[y, x]:
                    continue
                zbuf[y, x] = inv
                g = (u * val[i] + t * val[j] + s * val[k]) / inv
                kind = kinds[n]
                if kind == 1 or kind == 3:
                    xx = (u * pos[i, 0] + t * pos[j, 0] + s * pos[k, 0]) / inv
                    yy = (u * pos[i, 1] + t * pos[j, 1] + s * pos[k, 1]) / inv
                    r = math.sqrt(xx * xx + yy * yy)
                    angle = math.atan2(xx, yy)
                    plank = (r - 17) / 0.098
                    pn = math.floor(plank)
                    p = plank - pn
                    grain = math.sin(pn * 73.12) * 2.6 + math.sin(pn * 19.17) * 1.8
                    # The roof opening is projected onto the board coordinates
                    # along the key-light direction. Deep soft borders bracket
                    # two broad panes, never changing the screen pitch.
                    zr = (r - 17) * 0.6494
                    on_roof = xx + (11 - zr) * 0.97
                    along = on_roof + 0.24 * yy
                    defuse = 0.5 + 0.5 * math.tanh((along - 9.6) / 1.25)
                    penumbra = math.exp(-(((along - 12.2) / 0.40) ** 2))
                    softer = math.exp(-(((along - 16.6) / 0.64) ** 2))
                    shade = -37 * (1 - defuse) - 16 * penumbra - 7 * softer
                    if kind == 1:
                        g += grain + shade
                    else:
                        g += 0.60 * (grain + shade)
                    if formal:
                        # Staggered scarf joints, fine raised ribs and occasional grain in maple laths.
                        run = angle * r + 100
                        L = 3.0 + 0.65 * math.sin(13.4 * pn)
                        jn = math.floor(run / L + pn * 0.787)
                        jf = (run / L + pn * 0.787) - jn
                        g += 2.7 * math.sin(pn * 65.32 + jn * 9.01)
                        if jf * L < 0.0075:
                            g -= 19
                        if p < 0.049:
                            g -= 31
                        elif p < 0.077:
                            g += 16
                        aphase = run * 1.7 + pn * 7.2
                        grainline = (
                            0.27
                            + 0.1 * math.sin(aphase + 0.4 * math.sin(aphase))
                            + 0.03 * math.sin(run * 4.1 + pn)
                        )
                        if abs(p - grainline) < 0.021:
                            g -= 5
                col[y, x] = max(0.0, min(255.0, g))
                mask[y, x] = kind
    return col, mask


def render_mesh(mesh, cam, formal):
    points = np.asarray(mesh.vertices)
    return raster(
        cam.project(points),
        points,
        np.asarray(mesh.tone),
        np.asarray(mesh.faces),
        np.asarray(mesh.kind),
        cam.w,
        cam.h,
        formal,
    )
