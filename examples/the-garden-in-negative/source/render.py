"""Render The Garden in Negative from the editable specimen and print recipe."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import ImageDraw, ImageFont, PngImagePlugin
from exposure import leaf_exposure
from font_assets import font_path
from wood import woody_exposure
from paper import develop

BASE=Path(__file__).resolve().parent

def render(config,output):
    width,height=2560,1440
    scale=width/1000
    exposure=np.ones((height,width),np.float32)
    woody_exposure(config,scale,exposure)
    for leaf in config['leaves']:
        leaf_exposure(leaf,config,scale,exposure)
    plate=develop(config,exposure,scale)
    draw=ImageDraw.Draw(plate)
    caption=config['caption']
    base=round(caption['baseline']*scale)
    for content,face,size,x,anchor,color in (
        (config['title'],'Regular',caption['title_size'],config['field'][0],'ls',(30,55,80)),
        (config['species'],'Italic',caption['species_size'],config['field'][2],'rs',(46,70,89))
    ):
        font=ImageFont.truetype(str(font_path(f'fonts/LiberationSerif-{face}.ttf')),round(size*scale))
        draw.text((round(x*scale),base),content,fill=color,font=font,anchor=anchor)
    meta=PngImagePlugin.PngInfo()
    meta.add_text('Title',config['title'])
    meta.add_text('Description','Code-drawn cyanotype study of a rain-broken ginkgo spray.')
    plate.save(output,format='PNG',pnginfo=meta,compress_level=9)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parameters',type=Path,default=BASE/'plate.json')
    parser.add_argument('--output',type=Path,default=Path('plate.png'))
    args=parser.parse_args()
    render(json.loads(args.parameters.read_text()),args.output)
