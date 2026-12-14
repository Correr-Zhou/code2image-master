// Resolve this artwork's pinned fonts, or use local copies.
const { existsSync, readdirSync } = require('node:fs');
const path = require('node:path');

const sharedFonts = {
  "fonts/LiberationMono-Regular.ttf": "../../../runtime/workbench-fonts/liberation-mono-regular/font.ttf",
  "fonts/LiberationSans-Bold.ttf": "../../../fonts/assets/showcase/LiberationSans-Bold.ttf",
  "fonts/LiberationSans-Regular.ttf": "../../../fonts/assets/showcase/LiberationSans-Regular.ttf",
  "fonts/LiberationSerif-Italic.ttf": "../../../fonts/assets/showcase/LiberationSerif-Italic.ttf",
  "fonts/LiberationSerif-Regular.ttf": "../../../fonts/assets/showcase/LiberationSerif-Regular.ttf"
};

function fontPath(name) {
  const local = path.resolve(__dirname, name);
  const key = path.relative(__dirname, local).split(path.sep).join('/');
  const shared = sharedFonts[key];
  return existsSync(local) || !shared ? local : path.resolve(__dirname, shared);
}

function fontFiles(directory) {
  const local = path.resolve(__dirname, directory);
  const relatives = Object.keys(sharedFonts).filter(name =>
    path.dirname(path.resolve(__dirname, name)) === local
  );
  const names = new Set(relatives.map(name => path.basename(name)));
  if (existsSync(local)) {
    for (const name of readdirSync(local)) {
      if (name.endsWith('.ttf')) names.add(name);
    }
  }
  return [...names].sort().map(name => fontPath(path.join(local, name)));
}

module.exports = { fontPath, fontFiles };
