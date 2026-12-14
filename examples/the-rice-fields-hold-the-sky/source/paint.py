"""Render The Rice Fields Hold the Sky from the editable scene and pigment code."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, PngImagePlugin
from spatial import Camera, smooth
from pigment import nfield, pigment_noise, make_environment, rgb
from fields import Fields,paint_fields
from vegetation import groves, rice_rows, bank_marks, line, poly
from egret import paint_bird

def disturbance(im,cam,g,p,level):
    x,z=p['takeoff_xz_m'];age=p['ripple_age_seconds'];scale=p['egret_scale']
    p0=cam.project([x,level,z]);ix,iy=np.rint(p0).astype(int)
    if ix<0 or ix>=cam.w or iy<0 or iy>=cam.h:return
    before=im.copy();surface=im[iy,ix].astype('f')
    # Retarded circular crests from the last push, projected on this water level.
    for i,(velocity,arcs) in enumerate([
        (.38,[(-2.85,-.2),(.12,2.85)]),
        (.72,[(-2.65,-.41),(-.13,1.55),(1.70,3.0)]),
        (1.09,[(-2.7,-.34),(-.21,.96),(1.24,2.59)]),
        (1.42,[(-2.45,-1.12),(-.72,.58),(1.78,2.74)])]):
        rad=age*velocity*scale
        for start,end in arcs:
            a=np.linspace(start+.031*i,end-.055*i,64)
            r=rad*(1+.029*np.cos(3*a-.4))
            xx=x+r*np.cos(a)-.03*i
            zz=z+r*np.sin(a)+.014*np.cos(4*a)
            # Ends fade with the thickness of the little tapering lens.
            width=(.025+.006*i)*np.sin(np.linspace(0,np.pi,len(a)))**.72
            outer=cam.project(np.c_[xx+width*np.cos(a),np.full(len(a),level+.006),zz+width*np.sin(a)])
            inner=cam.project(np.c_[xx-width*np.cos(a),np.full(len(a),level+.006),zz-width*np.sin(a)])
            strength=.69-i*.086
            ink=surface*(1-strength)+rgb([101,124,124])*strength
            poly(im,np.vstack([outer,inner[::-1]]),ink)
            if start<0:
                lip=cam.project(np.c_[xx+width*1.6*np.cos(a),np.full(len(a),level+.016),zz+width*1.6*np.sin(a)])
                line(im,lip[5:54],surface*.49+rgb([248,238,211])*.51,.8*cam.w/2560)
    valid=(g[4]==1)&(abs(g[3]-level)<.05)
    im[~valid]=before[~valid]
    # Three remaining drops define the short distance between foot and pool.
    for off,ht,r in [(-.064,.20,.011),(.008,.118,.014),(-.053,.30,.009)]:
        a=cam.project([x+off,level+ht,z])
        v=max(.55,r*cam.f/(z-cam.eye[2]))
        poly(im,[(a[0],a[1]-v*1.72),(a[0]+v,a[1]+v*.2),(a[0],a[1]+v),(a[0]-v*.68,a[1])],surface*.37+rgb([242,238,219])*.63)

def settle(im,g,p,cam,level):
    h,w=im.shape[:2];shape=(h,w);sc=w/2560;seed=p['seed']
    # The pigment edge follows stretched fibres and breaks on paper tooth.
    # Two scales of displacement give separate wash drift and dry nibble.
    x,y=np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f'))
    rough=pigment_noise(shape,28*sc,seed+700)
    rough2=pigment_noise(shape,23*sc,seed+760)
    micro=nfield(shape,3.7*sc,3.1*sc,seed+799)
    disp=np.float32(sc*(1.5+.80*(g[4]!=1)))
    # The pointed dry brush stays controlled at the legs and bill. A quieter
    # edge also carries their reflection. The adjoining water wash remains soft.
    ox,oz=p['takeoff_xz_m'];bs=p['egret_scale']
    bird_c=cam.project([ox+.55*bs,level+.91*bs,oz])
    mirror_c=cam.project([ox+.55*bs,level-.83*bs,oz])
    unit=cam.f*bs/(oz-cam.eye[2])
    dry=np.zeros(shape,'f')
    for cx,cy in (bird_c,mirror_c):
        radius=((x-cx)/(unit*1.52))**2+((y-cy)/(unit*1.48))**2
        dry=np.maximum(dry,1-smooth((radius-.66)/.76))
    disp*=1-.85*dry
    im=cv2.remap(im,x+disp*(rough*2.2+micro*.6),y+disp*(rough2*2.15+micro*.7),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    arr=np.float32(im)
    value=arr.mean(axis=2)
    bleed=cv2.GaussianBlur(value,(0,0),max(.55,2.4*sc))
    diffuse=np.maximum(bleed-value,0)
    tide=(.26+.19*rough2)*diffuse
    arr-=tide[...,None]*rgb([.84,1,1.12])
    grain=np.random.default_rng(seed+21).normal(0,1,shape).astype('f')
    tooth=nfield(shape,3*sc,4.25*sc,seed+1001)
    fibres=nfield(shape,9*sc,2.1*sc,seed+88)
    pulp=pigment_noise(shape,85*sc,seed+756)
    density=(250-value)/165
    granule=(3.45*tooth+2.0*fibres+1.7*grain+.9*micro)*(density*.85+.39)
    # Sparse pale granules settle into the darker granulating loads.
    pits=smooth((tooth+.21*fibres-.64)/.42)*density*5.6
    arr+=(granule+pits+pulp*(2.4+3.1*density))[...,None]*rgb([1,.94,.87])
    arr+=(pulp*density*.95)[...,None]*rgb([3.8,-.25,-2.3])
    return np.uint8(np.rint(arr.clip(0,255)))

def render(p,output):
    cam=Camera(p['camera'],p['width'],p['height'])
    fields=Fields(p['terrace_step_m'])
    g,course=fields.view(cam)
    env=make_environment(p)
    im=paint_fields(g,course,fields,env,p)
    del env,course
    groves(im,cam,g,fields,p)
    rice_rows(im,cam,g,fields,p)
    bank_marks(im,cam,g,p)
    o=p['takeoff_xz_m'];level=np.floor(fields.point(*o)/fields.step)*fields.step
    paint_bird(im,cam,g,p,level,mirror=True)
    disturbance(im,cam,g,p,level)
    paint_bird(im,cam,g,p,level)
    out=Image.fromarray(settle(im,g,p,cam,level))
    tags=PngImagePlugin.PngInfo();tags.add_text('Title',p['title'])
    out.save(output,format='PNG',pnginfo=tags,compress_level=7)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--params',type=Path,default=Path(__file__).with_name('parameters.json'))
    parser.add_argument('--output',type=Path,default=Path('final.png'))
    args=parser.parse_args()
    cv2.setNumThreads(1);cv2.setUseOptimized(False)
    render(json.loads(args.params.read_text()),args.output)
