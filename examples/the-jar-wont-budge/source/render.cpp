// Small deterministic triangle renderer for the miniature set. Input is packed
// float32 mesh data.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
struct V {
  float x, y, z;
  float &operator[](int i) { return (&x)[i]; }
  float operator[](int i) const { return (&x)[i]; }
  V operator+(V b) const { return {x + b.x, y + b.y, z + b.z}; }
  V operator-(V b) const { return {x - b.x, y - b.y, z - b.z}; }
  V operator*(float k) const { return {x * k, y * k, z * k}; }
  V operator*(V b) const { return {x * b.x, y * b.y, z * b.z}; }
  V operator/(float k) const { return *this * (1 / k); }
};
float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
V cross(V a, V b) {
  return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x};
}
float length(V a) { return sqrtf(dot(a, a)); }
V unit(V a) { return a / (length(a) + 1e-16f); }
V lo(V a, V b) { return {min(a.x, b.x), min(a.y, b.y), min(a.z, b.z)}; }
V hi(V a, V b) { return {max(a.x, b.x), max(a.y, b.y), max(a.z, b.z)}; }
float sat(float x) { return clamp(x, 0.f, 1.f); }
float fract(float x) { return x - floorf(x); }
float mix(float a, float b, float t) { return a + (b - a) * t; }
uint32_t hash32(uint32_t n) {
  n ^= n >> 16;
  n *= 0x7feb352d;
  n ^= n >> 15;
  n *= 0x846ca68b;
  n ^= n >> 16;
  return n;
}
float rnd(uint32_t n) { return (hash32(n) >> 8) * 5.96046448e-8f; }
float noise(V a) {
  int x = floorf(a.x), y = floorf(a.y), z = floorf(a.z);
  V f = {fract(a.x), fract(a.y), fract(a.z)};
  f = f * f * (V{3, 3, 3} - f * 2);
  uint32_t b = x * uint32_t(1597334677) + y * uint32_t(3812015801) +
               z * uint32_t(2798796415);
  float v[4];
  for (int i = 0; i < 4; i++) {
    uint32_t k =
        b + (i & 1) * uint32_t(3812015801) + (i >> 1) * uint32_t(2798796415);
    v[i] = mix(rnd(k), rnd(k + 1597334677u), f.x);
  }
  return mix(mix(v[0], v[1], f.y), mix(v[2], v[3], f.y), f.z);
}
struct Tri {
  V p, e, f, n0, n1, n2, col;
  int mat;
  V l, h, c;
};
vector<Tri> ts;
struct Node {
  V l, h;
  int left, right, start, count;
};
vector<Node> tree;
int build(int a, int b) {
  Node n = {{1e20f, 1e20f, 1e20f}, {-1e20f, -1e20f, -1e20f}, 0, 0, a, b - a};
  V cl = n.l, ch = n.h;
  for (int i = a; i < b; ++i) {
    n.l = lo(n.l, ts[i].l);
    n.h = hi(n.h, ts[i].h);
    cl = lo(cl, ts[i].c);
    ch = hi(ch, ts[i].c);
  }
  n.l = n.l - V{.00003, .00003, .00003};
  n.h = n.h + V{.00003, .00003, .00003};
  int idx = tree.size();
  tree.push_back(n);
  if (b - a > 6) {
    V s = ch - cl;
    int axis = (s.x > s.y ? 0 : 1);
    if (s.z > s[axis])
      axis = 2;
    int m = (a + b) / 2;
    nth_element(
        ts.begin() + a, ts.begin() + m, ts.begin() + b,
        [axis](const Tri &x, const Tri &y) { return x.c[axis] < y.c[axis]; });
    tree[idx].left = build(a, m);
    tree[idx].right = build(m, b);
    tree[idx].count = 0;
  }
  return idx;
}
struct Hit {
  int id = -1;
  float t, u, v;
};
float box(const Node &n, V o, V inv, float maxdist) {
  V a = (n.l - o) * inv, b = (n.h - o) * inv;
  V h = hi(a, b), l = lo(a, b);
  float t = max(max(l.x, l.y), max(l.z, 0.f));
  return min(min(h.x, h.y), min(h.z, maxdist)) >= t ? t : 1e25f;
}
Hit trace(V o, V d, float limit, bool any = false, bool omitGlass = false) {
  Hit hit;
  hit.t = limit;
  V inv = {1 / d.x, 1 / d.y, 1 / d.z};
  int stack[96], sp = 0, idx = 0;
  while (true) {
    const Node &n = tree[idx];
    if (n.count) {
      for (int j = n.start; j < n.start + n.count; j++) {
        const Tri &t = ts[j];
        if (omitGlass && t.mat == 11)
          continue;
        V h = cross(d, t.f);
        float det = dot(h, t.e);
        if (fabsf(det) < 1e-11f)
          continue;
        float k = 1 / det;
        V s = o - t.p;
        float u = k * dot(s, h);
        if (u < 0 || u > 1)
          continue;
        V q = cross(s, t.e);
        float v = k * dot(d, q);
        if (v < 0 || v + u > 1)
          continue;
        float dist = k * dot(t.f, q);
        if (dist > .00018f && dist < hit.t) {
          hit = {j, dist, u, v};
          if (any)
            return hit;
        }
      }
    } else {
      float l = box(tree[n.left], o, inv, hit.t),
            r = box(tree[n.right], o, inv, hit.t);
      if (l < 1e24f || r < 1e24f) {
        if (l < r) {
          if (r < 1e24f)
            stack[sp++] = n.right;
          idx = n.left;
        } else {
          if (l < 1e24f)
            stack[sp++] = n.left;
          idx = n.right;
        }
        continue;
      }
    }
    if (!sp)
      break;
    idx = stack[--sp];
  }
  return hit;
}
float radical(uint32_t n) {
  n = (n << 16) | (n >> 16);
  n = ((n & 0x55555555) << 1) | ((n & 0xaaaaaaaa) >> 1);
  n = ((n & 0x33333333) << 2) | ((n & 0xcccccccc) >> 2);
  n = ((n & 0x0f0f0f0f) << 4) | ((n & 0xf0f0f0f0) >> 4);
  n = ((n & 0x00ff00ff) << 8) | ((n & 0xff00ff00) >> 8);
  return n * 2.3283064365e-10f;
}
const float pi = 3.14159265f;
V lightPos;
int quality, detail;
float pressure;
struct Imprint {
  V p, u, v;
  float width, height, spacing;
};
vector<Imprint> prints;
V shade(V p, V n, V d, V color, int mat, uint32_t seed) {
  float gloss = .10f, expn = 22, relief = 0;
  V albedo = color;
  if (detail) {
    if (mat == 1 || mat == 8 || mat == 10) {
      float a = noise(p * 8), b = noise(p * 23);
      albedo = albedo * (.929f + .10f * a + .045f * b);
      V dp = {.013, 0, 0};
      float w = noise(p * 18);
      V g = {noise(p * 18 + dp) - w, noise(p * 18 + V{0, .013, 0}) - w,
             noise(p * 18 + V{0, 0, .013}) - w};
      n = unit(n + (g - n * dot(g, n)) * 4.5f);
      for (auto &q : prints) {
        V s = p - q.p;
        float dl = dot(s, s);
        if (dl > q.width * q.width * 1.5f)
          continue;
        float x = dot(s, q.u) / q.width, y = dot(s, q.v) / q.height;
        float rr = sqrtf(x * x + y * y);
        if (rr > 1)
          continue;
        float Fade = powf(sat(1 - rr * rr), 1.4f) *
                     sat(1 - dl / (q.width * q.width * 1.5f));
        // A small part of a finger pad lands here. Its whorl centre normally
        // lies outside the transferred impression, leaving incomplete loops.
        float drift = .12f * sinf(y * 3.2f + .75f * x) + .06f * sinf(4 * x - y);
        float a = x + 1.38f + drift, b = y + .23f + .18f * x * x;
        float r = sqrtf(a * a * .43f + b * b);
        float theta = r / q.spacing * (2 * pi) + .37f * sinf(x * 3 + y * 5);
        V dir = unit(q.u * (a * .43f / q.width) + q.v * (b / q.height));
        float wear = .39f + .61f * noise(p * 21.5f);
        float strength = q.width < .16f ? .36f : .205f;
        n = unit(n + (dir - n * dot(n, dir)) *
                         (strength * pressure * cosf(theta) * Fade * wear));
        albedo = albedo * (1 + .014f * sinf(theta) * Fade * wear);
      }
    }
    if (mat == 2) {
      float sw = noise({p.x * .65f, p.y * 3, p.z * 3});
      float g = p.y * 51 + p.z * 35 + sw * 7.3f +
                noise({p.x * .34f, p.y * 10, p.z * 9}) * 1.52f;
      float stripe = powf(.5f + .5f * cosf(g), 8);
      float grain = noise({p.x * 4, p.y * 136, p.z * 100});
      albedo = albedo * (.84f + .23f * sw + .11f * grain - .083f * stripe);
      n = unit(n + V{0, .014f * sinf(g), .003f * grain});
      gloss = .12f;
      expn = 32;
    }
    if (mat == 3 || mat == 6) {
      gloss = mat == 3 ? .36f : .42f;
      expn = mat == 3 ? 125 : 55;
      float a = noise(p * 12);
      albedo = albedo * (.90f + .20f * a);
    }
    if (mat == 4) {
      gloss = .52f;
      expn = 64;
    }
    if (mat == 5) {
      gloss = .40f;
      expn = 50;
      albedo = albedo * (.95f + .09f * noise(p * 6));
    }
    if (mat == 7) {
      float a = noise(p * 27);
      albedo = albedo * (.94f + .08f * a);
    }
    if (mat == 9) {
      float k = cosf(p.x * 545) * cosf(p.y * 465 + p.z * 380);
      albedo = albedo * (.96f + .04f * k);
      gloss = .03f;
    }
  }
  int samples = quality;
  V t = unit(cross(n, fabs(n.z) > .85f ? V{1, 0, 0} : V{0, 0, 1})),
    b = cross(n, t);
  float rot = rnd(seed) * 2 * pi, phi = rnd(seed + 1);
  float occ = 0, lit = 0, spec = 0;
  V offs = p + n * .0016f;
  float dist = length(lightPos - p);
  for (int i = 0; i < samples; i++) {
    float u = (i + .5f) / samples, v = radical(i);
    float a = rot + 2 * pi * v;
    float r = sqrtf(u);
    V lp = lightPos +
           V{1.75f * r * cosf(a), .91f * r * sinf(a), 1.27f * r * sinf(a)};
    V l = unit(lp - p);
    float ndl = dot(n, l);
    if (ndl > 0 && trace(offs, l, dist + 1, true, true).id < 0) {
      lit += ndl;
      float dh = sat(dot(n, unit(l - d)));
      spec += powf(dh, expn);
    }
    if (i % 2 == 0) {
      float j = fract(v * 1.6f + phi);
      float theta = 2 * pi * fract(.618034f * (i / 2) + phi);
      V ad = t * (sqrtf(j) * cosf(theta)) + b * (sqrtf(j) * sinf(theta)) +
             n * sqrtf(1 - j);
      Hit h = trace(offs, ad, .86, false, true);
      if (h.id >= 0)
        occ += 1 - sqrtf(h.t / .86f);
    }
  }
  occ = 1 - occ / ((samples + 1) / 2);
  lit /= samples;
  spec /= samples;
  float sky = .24f + .16f * (n.z * .5f + .5f);
  float bounce = .045f + .07f * sat(-n.z + .20f);
  float rim = powf(sat(dot(n, unit(V{3, -3, 4} - p))), 2);
  V diffuse = V{.78f, .87f, 1.02f} * (sky * occ * occ) +
              V{1.0, .61, .37} * (bounce * occ) +
              V{1.32f, 1.10f, .86f} *
                  (lit * 1.62f * clamp(49 / (dist * dist), .42f, 1.4f)) +
              V{1.0, .81, .58} * (rim * .27f * occ);
  V c = albedo * diffuse +
        V{1, .83, .65} * (spec * gloss * (mat == 1 ? .35f : 1.f));
  if (detail && (mat == 3 || mat == 4 || mat == 6)) {
    V ref = d - n * (2 * dot(d, n));
    V lamp = unit(lightPos - p);
    float f = .025f + .80f * powf(1 - sat(-dot(d, n)), 5);
    float rect = expf(-powf((ref.x - lamp.x) / .19f, 6) -
                      powf((ref.z - lamp.z) / .33f, 6));
    c = c + V{1, .90, .80} * (rect * (.19f + f)) +
        V{.7, .81, .78} * f * (.16f + .19f * sat(ref.z));
  }
  return c;
}
// Across a glass interface use Snell refraction and Fresnel reflection. Rays
// through the headspace can exit through the back and reach the kitchen.
V refractRay(V d, V n, float eta) {
  float c = -dot(d, n);
  float b = 1 - eta * eta * (1 - c * c);
  return b < 0 ? d - n * (2 * dot(d, n))
               : unit(d * eta + n * (eta * c - sqrtf(b)));
}
V hitNormal(const Tri &q, Hit h, V d) {
  V n = unit(q.n0 * (1 - h.u - h.v) + q.n1 * h.u + q.n2 * h.v);
  return dot(n, d) > 0 ? n * -1 : n;
}
V shadeGlass(V p, V n, V d, uint32_t seed) {
  V through = refractRay(d, n, 1 / 1.49f), start = p + through * .0013f;
  Hit h = trace(start, through, 80);
  V under = {.39, .49, .41};
  if (h.id >= 0 && ts[h.id].mat == 11) {
    V back = start + through * h.t, normal = hitNormal(ts[h.id], h, through);
    through = refractRay(through, normal, 1.49f);
    start = back + through * .0013f;
    h = trace(start, through, 80, false, true);
  }
  if (h.id >= 0) {
    const Tri &q = ts[h.id];
    under = shade(start + through * h.t, hitNormal(q, h, through), through,
                  q.col, q.mat, seed);
  }
  V reflected = d - n * (2 * dot(n, d));
  float facing = sat(-dot(n, d)), fres = .045f + .92f * powf(1 - facing, 5);
  V r = reflected, lp = unit(lightPos - p);
  float shape =
      expf(-powf((r.x - lp.x) / .235f, 6) - powf((r.z - lp.z) / .55f, 6));
  float card =
      expf(-powf((r.x + .87f) / .10f, 4) - powf((r.z - .12f) / .54f, 6)) *
      sat(r.y + .7f);
  float bounce =
      expf(-powf((r.x - .82f) / .12f, 6) - powf((r.z - .11f) / .64f, 6)) *
      sat(r.y + .25f);
  float top = powf(sat(r.z), 3), edge = powf(1 - facing, 2.8f);
  V env = V{.18f, .22f, .21f} + V{.46f, .55f, .57f} * top +
          V{3.1f, 2.56f, 1.93f} * shape + V{1.8f, 1.85f, 1.68f} * card +
          V{1.91f, 1.45f, .93f} * bounce;
  float foot = expf(-powf((p.z - .084f) / .053f, 2)),
        lip = expf(-powf((p.z - 1.437f) / .019f, 2));
  return under * V{.968f, .980f, .955f} * (1 - fres) +
         env * (fres + .040f * edge) +
         V{.82f, .84f, .70f} * (.075f * foot + .025f * lip);
}
void readExactly(FILE *file, void *dest, size_t size, size_t count) {
  if (fread(dest, size, count, file) != count)
    throw runtime_error("Incomplete geometry stream");
}
int main(int ac, char **av) {
  if (ac != 18) {
    fprintf(
        stderr,
        "Expected mesh, temporary prefix, render size and scene parameters.\n");
    return 2;
  }
  FILE *f = fopen(av[1], "rb");
  if (!f)
    return 2;
  int count;
  readExactly(f, &count, 4, 1);
  for (int i = 0; i < count; i++) {
    float v[22];
    readExactly(f, v, 4, 22);
    V p[7];
    for (int j = 0; j < 7; j++)
      p[j] = {v[j * 3], v[j * 3 + 1], v[j * 3 + 2]};
    Tri t = {p[0], p[1] - p[0], p[2] - p[0], p[3],
             p[4], p[5],        p[6],        (int)v[21]};
    t.l = lo(p[0], lo(p[1], p[2]));
    t.h = hi(p[0], hi(p[1], p[2]));
    t.c = (t.l + t.h) * .5;
    ts.push_back(t);
  }
  int np;
  readExactly(f, &np, 4, 1);
  prints.resize(np);
  readExactly(f, prints.data(), sizeof(Imprint), np);
  fclose(f);
  build(0, ts.size());
  int w = atoi(av[3]), h = atoi(av[4]);
  quality = atoi(av[5]);
  detail = atoi(av[6]);
  V eye = {float(atof(av[7])), float(atof(av[8])), float(atof(av[9]))},
    aim = {float(atof(av[10])), float(atof(av[11])), float(atof(av[12]))};
  float span = atof(av[13]);
  lightPos = {float(atof(av[14])), float(atof(av[15])), float(atof(av[16]))};
  pressure = atof(av[17]);
  V dir = unit(aim - eye), right = unit(cross(V{0, 0, 1}, dir)),
    up = cross(dir, right);
  vector<unsigned char> pixels(w * h * 3);
  vector<float> depths(w * h);
#pragma omp parallel for schedule(dynamic, 3)
  for (int y = 0; y < h; y++)
    for (int x = 0; x < w; x++) {
      float u = (x + .5f) / w - .5f, v = .5f - (y + .5f) / h;
      V d = unit(dir + right * (u * span / length(aim - eye)) +
                 up * (v * span * h / w / length(aim - eye)));
      Hit hit = trace(eye, d, 100);
      V c = {.20, .28, .26};
      int at = y * w + x;
      depths[at] = hit.t;
      if (hit.id >= 0) {
        auto &q = ts[hit.id];
        V n = unit(q.n0 * (1 - hit.u - hit.v) + q.n1 * hit.u + q.n2 * hit.v);
        if (dot(n, d) > 0)
          n = n * -1;
        c = q.mat == 11
                ? shadeGlass(eye + d * hit.t, n, d, hash32(at))
                : shade(eye + d * hit.t, n, d, q.col, q.mat, hash32(at));
      }
      float vig = 1 - .34f * (u * u * 2.3f + v * v);
      for (int k = 0; k < 3; k++) {
        float a = max(0.f, c[k] * vig);
        a = a / (1 + .22f * a);
        a = 1.055f * powf(a, 1 / 2.4f) - .055f;
        float dith = (rnd(at + 99) - .5f) * (detail ? 1.7f : .65f);
        pixels[at * 3 + k] =
            (unsigned char)clamp(a * 255 + dith + .5f, 0.f, 255.f);
      }
    }
  string stem = av[2];
  f = fopen((stem + ".rgb").c_str(), "wb");
  fwrite(pixels.data(), 1, pixels.size(), f);
  fclose(f);
  f = fopen((stem + ".z").c_str(), "wb");
  fwrite(depths.data(), 4, depths.size(), f);
  fclose(f);
}
