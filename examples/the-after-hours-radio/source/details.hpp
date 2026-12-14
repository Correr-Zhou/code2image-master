// The surface of each bore is independent of the sheet: the flared entrance
// catches the stripbox, the shorter cylindrical throat shades the opening.
void punchedLips() {
  int rows = ceilf(gh / (2 * holePitch * .8660254f)), cols = ceilf(gw / (2 * holePitch));
  for (int j = -rows; j <= rows; j++)
    for (int i = -cols; i <= cols; i++) {
      float u = (i + .5f * (j & 1)) * holePitch, v = j * .8660254f * holePitch;
      if (!allowedHole(u, v))
        continue;
      float r = holeRadius;
      const float frontY = -27.815f;
      V origin = {gx + u, frontY, gz + v};
      // Each hole has a rolled entry, a sheared land, and a dark underside.
      turned(origin, face,
             {{r + .012f, .0015f}, {r - .018f, -.026f}, {r - .091f, -.068f}, {r - .116f, -.119f}},
             grilleLip, 18);
      turned(origin, face, {{r - .116f, -.119f}, {r - .122f, -.54f}, {r - .07f, -.615f}}, boreWall,
             18);
    }
}
// Each cut intersects both helical families at the root of a diamond.
// A small flat facet is left at the peak, as on a fine rolled knurl.
void diamondRing() {
  const int count = std::clamp(int(param("knurl_count", 124)), 50, 220), rows = 11;
  const float pitch = 2 * PI / count, lo = 5.02f, hi = 12.08f;
  auto point = [&](float angle, float t, float radius) {
    return dial + face.apply({radius * cosf(angle), radius * sinf(angle), t});
  };
  float step = (hi - lo) / (rows + 1);
  for (int j = 0; j < rows + 2; j++)
    for (int i = 0; i < count; i++) {
      float a = (i + .5f * (j & 1)) * pitch, t = lo + j * step;
      std::array<V, 4> valley, peak;
      const float da[4] = {-.5f * pitch, 0, .5f * pitch, 0}, dt[4] = {0, step, 0, -step};
      for (int k = 0; k < 4; k++) {
        valley[k] = point(a + da[k], clamp(t + dt[k], lo, hi), 19.10f);
        peak[k] = point(a + da[k] * .16f, clamp(t + dt[k] * .16f, lo, hi), 19.46f);
      }
      for (int k = 0; k < 4; k++) {
        int n = (k + 1) % 4;
        flat(valley[k], valley[n], peak[n], dialWall);
        flat(valley[k], peak[n], peak[k], dialWall);
      }
      flat(peak[0], peak[1], peak[2], dialWall);
      flat(peak[0], peak[2], peak[3], dialWall);
    }
}
void fineParts() {
  punchedLips();
  diamondRing();
  // Thin rail under the movable, glass-covered station needle.
  housing({51, -28.31f, 70.04f}, 47.9, .16, .06, .07, .015f, printed);
  for (int k = 0; k <= 23; k++) {
    float h = k % 5 == 0 ? .86f : .40f;
    housing({27.5f + k * 2.035f, -28.32f, 69.91f + h * .5f}, .13, h, .07, .055f, .02f, printed);
  }
  float cursor = 27.3f + 47.f * param("station", .57);
  housing({cursor, -28.5f, 74.90f}, 1.38, .64, .21, .17, .06, metal);
  // Two small swaged sleeves and the split retaining clip.
  V rod = {-65, 14.8f, 94.5f};
  for (float x : {6.2f, 111.7f})
    turned(rod, alongX, {{2.02f, x}, {2.19f, x + .12f}, {2.19f, x + .67f}, {2.02f, x + .82f}},
           silver, 64);
  turned(rod, alongX, {{2.02f, 117.1f}, {2.47f, 117.32f}, {2.47f, 119.0f}, {1.65f, 119.22f}},
         darkMetal, 64);
  // Ribs and a warm telltale on the recessed side control.
  for (int i = 0; i < 9; i++)
    housing({87.36f, -6.48f + i * 1.00f, 66.6f}, .32, 2.42, .45, .14, .07, darkMetal, rightSide);
  housing({86.89f, 5.97f, 66.6f}, .65, 2.27, .11, .18, .04, indexMat, rightSide);
}
