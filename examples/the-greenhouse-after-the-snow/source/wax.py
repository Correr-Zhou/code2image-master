"""Hand-directed side and corner marks, and a shared, pressure-sensitive paper."""
from math import cos,sin,pi,ceil
import random
import numpy as np
from PIL import Image,ImageDraw,ImageColor

def rgb(c): return ImageColor.getrgb(c) if isinstance(c,str) else tuple(int(v) for v in c)
def mix(a,b,t): return tuple(round(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))
def points(p): return [tuple(map(float,q)) for q in p]
class Sheet:
    def __init__(self,width,formal,seed):
        self.w=width; self.h=round(width*9/16); self.s=width/1000
        self.formal=formal; self.r=random.Random(seed); self.seed=seed
        self.im=Image.new('RGB',(width,self.h),'#b5bfbb')
        self.press=Image.new('L',self.im.size,128)
    def scaled(self,p): return [(round(x*self.s),round(y*self.s)) for x,y in p]
    def line(self,p,col,w=1.0,pressure=.85):
        if len(p)<2:return
        p=self.scaled(p); w=max(1,round(w*self.s))
        ImageDraw.Draw(self.im).line(p,fill=rgb(col),width=w,joint='curve')
        ImageDraw.Draw(self.press).line(p,fill=int(pressure*230),width=w,joint='curve')
    def fill(self,p,col,press=.65):
        if len(p)<3:return
        p=self.scaled(p)
        ImageDraw.Draw(self.im).polygon(p,fill=rgb(col));ImageDraw.Draw(self.press).polygon(p,fill=int(press*230))
    def patch(self,p,base,palette,angle=0,unit=22,density=.42,force=.66):
        """Visible strokes follow a local face. Marks clip at its authored contour."""
        p=points(p); sp=self.scaled(p); xx,yy=zip(*sp)
        x0=max(0,min(xx)-2);x1=min(self.w,max(xx)+3);y0=max(0,min(yy)-2);y1=min(self.h,max(yy)+3)
        if x1<=x0 or y1<=y0:return
        w,h=x1-x0,y1-y0; size=(w,h)
        mask=Image.new('L',size); ImageDraw.Draw(mask).polygon([(x-x0,y-y0) for x,y in sp],fill=255)
        img=Image.new('RGB',size,rgb(base));prs=Image.new('L',size,int(force*230)); di=ImageDraw.Draw(img);dp=ImageDraw.Draw(prs)
        s=self.s; un=unit*s; ang=angle*pi/180; rng=self.r
        dd=density*(1.8 if self.formal else .68)
        n=min(11000,ceil((w+un)*(h+un)/(max(1,un*un)) * dd * 7))
        for i in range(n):
            a=ang+rng.gauss(0,.075 if self.formal else .08)
            length=un*rng.uniform(.35,1.8)
            width=max(.6*s,un*rng.uniform(.025,.17))
            x=rng.uniform(-un,w+un); y=rng.uniform(-un,h+un)
            dx,dy=cos(a),sin(a); nx,ny=-dy,dx
            bend=rng.uniform(-.1,.1)*length
            v=[(x,y),(x+dx*length*.18+nx*width*.45,y+dy*length*.18+ny*width*.45),
               (x+dx*length*.52+nx*(bend+width*.50),y+dy*length*.52+ny*(bend+width*.5)),
               (x+dx*length+nx*width*.05,y+dy*length+ny*width*.05),
               (x+dx*length*.86-nx*width*.38,y+dy*length*.86-ny*width*.38),
               (x+dx*length*.5+nx*(bend-width*.41),y+dy*length*.5+ny*(bend-width*.41))]
            if self.formal:
                # The broad wax flank lifts unevenly and leaves blunt, frayed tails.
                left=[];right=[]
                shoulder=rng.uniform(.51,.90); rough=rng.uniform(.04,.14)*width
                for t in (0,.065,.16,.32,.52,.72,.87,.96,1):
                    bulge=(shoulder+(1-shoulder)*sin(pi*t))*(.72+.28*sin(pi*t)**.4)
                    cx=x+dx*length*t+nx*bend*sin(pi*t);cy=y+dy*length*t+ny*bend*sin(pi*t)
                    w1=width*.5*bulge+rng.uniform(-rough,rough);w2=width*.5*bulge+rng.uniform(-rough,rough)
                    left.append((cx+nx*w1,cy+ny*w1));right.append((cx-nx*w2,cy-ny*w2))
                v=left+right[::-1]
            ink=rng.choice(palette); blend=rng.uniform(.43,.94)
            col=mix(base,ink,blend); di.polygon(v,fill=col)
            strength=min(.98,max(.12,force+rng.uniform(-.29,.26)))
            dp.polygon(v,fill=int(strength*230))
            if self.formal and i%5==0 and width>2:
                for j in range(3):
                    t=rng.uniform(.04,.96);f=rng.choice([-1,1])*width*rng.uniform(.49,.72)
                    px=x+dx*length*t+nx*(bend*sin(pi*t)+f);py=y+dy*length*t+ny*(bend*sin(pi*t)+f)
                    le=rng.uniform(.4,1.80)*s
                    di.line([(px,py),(px+dx*le,py+dy*le)],fill=col,width=max(1,round(s*.38)))
            if self.formal and i%3==0 and width>2:
                start=rng.uniform(.03,.31);end=rng.uniform(.55,.93)
                offset=width*rng.uniform(-.25,.25)
                q=[(x+dx*length*t+nx*(offset+bend*sin(t*pi)),y+dy*length*t+ny*(offset+bend*sin(t*pi))) for t in (start,(start+end)/2,end)]
                di.line(q,fill=mix(col,rng.choice(palette),.55),width=max(1,int(s*.42)))
        self.im.paste(img,(x0,y0),mask);self.press.paste(prs,(x0,y0),mask)
    def finish(self):
        if not self.formal:return self.im
        rng=np.random.default_rng(self.seed+911)
        sz=self.im.size; s=self.s
        def field(scale):
            raw=(rng.uniform(0,255,(max(2,int(self.h/(scale*s))),max(2,int(self.w/(scale*s)))))).astype('uint8')
            return np.asarray(Image.fromarray(raw).resize(sz,Image.Resampling.BILINEAR),dtype=np.float32)/255
        small=field(1.1);medium=field(2.9); coarse=field(16)
        relief=small*.55+medium*.26+rng.random((self.h,self.w),dtype=np.float32)*.19
        pressure=np.asarray(self.press,np.float32)/230
        skip=np.clip((relief-(.63+.11*pressure))*7,0,1)*(.73-.32*pressure)
        arr=np.asarray(self.im,np.float32)
        arr=arr*(1-skip[:,:,None])+np.array([222,213,185],np.float32)*skip[:,:,None]
        arr+=(relief[:,:,None]-.5)*14+(coarse[:,:,None]-.5)*8
        return Image.fromarray(np.uint8(np.clip(arr,0,255)))
