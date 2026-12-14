"""Render the original chalk drawing. Usage: python render.py --output final.png"""
import argparse,json
from pathlib import Path
from PIL.PngImagePlugin import PngInfo
from drawing import Drawing
from room import wall, shelf, metal_pail, crate, atmosphere, torch
from botany import bouquet
from scene import BUCKET

def render(params,detail=True):
    d=Drawing(params,detail)
    wall(d);shelf(d)
    metal_pail(d,2.32,.99,1.54,.25,.46)
    metal_pail(d,2.98,.83,1.64,.265,.56)
    metal_pail(d,*BUCKET,1.50,main=True)
    crate(d);atmosphere(d);torch(d)
    bouquet(d)
    return d.c.image()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--parameters',type=Path,default=Path(__file__).with_name('parameters.json'))
    ap.add_argument('--output',type=Path,default=Path('final.png'))
    ap.add_argument('--width',type=int,help='Override output width; original aspect ratio retained.')
    ap.add_argument('--construction',action='store_true',help='Draw only the underlying masses and contacts.')
    args=ap.parse_args()
    params=json.loads(args.parameters.read_text(encoding='utf-8'))
    if args.width:params['width']=args.width
    if not 320<=params['width']<=5000:raise ValueError('width must be between 320 and 5000')
    image=render(params,not args.construction)
    meta=PngInfo();meta.add_itxt('Title','冷藏室里的星群')
    image.save(args.output,pnginfo=meta)
if __name__=='__main__':main()
