"""Render from editable vector source and finish its silk/pigment condition."""
import json,sys,tempfile
from pathlib import Path
from PIL import Image
sys.dont_write_bytecode = True
from painting import P,raster,make_svg
from finish import weather
def main():
 params=json.loads((P/'parameters.json').read_text())
 out=Path(sys.argv[1] if len(sys.argv)>1 else 'final.png')
 svg=P/'artwork.svg'
 if '--rebuild-svg' in sys.argv:
  svg.write_text(make_svg(params,True)[0])
 with tempfile.TemporaryDirectory() as d:
  if not svg.is_file():
   svg=Path(d)/'artwork.svg'
   svg.write_text(make_svg(params,True)[0])
  raw=Path(d)/'paint.png'
  raster(svg,raw,params['width'])
  with Image.open(raw) as im:weather(im,params['age'],params['seed']).save(out)
if __name__=='__main__':main()
