// Orthographic, two-sided triangle rasterizer. Depth is also used for the sun
// map.
#include <algorithm>
#include <cmath>
#include <cstdint>
extern "C" void draw(int w, int h, int n, const float *verts, float *depth,
                     int32_t *ids) {
  for (int t = 0; t < n; ++t) {
    const float *a = verts + t * 9, *b = a + 3, *c = b + 3;
    float bx = b[0] - a[0], by = b[1] - a[1], cx = c[0] - a[0],
          cy = c[1] - a[1], det = bx * cy - by * cx;
    if (std::abs(det) < 1e-7f)
      continue;
    int x0 = std::max(0, (int)std::floor(std::min({a[0], b[0], c[0]}))),
        x1 = std::min(w - 1, (int)std::ceil(std::max({a[0], b[0], c[0]})));
    int y0 = std::max(0, (int)std::floor(std::min({a[1], b[1], c[1]}))),
        y1 = std::min(h - 1, (int)std::ceil(std::max({a[1], b[1], c[1]})));
    for (int y = y0; y <= y1; ++y)
      for (int x = x0; x <= x1; ++x) {
        float px = x + .5f - a[0], py = y + .5f - a[1],
              u = (px * cy - py * cx) / det, v = (py * bx - px * by) / det;
        if (u >= -.00001f && v >= -.00001f && u + v <= 1.00001f) {
          float z = a[2] + u * (b[2] - a[2]) + v * (c[2] - a[2]);
          int i = y * w + x;
          if (z >= depth[i]) {
            depth[i] = z;
            ids[i] = t;
          }
        }
      }
  }
}
