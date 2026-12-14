#include "render.hpp"
std::map<std::string, float> setting;
float param(const char *name, float fallback) {
  return setting.count(name) ? setting[name] : fallback;
}
#include "model.hpp"
struct Camera {
  V pos, forward, right, up;
  float hw, hh, distance;
  Camera(float az, float el, float dist, float width, float tx, float tz) {
    float a = az * PI / 180, e = el * PI / 180;
    V target = {tx, 0, tz};
    pos = target + V{sinf(a) * cosf(e), -cosf(a) * cosf(e), sinf(e)} * dist;
    forward = unit(target - pos);
    right = unit(cross(forward, {0, 0, 1}));
    up = cross(right, forward);
    hw = width * .5f / dist;
    hh = hw * 9 / 16;
    distance = dist;
  }
  V ray(float u, float v) const {
    return unit(forward + right * ((2 * u - 1) * hw) + up * ((1 - 2 * v) * hh));
  }
};
V sky(V d) { return mix({.045, .048, .052}, {.086, .095, .104}, clamp(d.z * .8f + .28f)); }
float cardBand(float coord, float extent, float blur) {
  float t1 = (coord + extent * .5f) / blur, t2 = (coord - extent * .5f) / blur;
  auto cdf = [](float x) { return x / sqrtf(1 + x * x); };
  return .5f * (cdf(t1) - cdf(t2));
}
#include "surfaces.hpp"
V light(V p, V n, V view, int m, uint32_t seed, int depth);
V trace(V o, V d, uint32_t seed, int depth, int skip = -1) {
  float floorT = d.z < -.000001f ? -o.z / d.z : 1.e20f;
  Hit h = hit(o, d, floorT, false, skip);
  if (h.i < 0) {
    V backDirection = {-.53f, .848f, 0};
    float approach = dot(d, backDirection);
    float wallT = approach > .0001f ? (340.f - dot(o, backDirection)) / approach : 1.e20f;
    V wall = wallT > 0 && wallT < 1.e10f ? backdrop(o + d * wallT) : sky(d);
    if (floorT > 3000)
      return wall;
    V groundLight = light(o + d * floorT, {0, 0, 1}, -d, ground, seed, depth);
    return mix(groundLight, wall, smooth((dot(o + d * floorT, backDirection) - 65.f) / 271.f));
  }
  auto &t = tris[h.i];
  V n = unit(t.n[0] * (1 - h.u - h.v) + t.n[1] * h.u + t.n[2] * h.v);
  if (dot(n, d) > 0)
    n = -n;
  V p = o + d * h.t;
  V surface = light(p, n, -d, t.m, seed, depth);
  if (t.m == crystal) {
    float cosI = -dot(d, n), eta = 1.f / 1.51f;
    V bent = unit(d * eta + n * (eta * cosI - sqrtf(1 - eta * eta * (1 - cosI * cosI))));
    V transmitted = trace(p + bent * .43f, d, seed + 32, depth + 1, crystal);
    return surface + transmitted * V{.86f, .84f, .79f};
  }
  return surface;
}
V light(V p, V n, V view, int m, uint32_t seed, int depth) {
  Mat a = materials[m];
  n = materialNormal(p, n, m, a);
  V reflection = n * (2 * dot(n, view)) - view;
  float fres = powf(1 - clamp(dot(view, n)), 5);
  V f0 = mix(grey(.041f), a.color, a.metal), F = mix(f0, grey(1), fres);
  V diffuse = a.color * (1 - a.metal);
  V out = diffuse * (m == ground ? .15f : .22f) + a.color * a.emit;
  if (m == ground)
    F = grey(.023f + .095f * fres);
  V env = sky(reflection);
  if (depth == 0 && m != ground && a.rough < .4f) {
    V bounce = reflection;
    if (m == enamel) {
      V u = unit(cross(reflection, {0, 0, 1})), v = cross(u, reflection);
      float r = sqrtf(uniform(seed + 332)) * .156f, phi = 2 * PI * uniform(seed + 449);
      bounce = unit(reflection + u * (r * cosf(phi)) + v * (r * sinf(phi)));
    }
    env = trace(p + n * .018f, bounce, seed + 9301, 1);
    if (m == enamel)
      env = mix(sky(reflection), env, .59f);
  }
  out += F * env;
  int k = 0;
  for (auto &l : cards) {
    V delta = l.p - p;
    float distance = length(delta);
    V ldir = delta / distance;
    float ndl = dot(n, ldir), angle = fabsf(dot(l.n, ldir));
    float solid = l.w * l.h * angle / (distance * distance + .27f * l.w * l.h);
    // The direct diffuse penumbra is sampled on the surface of each softbox.
    if (ndl > 0) {
      V target = l.p + l.u * ((uniform(seed + 31 * k) - .5f) * l.w) +
                 l.v * ((uniform(seed + 911 + 31 * k) - .5f) * l.h);
      V sd = target - p;
      float len = length(sd);
      bool visible = depth > 0 || hit(p + n * .014f, sd / len, len - .03f, true, crystal).i < 0;
      out += diffuse * l.c * (std::max(0.f, ndl) * solid / PI * (visible ? 1 : 0));
    }
    if (ndl > -.075f) {
      V sample = l.p;
      V ref = cardReflection(l, p, reflection, a.rough, k, sample);
      if (m == cap) {
        float r = hypotf(p.x - dialX, p.z - dialZ);
        if (r < 17.45f && r > .001f) {
          V radial = {(p.x - dialX) / r, 0, (p.z - dialZ) / r};
          V sum{};
          // Integrate a spread of tool-groove slopes across the circular lay.
          const float slope[7] = {-.28f, -.155f, -.078f, 0, .078f, .155f, .28f};
          const float weight[7] = {.065f, .135f, .19f, .22f, .19f, .135f, .065f};
          for (int j = 0; j < 7; j++) {
            V micro = unit(n + radial * slope[j]), q;
            sum += cardReflection(l, p, micro * (2 * dot(micro, view)) - view, .205f, k, q) *
                   weight[j];
          }
          ref = sum;
        }
      }
      if (depth == 0 && ref.x > .028f) {
        V path = sample - p;
        float dist = length(path);
        if (m == enamel && p.y < -25.99f && p.x > 18 && p.z < 65 && n.y < -.95f) {
          float visible = dialPenumbra(p, sample, l);
          ref = ref * (.19f + .81f * visible);
        } else if (hit(p + n * .018f, path / dist, dist - .04f, true, crystal).i >= 0)
          ref = ref * .14f;
      }
      out += F * ref * smooth((ndl + .075f) / .18f);
    }
    k++;
  }
  if (m == ground) {
    float dx = std::max(fabsf(p.x) - 83.f, 0.f), dy = std::max(fabsf(p.y) - 24.f, 0.f);
    float edgeDist = sqrtf(dx * dx + dy * dy);
    out = out * (1 - .55f * expf(-edgeDist / 9.4f));
  }
  return out;
}
float transfer(float v) {
  v = std::max(v, 0.f);
  v = v * (1 + .025f * v) / (1 + v * .88f);
  return v < .0031308f ? 12.92f * v : 1.055f * powf(v, 1 / 2.4f) - .055f;
}
int main(int argc, char **argv) {
  if (argc != 3)
    return 2;
  std::ifstream params(argv[1]);
  std::string key;
  float val;
  while (params >> key >> val)
    setting[key] = val;
  int width = param("width", 800), height = width * 9 / 16, N = param("grid", 2);
  scene();
  build(0, tris.size());
  Camera camera(param("az", 23), param("el", 13), param("distance", 410), param("frame", 226),
                param("target_x", 0), param("target_z", 43));
  vector<unsigned char> pixels(width * height * 3);
  float exposure = param("exposure", 1);
#pragma omp parallel for schedule(dynamic, 4)
  for (int y = 0; y < height; y++)
    for (int x = 0; x < width; x++) {
      V c{};
      int idx = y * width + x;
      for (int j = 0; j < N; j++)
        for (int i = 0; i < N; i++) {
          uint32_t seed = scramble(idx * 234287u + (j * N + i) * 370919u + 567u);
          V d = camera.ray((x + (i + uniform(seed + 917)) / N) / width,
                           (y + (j + uniform(seed + 118)) / N) / height);
          c += trace(camera.pos, d, seed, 0);
        }
      c = c * (exposure / (N * N));
      float grain = (uniform(idx + 19244) - .5f) * .9f;
      for (int k = 0; k < 3; k++)
        pixels[idx * 3 + k] = clamp(255 * transfer(c[k]) + grain + .5f, 0, 255);
    }
  std::ofstream of(argv[2], std::ios::binary);
  of << "P6\n" << width << " " << height << "\n255\n";
  of.write((char *)pixels.data(), pixels.size());
  return of.good() ? 0 : 1;
}
