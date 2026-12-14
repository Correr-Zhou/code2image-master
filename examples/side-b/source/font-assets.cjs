// Resolve this artwork's pinned fonts, or use local copies.
const { existsSync } = require('node:fs');
const path = require('node:path');

const sharedFonts = {
  "assets/DejaVuSans.ttf": "../../../fonts/assets/DejaVuSans.ttf"
};

function fontPath(name) {
  const local = path.resolve(__dirname, name);
  const key = path.relative(__dirname, local).split(path.sep).join('/');
  const shared = sharedFonts[key];
  return existsSync(local) || !shared ? local : path.resolve(__dirname, shared);
}

module.exports = { fontPath };
