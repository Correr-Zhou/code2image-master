"""Render the plate from editable local geometry to a deterministic PNG."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import argparse,json
from pathlib import Path
from PIL import Image,PngImagePlugin
from geometry import Drawing,View,ground,watch
from movement import movement
from light import paint

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--params',type=Path,default=Path(__file__).with_name('parameters.json'))
    parser.add_argument('--output',type=Path,default=Path('final.png'))
    parser.add_argument('--width',type=int)
    parser.add_argument('--construction',action='store_true')
    args=parser.parse_args()
    p=json.loads(args.params.read_text())
    w=args.width or p['width'];h=round(w*p['height']/p['width'])
    d=Drawing()
    ground(d,True)
    d,center,lid,hinge=watch(d,p,True)
    movement(d,p)
    if not args.construction:
        from finish import details,impression
        details(d,center,lid,hinge,p)
    tone,ids=paint(d,View(**p['camera']),w,h,p,not args.construction)
    if args.construction:
        import numpy as np
        ink=np.array(p['ink']);paper=np.array(p['paper'])
        img=Image.fromarray(np.uint8(np.clip(ink+(paper-ink)*tone[:,:,None],0,255)))
    else:
        img=impression(tone,ids,p)
    meta=PngImagePlugin.PngInfo()
    meta.add_text('Title',p['title'])
    meta.add_text('Medium','Code-drawn copperplate mezzotint')
    img.save(args.output,pnginfo=meta)

if __name__=='__main__':
    main()
