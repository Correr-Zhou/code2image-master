# Late-night radio mast

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

The original is the fixed-width printable ASCII in `artwork.txt`. Its 112 columns and 38 rows use ordinary spaces and LF line endings. View at 112 columns or wider, with a monospaced font and wrapping disabled. For example, from this directory run `less -S artwork.txt`.

To render the print, install the pinned dependency with `python3 -m pip install -r requirements.txt`, then run `python3 typeset.py --output final.png`. Use `--monochrome` to proof the same cells in a single terminal ink. The artwork page links to the Liberation Mono Bold face. Its license is in `fonts/`. The reference environment uses Python 3.12.3, Pillow 11.1.0, and FreeType 2.13.2.

Edit any glyph directly in `artwork.txt`. The corresponding character of `ink.txt` chooses its ink from the palette in `print.json`. Each blank position may stay blank in the ink grid when adding a new glyph, in which case the default ink applies. Preserve equal row widths in both files. The print settings control the canvas, face, font size and row pitch. At the default size of 37 px the font advances 22.203125 px per cell; the row pitch is 36.5 px. All placements use the same grid. The image contains no separate graphic marks.

To regenerate the grid from its editable construction, change `scene.json` and run `python3 compose.py` before typesetting. This replaces both text grids, including any hand edits. Scene controls include the rain and skyline seeds, the width, position and density of each rain band, frontal roof and facade strokes, mast bays and antenna fittings. In a rain band, the three numbers are its x-intercept at row zero, spread in grid cells, and density. All coordinates are in cells; row zero is the top. Facade bands contain a horizontal offset, ASCII group and ink identifier.
