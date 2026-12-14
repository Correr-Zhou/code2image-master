The Vase Holds the Spring
=========================
The editable artwork.svg preserves the native vector motifs, six independent panel transforms and reusable groups. Edit its paths and render with the following commands from this folder. Node.js and Python 3 are required.

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

    npm install --ignore-scripts
    python -m pip install -r requirements.txt
    python render.py final.png

painting.py is the original geometry program. For a compositional or camera edit change parameters.json or the native geometry in painting.py and use `python render.py final.png --rebuild-svg`. Regenerating replaces manual edits to artwork.svg. The age, seed and width controls are applied every render. The finish.py process models the effects of silk weave and localized pigment loss. All artwork is original code-drawn geometry; no external image is read.

Visual research: Cleveland Museum of Art, Peonies and Rocks, accession 2022.60, early 1900s. https://www.clevelandart.org/art/2022.60

Additional historical material studies were Cleveland Museum of Art 1985.18 (19th-century ink and color on silk) and 1989.117 (blue and white porcelain). The museum reference photographs are research only and are not required at runtime.
