# Techniques for making ASCII art

## Measure the true shape of the character cell

Fix the monospaced font, type size, line spacing, and foreground and background colors. Measure the actual character advance width and line height. Divide the source composition according to this aspect ratio and sample the entire area covered by each cell. Sampling at a single point or assuming square cells will stretch round faces and clock faces into elongated ovals. For plain-text delivery you must also preserve consecutive spaces, line breaks, and leading whitespace. Turn off automatic line wrapping and ligatures.

## Build your own ink coverage scale

Rasterize each candidate character in an identical cell using the final font. Measure its actual ink coverage and order the characters from the space to the densest glyph. Map brightness to this scale, then use the dominant edge direction to choose among characters with similar coverage. Give sloping edges diagonal strokes and keep vertical strokes continuous along upright columns. Where necessary, choose characters by hand for small features such as eyes, points, and notches. The individual characters should be interesting up close and still form a coherent whole from a distance.

## Check the silhouette against the typesetting

Calibrate the grid by drawing a box of known proportions on it, then see whether the sides of the subject’s narrowest gap remain clearly separated. If strong horizontal stripes appear in large dark areas, replace dense characters whose strokes run too consistently in one direction, or adjust the line spacing slightly. If the image changes shape on export, check for font fallback and changes in line height. Adding more kinds of characters will not correct misaligned columns.
