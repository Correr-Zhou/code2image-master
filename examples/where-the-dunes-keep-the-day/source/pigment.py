"""Original dry-stick marks. Lengths and gesture are in canvas pixels."""
import math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from land import rgb,paper_field

def colour(c):
    return tuple(int(max(0,min(255,v))) for v in c)
def delta(c,d):
    return colour([i+d for i in c])
def blend(c,b,t):
    return colour([k+(j-k)*t for k,j in zip(c,b)])
def chalk(draw,r,x,y,length,width,angle,c,alpha,rag=.17):
    """Oblique side of a snapped stick, with uneven pressure at each shoulder."""
    dx=math.cos(angle); dy=math.sin(angle)
    nx=-dy; ny=dx
    seg=max(3,min(12,round(length/5)))
    top=[];bottom=[]
    tip0=r.uniform(.30,.83);tip1=r.uniform(.22,.84)
    bow=width*r.uniform(-.3,.3)
    for i in range(seg+1):
        u=i/seg
        off=(u-.5)*length
        rad=(tip0 if i==0 else tip1 if i==seg else .95)*width*.5
        center=bow*(1-(u*2-1)**2)
        a=center-rad*r.uniform(1-rag,1+rag)
        b=center+rad*r.uniform(1-rag,1+rag)
        top.append((x+off*dx+nx*a,y+off*dy+ny*a))
        bottom.append((x+off*dx+nx*b,y+off*dy+ny*b))
    draw.polygon(top+bottom[::-1],fill=(*colour(c),int(max(0,min(alpha,255)))))
def finish(im,seed,strength):
    """Shared paper tooth, broken rubbed pigment and a little catch on the ridges."""
    w,h=im.size
    rng=np.random.default_rng(seed)
    a=np.asarray(im,dtype=np.float32)
    fibre=paper_field(rng,w,h,int(w*.72),int(h*.62))
    grit=rng.standard_normal((h,w),dtype=np.float32)
    grit2=paper_field(rng,w,h,int(w*.27),int(h*.37))
    pulp=.61*grit+.75*fibre+.34*grit2
    porous=np.clip((pulp-.3)*.39,0,.58)*strength
    # Abraded tooth exposes the violet-buff paper between deposits.
    paper=rgb('#97888c')
    a+=(paper-a)*porous[...,None]
    a+=((grit*3.6+fibre*3.8+grit2*2.2)*strength)[...,None]
    return Image.fromarray(np.uint8(np.clip(a,0,255)))
