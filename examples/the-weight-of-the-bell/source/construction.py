"""Shared ringing-chamber construction. Metres, Y up, positive Z toward the near gallery."""
import math, json, random, sys
from pathlib import Path
from math import sin,cos,pi,sqrt
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,k):return tuple(x*k for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(a):return mul(a,1/sqrt(dot(a,a)))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def mix(a,b,t):return add(mul(a,1-t),mul(b,t))
def seq(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
def fmt(p):return ' '.join(f'{x:.2f}' for x in p)
def chain(pts):return 'M'+' L'.join(fmt(p) for p in pts)
class Page:
 def __init__(self): self.ops=[]
 def emit(self,s):self.ops.append(s)
 def group(self,id,attr=''):self.emit(f'<g id="{id}" {attr}>')
 def end(self):self.emit('</g>')
 def path(self,d,c,stroke='none',w=1):self.emit(f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{w:.3f}" stroke-linejoin="round" stroke-linecap="round"/>')
 def poly(self,p,c,stroke='none',w=1):self.path(chain(p)+'Z',c,stroke,w)
 def line(self,p,c,w):self.path(chain(p),'none',c,w)
 def ellipse(self,p,rx,ry,c,stroke='none',w=0):self.emit(f'<ellipse cx="{p[0]:.3f}" cy="{p[1]:.3f}" rx="{rx:.3f}" ry="{ry:.3f}" fill="{c}" stroke="{stroke}" stroke-width="{w:.3f}"/>')
 def svg(self):return '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720"><title>The Weight of the Bell</title>\n'+'\n'.join(self.ops)+'</svg>'
class Camera:
 def __init__(self,conf):
  a,b,c,x,y,w=conf;self.n=unit((a,b,c));self.u=unit(cross((0,1,0),self.n));self.v=cross(self.n,self.u);self.center=(x,y,0);self.scale=1280/w
 def __call__(self,p):
  q=sub(p,self.center);return (640+dot(q,self.u)*self.scale,360-dot(q,self.v)*self.scale)
def ik(r,t,pole,l,m):
 delta=sub(t,r);n=unit(delta);d=sqrt(dot(delta,delta));d=min(d,l+m-1e-5);u=(d*d+l*l-m*m)/(2*d);pv=sub(pole,r);side=unit(sub(pv,mul(n,dot(pv,n))));return add(add(r,mul(n,u)),mul(side,sqrt(max(0,l*l-u*u))))

CFG=json.loads(Path(__file__).with_name('parameters.json').read_text())
P=CFG['palette']
ink,paper=P['ink'],P['paper']
c=Camera(CFG['camera'])
swing=math.radians(CFG['bellSwingDegrees'])
pivot=(.25,4.75,0); wheelz=-1.25; R=CFG['wheelRadiusMetres']; slope=CFG['ropeSlope']
touch=add((pivot[0],pivot[1],wheelz),mul(unit((-1,slope,0)),R))
light=unit(CFG['sunDirection'])
def rope(y):return (touch[0]+slope*(y-touch[1]),y,wheelz)
def body():
 z=wheelz
 upper=rope(1.66);lower=rope(1.40);x=lower[0]
 a={'upperGrip':upper,'lowerGrip':lower,'hip':(x-.96,.66,z+.19),'shoulder':(x-.73,1.23,z+.12),'head':(x-.70,1.48,z+.15),
    'shoulderFar':(x-.47,1.31,z-.045),'hipFar':(x-.88,.68,z+.017),
    'ankle':(x-.24,.12,z+.19),'ankleFar':(x-1.62,.12,z+.035)}
 for arm,b,k,dl in [('near','shoulder','lowerGrip',.10),('far','shoulderFar','upperGrip',-.12)]:
  r=a[b];t=add(a[k],(-.088,-.035,dl*.18));pole=(.41,-.71,dl)
  if arm=='far':
   t=add(a[k],(-.085,-.05,-.02));pole=(-.35,-.69,.76)
  a[arm+'Wrist']=t;a[arm+'Elbow']=ik(r,t,add(r,pole),.377,.352)
 for side,hip,foot,sign in [('near','hip','ankle',1),('far','hipFar','ankleFar',-1)]:
  r=a[hip];t=a[foot];a[side+'Knee']=ik(r,t,add(r,(.73*sign,.35,sign*.10)),.496,.487)
 return a
profile=[(.21,.26),(.29,.67),(.36,.79),(.46,.83),(.58,.82),(.69,.78),(.86,.785),(1.12,.81),(1.46,.867),(1.76,.973),(2.02,1.116),(2.25,1.30),(2.43,1.51),(2.51,1.59),(2.57,1.605),(2.62,1.55)]

def radial(h,r,a):
 x=r*cos(a);y=-h;return add(pivot,(x*cos(swing)-y*sin(swing),x*sin(swing)+y*cos(swing),r*sin(a)))
def radius(h):
 for (y,r),(j,s) in zip(profile,profile[1:]):
  if h<=j:return r+(s-r)*(h-y)/(j-y)
 return profile[-1][1]
def skin(h,a,offset=0):return radial(h,radius(h)+offset,a)

def project(points):return [c(p) for p in points]
def oval(g,h,r,fill,stroke='none',w=0):
 g.poly([c(radial(h,r,t)) for t in seq(0,2*pi,150)],fill,stroke,w)
def nib(g,pts,width,color):
 # Closed brush shape with tapered terminals and full pressure through the turn.
 if len(pts)<3:pts=[pts[0],mix(pts[0],pts[-1],.55),pts[-1]]
 sides=[[],[]];n=len(pts)
 for i,p in enumerate(pts):
  d=sub(pts[min(n-1,i+1)],pts[max(0,i-1)])
  if dot(d,d)<1e-8:continue
  d=unit(d);normal=(-d[1],d[0]);v=width*.5*(.045+.955*max(0.0,sin(pi*i/(n-1)))**.72)
  sides[0].append(add(p,mul(normal,v)));sides[1].append(sub(p,mul(normal,v)))
 if sides[0]:g.poly(sides[0]+sides[1][::-1],color)
def clip(g,name,d):
 g.emit(f'<defs><clipPath id="{name}"><path d="{d}"/></clipPath></defs>')
 g.emit(f'<g clip-path="url(#{name})">')
