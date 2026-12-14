# The Hare That Stole the Moon
Use Node.js 24.16.0 and Python 3.12.13. In this directory install the native SVG rasterizer with `npm install`, then the two surface dependencies with `python3 -m pip install -r requirements.txt`. Run `python3 render.py render.png` to rebuild the exact 2560 × 1440 picture. The render needs no network or fonts.

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Edit the rubric, palette or deterministic surface settings in `parameters.json`. The geometry program builds the two folios in a 1280 × 720 coordinate space. The original broad-nib alphabet consists of drawn paths. To work directly on the grouped vector drawing, edit `folio.svg` and use `python3 render.py render.png --from-svg`. To regenerate the native SVG after a parameter or drawing change, use `python3 folio.py folio.svg`.

The Latin is an original fable written for this spread. The composition refers to manuscript page organization in the Morgan Library and Museum's Psalter-Hours, MS M.88, fol. 162v (France, perhaps Metz, 1370–1380), https://ica.themorgan.org/manuscript/page/22/77020. All visible geometry is newly drawn.

## Words on the leaves

*De lepore et luna* means “Of the hare and the moon.” The fable reads: “The hare was passing through the meadows at night. In an open book he saw the shape of the moon. Then he approached the golden letter. The whole sky was silent. ‘O moon, come with me,’ said the hare. ‘I am a letter,’ she replied. But the hare dragged the gold to the wood. And the stars laughed.”
