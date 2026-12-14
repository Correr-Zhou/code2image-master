// Make an indexed PNG with exactly one ink and one paper. Each bit is a physical ink decision.
const fs = require('node:fs');
const zlib = require('node:zlib');
const {Resvg} = require('@resvg/resvg-js');
const {ink, paper, title} = require('./parameters.json');
const color = hex => Buffer.from(hex.slice(1), 'hex');
const crcTable = Uint32Array.from({length: 256}, (_, i) => {
  let n = i;
  for (let j = 0; j < 8; j++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1;
  return n >>> 0;
});
function chunk(id, data) {
  const body = Buffer.concat([Buffer.from(id, 'ascii'), data]), head = Buffer.alloc(4),
        tail = Buffer.alloc(4);
  let crc = 0xffffffff;
  for (const value of body) crc = crcTable[(crc ^ value) & 255] ^ (crc >>> 8);
  head.writeUInt32BE(data.length);
  tail.writeUInt32BE((crc ^ 0xffffffff) >>> 0);
  return Buffer.concat([head, body, tail]);
}
function print(svg, output) {
  const raster = new Resvg(svg, {fitTo: {mode: 'width', value: 2560}}).render();
  const {pixels, width, height} = raster, bytes = Math.ceil(width / 8) + 1,
                        rows = Buffer.alloc(height * bytes);
  const black = color(ink), light = color(paper), split = (black[0] + light[0]) * .5;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (pixels[4 * (width * y + x)] >= split) rows[y * bytes + 1 + (x >> 3)] |= 128 >> (x % 8);
    }
  }
  const header = Buffer.alloc(13);
  header.writeUInt32BE(width);
  header.writeUInt32BE(height, 4);
  header[8] = 1;
  header[9] = 3;
  const chunks = [
    Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', header),
    chunk('PLTE', Buffer.concat([black, light])), chunk('tEXt', Buffer.from('Title\0' + title, 'latin1')),
    chunk('IDAT', zlib.deflateSync(rows, {level: 9})), chunk('IEND', Buffer.alloc(0))
  ];
  fs.writeFileSync(output, Buffer.concat(chunks));
}
module.exports = {print};
