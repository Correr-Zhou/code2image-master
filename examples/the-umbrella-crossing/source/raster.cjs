/* Resolve anti-aliased edge samples back to the closest physical swatch.
   Emit an indexed, opaque PNG; each pixel names a paper/ink color. */
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const { Resvg } = require('@resvg/resvg-js');
const [input, output, parameterFile = path.join(__dirname, 'parameters.json')] = process.argv.slice(2);
const params = JSON.parse(fs.readFileSync(parameterFile, 'utf8'));
const palette = Object.values(params.inks).map(hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)));
const raster = new Resvg(fs.readFileSync(input)).render();
const {width, height, pixels} = raster;
const scan = Buffer.alloc(height * (width + 1));
const colors = new Map();
for (let y = 0, j = 0; y < height; y++) {
  const start = y * (width + 1) + 1;
  for (let x = 0; x < width; x++, j += 4) {
    const r = pixels[j], g = pixels[j + 1], b = pixels[j + 2];
    const key = (r << 16) | (g << 8) | b;
    let best = colors.get(key);
    if (best === undefined) {
      let distance = Infinity;
      for (let i = 0; i < palette.length; i++) {
        const [pr, pg, pb] = palette[i];
        const d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2;
        if (d < distance) { distance = d; best = i; }
      }
      colors.set(key, best);
    }
    scan[start + x] = best;
  }
}
const crcTable = Array.from({length: 256}, (_, i) => {
  let v = i;
  for (let k = 0; k < 8; k++) v = (v & 1) ? (0xedb88320 ^ (v >>> 1)) : v >>> 1;
  return v >>> 0;
});
function chunk(name, payload) {
  const data = Buffer.concat([Buffer.from(name), payload]);
  let crc = 0xffffffff;
  for (const byte of data) crc = (crc >>> 8) ^ crcTable[(crc ^ byte) & 255];
  const result = Buffer.alloc(data.length + 8);
  result.writeUInt32BE(payload.length);
  data.copy(result, 4);
  result.writeUInt32BE((crc ^ 0xffffffff) >>> 0, result.length - 4);
  return result;
}
const header = Buffer.alloc(13);
header.writeUInt32BE(width); header.writeUInt32BE(height, 4);
header[8] = 8; header[9] = 3;
fs.writeFileSync(output, Buffer.concat([
  Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', header),
  chunk('PLTE', Buffer.from(palette.flat())),
  chunk('tEXt', Buffer.from('Title\0The Umbrella Crossing')),
  chunk('IDAT', zlib.deflateSync(scan, {level: 9})), chunk('IEND', Buffer.alloc(0))
]));
