// Cabinet dimensions and all turned sections are in millimetres.
// Local (u,v,t) on a part means across, up, outward from its mounting plane.
int enamel, backShell, gasket, metal, grille, liner, scaleMat, indexMat, silver, foot, ground, cap,
    crystal;
int grilleLip, boreWall, dialWall, darkMetal, coneMat, coneSurround, coneDome, scaleInk, printed,
    socket, rimMetal;
const Basis rightSide = {{0, 1, 0}, {0, 0, 1}, {1, 0, 0}};
const float gx = -31, gz = 47, gw = 94, gh = 65, dialX = 51, dialZ = 37;
const V dial = {dialX, -26.3f, dialZ};
float holePitch, holeRadius, holeChamfer = .12f;
bool fullDetail = true;
float roundRectSDF(float x, float z, float w, float h, float r) {
  float a = fabsf(x) - w * .5f + r, b = fabsf(z) - h * .5f + r;
  return hypotf(std::max(a, 0.f), std::max(b, 0.f)) + std::min(std::max(a, b), 0.f) - r;
}
bool allowedHole(float x, float z) {
  return roundRectSDF(x, z, gw - 4.4f, gh - 4.4f, 3.5f) < -holeRadius;
}
bool cutout(int m, V p) {
  if (m == grille) {
    float x = p.x - gx, z = p.z - gz, spacing = holePitch * .8660254f;
    int row = lroundf(z / spacing);
    float cz = row * spacing;
    float cx = x - remainderf(x - (row & 1) * holePitch * .5f, holePitch);
    return (x - cx) * (x - cx) + (z - cz) * (z - cz) < holeRadius * holeRadius &&
           allowedHole(cx, cz);
  }
  if (m == enamel && p.y < -24) {
    return roundRectSDF(p.x - gx, p.z - gz, gw - 1.3f, gh - 1.3f, 4.f) < 0 ||
           roundRectSDF(p.x - 51, p.z - 72, 52.f, 7.3f, 1.8f) < 0;
  }
  if (m == gasket && p.y < -25 && fabsf(p.x - gx) < 48)
    return roundRectSDF(p.x - gx, p.z - gz, gw - 1.7f, gh - 1.7f, 4.f) < 0;
  return false;
}
void materialsForRadio() {
  enamel = material({param("enamel_r", .017), param("enamel_g", .043), param("enamel_b", .046)},
                    .095, .18);
  backShell = material({.020, .037, .039}, .12, .24);
  grilleLip = material({.215, .223, .211}, .83, .29);
  boreWall = material({.067, .072, .069}, .52, .42);
  gasket = material({.009, .011, .010}, .04, .54);
  metal = material({.44, .41, .35}, .89, .245);
  grille = material({.174, .185, .177}, .78, .27);
  liner = material({.016, .018, .017}, .025, .56);
  scaleMat = material({.046, .027, .015}, .25, .34);
  indexMat = material({.94, .268, .045}, .16, .27, .34);
  silver = material({.61, .595, .545}, .96, .19);
  foot = material({.028, .025, .022}, .02, .65);
  ground = material({.153, .107, .074}, .03, .62);
  cap = material({.46, .451, .397}, .94, .27);
  dialWall = material({.307, .304, .276}, .92, .26);
  crystal = material({.001, .002, .002}, 0, .11);
  darkMetal = material({.095, .099, .095}, .78, .30);
  rimMetal = material({.39, .371, .321}, .91, .155);
  coneMat = material({.026, .029, .027}, .03, .67);
  coneSurround = material({.033, .035, .032}, .03, .46);
  coneDome = material({.036, .035, .031}, .05, .52);
  scaleInk = material({.59, .48, .307}, .32, .36, .11);
  printed = material({.19, .159, .104}, .27, .4);
  socket = material({.004, .005, .004}, .12, .36);
}
void cabinet() {
  for (float x : {-65.f, 65.f})
    for (float y : {-15.f, 15.f}) {
      housing({x, y, 1.96}, 20.4, 11.9, 3.92, 3.2, .8, foot, top);
      housing({x, y, 4.12}, 19.6, 11.2, 1.30, 2.7, .44, gasket, top);
    }
  housing({0, -3.55, 47.5}, 172, 86, 44.9, 9.5, 3.15, enamel);
  housing({0, 19.28, 47.5}, 171.1, 85.1, 1.7, 9.15, .4, gasket);
  housing({0, 22.72, 47.5}, 171.85, 85.85, 6.51, 9.44, 1.18, backShell);
}
void acousticAssembly() {
  housing({gx, -25.8f, gz}, gw + 2.8f, gh + 2.8f, 2.7, 5.35, .76, gasket);
  housing({gx, -27.5075f, gz}, gw, gh, .615, 4.9, .26, grille);
  housing({gx, -20.f, gz}, gw - 1, gh - 1, 2.8, 4, .65, liner);
  V driver = {gx - .8f, -21.9f, gz};
  turned(driver, face, {{0, -.03f}, {8, -.03f}, {18, .9f}, {24, 2.55f}, {25.8f, 2.55f}}, coneMat);
  turned(driver, face,
         {{23.5f, 2.25f},
          {24.2f, 2.9f},
          {25.3f, 3.38f},
          {26.2f, 3.52f},
          {27, 3.24f},
          {27.9f, 2.4f},
          {28.8f, 1.15f},
          {30, 1.12f}},
         coneSurround);
  turned(driver, face, {{0, 2.6f}, {3, 2.47f}, {5.7f, 1.84f}, {7.7f, .62f}, {8.2f, .1f}}, coneDome);
}
void tuner() {
  housing({51, -26.34f, 72}, 55.5, 10.8, 1.78, 2.85, .74, darkMetal);
  housing({51, -27.00f, 72}, 54.3, 9.55, 1.63, 2.3, .63, gasket);
  housing({51, -27.99f, 72}, 52.3, 7.72, .54, 1.77, .22, scaleMat);
  housing({51, -28.85f, 72}, 52.65, 8.04, .52, 1.86, .20, crystal);
  for (int i = 0; i <= 46; i++) {
    float x = 27.5f + i * 1.02f, h = i % 5 == 0 ? 2.65f : 1.17f;
    housing({x, -28.32f, 73.7f - h * .5f}, i % 5 == 0 ? .22f : .155f, h, .12, .069f, .025f,
            scaleInk);
  }
  float indexX = 27.3f + 47.0f * param("station", .57);
  housing({indexX, -28.56f, 72.05f}, .53, 6.12, .18, .12, .05, indexMat);
}
void tuningWheel() {
  turned(dial, face,
         {{0, -.2f},
          {20.2f, -.2f},
          {21.14f, .32f},
          {21.45f, .79f},
          {21.45f, 1.16f},
          {20.7f, 1.8f},
          {0, 1.8f}},
         gasket);
  turned(dial, face,
         {{0, 1.31f},
          {20.15f, 1.31f},
          {20.7f, 1.63f},
          {20.7f, 1.92f},
          {20.4f, 2.18f},
          {16.1f, 2.18f},
          {16.1f, 3.98f},
          {0, 3.98f}},
         darkMetal);
  turned(dial, face,
         {{0, 3.15f},
          {18, 3.15f},
          {19, 3.69f},
          {19.38f, 4.2f},
          {19.38f, 4.9f},
          {19.06f, 5.05f},
          {19.06f, 12.0f},
          {19.45f, 12.15f},
          {19.45f, 12.95f},
          {19.25f, 13.41f},
          {18.82f, 13.84f},
          {18.45f, 14.01f},
          {0, 14.01f}},
         rimMetal, 180);
  turned(dial, face,
         {{0, 14.47f},
          {5, 14.5f},
          {9.5f, 14.63f},
          {13.2f, 14.81f},
          {16.0f, 15.02f},
          {17.3f, 15.16f},
          {17.63f, 15.14f},
          {17.9f, 14.97f},
          {18.51f, 14.24f},
          {18.61f, 14.04f},
          {18.61f, 13.91f}},
         cap, 200);
}
void antenna() {
  V c = {-65, 14.8f, 94.5f};
  housing({-65.2f, 14.8f, 90.95f}, 9.0, 9.1, 2.44, 2.35, .62, gasket, top);
  housing({-65.12f, 14.8f, 92.4f}, 6.2, 6.8, 3.65, 1.6, .55, darkMetal, top);
  turned(c, alongX,
         {{0, -3.8f}, {2.7f, -3.8f}, {3.18f, -3.22f}, {3.18f, 2.6f}, {2.85f, 3.03f}, {0, 3.03f}},
         metal, 64);
  turned(c, alongX,
         {{0, 2.7f},
          {2.06f, 2.7f},
          {2.06f, 113.2f},
          {1.85f, 113.55f},
          {1.63f, 113.55f},
          {1.63f, 120.1f},
          {1.43f, 120.5f},
          {1.16f, 120.5f},
          {1.16f, 125.1f},
          {2.13f, 125.41f},
          {2.24f, 125.81f},
          {2.24f, 127.82f},
          {2.03f, 128.23f},
          {0, 128.23f}},
         metal, 64);
  housing({53.7f, 14.8f, 91.32f}, 5.5, 5.7, 2.62, 1.23, .46, gasket, top);
}
void sideControls() {
  V c = {85.96f, -1.8f, 66.6f};
  housing(c, 19.8, 6.5, 1.05, 2.7, .45, darkMetal, rightSide);
  housing(c + V{.44f, 0, 0}, 18.85, 5.62, .65, 2.32, .26, gasket, rightSide);
  housing(c + V{.89f, -.5f, 0}, 13.2, 3.74, 1.02, 1.54, .38, dialWall, rightSide);
  V phone = {85.93f, -1.8f, 55.1f};
  turned(phone, rightSide,
         {{0, -.14f}, {2.75f, -.14f}, {2.97f, .22f}, {2.83f, .46f}, {2.2f, .46f}, {1.7f, .06f}},
         darkMetal, 64);
  turned(phone, rightSide, {{1.76f, .09f}, {0, .09f}}, socket, 64);
}
void studio() {
  panel({-47, -103, param("strip_height", 40)}, {1, 0, -.20f}, {0, 0, 1}, 202, 20,
        {1, .969f, .875f});
  cards.back().c = cards.back().c * param("strip_power", 5.4f);
  panel({-102, -52, 173}, {1, .30f, 0}, {.25f, 1, .61f}, 139, 86, {3.55f, 3.64f, 3.48f});
  panel({123, 34, 117}, {0, 1, -.13f}, {-.3f, 0, 1}, 53, 122, {3.45f, 2.95f, 2.39f});
  panel({32, -120, 109}, {1, 0, 0}, {0, .5f, 1}, 90, 80, {.82f, .89f, .98f});
}
#include "details.hpp"
void scene() {
  fullDetail = param("detail", 1) > 0;
  holePitch = param("hole_pitch", 2.12f);
  holeRadius = holePitch * .316f;
  materialsForRadio();
  cabinet();
  acousticAssembly();
  tuner();
  tuningWheel();
  antenna();
  sideControls();
  studio();
  if (fullDetail)
    fineParts();
}
