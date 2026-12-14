// Resolve this artwork's pinned fonts, or use local copies.
const { existsSync } = require('node:fs');
const path = require('node:path');

const sharedFonts = {
  "fonts/LiberationSans-Bold.ttf": "../../../fonts/assets/showcase/LiberationSans-Bold.ttf",
  "fonts/LiberationSans-Regular.ttf": "../../../fonts/assets/showcase/LiberationSans-Regular.ttf",
  "fonts/LiberationSerif-Italic.ttf": "../../../fonts/assets/showcase/LiberationSerif-Italic.ttf"
};

function fontPath(name) {
  const local = path.resolve(__dirname, name);
  const key = path.relative(__dirname, local).split(path.sep).join('/');
  const shared = sharedFonts[key];
  return existsSync(local) || !shared ? local : path.resolve(__dirname, shared);
}

module.exports = { fontPath };
