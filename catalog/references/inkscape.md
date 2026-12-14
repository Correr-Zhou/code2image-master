# Inkscape

In the source SVG, assign a unique ID to each layer, text element, and main object that you want to edit or export separately. Choose the viewBox, page dimensions, and fonts. An object's geometric bounds may differ from its visual bounds, which include strokes and filters. Before a batch export, decide whether the page, the drawing, or a specified object sets the bounds.

If Inkscape is available, you can first use `inkscape --query-all file.svg` to view the IDs and bounds of queryable objects. Check that the target exists and its dimensions are reasonable. Keep the original SVG and the actual fonts. When you need to preserve a fixed appearance, make a separate export. Deliver the file with text converted to paths separately from the source document with editable text.

[Official documentation](https://inkscape.org/doc/inkscape-man.html)
