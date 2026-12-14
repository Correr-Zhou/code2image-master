# Polar lifeboat

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Use Python 3.12.13, Node.js 24.16 and npm. From this directory run:

```sh
npm install
python3 -B draw.py final.png
```

This writes the 2560 × 1440 PNG and a matching editable SVG beside it. Rendering uses the bundled DejaVu Sans font and @resvg/resvg-js 2.6.2. Python uses only its standard library. For an offline installation, point NODE_PATH at an existing installation of that exact npm package and native backend.

Edit parameters.json to change the seeded ocean marks, shell and section colors, lamp color or published size. Yaw, elevation and pitch are in degrees. The shipped camera is the selected near-broadside study view. Large camera or pitch changes need a new circulation and immersion check.

The hull is a parametric, projected set of cross sections in draw.py. voyage.py defines the exposed edges, connected interior and water surface. fittings.py contains the articulated two-segment solve used by the passenger. finish.py adds the environment, paper/ink marks, cockpit equipment and marine hardware. The illustration depicts a fictional survival craft.
