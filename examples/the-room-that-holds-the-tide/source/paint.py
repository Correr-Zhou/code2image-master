#!/usr/bin/env python3
"""The Room That Holds the Tide. Native procedural painting in NumPy and Pillow."""
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,PngImagePlugin
from geometry import rays
from pigment import hash2,fbm,noise,plus,mix,rgb,sat
from hall import surface
from ocean import sea_paint
from furnishings import Painter,bench,sconce,fittings

def paint(p,width):
    h=round(width*p['size'][1]/p['size'][0]);w=width
    sea=sea_paint(p,1280)
    a=np.empty((h,w,3),dtype=np.uint8)
    for first in range(0,h,96):
        last=min(h,first+96);q=rays(p,w,h,first,last)
        c=surface(q,p,sea)
        a[first:last]=np.clip(c,0,255)
    im=Image.fromarray(a)
    g=Painter(im,p);bench(g);g.finish();sconce(g);g.finish();fittings(g);g.finish()
    # Dabs take colour from the underlying material. Their edge contrast falls off
    # at discontinuities, keeping cast shadows and small hardware in the same plane.
    a=np.asarray(im)
    d=ImageDraw.Draw(im,'RGBA');ran=np.random.default_rng(p['seed']+231)
    res=w/2560
    for k in range(round(86000*res)):
        x=int(ran.integers(w));y=int(ran.integers(h))
        n=ran.normal(0,4.1)
        length=max(1,ran.gamma(1.5,2.45)*res);wide=ran.uniform(.4,1.3)*res
        ax=min(w-1,x+round(length));ay=min(h-1,y+round(length*.44))
        c=a[y,x].astype(float);b=a[ay,ax].astype(float)
        if max(abs(b-c))>29:continue
        col=tuple(np.uint8(np.clip(.34*c+.66*b+n,0,255)))
        d.polygon([(x-length*.3,y),(x+length*.55,y+wide*.18),(x+length,y+wide),(x+length*.54,y+wide*1.3)],fill=(*col,ran.integers(42,168)))
    # Fine paper tooth under the opaque passages. No external texture or input image.
    a=np.array(im)
    for first in range(0,h,128):
        last=min(h,first+128);yy,xx=np.mgrid[first:last,0:w].astype(np.float32)
        X=xx/res;Y=yy/res;s=p['seed']
        grain=hash2(xx,yy,s+113)-.5
        tooth=noise(X*.76,Y*.96,s+214)-.50
        ground=fbm((X+.3*Y)/29,Y/11,s+54)-.5
        noiseval=grain*4.8+3.3*tooth+ground*4.4
        c=plus(a[first:last],noiseval,(1,.91,.82))
        # Color of the warm ground shows faintly through the darkest paint.
        c=mix(c,rgb('534847'),.06*(1-sat(np.mean(c,axis=-1)/118)))
        a[first:last]=np.uint8(np.clip(c,0,255))
    return Image.fromarray(a)

def main():
    args=argparse.ArgumentParser()
    args.add_argument('--output',default='final.png');args.add_argument('--params',default=str(Path(__file__).with_name('parameters.json')))
    args.add_argument('--width',type=int,default=None,help='optional working proof width')
    opt=args.parse_args();p=json.loads(Path(opt.params).read_text());w=opt.width or p['size'][0]
    im=paint(p,w);meta=PngImagePlugin.PngInfo();meta.add_text('Title',p['title'])
    im.save(opt.output,pnginfo=meta,compress_level=6)
if __name__=='__main__':main()
