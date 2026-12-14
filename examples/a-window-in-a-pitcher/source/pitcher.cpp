// Original scene and optical painting for A Window in a Pitcher. World units are decimetres.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <vector>
using namespace std;
constexpr double PI = 3.141592653589793, INF = 1e20, EPS = 0.000015;
struct V {
    double x = 0, y = 0, z = 0;
    double operator[](int k) const { return k == 0 ? x : k == 1 ? y : z; }
    V operator+(V a) const { return {x + a.x, y + a.y, z + a.z}; }
    V operator-(V a) const { return {x - a.x, y - a.y, z - a.z}; }
    V operator*(double b) const { return {x * b, y * b, z * b}; }
    V operator/(double b) const { return *this * (1 / b); }
    V operator*(V b) const { return {x * b.x, y * b.y, z * b.z}; }
};
double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
V unit(V a) { return a / sqrt(max(1e-30, dot(a, a))); }
double sat(double a) { return clamp(a, 0., 1.); }
double ramp(double a, double b, double x) {
    double t = sat((x - a) / (b - a));
    return t * t * (3 - 2 * t);
}
double sq(double a) { return a * a; }
V mix(V a, V b, double t) { return a * (1 - t) + b * t; }
V pigment(int r, int g, int b) {
    V c = V{double(r), double(g), double(b)} / 255;
    return c * c;
}
map<string, double> P;
struct Ray {
    V o, d;
};
struct Box {
    V lo{INF, INF, INF}, hi{-INF, -INF, -INF};
    void add(V p) {
        lo = {min(lo.x, p.x), min(lo.y, p.y), min(lo.z, p.z)};
        hi = {max(hi.x, p.x), max(hi.y, p.y), max(hi.z, p.z)};
    }
    bool intersects(Ray r, double limit) const {
        double low = EPS;
        for (int k = 0; k < 3; k++) {
            double inv = 1 / r.d[k], a = (lo[k] - r.o[k]) * inv, b = (hi[k] - r.o[k]) * inv;
            if (a > b)
                swap(a, b);
            low = max(low, a);
            limit = min(limit, b);
        }
        return low <= limit;
    }
};
struct Vertex {
    V p, n;
};
struct Tri {
    V p, e1, e2, n, u, v, center;
    int inside, outside, part;
};
struct Node {
    Box box;
    int first, count, left, right;
};
struct Hit {
    double t = INF;
    V n;
    int from = 0, to = 0, part = 0;
};
vector<Tri> tris;
vector<Node> tree;
void tri(Vertex a, Vertex b, Vertex c, int inside, int outside, int part) {
    V e = b.p - a.p, f = c.p - a.p;
    if (dot(cross(e, f), cross(e, f)) < 1e-20)
        return;
    tris.push_back(
        {a.p, e, f, a.n, b.n - a.n, c.n - a.n, (a.p + b.p + c.p) / 3, inside, outside, part});
}
int build(int first, int count) {
    Node n{};
    n.first = first;
    n.count = count;
    Box centers;
    for (int i = first; i < first + count; i++) {
        auto &t = tris[i];
        n.box.add(t.p);
        n.box.add(t.p + t.e1);
        n.box.add(t.p + t.e2);
        centers.add(t.center);
    }
    int id = tree.size();
    tree.push_back(n);
    if (count > 6) {
        V s = centers.hi - centers.lo;
        int k = s.x > s.y ? 0 : 1;
        if (s.z > s[k])
            k = 2;
        int mid = first + count / 2;
        nth_element(tris.begin() + first, tris.begin() + mid, tris.begin() + first + count,
                    [k](const Tri &a, const Tri &b) { return a.center[k] < b.center[k]; });
        int l = build(first, mid - first), r = build(mid, first + count - mid);
        tree[id].count = 0;
        tree[id].left = l;
        tree[id].right = r;
    }
    return id;
}
// Keep a single external boundary where the applied handle fuses to the shell.
struct GripSection {
    V center, tangent, across, depth;
    double width, thickness, length;
};
vector<GripSection> pads;
vector<V> exteriorProfile;
bool welded(V p, int part) {
    if (p.x < .54 || abs(p.z) > .18 || !((p.y > .46 && p.y < .79) || (p.y > 1.61 && p.y < 1.94)))
        return false;
    auto hi = lower_bound(exteriorProfile.begin(), exteriorProfile.end(), p.y,
                          [](V a, double h) { return a.y < h; });
    if (hi == exteriorProfile.end() || hi == exteriorProfile.begin())
        return false;
    V a = *(hi - 1), b = *hi;
    double radius = a.x + (b.x - a.x) * (p.y - a.y) / (b.y - a.y);
    double r = sqrt(p.x * p.x + p.z * p.z);
    if (part == 3)
        return r < radius - .0003;
    if (part != 1 || r < radius - .006)
        return false;
    for (auto &ring : pads) {
        V d = p - ring.center;
        double t = dot(d, ring.tangent);
        if (abs(t) < ring.length &&
            sq(dot(d, ring.across) / ring.width) + sq(dot(d, ring.depth) / ring.thickness) < .986)
            return true;
    }
    return false;
}
Hit intersect(Ray ray) {
    Hit h;
    int stack[80] = {0}, sp = 1;
    while (sp) {
        const Node &n = tree[stack[--sp]];
        if (!n.box.intersects(ray, h.t))
            continue;
        if (!n.count) {
            stack[sp++] = n.left;
            stack[sp++] = n.right;
            continue;
        }
        for (int i = n.first; i < n.first + n.count; i++) {
            const Tri &t = tris[i];
            V q = cross(ray.d, t.e2);
            double det = dot(t.e1, q);
            if (abs(det) < 1e-12)
                continue;
            V a = ray.o - t.p;
            double u = dot(a, q) / det;
            if (u < 0 || u > 1)
                continue;
            V b = cross(a, t.e1);
            double v = dot(ray.d, b) / det;
            if (v < 0 || u + v > 1)
                continue;
            double dist = dot(t.e2, b) / det;
            if (dist < EPS || dist >= h.t)
                continue;
            if (welded(ray.o + ray.d * dist, t.part))
                continue;
            V normal = unit(t.n + t.u * u + t.v * v);
            bool front = det > 0;
            if (dot(normal, ray.d) > 0)
                normal = normal * (-1);
            h = {dist, normal, front ? t.outside : t.inside, front ? t.inside : t.outside, t.part};
        }
    }
    return h;
}
V cubic(V a, V b, V c, V d, double t) {
    return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t +
            (b * 3 - a - c * 3 + d) * t * t * t) *
           .5;
}
vector<V> curve(vector<V> knots, int steps) {
    vector<V> result;
    for (int i = 0; i < int(knots.size()) - 1; i++)
        for (int j = 0; j < steps; j++)
            result.push_back(cubic(knots[max(0, i - 1)], knots[i], knots[i + 1],
                                   knots[min(i + 2, (int)knots.size() - 1)], double(j) / steps));
    result.push_back(knots.back());
    return result;
}
int sides = 192;
using Ring = vector<Vertex>;
void join(const Ring &a, const Ring &b, int in, int out, int part) {
    int n = a.size();
    for (int j = 0; j < n; j++) {
        int k = (j + 1) % n;
        tri(a[j], b[j], b[k], in, out, part);
        tri(a[j], b[k], a[k], in, out, part);
    }
}
V vesselPoint(V profile, double a) {
    double rise = ramp(1.66, 2.13, profile.y);
    double lobe = exp((cos(a - (PI - .15)) - 1) * 8.5) * rise;
    double handTurn = (.0023 * cos(7 * a + .4 * profile.y) + .0017 * sin(3 * a - 1.7 * profile.y)) *
                      (.12 + .88 * ramp(1.29, 1.85, profile.y));
    double radius = profile.x + .30 * lobe + profile.x * handTurn;
    return {radius * cos(a), profile.y + .125 * lobe, radius * sin(a)};
}
void shell() {
    double fill = P["fill"], w = P["wall_thickness"];
    vector<V> outer = curve({{.001, .026},
                             {.49, .026},
                             {.572, .013},
                             {.598, .008},
                             {.612, .014},
                             {.622, .034},
                             {.638, .045},
                             {.70, .115},
                             {.785, .29},
                             {.846, .58},
                             {.85, .81},
                             {.820, 1.06},
                             {.737, 1.39},
                             {.635, 1.70},
                             {.605, 1.86},
                             {.625, 2.00},
                             {.695, 2.116}},
                            3);
    for (auto v : outer)
        if (v.y > .13)
            exteriorProfile.push_back(v);
    vector<V> profile = outer;
    double top = 2.116, rad = .695 - w * .5;
    for (int i = 1; i <= 10; i++) {
        double a = PI * i / 10;
        profile.push_back({rad + w * .5 * cos(a), top + w * .76 * sin(a)});
    }
    int inner = profile.size() - 1;
    for (int i = int(outer.size()) - 2; i >= 0; i--) {
        if (outer[i].y < .11)
            break;
        V p = outer[i];
        p.x -= w * (1 + .42 * exp(-sq((p.y - 1.69) / .18)));
        if (profile.back().y > fill && p.y < fill) {
            V prev = profile.back();
            profile.push_back(prev + (p - prev) * ((fill - prev.y) / (p.y - prev.y)));
        }
        profile.push_back(p);
    }
    profile.push_back({.556, .145});
    profile.push_back({.44, .144});
    profile.push_back({.24, .147});
    profile.push_back({.001, .149});
    vector<Ring> rings(profile.size());
    double edgeR = 0;
    for (int i = 0; i < int(profile.size()); i++) {
        if (i >= inner && abs(profile[i].y - fill) < 1e-8)
            edgeR = profile[i].x;
        for (int j = 0; j < sides; j++) {
            double a = 2 * PI * j / sides;
            V pt = vesselPoint(profile[i], a);
            V along = vesselPoint(profile[min(i + 1, (int)profile.size() - 1)], a) -
                      vesselPoint(profile[max(0, i - 1)], a);
            V tangent = vesselPoint(profile[i], a + .0001) - vesselPoint(profile[i], a - .0001);
            rings[i].push_back({pt, unit(cross(along, tangent))});
        }
    }
    for (int i = 0; i < int(rings.size()) - 1; i++)
        join(rings[i], rings[i + 1], 1, (i >= inner && profile[i].y <= fill) ? 2 : 0, 1);
    // Concentric meniscus rings meet the wet inner wall exactly at fill.
    Ring prev;
    for (double f : {1., .996, .986, .958, .89, .60, .001}) {
        Ring ring;
        for (int j = 0; j < sides; j++) {
            double a = 2 * PI * j / sides, d = edgeR * (1 - f),
                   h = fill - .024 * (1 - exp(-d / .014)), dr = .024 / .014 * exp(-d / .014);
            V surface = vesselPoint({edgeR * f, h}, a);
            ring.push_back({surface, unit({-dr * cos(a), 1, -dr * sin(a)})});
        }
        // An inward radial tangent crossed with increasing azimuth points upward.
        if (prev.size())
            join(prev, ring, 2, 0, 2);
        prev = ring;
    }
}
void handle() {
    // Control points couple the top thumb-piece with the broad low attachment.
    vector<V> path = curve({{.594, 1.747, .006},
                            {.665, 1.796, -.010},
                            {.800, 1.865, -.037},
                            {1.003, 1.92, -.069},
                            {1.212, 1.845, -.069},
                            {1.30, 1.64, -.064},
                            {1.285, 1.42, -.052},
                            {1.20, 1.17, -.047},
                            {1.063, .904, -.028},
                            {.945, .724, .004},
                            {.888, .667, .017},
                            {.864, .592, .022},
                            {.836, .528, .018}},
                           8);
    vector<Ring> rows;
    constexpr int divisions = 72;
    for (int i = 0; i < int(path.size()); i++) {
        double t = double(i) / (path.size() - 1);
        V tangent = unit(path[min(i + 1, (int)path.size() - 1)] - path[max(i - 1, 0)]);
        V n = unit(cross(tangent, {0, 0, 1})), b = unit(cross(n, tangent));
        double breadth =
            .092 + .063 * exp(-sq((t - .024) / .100)) + .057 * exp(-sq((t - .985) / .12));
        double terminal = .10 + .90 * min(ramp(0, .074, t), ramp(1., .91, t));
        breadth *= terminal;
        if ((t < .24 || t > .79) && i + 1 < int(path.size())) {
            double length = sqrt(dot(path[i + 1] - path[i], path[i + 1] - path[i])) * .57;
            pads.push_back(
                {(path[i] + path[i + 1]) * .5, tangent, n, b, breadth, .120 * terminal, length});
        }
        Ring row;
        for (int j = 0; j < divisions; j++) {
            double a = 2 * PI * j / divisions;
            V offset = n * (breadth * cos(a)) + b * (.120 * terminal * sin(a));
            row.push_back({path[i] + offset,
                           unit(n * (cos(a) / breadth) + b * (sin(a) / (.120 * terminal)))});
        }
        rows.push_back(row);
    }
    // Derive the normal from the actual fused teardrop silhouette, including
    // the changing thickness at the two drawn-out glass terminals.
    int last = static_cast<int>(rows.size()) - 1;
    for (int i = 0; i <= last; i++) {
        for (int j = 0; j < divisions; j++) {
            V along = rows[min(last, i + 1)][j].p - rows[max(0, i - 1)][j].p;
            V around = rows[i][(j + 1) % divisions].p - rows[i][(j + divisions - 1) % divisions].p;
            rows[i][j].n = unit(cross(along, around));
        }
    }
    for (int i = 0; i < last; i++)
        join(rows[i], rows[i + 1], 1, 0, 3);
    V head = unit(path.front() - path[1]), tail = unit(path.back() - path[last - 1]);
    for (int j = 0; j < divisions; j++) {
        int k = (j + 1) % divisions;
        tri({path.front(), head}, rows[0][j], rows[0][k], 1, 0, 3);
        tri({path.back(), tail}, rows[last][k], rows[last][j], 1, 0, 3);
    }
}
void airSeed(V center, V radii, double tilt) {
    Ring prev;
    for (int i = 0; i <= 8; i++) {
        double lat = -PI * .5 + PI * i / 8.;
        Ring ring;
        for (int j = 0; j < 16; j++) {
            double az = 2 * PI * j / 16.;
            V v{cos(lat) * cos(az), sin(lat), cos(lat) * sin(az)};
            V offset = v * radii;
            V norm = unit({v.x / radii.x, v.y / radii.y, v.z / radii.z});
            auto turn = [tilt](V q) {
                return V{cos(tilt) * q.x - sin(tilt) * q.y, sin(tilt) * q.x + cos(tilt) * q.y, q.z};
            };
            ring.push_back({center + turn(offset), turn(norm)});
        }
        if (i)
            join(prev, ring, 0, 1, 4);
        prev = ring;
    }
}
void seeds() {
    struct Seed {
        double angle, y, r, length, tilt;
    };
    const Seed list[] = {{.61, .74, .006, .014, .34},     {.67, .771, .003, .005, .1},
                         {.91, 1.03, .004, .010, -.42},   {2.57, 1.27, .005, .013, -.22},
                         {2.36, .91, .0036, .0051, .42},  {2.76, .48, .0041, .013, -.49},
                         {1.74, 1.69, .0032, .008, -.34}, {2.47, 1.93, .004, .012, -.4},
                         {.49, .81, .0039, .005, .7},     {1.91, .69, .0029, .005, -.67}};
    for (Seed seed : list) {
        auto hi = lower_bound(exteriorProfile.begin(), exteriorProfile.end(), seed.y,
                              [](V a, double h) { return a.y < h; });
        if (hi == exteriorProfile.end() || hi == exteriorProfile.begin())
            continue;
        V a = *(hi - 1), b = *hi;
        double r = a.x + (b.x - a.x) * (seed.y - a.y) / (b.y - a.y) - .024;
        airSeed(vesselPoint({r, seed.y}, seed.angle), {seed.r, seed.length, seed.r * .79},
                seed.tilt);
    }
}
V sun;
double planeZ = -1.82;
double leftReveal = -2.65, rightReveal = 1.0;
double aperture(double x, double y, double blur) {
    return ramp(leftReveal - blur, leftReveal + blur, x) * ramp(.15 - blur, .15 + blur, y) *
           ramp(rightReveal + blur, rightReveal - blur, x);
}
double barMask(double x, double y, double blur) {
    double sx = P["bar_spacing"], origin = P["bar_origin"];
    double dx = abs(remainder(x - origin, sx)), dy = abs(remainder(y - .355, 1.235));
    return max(1 - ramp(.033 - blur, .033 + blur, dx), 1 - ramp(.027 - blur, .027 + blur, dy));
}
// The stone, pigment and iron use continuous world coordinates so the image
// seen through the vessel has precisely the same marks as the open view.
uint32_t scramble(uint32_t n) {
    n ^= n >> 16;
    n *= 0x7feb352dU;
    n ^= n >> 15;
    n *= 0x846ca68bU;
    return n ^ (n >> 16);
}
double grain(int x, int y, int salt = 0) {
    return scramble(uint32_t(x) * 0x1f123bb5U + uint32_t(y) * 0x548a7b89U + uint32_t(salt)) /
           4294967296.;
}
double noise(double x, double y) {
    int ix = floor(x), iy = floor(y);
    double u = x - ix, v = y - iy;
    u = u * u * (3 - 2 * u);
    v = v * v * (3 - 2 * v);
    double a = grain(ix, iy), b = grain(ix + 1, iy), c = grain(ix, iy + 1),
           d = grain(ix + 1, iy + 1);
    return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v;
}
double chalk(double x, double y) {
    return .53 * noise(x, y) + .28 * noise(2.2 * x + 4, 2.2 * y) +
           .135 * noise(5.7 * x, 5.7 * y + 1) + .055 * noise(16 * x + 2, 16 * y);
}
V plaster(V p, bool reveal) {
    double key = chalk(p.x * 2.7, p.y * 2.7), fleck = noise(142 * p.x, 142 * p.y);
    double glow = exp(-max(0., p.x - rightReveal) * 1.9);
    V warm = mix(pigment(163, 103, 85), pigment(195, 136, 108), key);
    V shaded = mix(pigment(98, 73, 76), pigment(152, 105, 88), key);
    V c = reveal ? mix(warm, pigment(226, 171, 123), .41) : mix(warm, shaded, glow * .46);
    return c * (.95 + .08 * fleck + .07 * (noise(42 * p.x, 42 * p.y) - .5));
}
V exterior(V p, V d) {
    // A distant low coastline, reduced to three softened planes.
    V q = p + d * (-1.05 / min(-.13, d.z));
    double x = q.x, y = q.y;
    double haze = .62 + .10 * sin(x * .86) + .11 * noise(1.8 * x, 4);
    V zenith = pigment(114, 174, 194), horizon = pigment(255, 225, 184);
    V sky = mix(horizon, zenith, ramp(.15, 3.72, y));
    double vapor = chalk(.77 * x + 6, 4.4 * y + 12);
    sky = mix(sky, pigment(255, 242, 212),
              (.08 + .20 * ramp(.43, .76, vapor)) * (1 - ramp(2.8, 4.5, y)));
    double far = .24 + .11 * cos(x * 1.9 + .4) + .09 * cos(x * 3.8) + .16 * sin(x * .83) +
                 .06 * noise(5 * x, 9);
    double near = -.01 + .16 * sin(x * 1.4 + 2) + .07 * cos(x * 4.1) + .025 * noise(10 * x, -4);
    sky = mix(sky, mix(pigment(163, 182, 191), pigment(228, 201, 184), haze),
              1 - ramp(far - .04, far + .04, y));
    sky = mix(sky, pigment(150, 177, 181), 1 - ramp(near - .025, near + .025, y));
    double sea = -.11 + .009 * sin(x);
    V water = mix(pigment(135, 176, 183), pigment(204, 211, 192), ramp(-1., sea, y));
    double silver = ramp(.62, .8, noise(x * 2, y * 73)) * ramp(-1.7, -.07, y);
    water = mix(water, pigment(244, 222, 186), silver * .42);
    return mix(sky, water, 1 - ramp(sea - .022, sea + .022, y));
}
double raisedBar(double dx, double halfWidth, double softness) {
    return 1 - ramp(halfWidth - softness, halfWidth + softness, abs(dx));
}
V windowColor(V p, V d) {
    V front = p + d * (.23 / min(-.02, d.z));
    // The aperture has an outer face, a sun-washed return, and an inset stile.
    if (front.x > rightReveal + .105 || front.x < leftReveal - .105)
        return plaster(front, false);
    if (p.x > rightReveal + .021 || p.x < leftReveal - .021) {
        V reveal = plaster(p, true);
        double revealEdge = min(rightReveal + .21 - p.x, p.x - leftReveal + .21);
        return reveal * (.79 + .21 * ramp(-.04, .18, revealEdge));
    }
    double margin = min(rightReveal - p.x, p.x - leftReveal);
    double sill = p.y - .135;
    if (sill < 0 || margin < .045) {
        double edge = min(margin, sill);
        double lines = .15 * exp(-sq((edge - .008) / .008)) - .17 * exp(-sq((edge + .015) / .008));
        V paint = mix(pigment(154, 125, 103), pigment(216, 189, 148), ramp(-.12, .02, edge));
        return paint * (1 + lines + .06 * (noise(4 * p.x, 60 * p.y) - .5));
    }
    V sky = exterior(p, d);
    double dx = remainder(p.x - P["bar_origin"], P["bar_spacing"]);
    double dy = remainder(p.y - .355, 1.235);
    double w = .032, h = .026, soft = .006;
    double frontMask = max(raisedBar(dx, w, soft), raisedBar(dy, h, soft));
    V back = p + d * (-.047 / min(-.11, d.z));
    double bx = remainder(back.x - P["bar_origin"], P["bar_spacing"]),
           by = remainder(back.y - .355, 1.235);
    double side = max(raisedBar(bx, w, soft), raisedBar(by, h, soft));
    V edge = mix(pigment(38, 67, 103), pigment(96, 130, 159), .60 * ramp(0, 2.6, p.y));
    sky = mix(sky, edge, side);
    if (frontMask < .0001)
        return sky;
    bool upright = (w - abs(dx)) > (h - abs(dy));
    double bevel = upright ? exp(-sq((dx + w - .005) / .008)) : exp(-sq((dy - h + .005) / .007));
    double fade = chalk(p.x * 3.4, p.y * 3.4);
    V iron =
        mix(pigment(31, 67, 119), pigment(62, 100, 150), .24 + .46 * fade + .15 * ramp(-1, 2, p.y));
    iron = mix(iron, pigment(122, 158, 183), .65 * bevel);
    return mix(sky, iron, frontMask);
}
V room(V d) {
    double az = atan2(d.x, d.z), el = asin(clamp(d.y, -1., 1.));
    V color = mix(pigment(31, 42, 55), pigment(147, 105, 86), ramp(-.57, 1.6, az));
    color = mix(color, pigment(187, 170, 145), .53 * ramp(.12, 1.45, el));
    double north = (1 - ramp(.26, .30, abs(az + .97))) * ramp(-.40, -.31, el) * ramp(1.05, .98, el);
    double divider = 1 - .63 * exp(-sq((az + .88) / .014));
    color = mix(color, pigment(231, 244, 247) * 2.7, north * divider);
    double slit =
        (1 - ramp(.045, .059, abs(az - 1.08))) * ramp(-.3, -.23, el) * ramp(1.12, 1.06, el);
    color = mix(color, pigment(255, 240, 211) * 3.6, slit);
    double rim = (1 - ramp(.102, .13, abs(az + .19))) * ramp(.10, .16, el) * ramp(.91, .84, el);
    return mix(color, pigment(214, 202, 175) * 1.10, rim);
}
double windowSun(V p) {
    double t = (planeZ - p.z) / sun.z;
    if (t <= 0)
        return 1;
    V q = p + sun * t;
    double pen = .014 + t * .013;
    return aperture(q.x, q.y, pen) * (1 - .66 * barMask(q.x, q.y, pen));
}
constexpr int mapSize = 760;
constexpr double mapMin = -2.5, mapExtent = 6.5;
vector<float> photons(mapSize *mapSize), sunVisibility(mapSize *mapSize, 1);
double lightMap(V p, const vector<float> &field, float outside) {
    double xx = (p.x - mapMin) / mapExtent * mapSize - .5,
           zz = (p.z - mapMin) / mapExtent * mapSize - .5;
    int i = floor(xx), j = floor(zz);
    if (i < 0 || j < 0 || i + 1 >= mapSize || j + 1 >= mapSize)
        return outside;
    double a = xx - i, b = zz - j;
    return (1 - b) * ((1 - a) * field[j * mapSize + i] + a * field[j * mapSize + i + 1]) +
           b * ((1 - a) * field[(j + 1) * mapSize + i] + a * field[(j + 1) * mapSize + i + 1]);
}
// Fine horizontally bedded travertine. Each pore has a warm recess and a
// paler lower facet in the sun, at a smaller scale than the grille shadows.
double pores(double x, double z, double scale) {
    double u = (x + .32 * z) * scale, v = (z - .12 * x) * scale * 1.6;
    int a = floor(u), b = floor(v);
    double birth = grain(a, b, 419);
    if (birth < .70)
        return 0;
    double du = (u - a - .22 - .55 * grain(a, b, 82)) / (.043 + .16 * grain(a, b, 128));
    double dv = (v - b - .22 - .55 * grain(a, b, 66)) / (.039 + .13 * grain(a, b, 70));
    double r = du * du + dv * dv;
    return (1 - ramp(.27, 1., r)) * (.4 + .6 * birth);
}
V floorColor(V p) {
    double lit = windowSun(p);
    double strength = .09 + .91 * lightMap(p, sunVisibility, 1);
    double ao = exp(-1.9 * (sq(p.x / .84) + sq(p.z / .79)));
    double bend = .2 * noise(p.x * .83, p.z * .88) + .03 * noise(p.x * 4, p.z * 2);
    double bed = p.z + .22 * p.x + bend;
    double mineral = chalk(p.x * .87, bed * 6.8);
    double vein = .095 * ramp(.62, .78, noise(p.x * 1.7, bed * 22. + 2)) * ramp(.36, .67, mineral);
    double grainField =
        .10 * (noise(61 * p.x, 61 * p.z) - .5) + .037 * (noise(171 * p.x, 171 * p.z) - .5);
    double pits = .17 * pores(p.x, p.z, 13) + .11 * pores(p.x + 1, p.z, 39);
    double stone = .92 + .18 * mineral + grainField - pits - vein;
    V ambient = mix(pigment(139, 124, 135), pigment(165, 142, 143), mineral) * (1 - .59 * ao);
    V direct = mix(pigment(183, 162, 132), pigment(204, 177, 134), mineral) * (lit * strength);
    double caustic = lightMap(p, photons, 0);
    // Compress the broad, overlapping energy before painting the limestone.
    // Leave a small white crest where several narrow ray families coincide.
    double warmLight = .60 * log1p(caustic);
    V concentrated = pigment(250, 219, 159) * warmLight +
                     pigment(236, 240, 230) * (.22 * ramp(9., 23., caustic));
    return (ambient + direct + concentrated) * stone;
}
V background(Ray r) {
    double floorT = r.d.y < 0 ? -r.o.y / r.d.y : INF;
    double winT = r.d.z < 0 ? (planeZ - r.o.z) / r.d.z : INF;
    double side = r.d.x > 0 ? (2.35 - r.o.x) / r.d.x : (-5.4 - r.o.x) / r.d.x;
    if (side > 0 && side < min(floorT, winT) && abs(r.o.x) < 2.345 && r.o.z < 2.5) {
        V p = r.o + r.d * side;
        V color = mix(pigment(47, 54, 69), pigment(137, 107, 99), ramp(.35, 2.8, p.y));
        double panel =
            ramp(-.22, -.16, p.z) * ramp(.22, .17, p.z) * ramp(.07, .11, p.y) * ramp(2.9, 2.8, p.y);
        double band =
            ramp(.62, .66, p.z) * ramp(.76, .71, p.z) * ramp(.05, .09, p.y) * ramp(3.4, 3.3, p.y);
        return mix(color, pigment(248, 238, 206) * 1.75, max(panel, band));
    }
    if (floorT > 0 && floorT < winT)
        return floorColor(r.o + r.d * floorT);
    if (winT > 0 && winT < INF)
        return windowColor(r.o + r.d * winT, r.d);
    return room(r.d);
}
double ior[3];
struct Interface {
    V bounce, pass;
    double F;
};
Interface split(V d, Hit h) {
    double ci = clamp(-dot(d, h.n), 0., 1.), eta = ior[h.from] / ior[h.to];
    double ct2 = 1 - eta * eta * (1 - ci * ci);
    V bounce = d + h.n * (2 * ci);
    if (ct2 <= 0)
        return {bounce, {}, 1};
    double ct = sqrt(ct2), rs = (eta * ci - ct) / (eta * ci + ct),
           rp = (ci - eta * ct) / (ci + eta * ct);
    return {bounce, d * eta + h.n * (eta * ci - ct), .5 * (rs * rs + rp * rp)};
}
void makeCaustic() {
    // Average the sun visibility on the receiving plane. Its finite extent
    // softens the distal silhouette while the weight at the heel is retained.
    for (int j = 0; j < mapSize; j++)
        for (int i = 0; i < mapSize; i++) {
            V p{mapMin + (i + .5) * mapExtent / mapSize, 0,
                mapMin + (j + .5) * mapExtent / mapSize};
            Hit h = intersect({p + sun * .0001, sun});
            sunVisibility[j * mapSize + i] = (h.t == INF);
        }
    for (int pass = 0; pass < 3; pass++) {
        vector<float> old = sunVisibility;
        for (int j = 7; j < mapSize - 7; j++)
            for (int i = 7; i < mapSize - 7; i++) {
                float total = 0;
                for (int k = -5; k <= 5; k++)
                    total += old[j * mapSize + i + k];
                sunVisibility[j * mapSize + i] = total / 11;
            }
        old = sunVisibility;
        for (int j = 7; j < mapSize - 7; j++)
            for (int i = 7; i < mapSize - 7; i++) {
                float total = 0;
                for (int k = -5; k <= 5; k++)
                    total += old[(j + k) * mapSize + i];
                sunVisibility[j * mapSize + i] = total / 11;
            }
    }
    const int density = 1360;
    for (int z = 0; z < density; z++)
        for (int x = 0; x < density; x++) {
            V landing{mapMin + (x + .5) * mapExtent / density, 0,
                      mapMin + (z + .5) * mapExtent / density};
            Ray r{landing + sun * (2.6 / sun.y), sun * (-1)};
            double power = 1;
            bool touched = false;
            for (int k = 0; k < 22; k++) {
                Hit h = intersect(r);
                if (h.t == INF) {
                    if (!touched || r.d.y > -.02)
                        break;
                    V q = r.o - r.d * (r.o.y / r.d.y);
                    double u = (q.x - mapMin) / mapExtent * mapSize - .5,
                           v = (q.z - mapMin) / mapExtent * mapSize - .5;
                    int i = floor(u), j = floor(v);
                    if (i < 0 || j < 0 || i + 1 >= mapSize || j + 1 >= mapSize)
                        break;
                    double a = u - i, b = v - j;
                    power *= sq(double(mapSize) / density);
                    photons[j * mapSize + i] += power * (1 - a) * (1 - b);
                    photons[(j + 1) * mapSize + i] += power * (1 - a) * b;
                    photons[j * mapSize + i + 1] += power * a * (1 - b);
                    photons[(j + 1) * mapSize + i + 1] += power * a * b;
                    break;
                }
                V p = r.o + r.d * h.t;
                if (!touched)
                    power = windowSun(p);
                touched = true;
                Interface s = split(r.d, h);
                if (s.F > .999)
                    r = {p + s.bounce * .00012, s.bounce};
                else {
                    power *= 1 - s.F;
                    r = {p + s.pass * .00012, s.pass};
                }
            }
        }
    for (int pass = 0; pass < 5; pass++) {
        auto prev = photons;
        for (int j = 1; j < mapSize - 1; j++)
            for (int i = 1; i < mapSize - 1; i++) {
                int k = j * mapSize + i;
                photons[k] = (prev[k] * 4 + prev[k - 1] + prev[k + 1] + prev[k - mapSize] +
                              prev[k + mapSize]) /
                             8;
            }
    }
}
V trace(Ray ray, int budget, double weight = 1) {
    V sum{}, atten{1, 1, 1};
    for (int k = 0; k < 18; k++) {
        Hit h = intersect(ray);
        if (h.t == INF)
            return sum + atten * background(ray);
        if (h.from == 1)
            atten = atten * V{exp(-.73 * h.t), exp(-.12 * h.t), exp(-.19 * h.t)};
        if (h.from == 2)
            atten = atten * V{exp(-.085 * h.t), exp(-.011 * h.t), exp(-.015 * h.t)};
        V p = ray.o + ray.d * h.t;
        Interface s = split(ray.d, h);
        Ray reflection{p + s.bounce * .00009, s.bounce};
        if (s.F > .999999) {
            ray = reflection;
            continue;
        }
        if (s.F > .0005) {
            V refl = budget && s.F * weight > .018 ? trace(reflection, budget - 1, s.F * weight)
                                                   : background(reflection);
            double sunDisk = exp(-max(0., 1 - dot(s.bounce, sun)) * 2300);
            if (sunDisk > .001)
                refl = refl + pigment(255, 246, 217) * (14 * sunDisk * windowSun(p));
            sum = sum + atten * refl * s.F;
        }
        atten = atten * (1 - s.F);
        ray = {p + s.pass * .00009, s.pass};
    }
    return sum + atten * background(ray);
}
int main(int argc, char **argv) {
    if (argc != 6) {
        cerr << "Usage: scene parameters.txt width height samples output.ppm\n";
        return 2;
    }
    ifstream params(argv[1]);
    string key;
    double val;
    while (params >> key >> val)
        P[key] = val;
    int W = atoi(argv[2]), H = atoi(argv[3]), S = atoi(argv[4]);
    ior[0] = 1;
    ior[1] = P["glass_index"];
    ior[2] = P["water_index"];
    sun = unit({P["sun_x"], P["sun_y"], P["sun_z"]});
    planeZ = P["window_z"];
    leftReveal = P["reveal_x"];
    rightReveal = P["reveal_right"];
    shell();
    handle();
    seeds();
    build(0, tris.size());
    makeCaustic();
    V eye{P["eye_x"], P["eye_y"], P["eye_z"]}, target{P["look_x"], P["look_y"], P["look_z"]};
    V ahead = unit(target - eye), right = unit(cross(ahead, {0, 1, 0})), up = cross(right, ahead);
    double f = tan(P["fov"] * PI / 360);
    vector<unsigned char> pixels(3 * W * H);
    int xmin = W, xmax = -1, ymin = H, ymax = -1, np = 0, nh = 0;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++) {
            V color{};
            for (int j = 0; j < S; j++) {
                double dx = (j + .5) / S, dy = (fmod(j * .61803398875 + .5 / S, 1.));
                V ray = unit(ahead + right * ((2 * (x + dx) / W - 1) * f * W / H) +
                             up * ((1 - 2 * (y + dy) / H) * f));
                if (j == 0) {
                    Hit h = intersect({eye, ray});
                    if (h.part) {
                        np++;
                        nh += h.part == 3;
                        xmin = min(xmin, x);
                        xmax = max(xmax, x);
                        ymin = min(ymin, y);
                        ymax = max(ymax, y);
                    }
                }
                color = color + trace({eye, ray}, 2);
            }
            color = color / S;
            for (int c = 0; c < 3; c++) {
                double v = sqrt(max(0., color[c]));
                // A smooth shoulder keeps tonal differences inside the brightest glass.
                if (v > .86)
                    v = .86 + .14 * (1 - exp(-((v - .86) / .14)));
                double corner = sq((x + .5) / W - .5) + sq((y + .5) / H - .5);
                v *= 1 - .073 * corner;
                double tooth = (grain(x, y, 705) - .5) * .009;
                pixels[(y * W + x) * 3 + c] = lround(255 * sat(v + tooth));
            }
        }
    ofstream out(argv[5], ios::binary);
    out << "P6\n" << W << " " << H << "\n255\n";
    out.write((char *)pixels.data(), pixels.size());
    cout << xmin / double(W) << " " << ymin / double(H) << " " << (xmax + 1.) / W << " "
         << (ymax + 1.) / H << " " << double(np) / (W * H) << " " << double(nh) / (W * H) << "\n";
}
