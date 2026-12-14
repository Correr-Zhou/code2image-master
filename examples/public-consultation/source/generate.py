"""Rebuild the editable SVG from the shared geometry and drawing parameters."""
import json
import sys
from pathlib import Path
from scene import tableau

root = Path(__file__).resolve().parent
parameters = json.loads((root / 'parameters.json').read_text())
canvas, _, _ = tableau(parameters['view'], formal=True, reorg=True, params=parameters)
artwork = canvas.svg()
for original, entry in [('#302a30','inkColor'),('#34474b','coatColor'),('#874637','mahoganyColor')]:
    artwork = artwork.replace(original, parameters[entry])
output = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'artwork.svg'
output.write_text(artwork)
