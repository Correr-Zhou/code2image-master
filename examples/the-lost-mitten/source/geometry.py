"""World axes: x right, y down, z away from the aisle."""
import math, re
import numpy as np
from PIL import Image, ImageDraw

def V(x): return np.array(x,dtype=float)
def unit(v): return v/max(1e-8,np.linalg.norm(v))
def rgb(s): return tuple(bytes.fromhex(s.strip('#')))
def mix(a,b,t): return tuple(round(x*(1-t)+y*t) for x,y in zip(a,b))

def shape(d):
    if not isinstance(d,str): return V(d)
    tok=re.findall(r'[MLQCZ]|-?(?:\d+(?:\.\d*)?|\.\d+)',d); i=0; pts=[]
    while i<len(tok):
        if tok[i].isalpha():
            op=tok[i]; i+=1
        if op=='Z': break
        n={'M':2,'L':2,'Q':4,'C':6}[op]
        v=V(tok[i:i+n]).reshape(-1,2); i+=n
        if op in ('L','M'): pts.append(v[0]); op='L'; continue
        a=pts[-1]
        for t in np.linspace(0,1,10)[1:]:
            q=1-t
            pts.append(q*q*a+2*q*t*v[0]+t*t*v[1] if op=='Q' else q**3*a+3*q*q*t*v[0]+3*q*t*t*v[1]+t**3*v[2])
    return V(pts)

def ellipse(x,y,rx,ry,n=80):
    t=np.arange(n)*math.tau/n
    return np.c_[x+rx*np.cos(t),y+ry*np.sin(t)]

def arc(x,y,rx,ry,a,b,width):
    t=np.linspace(a,b,40)
    return np.concatenate([np.c_[x+rx*np.cos(t), y+ry*np.sin(t)], np.c_[x+(rx-width)*np.cos(t[::-1]),y+(ry-width)*np.sin(t[::-1])]])

def ik(root,end,a,b,pole):
    root,end,pole=map(V,(root,end,pole)); axis=unit(end-root); l=np.linalg.norm(end-root)
    if l>a+b+1e-5 or l<abs(a-b)-1e-5: raise ValueError(('unreachable',root,end,l,a,b))
    along=(a*a-b*b+l*l)/(2*l); v=pole-root
    mid=root+axis*along+unit(v-axis*np.dot(v,axis))*math.sqrt(max(0,a*a-along*along))
    return np.stack((root,mid,end))

def limb(j,w):
    a,b,c=j; u=unit(b-a); v=unit(c-b); n=V([-u[1],u[0]]); m=V([-v[1],v[0]]); h=unit(n+m)
    w0,w1,w2=w
    return V([a+n*w0,b+h*w1,c+m*w2,c-m*w2,b-h*w1,a-n*w0])

class Camera:
    def __init__(self,yaw=0,pitch=0,zoom=1,target=(600,333,30),direct=False):
        y,p=map(math.radians,(yaw,pitch)); self.f=1750; self.zoom=zoom; self.direct=direct
        self.D=V([math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)])
        self.R=unit(np.cross([0,1,0],self.D)); self.U=np.cross(self.D,self.R)
        self.O=V(target)-self.D*self.f
    def project(self,v):
        v=V(v)
        if self.direct: return v[:,:2]
        q=v-self.O; return np.c_[q@self.R,q@self.U]*self.f*self.zoom/(q@self.D)[:,None]+[600,337.5]

class Draw:
    def __init__(self,cam,width=960):
        self.cam=cam; self.s=width/1200;self.im=Image.new('RGB',(width,round(width*9/16)),rgb('d9d7c5'));self.d=ImageDraw.Draw(self.im);self.reset()
    def reset(self):
        self.pos=V([0,0]);self.sc=V([1,1])
    def place(self,x=0,y=0,sx=1,sy=1):self.pos=V([x,y]);self.sc=V([sx,sy])
    def proj(self,pts,z):
        pts=shape(pts)*self.sc+self.pos; return self.cam.project(np.c_[pts,np.broadcast_to(z,len(pts))])
    def poly(self,d,c,z=0,**kw): self.screen(self.proj(d,z),c,**kw)
    def world(self,pts,c,**kw): self.screen(self.cam.project(pts),c,**kw)
    def screen(self,pts,c,**kw):
        self.d.polygon([tuple(q) for q in pts*self.s],fill=rgb(c))
    def rect(self,x,y,w,h,c,z=0,**kw):self.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,z,**kw)
    def oval(self,x,y,rx,ry,c,z=0,**kw):self.poly(ellipse(x,y,rx,ry),c,z,**kw)
