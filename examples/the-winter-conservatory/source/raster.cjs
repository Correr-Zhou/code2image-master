const fs = require('node:fs')
const {fontPath} = require('./font-assets.cjs')
const {Resvg} = require('@resvg/resvg-js')
const [input, output, width] = process.argv.slice(2)
const image = new Resvg(fs.readFileSync(input), {
  fitTo: {mode:'width',value:Number(width)},
  font:{loadSystemFonts:false,fontFiles:[fontPath('assets/LiberationSerif-Italic.ttf')]}
})
fs.writeFileSync(output,image.render().asPng())
