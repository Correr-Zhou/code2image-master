"""Exact parallel-light visibility using a grid of projected triangle bounds.

A lookup tests coverage at the actual sample, including the depth of the
face at that point. This avoids magnifying shadow-map pixels at grazing angles.
"""

import numpy as np
from numba import njit
from scene import unit


def prepare(verts, light):
    across = unit(np.cross([0.0, 0.0, 1.0], light))
    basis = np.stack([across, np.cross(light, across), light], axis=1)
    proj = verts @ basis
    cell = 2.0
    lo = proj[:, :, :2].min(axis=(0, 1)) - 0.01
    nx, ny = np.ceil((proj[:, :, :2].max(axis=(0, 1)) - lo) / cell).astype(int) + 1
    bins = [[] for _ in range(nx * ny)]
    eq = np.zeros((len(verts), 9), dtype=float)
    for i, (a, b, c) in enumerate(proj):
        ba = b - a
        ca = c - a
        det = ba[0] * ca[1] - ba[1] * ca[0]
        if abs(det) < 1e-10:
            continue
        eq[i] = [
            a[0],
            a[1],
            a[2],
            ca[1] / det,
            -ca[0] / det,
            -ba[1] / det,
            ba[0] / det,
            ba[2],
            ca[2],
        ]
        mins = np.floor((proj[i, :, :2].min(axis=0) - lo) / cell).astype(int)
        maxs = np.floor((proj[i, :, :2].max(axis=0) - lo) / cell).astype(int)
        for y in range(mins[1], maxs[1] + 1):
            for x in range(mins[0], maxs[0] + 1):
                bins[y * nx + x].append(i)
    ptr = np.array([0] + list(np.cumsum([len(b) for b in bins])), np.int32)
    ids = np.array([i for b in bins for i in b], np.int32)
    return basis, (lo, cell, nx, ny, ptr, ids, eq)


@njit
def test(points, lo, cell, nx, ny, ptr, ids, eq):
    result = np.ones(points.shape[:2], dtype=np.float32)
    for row in range(points.shape[0]):
        for col in range(points.shape[1]):
            x, y, z = points[row, col]
            kx = int(np.floor((x - lo[0]) / cell))
            ky = int(np.floor((y - lo[1]) / cell))
            if kx < 0 or ky < 0 or kx >= nx or ky >= ny:
                continue
            k = kx + ky * nx
            for j in range(ptr[k], ptr[k + 1]):
                ax, ay, az, bu, bv, cu, cv, d1, d2 = eq[ids[j]]
                u = (x - ax) * bu + (y - ay) * bv
                if u < 0 or u > 1:
                    continue
                v = (x - ax) * cu + (y - ay) * cv
                if v < 0 or v + u > 1:
                    continue
                if az + d1 * u + d2 * v > z + 0.025:
                    result[row, col] = 0.0
                    break
    return result


def visibility(world, prepared):
    basis, grid = prepared
    return test(world @ basis, *grid)
