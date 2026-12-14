"""Parametric sculpting tools. Coordinates are x across, y toward the lens, z up."""

import numpy as np
from math import pi, sin, cos
import struct


def unit(a):
    a = np.asarray(a, dtype=float)
    return a / np.maximum(1e-14, np.linalg.norm(a, axis=-1, keepdims=True))


def rgb(h):
    c = np.array([int(h[k : k + 2], 16) / 255 for k in (0, 2, 4)])
    return np.where(c < 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rot(ax=0, ay=0, az=0):
    ca, cb, cc = np.cos([ax, ay, az])
    sa, sb, sc = np.sin([ax, ay, az])
    return (
        np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])
        @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
        @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
    )


def smooth_path(controls, subdivisions=5):
    cp = np.array(controls, dtype=float)
    ext = np.concatenate([cp[:1], cp, cp[-1:]])
    out = []
    for i in range(len(cp) - 1):
        a, b, c, d = ext[i : i + 4]
        for t in np.arange(subdivisions) / subdivisions:
            out.append(
                0.5
                * (
                    (2 * b)
                    + (-a + c) * t
                    + (2 * a - 5 * b + 4 * c - d) * t * t
                    + (-a + 3 * b - 3 * c + d) * t**3
                )
            )
    return np.array(out + [cp[-1]])


class Model:
    def __init__(self, detail=False):
        self.triangles = []
        self.prints = []
        self.R = np.eye(3)
        self.T = np.zeros(3)
        self.detail = detail

    def frame(self, t=(0, 0, 0), r=None):
        self.T = np.asarray(t, dtype=float)
        self.R = np.eye(3) if r is None else r

    def world(self, p):
        return np.asarray(p) @ self.R.T + self.T

    def grid(self, P, color, material=1, wrap=True):
        P = self.world(P)
        du = np.roll(P, -1, axis=1) - np.roll(P, 1, axis=1) if wrap else np.gradient(P, axis=1)
        dv = np.gradient(P, axis=0)
        N = unit(np.cross(du, dv))
        a = P[:-1]
        b = np.roll(a, -1, axis=1)
        c = P[1:]
        d = np.roll(c, -1, axis=1)
        na = N[:-1]
        nb = np.roll(na, -1, axis=1)
        nc = N[1:]
        nd = np.roll(nc, -1, axis=1)
        pts = np.stack([a, b, c, b, d, c], axis=-2)
        norms = np.stack([na, nb, nc, nb, nd, nc], axis=-2)
        if not wrap:
            pts = pts[:, :-1]
            norms = norms[:, :-1]
        shape = pts.shape[:2]
        pts = pts.reshape(-1, 9)
        norms = norms.reshape(-1, 9)
        col = np.broadcast_to(rgb(color) if isinstance(color, str) else color, shape + (3,))
        col = np.repeat(col.reshape(-1, 3), 2, axis=0)
        self.triangles.append(
            np.concatenate([pts, norms, col, np.full((len(pts), 1), material)], axis=1).astype("<f4")
        )

    def blob(self, c, s, col, angles=(0, 0, 0), form=None, mat=1, n=None):
        n = n or (40 if self.detail else 28)
        h = max(12, n // 2)
        a, v = np.meshgrid(
            np.arange(n) * 2 * pi / n, np.linspace(-pi / 2 + 0.00012, pi / 2 - 0.00012, h + 1)
        )
        P = np.stack([np.cos(a) * np.cos(v), np.sin(a) * np.cos(v), np.sin(v)], axis=-1)
        if form:
            P = form(P)
        if self.detail and mat in (1, 8):
            x, y, z = np.moveaxis(P, -1, 0)
            und = 0.009 * np.sin(5 * x + 1.7 * y + 3 * z) * np.cos(3.5 * z - 4 * y) + 0.004 * np.sin(
                8 * x - 5 * y + 2 * z
            )
            P = P * (1 + und[..., None])
        self.grid((P * np.array(s)) @ rot(*angles).T + c, col, mat)

    def lathe(self, c, profile, col, mat=5, segs=None, ang=0, flute=None):
        n = segs or (72 if self.detail else 48)
        angs = np.arange(n) * 2 * pi / n + ang
        pr = np.array(profile)
        z = pr[:, 0, None]
        r = pr[:, 1, None]
        if flute:
            r = r * (1 + flute[1] * np.cos(angs * flute[0]))
        p = np.stack(np.broadcast_arrays(r * np.cos(angs), r * np.sin(angs), z), -1) + c
        self.grid(p, col, mat)

    def sweep(self, ctrl, col, mat=1, sides=None, subs=None, band=None):
        a = smooth_path(ctrl, subs or (6 if self.detail else 4))
        p = a[:, :3]
        r = np.maximum(0.0002, a[:, 3])
        rh = np.maximum(0.0002, a[:, 4]) if a.shape[1] > 4 else r
        t = unit(np.gradient(p, axis=0))
        basis = np.array([0.0, 1.0, 0.0]) if abs(t[0, 1]) < 0.86 else np.array([1.0, 0.0, 0.0])
        Q = []
        B = []
        for tangent in t:
            basis = unit(basis - tangent * np.dot(basis, tangent))
            Q.append(basis)
            B.append(unit(np.cross(tangent, basis)))
        n = sides or (28 if self.detail else 20)
        v = np.arange(n) * 2 * pi / n
        grid = (
            p[:, None]
            + np.array(Q)[:, None] * np.cos(v)[None, :, None] * r[:, None, None]
            + np.array(B)[:, None] * np.sin(v)[None, :, None] * rh[:, None, None]
        )
        if band:
            col = band(np.linspace(0, 1, len(p))[:-1, None], v[None, :])
        self.grid(grid, col, mat)

    def box(self, c, s, col, mat=2):
        c = np.array(c)
        s = np.array(s) / 2
        for i in range(3):
            for sign in [-1, 1]:
                p = np.zeros((2, 2, 3))
                p[..., i] = sign
                p[..., (i + 1) % 3] = [[-1, 1], [-1, 1]]
                p[..., (i + 2) % 3] = [[-1, -1], [1, 1]]
                self.grid(c + p * s, col, mat, False)

    def mark(self, p, u, v, w, h, spacing=0.106):
        self.prints.append([*self.world(p), *unit(self.R @ u), *unit(self.R @ v), w, h, spacing])

    def save(self, path):
        tri = np.concatenate(self.triangles)
        marks = np.asarray(self.prints, dtype="<f4")
        with open(path, "wb") as f:
            f.write(struct.pack("<i", len(tri)))
            tri.tofile(f)
            f.write(struct.pack("<i", len(marks)))
            marks.tofile(f)
