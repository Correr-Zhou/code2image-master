"""Clip view rays to the convex sun column from the open roof before painting air."""
import numpy as np
from PIL import Image
from scene import HALF,EAVE,RIDGE,OPEN_BAY,BAYS,SUN

def draw_air(sheet,cam,strength=.38):
    w,h=sheet.w,sheet.h
    xx,yy=np.meshgrid((np.arange(w,dtype='f')+.5)/sheet.s,(np.arange(h,dtype='f')+.5)/sheet.s)
    xd=(xx-500)/cam.f;yd=(281.25-yy)/cam.f
    ray=[cam.look[i]+cam.right[i]*xd+cam.up[i]*yd for i in range(3)]
    m=(RIDGE-EAVE)/HALF
    # At q on an eye ray the roof intersection q + k sun satisfies z = ridge + m*x.
    den=SUN[2]-m*SUN[0]
    k0=(RIDGE+m*cam.pos[0]-cam.pos[2])/den
    kd=(m*ray[0]-ray[2])/den
    start=np.zeros((h,w),'f');end=np.full((h,w),22,'f')
    def halfspace(c,d):
        inv=-c/np.where(np.abs(d)<1.e-6,1.e-6,d)
        np.maximum(start,np.where(d>0,inv,-1.e5),out=start)
        np.minimum(end,np.where(d<0,inv,1.e5),out=end)
    for i,lo,hi in [(0,-2.5,-.65),(1,BAYS[OPEN_BAY],BAYS[OPEN_BAY+1])]:
        p=cam.pos[i]+k0*SUN[i];v=ray[i]+kd*SUN[i]
        halfspace(p-lo,v);halfspace(hi-p,-v)
    halfspace(-k0,-kd)
    halfspace(cam.pos[2]-.01,ray[2])
    for i,lo,hi in [(0,-HALF,HALF),(1,-1.4,BAYS[-1])]:
        halfspace(cam.pos[i]-lo,ray[i]);halfspace(hi-cam.pos[i],-ray[i])
    thick=np.maximum(0,end-start)
    fac=np.minimum(.70,1-np.exp(-thick*strength))
    mask=Image.fromarray(np.uint8(fac*255))
    sheet.im.paste((249,221,150),(0,0,w,h),mask)
