"""Regenerate the native curves, rasterize them, and apply the vellum surface."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
import json
from surface import finish

here = Path(__file__).resolve().parent
output = Path(sys.argv[1] if len(sys.argv)>1 else 'render.png').resolve()
with TemporaryDirectory(prefix='hare-illumination-') as folder:
    temporary = Path(folder)
    if '--from-svg' in sys.argv:
        svg = here / 'folio.svg'
    else:
        svg = temporary / 'folio.svg'
        run([sys.executable, here/'folio.py', svg], check=True)
    flat = temporary / 'flat.png'
    run(['node', here/'render.cjs', svg, flat], check=True)
    finish(flat, output, json.loads((here/'parameters.json').read_text()))
