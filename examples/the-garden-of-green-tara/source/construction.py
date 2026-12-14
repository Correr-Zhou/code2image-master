from pen import *

# World axes: lateral, downward, toward viewer. An orthographic view preserves devotional frontality.
cams = [
    (-13, 6, 0.95, 618, 8),
    (0, 5, 1.03, 640, 6),
    (13, 9, 0.96, 659, 12),
    (-6, 13, 0.99, 640, 24),
    (6, -2, 1.075, 636, -3),
    (0, 1, 0.88, 640, 16),
]


def project(p, c):
    a, b, k, x0, y0 = c
    a, b = map(radians, (a, b))
    x, y, z = p
    zz = x * sin(a) + z * cos(a)
    return (
        x0 + k * (x * cos(a) - z * sin(a)),
        340 + y0 + k * ((y - 340) * cos(b) + zz * sin(b)),
    )


def ik(root, target, pole, lengths):
    sub = lambda a, b: [x - y for x, y in zip(a, b)]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    unit = lambda a: [x / sqrt(dot(a, a)) for x in a]
    rt = sub(target, root)
    d = sqrt(dot(rt, rt))
    u = unit(rt)
    v = sub(pole, root)
    k = dot(v, u)
    v = unit([x - k * y for x, y in zip(v, u)])
    l, m = lengths
    t = (l * l - m * m + d * d) / (2 * d)
    h = sqrt(max(0, l * l - t * t))
    return [root, [x + t * y + h * z for x, y, z in zip(root, u, v)], target]


def pose(flat=False):
    points = {
        "giving": ((-48, 211, 7), (-103, 348, 56), (-78, 288, 18), (83, 74)),
        "holding": ((48, 211, 6), (38, 253, 48), (88, 307, 25), (86, 75)),
        "pendant": ((-18, 371, 6), (-93, 521, 97), (-110, 380, 85), (125, 141)),
        "folded": ((24, 369, 4), (-32, 405, 70), (135, 389, 42), (117, 149)),
    }
    if flat:
        points = {
            key: ([*r[:2], 0], [*t[:2], 0], [*p[:2], 0], lens)
            for key, (r, t, p, lens) in points.items()
        }
        points["pendant"] = ((-18, 371, 0), (-105, 528, 0), (-115, 372, 0), (112, 145))
        points["folded"] = ((24, 369, 0), (-26, 410, 0), (126, 405, 0), (103, 131))
    return {k: ik(*v) for k, v in points.items()}
