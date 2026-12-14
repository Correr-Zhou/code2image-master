"""Render the original charcoal drawing from its native geometry and marks."""
from pathlib import Path
from dataclasses import replace
import argparse,json
from PIL import Image,PngImagePlugin
from marks import Paper
from stage import CAMERA,stage_planes,curtains
from figure import shadows,person,tools_at_belt
from auditorium import seating

def render(params):
    if not 540<=params['width_px']<=3240:raise ValueError('width_px must be between 540 and 3240')
    if not 10<=params['curtain_gap_cm']<=38:raise ValueError('curtain_gap_cm must be between 10 and 38')
    camera = replace(CAMERA, **params.get('camera', {}))
    p=Paper(params,camera)
    stage_planes(p)
    curtains(p)
    shadows(p)
    person(p,True)
    tools_at_belt(p)
    seating(p,True)
    return Image.fromarray(p.finish())

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--params',type=Path,default=Path(__file__).with_name('parameters.json'))
    parser.add_argument('--output',type=Path,default=Path('final.png'))
    args=parser.parse_args()
    picture=render(json.loads(args.params.read_text(encoding='utf-8')))
    info=PngImagePlugin.PngInfo()
    info.add_itxt('Title','幕布静下来以后')
    picture.save(args.output,pnginfo=info,dpi=(300,300))

if __name__=='__main__':
    main()
