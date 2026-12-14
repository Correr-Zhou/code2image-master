"""Projection and joint construction in the native east, up, away coordinates."""

import math
import numpy as np

ANGLE = math.radians(8)


def world(x, y, z):
    return [x - 600, (355 - y + z * math.sin(ANGLE)) / math.cos(ANGLE), z]


def project(pt, camera):
    yaw, pitch, mag, dx, dy = camera
    a, b = map(math.radians, (yaw, pitch))
    x, y, z = np.array(pt).T
    along = z * np.cos(a) + x * np.sin(a)
    u = x * np.cos(a) - z * np.sin(a)
    return np.array(
        [600 + dx + mag * u, 355 + dy - mag * (y * np.cos(b) - along * np.sin(b))]
    ).T


def pose():
    # Pressed heel and trailing toes are on the deck. Unit is standing height.
    # Torso leans into the load. Solve each knee/elbow to fixed wrist/ankle targets.
    def chain(root, tip, side, l, m):
        a, b = np.array(root), np.array(tip)
        v = b - a
        dist = np.linalg.norm(v)
        u = v / dist
        q = (l * l - m * m + dist * dist) / (2 * dist)
        joint = (
            a + q * u + side * np.sqrt(max(0, l * l - q * q)) * np.array([-u[1], u[0]])
        )
        return [a, joint, b]

    return {
        "near leg": chain((-0.016, -0.408), (0.152, -0.025), -1, 0.219, 0.230),
        "far leg": chain((-0.043, -0.41), (-0.174, -0.019), -1, 0.224, 0.231),
        "near arm": chain((0.04, -0.703), (0.165, -0.586), 1, 0.157, 0.150),
        "far arm": chain((0.066, -0.703), (0.241, -0.452), 1, 0.164, 0.151),
    }
