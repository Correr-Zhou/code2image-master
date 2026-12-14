import numpy as np
from scipy.spatial import Delaunay
from cello import curve, path3


def inside(points, outline):
    x, y = points[:, 0], points[:, 1]
    hit = np.zeros(len(points), bool)
    for a, b in zip(outline, np.roll(outline, -1, axis=0)):
        if abs(b[1] - a[1]) < 1e-9:
            continue
        hit ^= ((a[1] > y) != (b[1] > y)) & (
            x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]
        )
    return hit


def curves(start, handles, n):
    segments = []
    for u, v, end in handles:
        segments.append((start, u, v, end))
        start = end
    return curve(segments, n)


def bridge(c, detailed=False):
    m = c.m
    m.part("bridge")
    # A bowed crown, narrow waist and open kidneys are carved from one blank.
    # The notch on either side connects the kidney to the outside edge.
    half = curves(
        (0, 2.22),
        [
            ((1.2, 2.22), (1.87, 1.8), (2.46, 0.88)),
            ((2.62, 0.70), (2.76, 0.55), (2.79, 0.41)),
            ((2.98, 0.40), (3.28, 0.40), (3.47, 0.41)),
            ((3.43, 0.48), (3.40, 0.55), (3.38, 0.62)),
            ((3.32, 0.72), (3.28, 0.84), (3.26, 0.95)),
            ((3.11, 1.61), (3.15, 2.57), (3.72, 2.91)),
            ((3.89, 3.04), (4.18, 3.05), (4.35, 3.10)),
            ((4.30, 3.32), (3.77, 3.41), (3.28, 3.27)),
            ((2.35, 3.04), (1.61, 3.47), (1.86, 4.35)),
            ((2.06, 5.14), (3.02, 5.81), (3.42, 5.31)),
            ((3.75, 4.94), (3.44, 4.34), (2.98, 4.23)),
            ((2.99, 3.68), (3.88, 3.6), (4.52, 3.43)),
            ((4.91, 4.55), (4.90, 6.44), (4.22, 7.98)),
            ((3.25, 8.49), (1.46, 8.70), (0, 8.71)),
        ],
        8,
    )
    outline = np.vstack([half, half[-2:0:-1] * [-1, 1]])
    heart = curves(
        (0, 5.37),
        [
            ((-0.44, 5.80), (-1.29, 6.16), (-1.28, 6.75)),
            ((-1.26, 7.24), (-0.53, 7.32), (0, 6.68)),
            ((0.52, 7.32), (1.26, 7.24), (1.28, 6.75)),
            ((1.29, 6.16), (0.45, 5.8), (0, 5.37)),
        ],
        9,
    )[:-1]
    grid = np.array(
        [
            (x, y)
            for x in np.arange(-4.8, 4.8, 0.28)
            for y in np.arange(0.12, 8.80, 0.28)
        ]
    )
    grid = grid[inside(grid, outline) & ~inside(grid, heart)]
    vertices = np.unique(np.vstack([outline, heart, grid]), axis=0)
    triangles = Delaunay(vertices).simplices
    centre = vertices[triangles].mean(axis=1)
    triangles = triangles[inside(centre, outline) & ~inside(centre, heart)]

    def P(p, side):
        x, h = p.T
        y = c.by + side * (0.52 - 0.031 * h)
        z = c.at(x, y)[..., 2] + h
        return path3(x, y, z)

    for side in [-1, 1]:
        m.face(P(vertices, side)[triangles])
    for loop in [outline, heart]:
        loop = np.vstack([loop, loop[0]])
        g = np.array([P(loop, side) for side in [-1, 1]])
        m.surface(g)
        for j in (0, 1):
            m.line(g[j], "bridge", 1.4 if j == 0 else 0.91, 1 if j == 0 else 0.87)
        if detailed:
            for k in range(0, len(loop) - 1, 9):
                m.line(g[:, k], "bridge", 0.64, 0.7)
    # Gridded cuts continue only through wood on the near face.
    for h in np.linspace(0.25, 8.4, 16) if detailed else [1.1, 4.75, 7.65]:
        p = np.column_stack([np.linspace(-4.85, 4.85, 181), np.full(181, h)])
        ok = inside(p, outline) & ~inside(p, heart)
        for row in np.split(
            np.where(ok)[0], np.where(np.diff(np.where(ok)[0]) > 1)[0] + 1
        ):
            if len(row) > 1:
                m.line(P(p[row], -1), "bridge", 0.77, 0.77)
    # Each foot has a broad fitted sole. Its elliptical fillets turn into
    # short flat ends, distinct from the vertical pierced blank.
    for side in [-1, 1]:
        ang = np.linspace(0, 2 * np.pi, 65)

        def pad(t):
            a = np.cos(ang)
            b = np.sin(ang)
            x = side * (3.53 + np.sign(a) * abs(a) ** 0.48 * (1.69 - 0.19 * t))
            y = c.by + np.sign(b) * abs(b) ** 0.61 * (0.88 - 0.16 * t)
            z = c.at(x, y)[..., 2] + 0.045 + t * (0.46 + 0.16 * (1 - abs(a)))
            return path3(x, y, z)

        rim0, rim1 = pad(0), pad(1)
        centre = c.at(side * 3.53, c.by) + [0, 0, 0.76]
        m.surface(np.array([rim0, rim1]))
        m.face(
            np.stack([rim1[:-1], rim1[1:], np.tile(centre, (len(rim1) - 1, 1))], axis=1)
        )
        m.line(rim0, "bridge", 1.78, 0.95)
        m.line(rim1, "bridge", 1.5, 1.1)
        for k in [0, 12, 24, 32, 40, 52]:
            m.line([rim0[k], rim1[k]], "bridge", 0.9, 0.86)
    # Crown comes from the final Bezier, including the transverse plate arch.
    crest = half[-9:]
    cp = crest[np.argsort(crest[:, 0])]

    def contact(x):
        h = np.interp(abs(x), cp[:, 0], cp[:, 1])
        return P(np.array([[x, h + 0.045]]), -1)[0]

    m.part("strings")
    c.string_contacts = []
    for i, x in enumerate(np.linspace(-2.73, 2.73, 4)):
        b = contact(x)
        c.string_contacts.append(b)
        tail = c.tail(0.988, x / 3.45) + [0, 0, 0.11]
        nut = np.array([x * 0.39, 103.65, 20.47 - 0.44 * (x / 2.73) ** 2])
        z = b[2]
        m.line([tail, b, b + [0, 0.47, 0], nut], "wire", 1.65 - 0.13 * i, 1 - 0.024 * i)
        t = 0.16 + i * 0.2
        m.line(
            [nut, [x * 0.30, 103.6 + 12.6 * t, 19.65 - 6.4 * np.sin(t * np.pi * 0.71)]],
            "wire",
            0.9,
            0.75,
        )
