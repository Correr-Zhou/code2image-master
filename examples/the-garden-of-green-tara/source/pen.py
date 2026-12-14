from math import sin, cos, pi, radians, atan2, hypot, sqrt


def n(x):
    return f"{float(x):.3f}".rstrip("0").rstrip(".") if abs(x) > 0.0004 else "0"


def xy(p):
    return " ".join(n(x) for x in p[:2])


def node(tag, **a):
    return (
        "<"
        + tag
        + "".join(f' {k.replace("_","-")}="{v}"' for k, v in a.items() if v is not None)
        + "/>"
    )


def path(d, f="none", s="none", w=1, **a):
    return node(
        "path",
        d=d,
        fill=f,
        stroke=s,
        stroke_width=n(w),
        stroke_linecap="round",
        stroke_linejoin="round",
        **a,
    )


def ellipse(x, y, rx, ry, f, s="none", w=1, **a):
    return node(
        "ellipse",
        cx=n(x),
        cy=n(y),
        rx=n(rx),
        ry=n(ry),
        fill=f,
        stroke=s,
        stroke_width=n(w),
        **a,
    )


def group(v, tr="", **kw):
    return (
        "<g"
        + (' transform="' + tr + '"' if tr else "")
        + "".join(f' {k.replace("_","-")}="{val}"' for k, val in kw.items())
        + ">"
        + v
        + "</g>"
    )


def at(v, x, y, sc=1, sy=None, angle=0):
    return group(
        v,
        f"translate({n(x)} {n(y)}) rotate({n(angle)}) scale({n(sc)} {n(sc if sy is None else sy)})",
    )


def line(pts, c, w=1):
    return path("M" + " L".join(map(xy, pts)), s=c, w=w)


def grad(name, colors, vertical=True):
    return (
        f'<linearGradient id="{name}" x2="{0 if vertical else 1}" y2="{1 if vertical else 0}">'
        + "".join(f'<stop offset="{v}" stop-color="{c}"/>' for v, c in colors)
        + "</linearGradient>"
    )


def rad(name, colors, x=".43", y=".34", r=".76"):
    return (
        f'<radialGradient id="{name}" cx="{x}" cy="{y}" r="{r}">'
        + "".join(f'<stop offset="{v}" stop-color="{c}"/>' for v, c in colors)
        + "</radialGradient>"
    )


def url(k):
    return f"url(#{k})"


def svg(v, w=1280, h=720, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 1280 720"><title>The Garden of Green Tara</title><defs>{defs}</defs>{v}</svg>'
