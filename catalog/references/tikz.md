# TikZ/PGF

Use named coordinates and node anchors to draw connections, for example from the east anchor of one label to the west anchor of another. Use a scope to manage local transformations and define shared line widths and fonts in styles. The width of the node text affects the bounding box. When the text varies by language, allow for inner padding and have the connections use the actual anchors.

Use the same fonts and math environment as the body text. Save the .tex file, the required TikZ libraries and the settings for the engine used. You can check the compilation log for missing fonts, undefined coordinates and missing packages. Whether the nodes are far enough apart also depends on the final text widths. Choose an appropriately cropped page only when you need to deliver a standalone figure.

[Official documentation](https://tikz.dev/tikz-shapes)
