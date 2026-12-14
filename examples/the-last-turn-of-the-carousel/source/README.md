# The Last Turn of the Carousel

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

This original airbrush illustration has a 2560 × 1440 canvas. The native drawing consists of editable Bézier contours, tapered carved locks, clipped spray, material gradients and projected circular pavilion geometry. The standalone `carousel.svg` opens in a vector editor. Its named groups include the pavilion, mounting pole, enamel and hooves, saddle and harness, mane, tail, bridle and rein. The PNG renderer adds a fine, seeded pigment grain over the vector drawing.

## Reproduce the PNG

Use Node.js 22.22.3. Copy this source folder to a fresh working directory. Run these commands inside the copy.

```sh
npm ci
node render.cjs ../final.png
```

The lockfile pins `@resvg/resvg-js` 2.6.2, its platform renderer and `pngjs` 7.0.0. The drawing uses self-contained geometry and colors.

## Edit the painting

`parameters.json` contains the main controls.

| Parameter | Effect |
| --- | --- |
| `camera` | Changes the projection of the pavilion, horse planes and mount. Yaw and tilt are in degrees. The selected view uses 27° yaw, −13° tilt and 1.22× zoom. |
| `litBulbs` | Lights a consecutive run around the rim, starting at the same socket. The painting uses four. The range is 0–18. The same positions guide the enamel glints and cast shadows. |
| `enamelLight`, `enamelShadow` | Set the warm forequarter spray and cooler hindquarter color using six-digit hex colors. |
| `saddleCloth` | Sets the central teal in the saddle cloth gradient. |
| `grain`, `seed` | Control the final pigment grain strength and deterministic surface variation. A grain of 0 gives the clean vector surface. |
| `width` | Sets the output width. The 16:9 aspect ratio follows the native view box. |

Edit the horse contours in `horse-shapes.cjs`, enamel modeling in `enamel.cjs`, flowing mane and tail centerlines in `fluting.cjs`, and face, tack and gilt ornament in `tack.cjs`. The mounting pole, light rail, cabinet and deck are drawn in `pavilion.cjs`. The selected camera coordinates the arrangement. Large camera edits may also require repositioning the painted cabinet and atmospheric backdrop.

To export a revised PNG and a fresh vector drawing from the parameters, run the following command.

```sh
node render.cjs ../revised.png --svg ../revised.svg
```

For manual vector edits, save a copy of `carousel.svg` and render that copy with the same pigment grain.

```sh
node render.cjs ../edited.png --from-svg ../edited.svg
```

The accepted PNG has SHA-256 `3891f35141f2a3e926bb855a7b0cbc662de86462441ef3234063dafba500d5b4`.
