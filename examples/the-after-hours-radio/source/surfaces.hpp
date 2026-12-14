// Stationary fields in object space keep the materials attached to the parts.
float noise2(float x, float y) {
  int i = floorf(x), j = floorf(y);
  float u = smooth(x - i), v = smooth(y - j);
  uint32_t h = uint32_t(i) * 34467917u + uint32_t(j) * 78403471u;
  float a = uniform(h), b = uniform(h + 34467917u), c = uniform(h + 78403471u),
        d = uniform(h + 34467917u + 78403471u);
  return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v;
}
float wood(V p) {
  // Long fibres and pores follow gently deflected annual rings in the bench.
  float along = p.x * .96f + p.y * .28f, across = p.y * .96f - p.x * .28f;
  float growth = noise2(along * .009f, across * .044f);
  float w = across + 2.5f * growth + .4f * noise2(along * .045f, across * .15f);
  float rings = .5f + .5f * cosf(w * .83f + 1.9f * noise2(along * .009f, across * .066f));
  float pore = noise2(along * .67f + w * .6f, w * 8.8f);
  return .83f + .14f * noise2(along * .056f, w * 1.68f) + .15f * growth - .11f * powf(rings, 7) -
         .19f * smooth((pore - .53f) * 4);
}
V materialNormal(V p, V n, int m, Mat &a) {
  if (m == enamel || m == backShell) {
    float u = p.x * .98f + p.y * .78f, v = p.z * .94f + p.y * .41f;
    float mx =
        .0030f * (noise2(u * 1.53f, v * 1.53f) - .5f) + .0022f * (noise2(u * .13f, v * .13f) - .5f);
    float my = .0030f * (noise2(u * 1.53f + 73, v * 1.53f) - .5f) +
               .0026f * (noise2(u * .13f, v * .13f + 37) - .5f);
    V e = unit(fabsf(n.z) < .9f ? cross(n, {0, 0, 1}) : cross(n, {0, 1, 0}));
    return unit(n + e * mx + cross(e, n) * my);
  }
  if (m == cap) {
    float dx = p.x - dialX, dz = p.z - dialZ, r = hypotf(dx, dz);
    if (r < 17.45f && r > .004f) {
      V radial = {dx / r, 0, dz / r};
      // Shallow dishing, circular lathe feed and a very fine concentric tool lay.
      float f = r * 2 * PI / .228f;
      float slope = -.0055f * r + .019f * sinf(f + .26f * sinf(r * 1.69f)) +
                    .011f * (noise2(44.3f, r * 27.0f) - .5f);
      n = unit(face.z + radial * slope);
      a.color = a.color * (.97f + .035f * cosf(f) + .025f * noise2(dx * 5.6f, dz * 5.6f));
    }
  }
  if (m == grille) {
    float lay = noise2(p.x * .11f + p.z * .09f, p.z * 5.1f);
    a.color = a.color * (.945f + .08f * lay + .034f * noise2(p.x * 3.2f, p.z * 3.2f));
    n = unit(n + V{.0024f * (lay - .5f), 0, .006f * (lay - .5f)});
  }
  if (m == ground)
    a.color = a.color * wood(p);
  return n;
}
// A soft, out-of-focus studio wall beyond the bench. World coordinates
// continue the gradient behind reflections as the camera angle changes.
V backdrop(V p) {
  float u = p.x * .848f + p.y * .530f;
  float glow = expf(-powf((u + 114.f) / 205.f, 2) - powf((p.z - 46.f) / 245.f, 2));
  return mix({.021f, .024f, .024f}, {.143f, .113f, .092f}, glow);
}
V cardReflection(const Card &l, V p, V r, float rough, int cardIndex, V &sample) {
  float den = dot(r, l.n);
  if (fabsf(den) < .00002f)
    return {};
  float t = dot(l.p - p, l.n) / den;
  if (t <= 0)
    return {};
  V local = p + r * t - l.p;
  float u = dot(local, l.u), v = dot(local, l.v);
  float width = std::max(.2f, rough * rough * t * 1.36f);
  float gain = cardBand(u, l.w, width) * cardBand(v, l.h, width);
  if (cardIndex == 0)
    gain *= .22f + .78f * smooth(.47f + 1.6f * u / l.w);
  sample =
      l.p + l.u * clamp(u, -.499f * l.w, .499f * l.w) + l.v * clamp(v, -.499f * l.h, .499f * l.h);
  return l.c * gain;
}

// Integrate the softbox image obscured by the wheel. In this local front
// region its turned envelope is the only tall blocker. Intersect each
// direction with both the rear and leading ends of the grip instead of
// assigning the whole glossy lobe the visibility of its single central ray.
float dialPenumbra(V p, V onCard, const Card &card) {
  const float radius = 19.48f;
  float total = 0;
  for (int j = 0; j < 3; j++)
    for (int i = 0; i < 9; i++) {
      float u = (i + .5f) / 9.f - .5f, v = (j + .5f) / 3.f - .5f;
      V source = onCard + card.u * (u * card.w * .71f) + card.v * (v * card.h * .91f);
      V ray = source - p;
      if (ray.y > -.01f) {
        total += 1;
        continue;
      }
      float lo = (-30.2f - p.y) / ray.y, hi = (-40.8f - p.y) / ray.y;
      float dx = p.x - dialX, dz = p.z - dialZ;
      float t =
          clamp(-(dx * ray.x + dz * ray.z) / (ray.x * ray.x + ray.z * ray.z + 1.e-8f), lo, hi);
      float dist = hypotf(dx + t * ray.x, dz + t * ray.z);
      total += smooth((dist - radius + 1.3f) / 2.6f);
    }
  return total / 27.f;
}
