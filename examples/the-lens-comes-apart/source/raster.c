/* Interpolate projected native triangles into an orthographic depth buffer. */
#include <math.h>
#include <stdint.h>
void raster(int w, int h, int count, const float *tri, const float *rgb,
            const int *parts, float *depth, uint8_t *image, uint8_t *ids) {
  for (int i = 0; i < count; i++) {
    const float *p = tri + 9 * i, *c = rgb + 9 * i;
    float ax = p[0], ay = p[1], bx = p[3], by = p[4], cx = p[6], cy = p[7];
    float det = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy);
    if (fabsf(det) < 0.00005)
      continue;
    int x0 = fmaxf(0, floorf(fminf(ax, fminf(bx, cx)))),
        x1 = fminf(w - 1, ceilf(fmaxf(ax, fmaxf(bx, cx))));
    int y0 = fmaxf(0, floorf(fminf(ay, fminf(by, cy)))),
        y1 = fminf(h - 1, ceilf(fmaxf(ay, fmaxf(by, cy))));
    for (int y = y0; y <= y1; y++)
      for (int x = x0; x <= x1; x++) {
        float u =
            ((by - cy) * (x + .5f - cx) + (cx - bx) * (y + .5f - cy)) / det;
        float v = ((cy - ay) * (x + .5f - cx) + (ax - cx) * (y + .5f - cy)) /
                  det,
              t = 1 - u - v;
        if (u < -.00003f || v < -.00003f || t < -.00003f)
          continue;
        int k = y * w + x;
        float z = u * p[2] + v * p[5] + t * p[8];
        if (z <= depth[k])
          continue;
        depth[k] = z;
        ids[k] = parts[i];
        for (int j = 0; j < 3; j++)
          image[k * 3 + j] = (uint8_t)fminf(
              255, fmaxf(0, u * c[j] + v * c[3 + j] + t * c[6 + j] + .5f));
      }
  }
}
