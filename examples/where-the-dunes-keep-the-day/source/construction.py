"""Reusable camera projections for the painted fox, dune grass and contacts."""
import math, random
import numpy as np
import shoulder
from forms import planes
from land import mix,rgb
from PIL import ImageDraw

def fox_projection(cam,w,h,fox):
    bx,bz,s=fox['x'],fox['z'],fox['metres_per_unit']
    def project(p,side=0):
        p=np.array(p)
        x=bx+(p[:,0]-111)*s
        z=bz+side-(p[:,0]-111)*s*.07
        ground=shoulder.height(x,z)
        # The sand supports each paw. Keep the spine and skull on their own axis.
        stance=shoulder.height(bx,bz)
        floor=stance+(ground-stance)*np.clip((p[:,1]-52)/45,0,1)
        y=floor+(102-p[:,1])*s
        u,v=cam.project(x,y,z)
        return np.column_stack((u*w,v*h))
    return project

def tussocks(clusters,density=1):
    for j,(cx,cz,rx,rz,ht,num) in enumerate(clusters):
        rng=np.random.default_rng(320+j)
        for k in range(round(num*density)):
            a=rng.uniform(0,2*math.pi)
            radius=math.sqrt(rng.random())
            x,z=cx+rx*radius*math.cos(a),cz+rz*radius*math.sin(a)
            yield x,z,ht*rng.uniform(.65,1.24)*(1-.32*radius),int(rng.integers(100000))

def layout(cam,w,h,dep,options):
    fox=options['fox']
    objects=list(tussocks(shoulder.COLONIES, options['grass_density']))
    objects.append((fox['x'],fox['z'],-1,-1))
    for x,z,ht,seed in sorted(objects,key=lambda q:-(q[0]*cam.sn+q[1]*cam.cs)):
        if seed<0:
            yield 'fox',()
            continue
        elev=shoulder.height(x,z)
        u,v=cam.project(x,elev,z); _,top=cam.project(x,elev+ht,z)
        depth=(x-cam.x)*cam.sn+(z-cam.z)*cam.cs
        px,py,ph=u*w,v*h,(v-top)*h
        if not (-ph<px<w+ph and 0<py<h+ph):continue
        ix,iy=min(w-1,max(0,int(px))),min(h-1,max(0,int(py)))
        if 0<py<h and abs(px-ix)<1 and dep[iy,ix]<depth-.65:continue
        yield 'grass',(px,py,ph,seed,z)

def draw_flat(im,dep,cam,param):
    w,h=im.size
    f=fox_projection(cam,w,h,param['fox'])
    draw=ImageDraw.Draw(im)
    for kind,group in layout(cam,w,h,dep,param):
        if kind=='fox':
            for _,poly,color,side in planes:
                draw.polygon(list(map(tuple,f(poly,side))),fill=color)
        else:
            px,py,H,seed,z=group
            r=random.Random(seed)
            for k in range(r.randint(14,26)):
                q=r.uniform(-.8,1.2); ht=H*r.uniform(.35,1.)/(1+.28*abs(q))
                x0=px+q*.19*H; y0=py+r.uniform(-.045,.05)*H
                draw.polygon([(x0-.035*H,y0),(x0+q*.3*H,y0-ht*.78),(x0+q*H,y0-ht),(x0+q*.28*H,y0-ht*.70),(x0+.035*H,y0)],fill=tuple(mix(rgb('#423e50'),rgb('#a49599'),min(.85,z/27)).astype('int')))
    return im
