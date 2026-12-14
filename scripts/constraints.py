"""Deterministic two-segment IK and oriented-box placement, in caller world units."""
import argparse
import json
import math
from itertools import product
from pathlib import Path

XYZ = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))
LINEAR_TOL = 1e-9
PARALLEL_TOL = 1e-12
CONVENTIONS = {
    "lengths": "one caller-selected world unit; size is full local XYZ extent",
    "orientation": "right-handed, +Z up; degrees; Rz(yaw) Ry(pitch) Rx(roll); axes are world directions of local XYZ",
    "clearance": "minimum over fixed axis-aligned solid slabs: Euclidean surface gap if disjoint, zero at contact, negative minimum translation to separate if overlapping",
    "yaw_sampling": "lo + k*step inside [lo,hi], both endpoints, and preferred yaw clamped to range; ordinary angle difference, no wrap or integer rounding",
    "selection": "first feasible by (absolute preferred-yaw error, yaw); otherwise best sampled clearance in that order; static poses only",
    "linear_tolerance": LINEAR_TOL,
    "cross_axis_parallel_tolerance": PARALLEL_TOL,
}


def number(x):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise ValueError("expected a finite number")
    return float(x)


def vector(value, n=3):
    if len(value) != n:
        raise ValueError(f"expected {n} components")
    return tuple(number(x) for x in value)


def add(a, b):
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2])


def sub(a, b):
    return (a[0]-b[0], a[1]-b[1], a[2]-b[2])


def scale(v, k):
    return (v[0]*k, v[1]*k, v[2]*k)


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(v):
    return scale(v, 1 / math.hypot(*v))


def perpendicular(v):
    seed = min(XYZ, key=lambda axis: abs(dot(axis, v)))
    return unit(sub(seed, scale(v, dot(seed, v))))


def two_bone(spec):
    root, target, pole = (vector(spec[k]) for k in ("root", "target", "pole"))
    upper, lower = vector(spec["lengths"], 2)
    if min(upper, lower) <= 0:
        raise ValueError("segment lengths must be positive")
    delta, hint = sub(target, root), sub(pole, root)
    distance, hint_length = math.hypot(*delta), math.hypot(*hint)
    if distance:
        axis = unit(delta)
    elif hint_length:
        axis = perpendicular(unit(hint))
    else:
        axis = XYZ[0]
    plane_normal = cross(axis, hint)
    fallback = math.hypot(*plane_normal) <= PARALLEL_TOL * hint_length
    bend = perpendicular(axis) if fallback else unit(cross(plane_normal, axis))
    near, far = abs(upper-lower), upper+lower
    d = max(near, min(distance, far))
    if d:
        along = 0.5 * (d + (upper-lower)*(upper+lower)/d)
        along = max(-upper, min(along, upper))
        height = math.sqrt(max(0., (upper-along)*(upper+along)))
        joint = add(root, add(scale(axis, along), scale(bend, height)))
    else:
        joint = add(root, scale(bend, upper))
    end = target if near <= distance <= far else add(root, scale(axis, d))
    residual = math.dist(target, end)
    return dict(root=root, joint=joint, end=end, target=target, reach=[near, far],
                residual=residual, reachable=residual <= LINEAR_TOL,
                bend_plane=dict(axis=axis, bend=bend, normal=unit(cross(axis, bend)),
                                pole_fallback=fallback))


def orientation(yaw, pitch, roll):
    a, b, c = map(math.radians, (yaw, pitch, roll))
    ca, cb, cc = math.cos(a), math.cos(b), math.cos(c)
    sa, sb, sc = math.sin(a), math.sin(b), math.sin(c)
    return ((ca*cb, sa*cb, -sb),
            (ca*sb*sc - sa*cc, sa*sb*sc + ca*cc, cb*sc),
            (ca*sb*cc + sa*sc, sa*sb*cc - ca*sc, cb*cc))


def local_to_world(center, axes, point):
    for axis, coordinate in zip(axes, point):
        center = add(center, scale(axis, coordinate))
    return center


class SolidBox:
    def __init__(self, center, half, axes):
        self.center, self.half, self.axes = center, half, axes
        self.corners = [local_to_world(center, axes, p) for p in product(*[(-h, h) for h in half])]
        # Corner order is a binary XYZ sign mask, X most significant.
        self.edges = [(p, axes[k], half[k]*2) for i, p in enumerate(self.corners)
                      for k, bit in enumerate((4, 2, 1)) if not i & bit]

    def projected_radius(self, axis):
        return sum(h * abs(dot(axis, u)) for h, u in zip(self.half, self.axes))

    def distance_to_point(self, point):
        d = sub(point, self.center)
        return math.hypot(*(max(0., abs(dot(d, u))-h) for h, u in zip(self.half, self.axes)))


def signed_gap(a, b):
    # 15 separating axis candidates of the boxes' Minkowski difference.
    axes = list(a.axes + b.axes)
    for u, v in product(a.axes, b.axes):
        n = cross(u, v)
        if math.hypot(*n) > PARALLEL_TOL:
            axes.append(unit(n))
    d = sub(a.center, b.center)
    gap = max(abs(dot(n, d))-a.projected_radius(n)-b.projected_radius(n) for n in axes)
    if gap <= 0:
        return gap
    # A closest point pair lies on a vertex and face or on two edges.
    best = min(min(b.distance_to_point(p) for p in a.corners),
               min(a.distance_to_point(p) for p in b.corners))
    for (p, u, plen), (q, v, qlen) in product(a.edges, b.edges):
        n = cross(u, v)
        determinant = dot(n, n)
        if determinant <= PARALLEL_TOL**2:
            continue  # Parallel finite segments have an endpoint attaining the distance.
        offset = sub(q, p)
        s = dot(cross(offset, v), n) / determinant
        t = dot(cross(offset, u), n) / determinant
        if 0 <= s <= plen and 0 <= t <= qlen:
            best = min(best, abs(dot(offset, n)) / math.sqrt(determinant))
    return best


def make_slab(spec):
    lo, hi = vector(spec["min"]), vector(spec["max"])
    half = scale(sub(hi, lo), .5)
    if min(half) <= 0:
        raise ValueError("each slab max must exceed min on every axis")
    return SolidBox(add(lo, half), half, XYZ)


def indexed(items, make):
    result = {}
    for item in items:
        ident = item["id"]
        if not isinstance(ident, str) or not ident or ident in result:
            raise ValueError("identifiers must be nonempty unique strings within a list")
        result[ident] = make(item)
    return result


def box_pose(spec):
    center, size = vector(spec["center"]), vector(spec["size"])
    half = scale(size, .5)
    if min(half) <= 0:
        raise ValueError("box size must be positive")
    slabs = indexed(spec["slabs"], make_slab)
    if not slabs:
        raise ValueError("supply at least one slab")
    preferred, step = number(spec["preferred_yaw"]), number(spec["yaw_step"])
    lo, hi = vector(spec["yaw_range"], 2)
    pitch, roll = (number(spec.get(k, 0)) for k in ("pitch", "roll"))
    required = number(spec.get("min_clearance", 0))
    if not (step > 0 and lo <= hi and required >= 0):
        raise ValueError("use positive yaw_step, ordered yaw_range and nonnegative min_clearance")
    grid = {lo, hi, max(lo, min(preferred, hi))}
    for k in range(1, math.floor((hi-lo)/step) + 1):
        grid.add(min(hi, lo+k*step))
    best = None
    for count, yaw in enumerate(sorted(grid, key=lambda y: (abs(y-preferred), y)), 1):
        body = SolidBox(center, half, orientation(yaw, pitch, roll))
        gaps = {name: signed_gap(body, slab) for name, slab in slabs.items()}
        limiting = min(gaps, key=gaps.get)
        clearance = gaps[limiting]
        feasible = clearance + LINEAR_TOL >= required
        if best is None or clearance > best["clearance"]:
            best = dict(center=center, size=size, yaw=yaw, pitch=pitch, roll=roll,
                        axes=body.axes, corners=body.corners, feasible=feasible,
                        clearance=clearance, min_clearance=required, limiting_slab=limiting,
                        slab_clearances=gaps)
        if feasible:
            break
    best.update(samples_available=len(grid), samples_evaluated=count)
    return best


def solve(scene):
    return dict(conventions=CONVENTIONS.copy(), ik=indexed(scene.get("ik", []), two_bone),
                boxes=indexed(scene.get("boxes", []), box_pose))


def apply_override(scene, assignment):
    pointer, separator, value = assignment.partition("=")
    if not separator or not pointer.startswith("/"):
        raise ValueError("use --override /path/to/existing/number=VALUE")
    keys = [s.replace("~1", "/").replace("~0", "~") for s in pointer[1:].split("/")]
    node = scene
    for i, key in enumerate(keys):
        if isinstance(node, list):
            if not key.isdecimal():
                raise ValueError("list indices must be nonnegative integers")
            key = int(key)
        old = node[key]
        if i == len(keys)-1:
            number(old)
            node[key] = number(json.loads(value))
        else:
            node = old


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--override", action="append", default=[], metavar="/POINTER=NUMBER")
    args = parser.parse_args()
    try:
        scene = json.loads(args.input.read_text(encoding="utf-8"))
        for assignment in args.override:
            apply_override(scene, assignment)
        output = json.dumps(solve(scene), indent=2, sort_keys=True, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, TypeError, KeyError, IndexError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
