"""Shared lido geometry. Metres in an east, north, up coordinate system."""
import math
import numpy as np
from PIL import Image, ImageDraw
V=lambda x,y,z:np.array([x,y,z],float)
def unit(v):
    return v/max(1.e-10,np.linalg.norm(v))
def ik(root,end,pole,a,b):
    axis=unit(end-root)
    d=np.clip(np.linalg.norm(end-root),abs(a-b)+1.e-7,a+b-1.e-7)
    along=(a*a-b*b+d*d)/(2*d)
    radial=unit(pole-root-axis*np.dot(pole-root,axis))
    return root+axis*along+radial*math.sqrt(max(0,a*a-along*along))
class Camera:
    def __init__(self, eye, aim, focal):
        self.eye=V(*eye); self.fw=unit(V(*aim)-self.eye)
        self.right=unit(np.cross(self.fw,V(0,0,1))); self.up=np.cross(self.right,self.fw)
        self.focal=focal
    def point(self,p):
        q=p-self.eye; d=max(.6,q@self.fw)
        return np.array([480+(q@self.right)*self.focal/d,270-(q@self.up)*self.focal/d])
class Canvas:
    def __init__(self,w,camera):
        self.s=w/960;self.im=Image.new('RGB',(w,round(w*9/16)),'#dedbc8');self.d=ImageDraw.Draw(self.im);self.cam=camera
    def points(self,ps):return [(round(p[0]*self.s),round(p[1]*self.s)) for p in ps]
    def poly(self,ps,col):
        self.d.polygon(self.points(ps),fill=col)
    def line(self,ps,col,width=1):
        self.d.line(self.points(ps),fill=col,width=max(1,round(width*self.s)),joint='curve')
    def oval(self,p,rx,ry,col):
        x,y=p;self.d.ellipse(self.points([(x-rx,y-ry),(x+rx,y+ry)]),fill=col)
    def p(self,p):return self.cam.point(np.asarray(p))
    def face(self,ps,col):self.poly([self.p(p) for p in ps],col)
    def path(self,ps,col,w):self.line([self.p(p) for p in ps],col,w)
def quad(x0,x1,y0,y1,z):return [(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]
def wall(x0,x1,y,z0,z1):return [(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
Y=5.8;Z=2.0; LEFT=2.15; RIGHT=7.6; DEPTH=.61; RISE=.25
def nose(i):return Y-(9-i)*DEPTH
def stairz(y):return max(0,min(8,math.floor((y-Y)/DEPTH+9+1e-6)))*RISE
def step(i):return i*RISE
class Worker:
    def __init__(self,base,f,low):
        self.base=V(*base);self.f=unit(V(f[0],f[1],0));self.side=np.cross(V(0,0,1),self.f); self.low=low
        self.limbs=[]
        for j in [-1,1]:
            if low:
                hip=self.at(-.105,j*.112,.82);sh=self.at(.26,j*.207,1.20)
                foot=self.at(.055+j*.235,j*.13,.10)
                hand=self.at(.48+.12*j,j*.145,.79+.105*j)
            else:
                hip=self.at(-.04,j*.116,.93);sh=self.at(.134,j*.204,1.430)
                foot=self.at(-.03+j*.19,j*.145,.10)
                hand=self.at(.462+j*.09,j*.135,1.03-.07*j)
            knee=ik(hip,foot,self.at(.86,j*.15,.46),.46,.45)
            elbow=ik(sh,hand,self.at(-.1,j*.44,.73),.324,.312)
            self.limbs.append(dict(hip=hip,knee=knee,foot=foot,sh=sh,el=elbow,hand=hand,j=j))
    def at(self,f,s,z):return self.base+self.f*f+self.side*s+V(0,0,z)
    def head(self):return self.at(.355 if self.low else .22,0,1.375 if self.low else 1.615)
def workers():
    i=4
    return [Worker((-1.12,.23,0),(.98,.19),True),Worker((2.63,nose(i)+DEPTH*.50,step(i)),(-.96,-.27),False)]
def sag(a,b,slack,n=60):
    return [a*(1-t)+b*t-V(0,0,slack*4*t*(1-t)) for t in np.linspace(0,1,n)]
def ropepath(ws):
    lo,hi=ws
    hand=lambda w,j:w.limbs[j]['hand']
    # A coiled end on the floor, free curve up to the receiver and weighted span between hands.
    coil=[lo.base+V(-.86+(.50+.015*t)*math.cos(t),-.93+(.30+.011*t)*math.sin(t),.052+.001*t) for t in np.linspace(-1.94*math.pi,2.14*math.pi,130)]
    a,b=sorted([hand(lo,0),hand(lo,1)],key=lambda v:v[0])
    d,e=sorted([hand(hi,0),hand(hi,1)],key=lambda v:v[0])
    pickup=sag(coil[-1],a,.10)
    pickup=[v+V(.39,-.42,0)*math.sin(math.pi*t) for v,t in zip(pickup,np.linspace(0,1,len(pickup)))]
    return coil+pickup+sag(a,b,.016)+sag(b,d,.55)+sag(d,e,.03)+sag(e,hi.base+V(.97,.08,.053),.13)

def railpath(x):
    coords=[(6.40,2),(6.40,2.62),(6.39,2.73),(6.34,2.81),(6.24,2.85),(5.94,2.85),(5.79,2.83),(5.65,2.78),(2.39,1.50),(2.27,1.44),(2.22,1.35),(2.21,1.24),(2.21,.74)]
    return [V(x,y,z) for y,z in coords]
