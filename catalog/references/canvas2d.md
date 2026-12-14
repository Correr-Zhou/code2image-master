# Canvas 2D · Pixel clusters and integer-scale export

Set the canvas `width` and `height` in the browser, then call `getContext("2d")`. CSS dimensions control only the display area on the page. To draw a device with a limited palette, lay out its outline, shadows and highlights at integer coordinates on a small canvas first. You can draw a sloping edge one row at a time with `fillRect` rectangles of integer width. Set `imageSmoothingEnabled = false` on the output canvas, then use `drawImage` to enlarge the image by an integer factor. This setting controls image scaling. Ordinary path drawing can still produce antialiased edges. [Canvas specification](https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element)

Retain the drawing parameters and the JavaScript to revise individual marks. Declare dependencies and module routes in the browser project. Confirm that the canvas context, fonts and images are ready, then freeze the final frame and notify the exporter.
