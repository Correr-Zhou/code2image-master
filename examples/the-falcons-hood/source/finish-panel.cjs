/** Deterministic gesso tooth and fine pigment variation over the editable SVG. */
const fs = require('node:fs');
const { PNG } = require('pngjs');
const [file, strengthText, seedText] = process.argv.slice(2);
const png = PNG.sync.read(fs.readFileSync(file));
const strength = Number(strengthText);
let state = Number(seedText) >>> 0;
function grain() {
  state ^= state << 13;
  state ^= state >>> 17;
  state ^= state << 5;
  return (state >>> 0) / 4294967296;
}
function field(step) {
  const w = Math.ceil(png.width / step) + 2;
  const h = Math.ceil(png.height / step) + 2;
  const values = Float32Array.from({length: w * h}, () => grain() - 0.5);
  return (x, y) => {
    const xi = x / step, yi = y / step, i = Math.floor(xi), j = Math.floor(yi);
    const fx = xi - i, fy = yi - j, off = j * w + i;
    const top = (1-fx)*values[off] + fx*values[off+1];
    const bottom = (1-fx)*values[off+w] + fx*values[off+w+1];
    return top + fy * (bottom - top);
  };
}
const stain = field(123);
const tooth = field(4);
const middle = field(27);
for (let y = 0; y < png.height; y++) {
  for (let x = 0; x < png.width; x++) {
    const i = 4 * (y * png.width + x);
    const n = strength * ((grain() + grain() - 1) * 11.7 + tooth(x,y)*4.4 + middle(x,y)*4 + stain(x,y)*8);
    for(let k = 0; k < 3; k++) png.data[i+k] = Math.max(0, Math.min(255, Math.round(png.data[i+k] + n*[1,.93,.80][k])));
  }
}
const encoded = PNG.sync.write(png, {colorType:2,inputColorType:6, inputHasAlpha:true, deflateLevel:9});
const { crc32 } = require('node:zlib');
const parameters = JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'parameters.json'),'utf8'));
function metadata(key, text) {
  const kind = Buffer.from('iTXt');
  const data = Buffer.concat([Buffer.from(key), Buffer.alloc(5), Buffer.from(text, 'utf8')]);
  const size = Buffer.alloc(4), crc = Buffer.alloc(4);
  size.writeUInt32BE(data.length);
  crc.writeUInt32BE(crc32(Buffer.concat([kind,data])));
  return Buffer.concat([size,kind,data,crc]);
}
fs.writeFileSync(file,Buffer.concat([encoded.subarray(0,-12),metadata('Title',parameters.title),metadata('Description','Original code-drawn egg tempera painting on a digital gesso ground.'),encoded.subarray(-12)]));
