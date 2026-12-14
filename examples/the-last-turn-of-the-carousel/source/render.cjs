const fs = require("node:fs");
const { Resvg } = require("@resvg/resvg-js");
const { PNG } = require("pngjs");
const { Paint, svg, space, lights, random } = require("./paint.cjs");
const { pavilion } = require("./pavilion.cjs");
const { horse } = require("./horse.cjs");
const params = require("./parameters.json");

function draw() {
  const paint = new Paint();
  const camera = params.camera;
  const bulbs = lights(params.litBulbs);
  const room = pavilion(camera, bulbs, paint, params);
  const figure = horse(space(camera), bulbs, paint, params);
  return svg(
    `<g id="pavilion">${room}</g><g id="carousel-horse">${figure}</g>`,
    paint.defs,
    params.title,
    params.width,
  );
}

const [output = "final.png", mode, vectorPath] = process.argv.slice(2);
if (mode && (!["--svg", "--from-svg"].includes(mode) || !vectorPath)) {
  throw new Error(
    "Usage: node render.cjs output.png [--svg output.svg | --from-svg edited.svg]",
  );
}
const drawing =
  mode === "--from-svg" ? fs.readFileSync(vectorPath, "utf8") : draw();
if (mode === "--svg") fs.writeFileSync(vectorPath, drawing);
const raster = new Resvg(drawing, {
  fitTo: { mode: "width", value: params.width },
}).render();

// Atomized deposit on the final surface. The seeded three-sample distribution
// favors small variations and preserves the color of narrow reflected bands.
const pixels = Buffer.from(raster.pixels);
const rand = random(params.seed);
for (let i = 0; i < pixels.length; i += 4) {
  const grain = (rand() + rand() + rand() - 1.5) * params.grain;
  for (let channel = 0; channel < 3; channel++) {
    pixels[i + channel] = Math.min(
      255,
      Math.max(0, Math.round(pixels[i + channel] + grain)),
    );
  }
}
fs.writeFileSync(
  output,
  PNG.sync.write(
    { width: raster.width, height: raster.height, data: pixels },
    { colorType: 2 },
  ),
);
