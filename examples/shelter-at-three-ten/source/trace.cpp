// Deterministic small triangle renderer for Shelter at 03:10. Scene coordinates
// are metres.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <limits>
#include <vector>

struct V {
  float x, y, z;
  float operator[](int a) const { return a == 0 ? x : a == 1 ? y : z; }
};
V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
V operator*(V a, float k) { return {a.x * k, a.y * k, a.z * k}; }
V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
V operator/(V a, float k) { return a * (1 / k); }
float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
V cross(V a, V b) {
  return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x};
}
V norm(V a) { return a / std::sqrt(std::max(1e-16f, dot(a, a))); }
V vmin(V a, V b) {
  return {std::min(a.x, b.x), std::min(a.y, b.y), std::min(a.z, b.z)};
}
V vmax(V a, V b) {
  return {std::max(a.x, b.x), std::max(a.y, b.y), std::max(a.z, b.z)};
}
V mix(V a, V b, float t) { return a * (1 - t) + b * t; }
float sat(float x) { return std::max(0.f, std::min(1.f, x)); }
float ss(float a, float b, float x) {
  float t = sat((x - a) / (b - a));
  return t * t * (3 - 2 * t);
}
uint32_t hash(uint32_t x) {
  x ^= x >> 16;
  x *= 0x7feb352d;
  x ^= x >> 15;
  x *= 0x846ca68b;
  x ^= x >> 16;
  return x;
}
float rnd(uint32_t x) { return (hash(x) >> 8) * (1.f / 16777216); }
float rand2(int x, int y, int seed = 0) {
  return rnd(uint32_t(x) * 73856093u + uint32_t(y) * 19349663u +
             uint32_t(seed));
}
float noise(float x, float y, int k = 0) {
  int i = floor(x), j = floor(y);
  float u = ss(0, 1, x - i), v = ss(0, 1, y - j);
  return (rand2(i, j, k) * (1 - u) + rand2(i + 1, j, k) * u) * (1 - v) +
         (rand2(i, j + 1, k) * (1 - u) + rand2(i + 1, j + 1, k) * u) * v;
}
struct Tri {
  V p, e, f, n, dn, en, ctr, lo, hi;
  int mat;
};
struct Node {
  V lo, hi;
  int start, count, left, right;
};
struct Mat {
  V albedo;
  float rough, metal, refl, emit, kind;
};
struct Light {
  V pos, span, color;
};
std::vector<Tri> tris;
std::vector<Node> nodes;
std::vector<Mat> materials;
std::vector<Light> lights;
V eye, target;
float fov, lip, exposure;
int rainSeed;
int build(int a, int b) {
  Node q{{1e20f, 1e20f, 1e20f}, {-1e20f, -1e20f, -1e20f}, a, b - a, 0, 0};
  V lo = q.lo, hi = q.hi;
  for (int i = a; i < b; i++) {
    q.lo = vmin(q.lo, tris[i].lo);
    q.hi = vmax(q.hi, tris[i].hi);
    lo = vmin(lo, tris[i].ctr);
    hi = vmax(hi, tris[i].ctr);
  }
  int id = nodes.size();
  nodes.push_back(q);
  if (b - a > 6) {
    V d = hi - lo;
    int axis = d.x > d.y && d.x > d.z ? 0 : d.y > d.z ? 1 : 2;
    int m = (a + b) / 2;
    std::nth_element(
        tris.begin() + a, tris.begin() + m, tris.begin() + b,
        [&](auto &s, auto &t) { return s.ctr[axis] < t.ctr[axis]; });
    int l = build(a, m), r = build(m, b);
    nodes[id].count = 0;
    nodes[id].left = l;
    nodes[id].right = r;
  }
  return id;
}
struct Hit {
  float dist, u, v;
  int tri = -1;
};
bool bounds(const Node &q, V o, V inv, float limit, float &near) {
  V a = (q.lo - o) * inv, b = (q.hi - o) * inv, d = vmin(a, b), e = vmax(a, b);
  near = std::max(d.x, std::max(d.y, d.z));
  return std::min(limit, std::min(e.x, std::min(e.y, e.z))) >=
         std::max(0.f, near);
}
Hit hit(V o, V ray, float limit, bool any = false) {
  Hit h{limit, 0, 0, -1};
  V inv{1.f / (ray.x + 1e-25f), 1.f / (ray.y + 1e-25f), 1.f / (ray.z + 1e-25f)};
  int stack[128], n = 1;
  stack[0] = 0;
  while (n) {
    int id = stack[--n];
    const Node &q = nodes[id];
    float near;
    if (!bounds(q, o, inv, h.dist, near))
      continue;
    if (!q.count) {
      float a, b;
      bool al = bounds(nodes[q.left], o, inv, h.dist, a),
           bl = bounds(nodes[q.right], o, inv, h.dist, b);
      if (al && bl) {
        stack[n++] = a < b ? q.right : q.left;
        stack[n++] = a < b ? q.left : q.right;
      } else if (al)
        stack[n++] = q.left;
      else if (bl)
        stack[n++] = q.right;
      continue;
    }
    for (int i = q.start; i < q.start + q.count; i++) {
      const Tri &t = tris[i];
      if (any && (materials[t.mat].kind == 6 || materials[t.mat].kind == 7))
        continue;
      V p = cross(ray, t.f);
      float det = dot(t.e, p);
      if (std::abs(det) < 1e-10)
        continue;
      float invdet = 1 / det;
      V s = o - t.p;
      float u = dot(s, p) * invdet;
      if (u < 0 || u > 1)
        continue;
      V qq = cross(s, t.e);
      float v = dot(ray, qq) * invdet;
      if (v < 0 || u + v > 1)
        continue;
      float d = dot(t.f, qq) * invdet;
      if (d > .00015f && d < h.dist) {
        h = {d, u, v, i};
        if (any)
          return h;
      }
    }
  }
  return h;
}
V sky(V r) {
  float strip = std::pow(sat(dot(r, norm({-.4f, .86f, .15f}))), 12.f);
  // Broken vertical sky reflections from distant unlit eaves.
  float haze = ss(-.04f, .16f, r.z);
  float glazing = std::pow(sat(dot(r, norm({-.68f, .72f, .18f}))), 44.f);
  return V{.11f, .21f, .29f} * (glazing * (.5f + .5f * haze)) +
         mix({.058f, .13f, .19f}, {.15f, .28f, .45f}, sat(r.z)) *
             (.68f + .6f * std::max(r.z, 0.f)) +
         V{.095f, .17f, .21f} * strip;
}
struct Surface {
  V p, n, col;
  float rough, metal, refl, emit, wet;
  int kind;
};
void puddle(Surface &s) {
  V p = s.p;
  float edge = lip - .043f + .12f * (noise(p.x * 2, 0) - .5f) +
               .037f * std::sin(3 * p.x) +
               .035f * (noise(p.x * 19.2, p.y * 12.8, 62) - .5f);
  float wet = ss(edge - .025f, edge + .027f, p.y);
  s.wet = wet;
  float sx = .009f * std::sin(p.x * 6.4 + p.y * 2.8) +
             .007f * std::cos(18 * p.x - 7 * p.y);
  float sy = .011f * std::cos(12 * p.y + 3 * p.x) +
             .013f * std::sin(15.8 * p.y - 5.1 * p.x);
  const float grid = .52;
  int gx = floor(p.x / grid), gy = floor(p.y / grid);
  for (int x = gx - 1; x <= gx + 1; x++)
    for (int y = gy - 1; y <= gy + 1; y++) {
      float dx = p.x - (x + .14f + .72f * rand2(x, y, rainSeed)) * grid,
            dy = p.y - (y + .14f + .72f * rand2(x, y, rainSeed + 9)) * grid;
      float d = std::sqrt(dx * dx + dy * dy),
            r = .037f + .23f * rand2(x, y, rainSeed + 21), e = (r - d);
      if (e < -.012f || e > .085f || d < .002f)
        continue;
      float wave = std::cos(e * 238.f) * (.14f + .10f * rand2(x, y, 91)) *
                   std::exp(-std::abs(e - .02f) * 36.f) * ss(.015, .06, d);
      sx += wave * dx / d;
      sy += wave * dy / d;
    }
  // Repeated impacts meet the wet surface directly below the scallop troughs.
  float troughWidth = (1.76f + 3.13f) / 9;
  int trough = (int)std::floor((p.x + 3.13f) / troughWidth);
  if (trough >= 0 && trough < 9) {
    float xx = -3.13f + (trough + .5f) * troughWidth + .0065f;
    float yy = lip + .017f + .014f * std::sin(3.14159f + .3f * trough) +
               (.020f + .011f * std::cos(float(trough))) * .649f;
    float dx = p.x - xx, dy = p.y - yy, d = std::sqrt(dx * dx + dy * dy);
    if (d > .004f && d < .32f) {
      float phase = std::fmod(d * 18.4f + .18f * trough, 1.f);
      float concentric = .12f * std::sin(phase * 6.283185f) * std::exp(-d * 9);
      sx += dx / d * concentric;
      sy += dy / d * concentric;
    }
  }
  // Offset stone courses, visible through shallow patches of water.
  float row = std::floor(p.y / .73f);
  float groutX = std::abs(std::remainder(p.x + .49f * row, 1.11f));
  float groutY = std::abs(std::remainder(p.y, .73f));
  float joint = 1 - ss(.001f, .007f, std::min(groutX, groutY));
  float variation =
      noise(p.x * 4, p.y * 3, 4) * .3f + noise(p.x * 26, p.y * 23, 9) * .12f;
  s.col = s.col * (.76f + variation - joint * (.26f - .16f * wet));
  s.col = mix(s.col, s.col * V{.20f, .29f, .37f}, wet);
  s.n = norm({sx * wet, sy * wet, 1});
  s.refl = .02f + .86f * wet;
  s.rough = .91f - .77f * wet;
}
Surface surface(Hit h, V o, V r) {
  const Tri &t = tris[h.tri];
  Mat m = materials[t.mat];
  V p = o + r * h.dist, n = norm(t.n + t.dn * h.u + t.en * h.v);
  if (dot(n, r) > 0)
    n = n * (-1);
  Surface s{p, n, m.albedo, m.rough, m.metal, m.refl, m.emit, 0, (int)m.kind};
  if (s.kind == 1)
    puddle(s);
  return s;
}
V hemisphere(V n, float u, float v) {
  V tangent = norm(cross(n, std::abs(n.z) > .9f ? V{0, 1, 0} : V{0, 0, 1})),
    b = cross(n, tangent);
  float rad = std::sqrt(u), a = 6.2831853f * v;
  return norm(tangent * (rad * std::cos(a)) + b * (rad * std::sin(a)) +
              n * std::sqrt(1 - u));
}
V shade(Surface s, V ray, uint32_t seed, int depth, int quality) {
  V p = s.p, n = s.n, v = ray * (-1);
  V origin = p + n * .0008f;
  if (s.emit > .01f) {
    float turn =
        s.kind == 10 ? .76f + .24f * std::pow(sat(dot(n, v)), .55f) : 1.f;
    return s.col * (s.emit * turn);
  }
  if ((s.kind == 6 || s.kind == 7) && depth < 2) {
    V start = p + ray * .0012f;
    Hit behind = hit(start, ray, 65);
    V through = behind.tri < 0
                    ? sky(ray)
                    : shade(surface(behind, start, ray), ray, seed + 117,
                            depth == 0 ? 0 : depth + 1, quality);
    float local =
        1.f / (.4f + dot(p - V{.72f, .5f, 1.5f}, p - V{.72f, .5f, 1.5f}));
    V scatter = V{.35f, .49f, .55f} + V{.68f, .37f, .13f} * local;
    return mix(through, scatter, (s.kind == 7 ? .51f : .22f));
  }
  float var = 1;
  int k = s.kind;
  if (k == 2 || k == 3 || k == 4 || k == 5) {
    float a = p.x * .79f + p.y * .64f, b = p.z + p.y * .43f;
    var = 1 + (noise(a * 22, b * 22, 7) - .5f) * (k == 2 ? .21f : .081f) +
          (noise(a * 210, b * 213, 11) - .5f) * (k == 2 ? .15f : .095f);
    if (k == 3)
      var += .026f * std::sin(a * 1200) * std::sin(b * 1050);
  }
  V base = s.col * var;
  float ao = 1;
  if (!depth) {
    int N = quality;
    float sum = 0;
    for (int i = 0; i < N; i++) {
      V w = hemisphere(n, (i + rnd(seed + 8)) / N, rnd(seed + 291 + i * 173));
      Hit h = hit(origin, w, .62);
      sum += h.tri < 0 ? 1 : ss(0, .62, h.dist);
    }
    ao = .29f + .71f * sum / N;
  }
  V ambient =
      mix({.052f, .074f, .093f}, {.101f, .158f, .197f}, sat(n.z * .5f + .5f));
  if (k == 8) {
    var *= .97f + .045f * noise(p.x * 43.f, p.z * 8.f);
    base = s.col * var;
  }
  if (k == 2) {
    float low =
        (1 - ss(.0f, .42f, p.z)) * (.45f + .55f * noise(p.x * 5.f, p.z * .53f));
    base = base * (1 - .18f * low);
  }
  if (k == 9) {
    float cloud = .9f + .12f * noise(p.x * 7.7f, p.z * 5.2f);
    base = base * cloud;
  }
  V col = base * ambient * ao;
  for (size_t j = 0; j < lights.size(); j++) {
    Light l = lights[j];
    int count = (depth ? 1 : quality);
    V lightSum{0, 0, 0};
    uint32_t st = seed + 1741 * j;
    for (int i = 0; i < count; i++) {
      float a = (i + rnd(st + 34)) / count - .5f,
            b = rnd(st + i * 193 + 63) - .5f, c = rnd(st + i * 51 + 43) - .5f;
      V light = l.pos + l.span * V{a, b, c};
      V delta = light - p;
      float dd = dot(delta, delta);
      V dir = delta / std::sqrt(dd);
      float nd = dot(n, dir);
      if (nd <= 0)
        continue;
      if (hit(origin, dir, std::sqrt(dd) - .005f, true).tri >= 0)
        continue;
      V h = norm(dir + v);
      float rough = s.rough;
      float power = std::min(1200.f, 2.f / (rough * rough * rough + .001f));
      float sp = (power + 2) * .075f * std::pow(sat(dot(n, h)), power);
      V spec = mix({.067f, .067f, .067f}, base, s.metal);
      lightSum = lightSum + (base * (1 - s.metal * .5f) + spec * sp) * l.color *
                                (nd / (dd + .29f));
    }
    col = col + lightSum / count;
  }
  if (s.refl > .001f && !depth) {
    V rr = ray - n * (2 * dot(ray, n));
    float spread = s.rough * s.rough * .3f;
    rr = norm(rr + hemisphere(n, rnd(seed + 345), rnd(seed + 187)) * spread);
    Hit h = hit(origin, rr, 65);
    V mirror = h.tri < 0 ? sky(rr)
                         : shade(surface(h, origin, rr), rr, seed + 483, 1, 1);
    float f = .15f + .85f * std::pow(1 - sat(dot(n, v)), 3.f);
    col = mix(col, mirror, s.refl * (.65f + f * .35f));
  }
  return col;
}
template <class T> T read(std::ifstream &f) {
  T value;
  f.read((char *)&value, sizeof(value));
  return value;
}
int main(int argc, char **argv) {
  if (argc != 7)
    return 2;
  std::ifstream f(argv[1], std::ios::binary);
  int W = atoi(argv[3]), H = atoi(argv[4]), spp = atoi(argv[5]),
      quality = atoi(argv[6]);
  eye = read<V>(f);
  target = read<V>(f);
  fov = read<float>(f);
  lip = read<float>(f);
  exposure = read<float>(f);
  rainSeed = read<int>(f);
  int nm = read<int>(f), nl = read<int>(f), nt = read<int>(f);
  for (int i = 0; i < nm; i++)
    materials.push_back(read<Mat>(f));
  for (int i = 0; i < nl; i++)
    lights.push_back(read<Light>(f));
  for (int i = 0; i < nt; i++) {
    V p = read<V>(f), a = read<V>(f), b = read<V>(f), n = read<V>(f),
      na = read<V>(f), nb = read<V>(f);
    int m = read<int>(f);
    tris.push_back({p, a - p, b - p, n, na - n, nb - n, (p + a + b) / 3,
                    vmin(p, vmin(a, b)), vmax(p, vmax(a, b)), m});
  }
  build(0, tris.size());
  V fw = norm(target - eye), right = norm(cross(fw, {0, 0, 1})),
    up = cross(right, fw);
  float span = std::tan(fov * 3.14159265f / 360);
  std::vector<unsigned char> out(W * H * 3);
  // Denoise irradiance at the scale of the penumbra using the visible material,
  // depth and normal.
  struct Guide {
    V n;
    float depth;
    int mat;
    V p;
  };
  std::vector<Guide> guides(W * H);
  std::vector<V> raw(W * H);
#pragma omp parallel for schedule(dynamic, 4)
  for (int y = 0; y < H; y++)
    for (int x = 0; x < W; x++) {
      V result{};
      uint32_t seed = hash(y * W + x);
      for (int s = 0; s < spp; s++) {
        uint32_t st = hash(seed + s * 8791);
        float dx = spp == 1 ? .5f : (s + rnd(st)) / spp,
              dy = spp == 1 ? .5f
                            : std::fmod(s * .618034f + rnd(seed + 84), 1.f);
        V r = norm(fw + right * ((2 * (x + dx) / W - 1) * span * W / H) +
                   up * ((1 - 2 * (y + dy) / H) * span));
        Hit h = hit(eye, r, 90);
        if (s == 0) {
          if (h.tri < 0) {
            guides[y * W + x] = {{0, 0, 1}, 90, -1, {0, 0, 0}};
          } else {
            Surface surf = surface(h, eye, r);
            guides[y * W + x] = {surf.n, h.dist, tris[h.tri].mat, surf.p};
          }
        }
        result =
            result +
            (h.tri < 0 ? sky(r) : shade(surface(h, eye, r), r, st, 0, quality));
      }
      raw[y * W + x] = result * (exposure / spp);
    }
  std::vector<V> next(W * H);
  for (int step : {1, 2, 4}) {
#pragma omp parallel for schedule(static)
    for (int y = 0; y < H; y++)
      for (int x = 0; x < W; x++) {
        int idx = y * W + x;
        Guide g = guides[idx];
        V sum = raw[idx] * 4;
        float weight = 4;
        int kind = g.mat < 0 ? 0 : (int)materials[g.mat].kind;
        for (int j = -1; j <= 1; j++)
          for (int i = -1; i <= 1; i++) {
            if (i == 0 && j == 0)
              continue;
            int xx = x + i * step, yy = y + j * step;
            if (xx < 0 || xx >= W || yy < 0 || yy >= H)
              continue;
            int off = yy * W + xx;
            Guide a = guides[off];
            if (g.mat != a.mat)
              continue;
            float distance = std::abs(g.depth - a.depth);
            if (distance > .011f * step + .003f * g.depth)
              continue;
            float normal = dot(g.n, a.n);
            float w = (i == 0 || j == 0 ? 2.f : 1.f) * ss(.943f, .998f, normal);
            V diff = raw[idx] - raw[off];
            float colorDiff = dot(diff, diff);
            // Keep recognizable reflected edges and wave crests in wet stone
            // and glass.
            float preserve = kind == 1 || kind == 9 ? 135.f : 12.f;
            w /= 1 + preserve * colorDiff;
            sum = sum + raw[off] * w;
            weight += w;
          }
        float edgeMix = 1;
        if (x > 0 && x + 1 < W && y > 0 && y + 1 < H &&
            (guides[idx - 1].mat != g.mat || guides[idx + 1].mat != g.mat ||
             guides[idx - W].mat != g.mat || guides[idx + W].mat != g.mat))
          edgeMix = .30f;
        next[idx] = mix(raw[idx], sum / weight, edgeMix);
      }
    raw.swap(next);
  }
  for (int i = 0; i < W * H; i++) {
    Guide g = guides[i];
    int kind = g.mat < 0 ? 0 : (int)materials[g.mat].kind;
    V p = g.p;
    float u = p.x * .72f + p.y * .86f, v = p.z + .51f * p.y;
    float tooth = 1;
    if (kind == 2 || kind == 3 || kind == 4 || kind == 5) {
      float coarse = noise(u * 134.f, v * 154.f, 127) - .5f,
            grain = noise(u * 478.f, v * 490.f, 16) - .5f;
      tooth += coarse * (kind == 2 ? .115f : .052f) + grain * .061f;
      if (kind == 3)
        tooth += .016f * std::sin(u * 1090) * std::sin(v * 1350);
      if (kind == 4)
        tooth += .021f * (noise(u * 111.f, v * 388.f, 176) - .5f);
    }
    for (int c = 0; c < 3; c++) {
      float t = raw[i][c] * tooth;
      t = t * (1 + .085f * t) / (1 + .66f * t);
      t = t <= .0031308f ? 12.92f * t : 1.055f * std::pow(t, 1 / 2.4f) - .055f;
      out[i * 3 + c] = (unsigned char)(255 * sat(t) + .5f);
    }
  }
  FILE *o = fopen(argv[2], "wb");
  fprintf(o, "P6\n%d %d\n255\n", W, H);
  fwrite(out.data(), 1, out.size(), o);
  fclose(o);
}
