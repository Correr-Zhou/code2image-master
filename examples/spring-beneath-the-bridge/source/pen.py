"""Native pen drawing geometry for the panoramic river plate."""

from math import sin, cos, hypot
from random import Random
from pathlib import Path

W, H = 1536, 864
paper = "#f6f2e7"
ink = "#272b29"
clay = "#987452"
seed = 74219
density = 1.0
water_density = 1.0
rng = Random(seed)


def n(a):
    return f"{a:.2f}".rstrip("0").rstrip(".")


def xy(p):
    return " ".join(n(v) for v in p[:2])


def join(pts):
    return "M" + " L".join(xy(p) for p in pts)


def tint(t):
    def c(a, i):
        return int(a[1 + 2 * i : 3 + 2 * i], 16)

    return "#" + "".join(
        f"{round(c(paper,i)+(c(ink,i)-c(paper,i))*t):02x}" for i in range(3)
    )


class Plate:
    def __init__(self):
        self.items = []
        self.defs = []
        self.count = 0

    def raw(self, v):
        self.items.append(v)

    def group(self, name="", attrs=""):
        self.raw(f"<g " + (f'id="{name}" ' if name else "") + attrs + ">")

    def end(self):
        self.raw("</g>")

    def path(self, d, fill="none", stroke=None, w=1, attrs=""):
        self.raw(
            f'<path d="{d}" fill="{fill}" stroke="{ink if stroke is None else stroke}" stroke-width="{n(w)}" {attrs}/>'
        )

    def line(self, pts, w=1, col=None):
        self.path(join(pts), "none", col, w)

    def poly(self, pts, fill, stroke=None, w=1):
        self.path(join(pts) + "Z", fill, stroke, w)

    def ellipse(self, x, y, rx, ry, fill, stroke="none", w=0.6):
        self.raw(
            f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" fill="{fill}" stroke="{ink if stroke is None else stroke}" stroke-width="{n(w)}"/>'
        )

    def clip(self, d):
        self.count += 1
        cid = f"clip{self.count}"
        self.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        self.group(attrs=f'clip-path="url(#{cid})"')

    def save(self, file, width=W):
        header = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{round(width*H/W)}" viewBox="0 0 {W} {H}" stroke-linejoin="round" stroke-linecap="round"><title>桥腹里的春天</title>'
        Path(file).write_text(
            header
            + "<defs>"
            + "".join(self.defs)
            + f'</defs><rect width="{W}" height="{H}" fill="'
            + paper
            + '"/>'
            + "".join(self.items)
            + "</svg>",
            encoding="utf-8",
        )


class Camera:
    def __init__(self, s=10, y=1.1, z=-12, a=0.5, f=920, h=630, c=756):
        self.s, self.y, self.z, self.a, self.f, self.h, self.c = s, y, z, a, f, h, c

    def project(self, s, y, z):
        dx, dz = s - self.s, z - self.z
        dep = -sin(self.a) * dx + cos(self.a) * dz
        return (
            self.c + self.f * (cos(self.a) * dx + sin(self.a) * dz) / max(1, dep),
            self.h - self.f * (y - self.y) / max(1, dep),
        )

    def scale(self, s, z):
        return self.f / max(
            1, (-sin(self.a) * (s - self.s) + cos(self.a) * (z - self.z))
        )


class Scene:
    def __init__(self, cam):
        self.p = cam.project
        self.cam = cam
        self.g = Plate()

    def line(self, points, w=1, col=None):
        self.g.line([self.p(*v) for v in points], w, col)

    def face(self, points, fill, stroke=None, w=1):
        self.g.poly([self.p(*v) for v in points], fill, stroke, w)

    def side(self, s0, s1, y0, y1, z, fill, edge=None, w=1):
        self.face([(s0, y0, z), (s1, y0, z), (s1, y1, z), (s0, y1, z)], fill, edge, w)

    def soffit(self, s0, s1, z0, z1, y, fill, edge=None, w=1):
        self.face([(s0, y, z0), (s1, y, z0), (s1, y, z1), (s0, y, z1)], fill, edge, w)


def boxpath(sc, u0, u1, v0, v1, z, r=0.04):
    """Rounded panel on a vertical body side, projected with its own corners."""

    def pt(u, v):
        return xy(sc.p(u, v, z))

    return (
        f"M{pt(u0+r,v0)} L{pt(u1-r,v0)} Q{pt(u1,v0)} {pt(u1,v0+r)} "
        f"L{pt(u1,v1-r)} Q{pt(u1,v1)} {pt(u1-r,v1)} L{pt(u0+r,v1)} "
        f"Q{pt(u0,v1)} {pt(u0,v1-r)} L{pt(u0,v0+r)} Q{pt(u0,v0)} {pt(u0+r,v0)}Z"
    )


def stroke(g, points, w, col):
    """An occasional pen stroke with broad pressure at the turn and a fine exit."""
    if len(points) < 3:
        g.line(points, w, col)
        return
    a, b, c = points[:3]
    dx = c[0] - a[0]
    dy = c[1] - a[1]
    length = max(0.1, hypot(dx, dy))
    ox = -dy * w / length
    oy = dx * w / length
    g.path(
        f"M{xy(a)} Q{xy((b[0]+ox,b[1]+oy))} {xy(c)} Q{xy((b[0]-ox,b[1]-oy))} {xy(a)}Z",
        col,
        "none",
    )


def hatch(g, d, box, angle, step, w, col, length, rr):
    """Short overlapping hatch families contained by a visible plane."""
    x0, y0, x1, y1 = box
    g.clip(d)
    vx, vy = cos(angle), sin(angle)
    nx, ny = -vy, vx
    center = ((x0 + x1) / 2, (y0 + y1) / 2)
    reach = hypot(x1 - x0, y1 - y0) / 2 + 2
    result = []
    off = -reach
    while off < reach:
        start = -reach + rr.uniform(-4, 4)
        while start < reach:
            ll = rr.uniform(0.54, 1.42) * length
            dx = center[0] + off * nx + start * vx
            dy = center[1] + off * ny + start * vy
            if (
                min(dx, dx + ll * vx) < x1 + 4
                and max(dx, dx + ll * vx) > x0 - 4
                and min(dy, dy + ll * vy) < y1 + 4
                and max(dy, dy + ll * vy) > y0 - 4
            ):
                result.append(
                    f"M{n(dx)} {n(dy)}q{n(ll*vx*.49+rr.uniform(-.65,.65))} {n(ll*vy*.51)} {n(ll*vx)} {n(ll*vy)}"
                )
            start += ll + rr.uniform(1, 6.2)
        off += step * rr.uniform(0.76, 1.26)
    g.path("".join(result), "none", col, w)
    g.end()


def bounds(pts):
    xx, yy = zip(*pts)
    return min(xx), min(yy), max(xx), max(yy)
