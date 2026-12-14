const fs = require("node:fs");
const { Resvg } = require("@resvg/resvg-js");

const [input, output, width] = process.argv.slice(2);
const options = width ? { fitTo: { mode: "width", value: Number(width) } } : {};
const renderer = new Resvg(fs.readFileSync(input), options);
fs.writeFileSync(output, renderer.render().asPng());
