"""Replay an unbroken thread from the exact coordinates and pin order."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

def render(winding,settings,output,width=2560):
    H=width*9//16;S=width/1280
    rng=np.random.default_rng(settings['backing_seed'])
    # Dye and very fine tooth belong to the empty backing and carry no image.
    yy,xx=np.mgrid[0:H,0:width].astype(np.float32)
    u=xx/width;v=yy/H
    field=np.exp(-((u-.39)**2/.29+(v-.43)**2/.46))*.64+.16
    grain=rng.normal(0,.8,(H,width)).astype(np.float32)
    rgb=np.stack([lo+field*(hi-lo)+grain for lo,hi in zip(settings['backing_outer'],settings['backing_inner'])],axis=-1)
    # A subpixel-line coverage tile per span permits actual linear accumulation.
    pins=np.array(winding['pins'])*S;seq=winding['sequence']
    density=np.zeros((H,width),np.float32)
    scale=256
    for a,b in zip(seq,seq[1:]):
        p,q=pins[a],pins[b]
        x0=max(int(min(p[0],q[0]))-3,0);x1=min(int(max(p[0],q[0]))+4,width)
        y0=max(int(min(p[1],q[1]))-3,0);y1=min(int(max(p[1],q[1]))+4,H)
        if x0>=x1 or y0>=y1:continue
        stroke=np.zeros((y1-y0,x1-x0),np.uint8)
        offset=np.array([x0,y0])
        cv2.line(stroke,tuple(np.rint((p-offset)*scale).astype(int)),tuple(np.rint((q-offset)*scale).astype(int)),255,1,cv2.LINE_AA,8)
        density[y0:y1,x0:x1]+=stroke*(1/255)
    coverage=1-np.exp(-density*settings['single_span_optical_density']*S/2)
    color=np.array(settings['thread_rgb'])
    rgb+=coverage[:,:,None]*(color-rgb)
    Image.fromarray(np.clip(rgb+.5,0,255).astype('uint8')).save(output)

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='bridge.png')
    parser.add_argument('--width', type=int, default=2560)
    parser.add_argument('--winding', default='winding.json')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    try:
        winding = json.loads((root / args.winding).read_text())
    except FileNotFoundError:
        if args.winding != 'winding.json':
            raise
        from generate import build_winding

        winding = build_winding()
    settings = json.loads((root / 'parameters.json').read_text())
    render(winding, settings, args.output, args.width)
