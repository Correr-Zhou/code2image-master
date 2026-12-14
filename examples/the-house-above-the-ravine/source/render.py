"""Render the wood picture from native polygonal inlays and rotary-cut veneer fields."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from picture import pieces

HERE=Path(__file__).resolve().parent
def label_seed(label):
    return int.from_bytes(hashlib.blake2s(label.encode('utf-8'),digest_size=4).digest(),'little')

def timber_table(parts,par):
    # Each group keeps its own cut of veneer. Timber variation is defined in local u,v
    # coordinates, independently of the picture's elevation or depicted illumination.
    strength=[];figure=[];features=[];scale=[];angles=[];seeds=[];colors=[]
    for i,p in enumerate(parts):
        name=p['name']; species=p['col']
        seed=label_seed(name)+par['grainSeed']
        rng=np.random.default_rng(seed)
        a=p['angle']; st=1.0; fig=.68; sc=1; feat=1
        if name=='sky':st=.36;fig=.14;sc=1.55;feat=.5
        elif name in ('pale horizon','long distant ridge','fold behind basin','valley floor','valley throat'):
            st=.46;fig=.23;sc=1.14;feat=.47
        elif name in ('falcon ridge','opposite escarpment','quiet basin','near opposite shoulder'):
            st=.74;fig=.5;sc=1.0;feat=.82
        elif name in ('nearest dark field','folded walnut','inner rising face','cut face'):
            st=1.12; fig=1.2; sc=1.14
        elif name.startswith(('tread','riser','spruce','window','gable','chimney')):
            st=.55;fig=.15;sc=.55;feat=.5
        elif name.startswith('roof'):st=1.10;fig=1.55;sc=.74;a=-16
        elif name=='long wall': st=.75;fig=.1;sc=.70;a=83
        elif name=='short wall':st=.97;fig=.71;sc=.50;a=-29
        colors.append(tuple(bytes.fromhex(par['palette'][species][1:])))
        seeds.append(rng.uniform(0,220,6)); angles.append(math.radians(a))
        strength.append(st);figure.append(fig);scale.append(sc);features.append(feat)
    return [np.asarray(t,np.float32) for t in (colors,seeds,angles,strength,figure,scale,features)]

def smoothstep(t): return t*t*(3-2*t)
def noise1(t,seed):
    ix=np.floor(t).astype(np.int32); frac=t-ix
    with np.errstate(over='ignore'):
        q=ix.astype('uint32')+np.uint32(seed)
        def mix(n):
            n=n^(n>>16);n=n*np.uint32(0x7feb352d);n=n^(n>>15);n=n*np.uint32(0x846ca68b)
            return ((n^(n>>16))&65535).astype(np.float32)/32768-1
        lo=mix(q);hi=mix(q+np.uint32(1))
    return lo+(hi-lo)*smoothstep(frac)
def field(x,y,k,table,grain_strength):
    cs,seeds,aa,st,fig,scale,feature=table
    ang=aa[k];s=seeds[k]; sc=scale[k]
    co=np.cos(ang);si=np.sin(ang)
    u=(x*co+y*si)/sc+s[:,:,0];v=(-x*si+y*co)/sc+s[:,:,1]
    # An oblique slice through uneven tubular growth surfaces. The changing distance
    # of the cutting plane from the pith produces elongated nested arches.
    drift=(9*noise1(u*.012+s[:,:,0],193)+2.6*noise1(u*.039+s[:,:,2],75))
    span=124+19*np.sin(s[:,:,3])
    cross=(v+drift+span)/(2*span)
    blade=2*span*(np.remainder(cross,1)-.5)
    bow=32+14*noise1(u*.007+s[:,:,4],88)+8*np.sin(u*.012+s[:,:,2])
    # Mix a tangential figure into a continuous mainly straight cut; the square-root
    # term is smoothly periodic across the flitch, including at its widest points.
    folded=.5*span*(1-np.cos(blade*np.pi/span))
    kf=np.sqrt(folded*folded+bow*bow)
    base=v+drift+fig[k]*(kf-.51*span)
    distort=2.7*noise1(base*.065+s[:,:,3],42)+1.25*noise1(base*.165+s[:,:,2],73)
    ring=(base+distort)*(.62+.11*np.sin(s[:,:,1]))
    # Rings vary in thickness and darkness, making latewood bands intermittently legible.
    late=np.maximum(0,np.cos(ring+1.2*noise1(base*.13,822)))**6
    early=np.maximum(0,np.cos(ring-.62))**3
    longitudinal=noise1(u*.019+s[:,:,3]+noise1(v*.052,3),975)
    med=6.05*noise1(base*.115+s[:,:,4],221)+3.8*noise1(base*.34+s[:,:,2],632)
    broad=5.75*noise1((v+drift)*.035+s[:,:,0],144)+2.4*noise1(u*.016+v*.029+s[:,:,2],341)
    fleck_id=np.floor((base+distort*.25)*1.22)
    pore_gate=noise1(u*.36+fleck_id*10.3,299)
    pores=(np.maximum(0,pore_gate-.16)**1.1)*np.maximum(0,np.cos((base+distort*.25)*7.67))**6
    silk=1.65*np.sin((base+.21*longitudinal)*4.27)*(.55+.45*longitudinal)
    value=(broad+med+early*2.9-late*(8+5.0*longitudinal)-pores*21*feature[k]+silk)*st[k]*grain_strength
    return cs[k]+value[:,:,None]*np.array([1.08,.91,.70],np.float32)
def render(par,path):
    parts=pieces(True);width=par['width'];height=par['height']
    sw=round(width*1.5);sh=round(height*1.5)
    # One surface-ID mask makes every fitted edge shared; later inserts can cut only
    # the named parent veneer wherever that parent actually remains visible.
    sheet=Image.new('I',(sw,sh));d=ImageDraw.Draw(sheet);ids={}
    for i,p in enumerate(parts):
        pts=[(x*sw/1000,y*sh/562.5) for x,y in p['poly']]
        if 'within' in p:
            mask=Image.new('1',sheet.size); ImageDraw.Draw(mask).polygon(pts, fill=1)
            bb=mask.getbbox()
            if bb:
                old=np.array(sheet.crop(bb)); mk=np.asarray(mask.crop(bb))
                old[mk & (old==ids[p['within']])]=i;sheet.paste(Image.fromarray(old),bb)
        else:d.polygon(pts,fill=i)
        ids[p['name']]=i
    labels=np.asarray(sheet)
    table=timber_table(parts,par)
    x=np.arange(sw,dtype=np.float32)[None,:]*1000/sw
    final=np.empty((sh,sw,3),np.uint8)
    for start in range(0,sh,96):
        end=min(sh,start+96);k=labels[start:end]
        y=np.arange(start,end,dtype=np.float32)[:,None]*562.5/sh
        rgb=field(x,y,k,table,par['grainStrength'])
        # A hairline glue join is coplanar throughout, independent of face light.
        before=np.maximum(0,np.arange(start,end)-1)
        contact=(k!=labels[before]);contact[:,1:] |= k[:,1:]!=k[:,:-1]
        rgb-=contact[:,:,None]*par['seamStrength']*17
        final[start:end]=np.uint8(np.clip(rgb+.5,0,255))
    img=Image.fromarray(final).resize((width,height),Image.Resampling.LANCZOS)
    img.save(path,compress_level=6)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path('final.png'))
    parser.add_argument('--parameters',type=Path,default=HERE/'parameters.json')
    args=parser.parse_args()
    render(json.loads(args.parameters.read_text()),args.output)
