// Compact CPU triangle renderer. The floor and the studio cards are analytic.
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <vector>
using std::vector;
constexpr float PI = 3.14159265358979323846f;
struct V {
  float x = 0, y = 0, z = 0;
  float operator[](int i) const { return i == 0 ? x : i == 1 ? y : z; }
  V operator-() const { return {-x, -y, -z}; }
  V operator+(V b) const { return {x + b.x, y + b.y, z + b.z}; }
  V operator-(V b) const { return {x - b.x, y - b.y, z - b.z}; }
  V operator*(float s) const { return {x * s, y * s, z * s}; }
  V operator*(V b) const { return {x * b.x, y * b.y, z * b.z}; }
  V operator/(float s) const { return *this * (1.f / s); }
  V &operator+=(V b) {
    *this = *this + b;
    return *this;
  }
};
V vmin(V a, V b) { return {std::min(a.x, b.x), std::min(a.y, b.y), std::min(a.z, b.z)}; }
V vmax(V a, V b) { return {std::max(a.x, b.x), std::max(a.y, b.y), std::max(a.z, b.z)}; }
float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
float length(V a) { return sqrtf(dot(a, a)); }
V unit(V a) { return a / std::max(1.e-12f, length(a)); }
float clamp(float x, float a = 0, float b = 1) { return std::clamp(x, a, b); }
float smooth(float x) {
  x = clamp(x);
  return x * x * (3 - 2 * x);
}
V mix(V a, V b, float f) { return a * (1 - f) + b * f; }
V grey(float a) { return {a, a, a}; }
uint32_t scramble(uint32_t a) {
  a ^= a >> 16;
  a *= 0x7feb352du;
  a ^= a >> 15;
  a *= 0x846ca68bu;
  return a ^ (a >> 16);
}
float uniform(uint32_t n) { return (scramble(n) >> 8) * 0x1p-24f; }
struct Mat {
  V color;
  float metal, rough;
  float emit = 0;
};
vector<Mat> materials;
int material(V col, float metal, float rough, float emission = 0) {
  materials.push_back({col, metal, rough, emission});
  return materials.size() - 1;
}
struct Tri {
  V a, e1, e2, n[3], center;
  int m;
};
vector<Tri> tris;
void tri(V a, V b, V c, V na, V nb, V nc, int m) {
  if (length(cross(b - a, c - a)) < 1.e-8f)
    return;
  tris.push_back({a, b - a, c - a, {na, nb, nc}, (a + b + c) / 3, m});
}
void flat(V a, V b, V c, int m) {
  V n = unit(cross(b - a, c - a));
  tri(a, b, c, n, n, n, m);
}
struct Box {
  V lo = grey(1.e25f), hi = grey(-1.e25f);
  void add(V p) {
    lo = vmin(lo, p);
    hi = vmax(hi, p);
  }
  bool hits(V o, V inv, float last) const {
    V a = (lo - o) * inv, b = (hi - o) * inv, l = vmin(a, b), h = vmax(a, b);
    return std::max({.0003f, l.x, l.y, l.z}) <= std::min({last, h.x, h.y, h.z});
  }
};
struct Node {
  Box box;
  int begin = 0, end = 0, left = -1, right = -1;
};
vector<Node> tree;
int build(int start, int end) {
  int id = tree.size();
  tree.emplace_back();
  Box centers, b;
  for (int i = start; i < end; i++) {
    auto &t = tris[i];
    centers.add(t.center);
    b.add(t.a);
    b.add(t.a + t.e1);
    b.add(t.a + t.e2);
  }
  b.lo = b.lo - grey(.0002f);
  b.hi = b.hi + grey(.0002f);
  tree[id].box = b;
  if (end - start < 9) {
    tree[id].begin = start;
    tree[id].end = end;
    return id;
  }
  V span = centers.hi - centers.lo;
  int axis = span.x > span.y ? 0 : 1;
  if (span.z > span[axis])
    axis = 2;
  int mid = (start + end) / 2;
  std::nth_element(tris.begin() + start, tris.begin() + mid, tris.begin() + end,
                   [=](const Tri &a, const Tri &b) { return a.center[axis] < b.center[axis]; });
  int left = build(start, mid), right = build(mid, end);
  tree[id].left = left;
  tree[id].right = right;
  return id;
}
struct Hit {
  float t = 1.e20f;
  int i = -1;
  float u = 0, v = 0;
};
bool cutout(int m, V p);
Hit hit(V o, V d, float far = 1.e20f, bool any = false, int skip = -1) {
  Hit result;
  result.t = far;
  V inv = {1.f / (d.x + 1.e-30f), 1.f / (d.y + 1.e-30f), 1.f / (d.z + 1.e-30f)};
  int stack[96], count = 1;
  stack[0] = 0;
  while (count) {
    auto &node = tree[stack[--count]];
    if (!node.box.hits(o, inv, result.t))
      continue;
    if (node.left >= 0) {
      stack[count++] = node.left;
      stack[count++] = node.right;
      continue;
    }
    for (int i = node.begin; i < node.end; i++) {
      auto &t = tris[i];
      if (t.m == skip)
        continue;
      V a = cross(d, t.e2);
      float det = dot(t.e1, a);
      if (fabsf(det) < 1.e-10f)
        continue;
      V b = o - t.a;
      float u = dot(b, a) / det;
      if (u < 0 || u > 1)
        continue;
      V c = cross(b, t.e1);
      float v = dot(d, c) / det;
      if (v < 0 || u + v > 1)
        continue;
      float dist = dot(t.e2, c) / det;
      if (dist < .001f || dist >= result.t || cutout(t.m, o + d * dist))
        continue;
      result = {dist, i, u, v};
      if (any)
        return result;
    }
  }
  return result;
}
// Rounded rectangles are swept in depth. Tight rolled edge radii can be
// controlled independently of the larger corner radius of the face.
struct Basis {
  V x, y, z;
  V apply(V a) const { return x * a.x + y * a.y + z * a.z; }
};
const Basis face = {{1, 0, 0}, {0, 0, 1}, {0, -1, 0}}, top = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}},
            alongX = {{0, 1, 0}, {0, 0, 1}, {1, 0, 0}};
struct Vertex {
  V p, n;
};
using Loop = vector<Vertex>;
void join(const Loop &a, const Loop &b, int mat) {
  for (unsigned i = 0; i < a.size(); i++) {
    auto &v = a[i];
    auto &w = a[(i + 1) % a.size()];
    auto &x = b[i];
    auto &y = b[(i + 1) % a.size()];
    tri(v.p, w.p, y.p, v.n, w.n, y.n, mat);
    tri(v.p, y.p, x.p, v.n, y.n, x.n, mat);
  }
}
void housing(V c, float w, float h, float d, float radius, float edge, int mat, Basis axes = face) {
  vector<Loop> loops;
  auto ring = [&](float inset, float z, float normalXY, float normalZ) {
    Loop line;
    float r = std::max(.0001f, radius - inset), xx = w * .5f - radius, yy = h * .5f - radius;
    for (int k = 0; k < 4; k++)
      for (int i = 0; i <= 12; i++) {
        float a = (k + i / 12.f) * PI * .5f, cs = cosf(a), sn = sinf(a);
        V p = {(k == 0 || k == 3 ? xx : -xx) + r * cs, (k <= 1 ? yy : -yy) + r * sn, z};
        line.push_back({c + axes.apply(p), axes.apply({cs * normalXY, sn * normalXY, normalZ})});
      }
    loops.push_back(line);
  };
  edge = std::min({edge, d * .49f, radius * .98f});
  for (int s : {-1, 1})
    for (int i = 0; i <= 6; i++) {
      float a = (s < 0 ? 6 - i : i) * PI / 12.f;
      ring(edge * (1 - cosf(a)), s * (d * .5f - edge + edge * sinf(a)), cosf(a), s * sinf(a));
    }
  for (unsigned k = 1; k < loops.size(); k++)
    join(loops[k - 1], loops[k], mat);
  for (int side : {-1, 1}) {
    const auto &l = side < 0 ? loops.front() : loops.back();
    V n = axes.z * side, mid = c + axes.z * (side * d * .5f);
    for (unsigned j = 0; j < l.size(); j++)
      tri(mid, l[j].p, l[(j + 1) % l.size()].p, n, n, n, mat);
  }
}
// Revolve a machinist's (radius, axial position) section. Profile corners
// remain creased; concave cap profiles and narrow machined lands are possible.
struct Section {
  float r, t;
};
void turned(V c, Basis axes, vector<Section> section, int mat, int steps = 120) {
  for (size_t j = 1; j < section.size(); j++) {
    auto a = section[j - 1], b = section[j];
    V slope = unit({b.t - a.t, 0, a.r - b.r});
    Loop l, r;
    for (int i = 0; i < steps; i++) {
      float t = i * 2 * PI / steps, cs = cosf(t), sn = sinf(t);
      V n = axes.apply({slope.x * cs, slope.x * sn, slope.z});
      l.push_back({c + axes.apply({a.r * cs, a.r * sn, a.t}), n});
      r.push_back({c + axes.apply({b.r * cs, b.r * sn, b.t}), n});
    }
    join(l, r, mat);
  }
}
struct Card {
  V p, u, v, n, c;
  float w, h;
};
vector<Card> cards;
void panel(V p, V tangent, V up, float w, float h, V radiance) {
  V u = unit(tangent), v = unit(up - u * dot(up, u));
  cards.push_back({p, u, v, unit(cross(u, v)), radiance, w, h});
}
