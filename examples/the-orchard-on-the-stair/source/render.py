"""Write the fresco from editable geometry, using independently seeded plaster variation."""
import argparse
import json
import pathlib
import subprocess
import tempfile
from PIL import Image
from plaster import finish

HERE=pathlib.Path(__file__).resolve().parent

def render(plate, output, settings, width, save_svg=None, pigment=True, input_svg=None):
    svg=pathlib.Path(input_svg).read_text(encoding="utf-8") if input_svg else plate.render()
    if save_svg is not None:
        pathlib.Path(save_svg).write_text(svg, encoding='utf-8')
    with tempfile.TemporaryDirectory() as cache:
        paint=pathlib.Path(cache)/'cartoon.svg'
        raw=pathlib.Path(cache)/'pigment.png'
        paint.write_text(svg, encoding='utf-8')
        subprocess.run(['node',str(HERE/'raster.cjs'),str(paint),str(raw),str(width)], check=True)
        with Image.open(raw) as original:
            img=original.convert('RGB')
        if pigment: img=finish(img,settings['plasterSeed'],settings['plasterStrength'])
        img.save(output,compress_level=6)

if __name__=='__main__':
    from fresco import Fresco
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',default='final.png')
    ap.add_argument('--parameters',default=str(HERE/'parameters.json'))
    ap.add_argument('--svg', help='Also save the editable vector cartoon before the plaster finish.')
    ap.add_argument('--from-svg', help='Apply the fresco finish to an edited vector cartoon.')
    a=ap.parse_args()
    settings=json.loads(pathlib.Path(a.parameters).read_text())
    assert settings['width']*9==settings['height']*16
    plate=Fresco(settings['camera'],False,True,True)
    plate.knee=True
    render(plate,a.output,settings,settings['width'],a.svg,input_svg=a.from_svg)
