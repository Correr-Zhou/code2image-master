# resvg module

In Node, pass the SVG to `new Resvg(svg, { fitTo: { mode: 'original' } })`, then call `render().asPng()`. The npm package uses platform-specific native bindings. Check installation and import on the target platform and declare the actual fonts and local resources. [Official Node API and types](https://github.com/thx/resvg-js)

## Delivering the same layout as SVG and PNG

Keep the original SVG with its dimensions and `viewBox`. Pass the raster output to the stages that need pixels. Set the background explicitly when the rasterizer should produce an opaque image. Leave it transparent when a later stage applies the paper color.

- *Spring Beneath the Bridge* uses resvg to produce the finished PNG from editable pen paths written in Python. [Rasterizer source](../../examples/spring-beneath-the-bridge/source/raster.cjs) · [Artwork record](../../examples/spring-beneath-the-bridge/evidence.json)
- *The Sail Comes Down* uses resvg to rasterize the carved plate, then applies the ink and paper palette in the print stage. [Print source](../../examples/the-sail-comes-down/source/press.cjs) · [Artwork record](../../examples/the-sail-comes-down/evidence.json)
- *Read the City* explicitly loads its bundled Liberation Sans fonts before rasterizing the editable poster. [Renderer source](../../examples/read-the-city/source/render.cjs) · [Artwork record](../../examples/read-the-city/evidence.json)
