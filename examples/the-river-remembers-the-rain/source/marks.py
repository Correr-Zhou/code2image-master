"""Shape-aware pigment strokes. These helpers place marks in local contour coordinates."""

from math import sin, pi
from geometry import sample, curve


def region(g, f, ua, ub, va, vb, c, edge="none", w=1, n=35):
    # Follow all four boundaries. Both the vertical and lateral sides may be curved.
    pts = sample(lambda t: f(t, va), ua, ub, n) + sample(lambda t: f(ub, t), va, vb, 14)
    pts += sample(lambda t: f(t, vb), ub, ua, n) + sample(lambda t: f(ua, t), vb, va, 14)
    g.path(pts, c, edge, w)


def mark(g, f, u, v, du, dv, bulge, c, w=0.15, lean=0):
    # Leaf-shaped load of paint following a local longitudinal or transverse direction.
    def half(t, side):
        d = sin(pi * t) ** 0.83
        return f(
            u + (t - 0.5) * du + side * d * w,
            v + (t - 0.5) * dv + side * d * bulge + lean * d,
        )

    g.path(sample(lambda t: half(t, 1), n=8) + sample(lambda t: half(t, -1), 1, 0, 8), c)


def local_line(g, f, nodes, c, w):
    g.line([f(u, v) for u, v in sample(lambda t: curve(nodes, t), n=19)], c, w)


def dotrow(g, f, lo, hi, v, count, c, r):
    for i in range(count):
        t = (i + 0.5) / count
        g.circle(f(lo + (hi - lo) * t, v), r * (1 - 0.4 * t), c)
