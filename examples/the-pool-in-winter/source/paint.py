"""Acrylic deposits and planar paint supports. Dimensions of a Surface are metres."""
from math import sin, cos, floor, pi
from random import Random
import numpy as np
from PIL import Image,ImageDraw,ImageColor
def rgb(c):return ImageColor.getrgb(c) if isinstance(c,str) else tuple(c)
def blend(a,b,t):
    return tuple(round(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))
def tint(a,n):
    return tuple(max(0,min(255,round(x+n))) for x in rgb(a))
def wave(t):
    return sin(t*.99)+.45*sin(t*2.63+.7)+.2*sin(t*5.37-1.5)
class Surface:
    def __init__(self, bounds, base, seed, density=140):
        self.u,self.v,self.u1,self.v1=bounds;self.k=density
        self.im=Image.new('RGB',(round((self.u1-self.u)*density)+1,round((self.v1-self.v)*density)+1),base)
        self.draw=ImageDraw.Draw(self.im)
        self.rng=Random(seed)
    def px(self,p):return ((p[0]-self.u)*self.k,(p[1]-self.v)*self.k)
    def poly(self,ps,c):
        self.draw.polygon([self.px(p) for p in ps],fill=c)
    def line(self,ps,c,w=.008):
        self.draw.line([self.px(p) for p in ps],fill=c,width=max(1,round(self.k*w)),joint='curve')
    def rect(self,a,b,c):
        self.draw.rectangle([self.px(a),self.px(b)],fill=c)
    def dab(self,x,y,l,h,angle,c,bristle=.8):
        """Loaded flat brush. A staggered heel/frayed toe and stranded paint at its edges."""
        r=self.rng; cs=cos(angle);sn=sin(angle);n=r.randint(5,9)
        def uv(a,b):return x+a*cs-b*sn,y+a*sn+b*cs
        top=[];bot=[]
        for i in range(n+1):
            t=i/n
            edge=1-.10*abs(t*2-1)**3
            top.append(uv((t-.5)*l+r.uniform(-.025,.025)*l, h*(edge*r.uniform(.32,.59)+.07*sin(t*pi))))
            bot.append(uv((t-.5)*l+r.uniform(-.028,.028)*l,-h*(edge*r.uniform(.36,.6)-.07*sin(t*pi))))
        self.poly(top+bot[::-1],c)
        for j in range(round(bristle*7)):
            t=r.uniform(-.58,.58);start=r.uniform(-.66,-.13);end=r.uniform(.12,.64)
            q=r.uniform(-.05,.05)
            self.line([uv(start*l,t*h),uv(.01*l,(t+q)*h),uv(end*l,(t+q*.6)*h)],tint(c,r.uniform(-6,7)),r.uniform(.003,.012))
    def field(self,colors,seed,angle=0,coarse=.9):
        """Knit blocks of body colour, then broken filaments of dryer paint."""
        r=self.rng;area=(self.u1-self.u)*(self.v1-self.v)
        for layer,(n,lo,hi,hh) in enumerate([(12,.35,1.6,.38),(20,.22,.92,.17),(17,.08,.52,.063)]):
            for i in range(int(area*n/coarse**2)):
                x=r.uniform(self.u-.2,self.u1+.2);y=r.uniform(self.v-.2,self.v1+.2)
                a=angle+.09*wave(x*.9+y*.7)+r.uniform(-.14,.14)
                col=r.choice(colors); base=self.im.getpixel((min(max(int((x-self.u)*self.k),0),self.im.width-1),min(max(int((y-self.v)*self.k),0),self.im.height-1)))
                strength=r.uniform(.38,.85) if layer==0 else r.uniform(.28,.69)
                col=tint(blend(base,col,strength),r.gauss(0,2))
                self.dab(x,y,r.uniform(lo,hi)*coarse,r.uniform(hh*.23,hh)*coarse,a,col,r.uniform(.36,.85))
    def place(self,canvas,origin,uvec,vvec,corners=None):
        # Invert the same camera homography used for the drawn contours.
        cam=canvas.cam;s=canvas.s;o=np.asarray(origin)-cam.eye
        U=np.asarray(uvec);V=np.asarray(vvec)
        t=np.column_stack([U,V,o])
        transform=np.vstack([cam.focal*cam.right+480*cam.fw,270*cam.fw-cam.focal*cam.up,cam.fw])@t
        transform[:2]*=s
        uv=np.array([[self.k,0,-self.u*self.k],[0,self.k,-self.v*self.k],[0,0,1]])@np.linalg.inv(transform)
        rect=corners or [(self.u,self.v),(self.u1,self.v),(self.u1,self.v1),(self.u,self.v1)]
        projected=[canvas.p(np.asarray(origin)+U*a+V*b)*s for a,b in rect]
        poly=np.asarray(projected);W,H=canvas.im.size
        x0,y0=np.maximum([0,0],np.floor(poly.min(axis=0))-2).astype(int)
        x1,y1=np.minimum([W,H],np.ceil(poly.max(axis=0))+2).astype(int)
        if x1<=x0 or y1<=y0:return
        uv=uv@np.array([[1,0,x0],[0,1,y0],[0,0,1]]);uv/=uv[2,2]
        # Extend border paint for bicubic footprints which straddle the polygon edge.
        pad=4
        extended=Image.fromarray(np.pad(np.asarray(self.im),((pad,pad),(pad,pad),(0,0)),mode='edge'))
        uv[:2]+=pad*uv[2]
        im=extended.transform((x1-x0,y1-y0),Image.Transform.PERSPECTIVE,uv.flatten()[:8],Image.Resampling.BICUBIC,fillcolor=self.im.getpixel((0,0)))
        mask=Image.new('L',im.size)
        ImageDraw.Draw(mask).polygon([tuple(v-[x0,y0]) for v in projected],fill=255)
        canvas.im.paste(im,(x0,y0),mask)
