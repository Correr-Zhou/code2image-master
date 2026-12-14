"""Shared vector-paper construction. All dimensions are in 1000 × 562.5 design units."""

import math
import pathops
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen


def outline(d):
    p = pathops.Path()
    parse_path(d, p.getPen())
    return p


def joined(parts):
    build = pathops.OpBuilder()
    for part in parts:
        build.add(part, pathops.PathOp.UNION)
    return build.resolve()


def cut(shape, holes):
    return (
        pathops.op(shape, joined(holes), pathops.PathOp.DIFFERENCE) if holes else shape
    )


def poly(points):
    p = pathops.Path()
    p.moveTo(*points[0])
    for pt in points[1:]:
        p.lineTo(*pt)
    p.close()
    return p


def strap(a, k, b, width, end):
    # A tapered blade following one quadratic. Offset the control cage to leave
    # the unbroken outer edge as a genuine quadratic rather than a polygon.
    def n(u, v, w):
        dx = v[0] - u[0]
        dy = v[1] - u[1]
        d = math.hypot(dx, dy) or 1
        return -dy * w / (2 * d), dx * w / (2 * d)

    def offset(u, n, sgn):
        return (u[0] + sgn * n[0], u[1] + sgn * n[1])

    ns = [n(a, k, width), n(a, b, (width + end) / 2), n(k, b, end)]
    p = pathops.Path()
    p.moveTo(*offset(a, ns[0], 1))
    p.quadTo(*offset(k, ns[1], 1), *offset(b, ns[2], 1))
    p.lineTo(*offset(b, ns[2], -1))
    p.quadTo(*offset(k, ns[1], -1), *offset(a, ns[0], -1))
    p.close()
    return p


def lens(a, k, b, width):
    dx, dy = b[0] - a[0], b[1] - a[1]
    le = math.hypot(dx, dy) or 1
    nx, ny = -dy / le * width, dx / le * width
    p = pathops.Path()
    p.moveTo(*a)
    p.quadTo(k[0] + nx, k[1] + ny, *b)
    p.quadTo(k[0] - nx, k[1] - ny, *a)
    p.close()
    return p


def svg_d(shape):
    pen = SVGPathPen(
        None, ntos=lambda n: format(round(n, 4), ".4f").rstrip("0").rstrip(".") or "0"
    )
    shape.draw(pen)
    return pen.getCommands()


class FieldCamera:
    """Ortho camera chosen from the shared scene, X horizontal, D away, Z up."""

    def __init__(self, yaw=5, elevation=37, scale=1.04, base_y=359):
        self.yaw = math.radians(yaw)
        self.elevation = math.radians(elevation)
        self.scale = scale
        self.base_y = base_y

    def xy(self, x, d, z):
        u = x * math.cos(self.yaw) - d * math.sin(self.yaw)
        v = x * math.sin(self.yaw) + d * math.cos(self.yaw)
        return (
            500 + u * self.scale,
            self.base_y
            - self.scale
            * (v * math.sin(self.elevation) + z * math.cos(self.elevation)),
        )

    def profile(self, x, d, z, size):
        ox, oy = self.xy(x, d, z)
        ux, uy = self.xy(x + size, d, z)
        vx, vy = self.xy(x, d, z - size)
        return (ux - ox, uy - oy, vx - ox, vy - oy, ox, oy)
