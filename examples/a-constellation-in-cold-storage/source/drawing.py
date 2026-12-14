"""Marks shared by the room, wet metal, the cut scapes and their corollas."""
import numpy as np
from PIL import Image
from scene import *
from chalk import Chalk

class Drawing:
    def __init__(self,params,detail):
        self.par=params; w=params['width']
        self.c=Chalk(w,round(w*FRAME_H/FRAME_W),params['seed'],params['paper_rgb'],reference=FRAME_W)
        self.cam=Camera();self.detail=detail;self.rng=np.random.default_rng(params['seed']+137)
        self.flora=flowers();self.leaves=green_leaves()
    def light(self,p):
        p=np.asarray(p);v=p-LAMP;reach=np.maximum(0.,v@LIGHT_DIR)
        focus=np.clip(1.62/(reach+.12),.32,1.05)
        return np.minimum(1.,beam(p,self.par['beam_spread']*.91)*focus*self.par['beam_strength'])
    def xy(self,points): return self.cam.project(points)
    def face(self,points,col,power=.94,rough=.37):
        self.c.area(self.xy(points),col,power,rough)
    def mark(self,points,col,width=1,alpha=.8,rough=.64):
        self.c.stroke(self.xy(points),col,width,alpha,rough)
    def line(self,points,col,width=1,alpha=.8,rough=.58):
        self.c.line(self.xy(points),col,width,alpha,rough)
    def solid(self,points,col):
        # An opaque support receives its own paper ground; background edges stop at it.
        mask=self.c.bounds_mask(self.xy(points)).astype(bool)
        self.c.rgb[mask]=np.asarray(col)+self.c.grain[mask,None]
    def stip(self,pt,color,radius,alpha=.8,rough=.45,ratio=1.):
        pt=np.asarray(pt);t=np.linspace(0,2*pi,13)
        self.c.area(pt+np.column_stack((np.cos(t)*radius,np.sin(t)*radius*ratio)),color,alpha,rough)
    def bead(self,xy,r,level,trail=0):
        # The dark lower lens, a pale secondary bounce and the compact reflected emitter
        # separate transparent drops from the random tooth of the sheet.
        x,y=xy;h=r*(1.14+trail*.1)
        if trail:
            self.c.stroke([[x-.23*r,y-h-trail],[x-.12*r,y-h*.35]],(112,142,148),max(.52,r*.65),.32,.64)
        t=np.linspace(0,2*pi,18)
        boundary=np.column_stack([x+r*np.cos(t)*(1+.12*np.sin(t)),y+h*np.sin(t)])
        self.c.area(boundary,(16,36,45),.78,.35)
        self.c.stroke(boundary[1:8],blend((77,102,114),(157,185,177),level),max(.55,r*.35),.83,.46)
        self.stip([x-.33*r,y-.32*h],blend((111,138,149),(241,239,207),level),max(.38,.32*r),.97,.26,.80)
    def flat_shadow(self,polygons,low_z,bounds):
        x0,x1,y0,y1=bounds
        receiver=[V(x0,y0,low_z),V(x1,y0,low_z),V(x1,y1,low_z),V(x0,y1,low_z)]
        self.c.clip=self.c.bounds_mask(self.xy(receiver))
        for outline in polygons:
            pts=np.asarray(outline);den=pts[:,2]-LAMP[2]
            # Only fragments between the source and this plane cast onto it.
            if np.any(abs(den)<.02):continue
            t=(low_z-LAMP[2])/den
            if np.min(t)<1. or np.max(t)>7.5:continue
            hits=LAMP+t[:,None]*(pts-LAMP)
            self.face(hits,(14,29,37),.31,.67)
        self.c.clip=None
