"""Native ink drawing and shared projective geometry. Coordinates are metres, Z-up."""
from math import *
import random, json, subprocess, sys, os
from pathlib import Path
from PIL import Image
from ink import nib,sliver
from portrait import draw as draw_uniform
from setting import build_shed,car_detail,floor_details
HERE=Path(__file__).resolve().parent
config=json.loads((HERE/'params.json').read_text())
BLACK='#000'; WHITE='#fff'
def vadd(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,n):return tuple(x*n for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return sqrt(dot(a,a))
def unit(a):return mul(a,1/norm(a))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def lerp(a,b,t):return vadd(a,mul(sub(b,a),t))
def lin(a,b,n):return [a+(b-a)*k/(n-1) for k in range(n)]
def xy(p):return ' '.join(f'{x:.2f}' for x in p)
def ik(a,b,hint,l1,l2):
 d=unit(sub(b,a)); length=min(norm(sub(b,a)),l1+l2-1e-6);along=(length**2+l1*l1-l2*l2)/(2*length)
 perp=unit(sub(sub(hint,a),mul(d,dot(sub(hint,a),d))))
 return [a,vadd(a,vadd(mul(d,along),mul(perp,sqrt(max(0,l1*l1-along*along))))),b]
CAM={
 'one':((-5.8,-7.2,1.8),(-.05,.35,1.29),860),
 'two':((-4.4,-6.9,1.15),(-.17,.33,1.34),812),
 'three':((-3.45,-7.4,1.64),(-.1,.32,1.30),876),
 'four':((-5.0,-5.4,2.75),(-.03,.35,1.3),815),
 'five':((-2.65,-6.2,1.30),(-.22,.18,1.27),748),
 'six':((-4.90,-5.5,1.32),(-.27,.18,1.24),800)}
class Camera:
 def __init__(self,values):
  self.eye,look,self.focus=values;self.front=unit(sub(look,self.eye));self.right=unit(cross(self.front,(0,0,1)));self.up=cross(self.right,self.front)
 def p(self,w):
  q=sub(w,self.eye);d=max(.12,dot(q,self.front))
  return (500+self.focus*dot(q,self.right)/d,281.25-self.focus*dot(q,self.up)/d)
class Page:
 def __init__(self):self.parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="562.5" viewBox="0 0 1000 562.5"><rect width="1000" height="562.5" fill="black"/>']
 def path(self,d,fill=WHITE,stroke=None,width=1):self.parts.append(f'<path d="{d}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{width:.3f}" stroke-linejoin="round" stroke-linecap="round"' if stroke else '')+'/>')
 def poly(self,pts,fill=WHITE):self.path('M'+' L'.join(map(xy,pts))+'Z',fill)
 def line(self,pts,width=1,color=WHITE):self.path('M'+' L'.join(map(xy,pts)),'none',color,width)
 def ellipse(self,x,y,rx,ry,fill=WHITE):self.parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"/>')
 def group(self,attrs):self.parts.append('<g '+attrs+'>')
 def end(self):self.parts.append('</g>')
 def svg(self):return '\n'.join(self.parts+['</svg>'])
def silhouette(page,pts,widths,color):
 left=[];right=[]
 for i,p in enumerate(pts):
  d=unit(sub(pts[min(len(pts)-1,i+1)],pts[max(i-1,0)]));n=(-d[1],d[0]);left.append(vadd(p,mul(n,widths[i])));right.append(vadd(p,mul(n,-widths[i])))
 page.poly(left+right[::-1],color)

def inspector(g,frame,detail):
 """Uniformed inspector in profile. Local units descend from the cap to the floor."""
 ox,oy,sc=frame;g.group(f'id="inspector" transform="translate({ox} {oy}) scale({sc})"')
 # screen coordinates 0=ground, upper body points negative in y
 arm=ik((0,-143),(35,-103),(6,-100),32,29)
 far=ik((-13,-142),(-14,-86),(-35,-112),32,29)
 leg=ik((-11,-90),(-22,-7),(-15,-45),46,43)
 near=ik((3,-90),(15,-7),(22,-48),46,43)
 if detail:
  draw_uniform(g,arm,far,leg,near,WHITE,BLACK);g.end();return
 for a,widths in [(leg,[12,9,6]),(near,[13,10,6])]:silhouette(g,a,widths,BLACK)
 for a in (leg,near):
  p,j,e=a;g.poly([vadd(j,(-4,0)),vadd(e,(-5,1)),vadd(e,(-8,1))]);g.poly([vadd(p,(6,0)),vadd(j,(4,-4)),vadd(j,(8,-5))])
  x,y=e;g.path(f'M{x-6} {y-4} q5 3 11 0 q3 4 10 5 q4 1 3 5 q-3 2 -25 1 z',BLACK)
  g.path(f'M{x+3} {y-1} q6 3 10 2 l3 2 -9 0 z')
 silhouette(g,far,[10,8,5],BLACK)
 g.path('M-18 -151 Q-7 -157 2 -151 L9 -143 10 -121 8 -110 13 -87 16 -77 Q1 -73 -12 -76 L-29 -79 -23 -105 -23 -128Z',BLACK)
 g.path('M-20 -145 Q-15 -149 -9 -150 L-17 -142 -20 -119 -23 -107 -23 -130Z')
 g.path('M-9 -152 L-5 -160 4 -160 7 -151 0 -140Z',BLACK)
 # profiled head: crown, brow, nose, philtrum, chin, nape
 g.path('M-12 -177 Q-4 -186 7 -180 L12 -174 11 -169 Q15 -163 17 -162 L13 -160 13 -156 10 -154 8 -151 Q3 -149 -3 -154 L-8 -157 -11 -166Z',BLACK)
 g.path('M-3 -175 Q4 -179 10 -175 L8 -171 5 -170 9 -168 11 -170 11 -168 17 -162 11 -161 11 -158 7 -158 10 -156 8 -153 4 -153 0 -158 -3 -164 Q-6 -162 -7 -165 Q-8 -169 -4 -169 L-2 -165Z')
 g.path('M-17 -184 Q-8 -192 6 -188 L15 -183 12 -177 Q20 -175 21 -173 Q15 -171 9 -173 L-11 -175 -16 -178Z',BLACK)
 g.path('M-17 -184 Q-8 -194 5 -188 L12 -184 0 -186 -9 -185 -15 -180Z')
 g.path('M-12 -178 Q2 -179 13 -177 L19 -175 10 -175 -4 -176Z')
 g.path('M-5 -155 L1 -152 6 -149 1 -145 -7 -151Z')
 silhouette(g,arm,[10,8,5.1],BLACK)
 p,j,e=arm;g.poly([vadd(p,(-3,-4)),vadd(j,(-5,1)),vadd(e,(-2,4)),vadd(j,(-8,4)),vadd(p,(-7,1))])
 g.path('M30 -107 Q34 -110 38 -107 L41 -104 40 -100 34 -99 29 -102Z')
 # lamp grip bottom and conical metal shroud
 g.path('M36 -103 l6 -4 11 4 4 7 -3 5 -13 -5 -5 -3Z',BLACK)
 g.path('M39 -106 l4 -2 6 2 -3 1Z')
 g.path('M48 -104 l6 -2 5 3 -3 11 -6 -2Z',BLACK)
 g.path('M54 -105 Q62 -106 59 -98 Q57 -91 54 -90 Q51 -92 53 -100Z')
 if detail:
  for path in ['M-11 -148 l5 5 -2 13 8 -12 -1 -4 -5 2Z','M-23 -94 l9 3 -3 2 -7 -2Z','M-14 -82 q11 3 22 0 l-3 2 -13 1Z','M-4 -122 l8 2 1 2 -6 0Z','M-18 -154 l7 0 2 2 -7 -1Z','M5 -172 l6 -1 -4 3Z','M-7 -168 q3 -3 4 1 l-2 2Z','M6 -156 l5 -1 -3 2Z']:
   g.path(path,BLACK if '172' in path or '168' in path or '156' in path else WHITE)
  for i in range(7):
   g.line([(-15+i*.8,-140+i*1.8),(-12+i*.8,-140+i*1.8-1.2)],.6)
  for u in (.25,.44,.61):
   a=lerp(j,e,u);g.line([vadd(a,(-1,-3)),vadd(a,(2,-1))],.8)
  g.ellipse(-10,-134,1,1.3);g.ellipse(-8,-119,.8,1.2)
 g.end()
def figureframe(cam,x,y):
 foot=cam.p((x,y,0));head=cam.p((x,y,1.84));return (*foot,(foot[1]-head[1])/190)
def floorprint(g,mapper,x,y,angle,size,kind,detail,white=False):
 def pt(s,t):
  c,sn=cos(angle),sin(angle);return mapper((x+size*(s*c-t*sn),y+size*(s*sn+t*c),.006))
 ink=WHITE if white else BLACK
 heel=[(-.075,-.15),(.062,-.152),(.071,-.093),(.055,-.058),(-.065,-.06),(-.082,-.09)]
 toe=[(-.056,-.009),(.061,-.012),(.072,.068),(.071,.129),(.041,.172),(-.008,.182),(-.05,.165),(-.077,.107),(-.076,.042)]
 if kind==1:toe=[(s*.80,t*1.06) for s,t in toe];heel=[(s*.7,t) for s,t in heel]
 for shape in (heel,toe):g.poly([pt(s,t) for s,t in shape],ink)
 if detail:
  other=BLACK if white else WHITE
  for t in [-.119,-.101,.026,.059,.096,.125]:
   g.line([pt(-.055,t),pt(-.012,t+.013),pt(.041,t-.001)],.75,other)
  for s,t in [(-.092,.08),(.088,.121),(.080,-.10)]:g.poly([pt(s,t),pt(s+.011,t-.026),pt(s+.018,t+.006)],ink)

def ending_step(g,at,scale,side):
 """A locally developed wet imprint. Its forward toe is drawn before and interrupted by the fender."""
 x,y=at;g.group(f'transform="translate({x} {y}) scale({scale})"')
 # Travel to the upper left. Toe at (0,0); a distinct waist, open arch, and isolated blunt heel trail behind it.
 g.path('M-7 -6 Q-10 -4 -8 -1 Q-5 4 2 8 Q6 10 9 9 L12 7 Q12 5 9 3 L2 -4 Q-2 -7 -7 -6Z',BLACK)
 g.path('M13 9 Q15 8 18 9 L23 12 Q25 14 23 15 L19 17 Q17 17 14 15 L10 12Z',BLACK)
 # A single light nick wraps the striking edge; broad black reads as wet rubber against the floor.
 g.path('M-5 -2 Q-2 1 2 2 L0 2 -4 1Z')
 g.path('M5 5 l3 0 2 1 -3 0Z')
 g.path('M16 12 l4 1 -1 1 -3 -1Z')
 g.path('M23 17 l4 1 -1 1 -2 0Z',BLACK)
 g.end()

def render(camid,detail=False,rev=0,construction=False):
 cam=Camera(CAM[camid]);P=cam.p;g=Page();rng=random.Random(config['seed'])
 def wl(pts,w=1,col=WHITE):g.line([P(a) for a in pts],w,col)
 def wp(pts,c=WHITE):g.poly([P(a) for a in pts],c)
 def rect(x,y1,y2,z1,z2,col):wp([(x,y1,z1),(x,y2,z1),(x,y2,z2),(x,y1,z2)],col)
 x,y=config['inspector'];x-=.60*bool(rev);y-=.64*bool(rev);frame=figureframe(cam,x,y)
 # Wrist light origin derives from the inspector's projected lamp. Reconstruct the source on its facing vertical plane.
 sc=frame[2]; forward=cam.right
 lamp=vadd((x,y,config['lampHeight']),mul(forward,.55));aim=(.74,-.92,.20) if rev else (.86,-.66,.16)
 # Source rays: footprint of ellipsoidal beam on the ground, with lateral penumbra cut into ink
 axis=unit(sub(aim,lamp));side=unit(cross(axis,(0,0,1)));up=unit(cross(side,axis))
 def lit(q):
  d=sub(q,lamp);t=dot(d,axis)
  return t>0 and (dot(d,side)/(.43*t))**2+(dot(d,up)/(.35*t))**2<1
 g.group('id="depot-structure"')
 for yy in [14,10,6,2,-2]:
  wl([(-4.9+1.12*bool(rev),yy,0),(-4.9+1.12*bool(rev),yy,3.7),(-2,yy,5.4),(4,yy,5.4)],1.05 if detail else .7)
  wl([(-4.84+1.12*bool(rev),yy,.46),(-4.84+1.12*bool(rev),yy,3.62),(-2,yy,5.27)],.75)
  if detail:
   for zz in lin(3.7,5.2,6)[:-1]:
    t=(zz-3.7)/1.7;a=(-4.9+2.9*t,yy,zz);b=(-4.9+2.9*(t+.13),yy,zz+.1);wl([a,b],.75)
   wl([(-4.9+1.12*bool(rev),yy,3.10),(-4.0,yy,4.2)],1.4)
 for z in (2.28,2.35,3.08):
  wl([(-4.88+1.12*bool(rev),-1,z),(-4.88+1.12*bool(rev),14,z)],.65)
 for yy in lin(.2,13,13):wl([(-4.87+1.12*bool(rev),yy,2.35),(-4.87+1.12*bool(rev),yy,3.04)],.7)
 if detail:build_shed(g,P,rng)
 g.end();g.group('id="wet-floor"')
 # elliptical spot sampled in local coordinates. Every ground mark checks the same emission cone.
 ground=[]
 for a in lin(0,2*pi,181):
  d=vadd(axis,vadd(mul(side,.43*cos(a)),mul(up,.35*sin(a))))
  if d[2]>=-.002:d=(d[0],d[1],-.002)
  hit=vadd(lamp,mul(d,-lamp[2]/d[2])); flat=sub(hit,(lamp[0],lamp[1],0)); ground.append(vadd((lamp[0],lamp[1],0),mul(flat,min(1,4.1/norm(flat)))))
 wp(ground)
 # nonreflecting floor seams and painterly, low-angle breaks in floor return
 for k in range(195 if detail else 25):
  a=rng.uniform(-2.1,3);b=rng.uniform(-4.5,2.0)
  if lit((a,b,0)):wp([(a,b,0),(a+rng.uniform(.035,.32),b+.015,0),(a+.03,b+.025,0)],BLACK)
 for xx in (.45,2.72) if rev else (-.05,1.52):
  wl([(xx,-10,0),(xx,14,0)],2.25)
  wl([(xx+.025,-10,0),(xx+.025,14,0)],1.9,BLACK)
 if detail:floor_details(g,P,rng,lit,lamp,cam)
 # inspector's first, smaller prints and second sole ending in obscurity under front apron
 for k in range(10 if rev else 8):
  t=k/(9 if rev else 7);a=-.28+1.09*t +(-1)**k*.106;b=-3.38+3.51*t
  if rev:a=.55+.48*t+.38*sin(t*pi)+(-1)**k*.104;b=-3.65+3.66*t
  if rev>=2:
   ga=.82; guardedge=(1.63-1.33*cos(ga),-.55-.86*sin(ga),.16)
   ray=sub(guardedge,cam.eye);footpoint=vadd(cam.eye,mul(ray,-cam.eye[2]/ray[2]))
   a=.25*(1-t)+footpoint[0]*t+.25*sin(pi*t)+((-1)**k+1)*.09
   b=-4.22*(1-t)+(footpoint[1]-.072)*t
   if k==8:b-=.12
  if rev>=3:
   if k>=8:
    ga=.82;last=P((1.63-1.33*cos(ga),-.55-.86*sin(ga),.16))
    # The submitted penultimate and terminal stamps use the same toe/arch/heel language.
    # Their registration fixes only the local foreshortening that collapsed the final forefoot to a slash.
    target=(last[0]+(48 if k==8 else 0),last[1]+(16 if k==8 else -.8))
    ending_step(g,target,.84 if k==8 else .92,k%2);continue
   sx,sy=P((1.63-1.33*cos(.82),-.55-.86*sin(.82),.16))
   stride_offsets=[(326,165),(287,133),(263,112),(222,90),(202,72),(162,58),(143,44),(103,32)]
   dx,dy=stride_offsets[k];ray=vadd(cam.front,vadd(mul(cam.right,(sx+dx-500)/cam.focus),mul(cam.up,(281.25-sy-dy)/cam.focus)))
   foot=vadd(cam.eye,mul(ray,-cam.eye[2]/ray[2]));a,b=foot[:2]
  floorprint(g,P,a,b,-.27+(-1)**k*.13,config['footprintScale']*((1.22-.27*t) if rev>=2 else 1),0,detail,not lit((a,b,.002)))
 for k in range(6):
  a=x-.27-.07*k+(-1)**k*.081;b=y-.30-.31*k
  floorprint(g,P,a,b,.16+(-1)**k*.11,.86,1,detail,True)
 g.end()
 # Car skin is a swept bowed section whose floor and grazing returns meet the same light.
 u=0.30;v=2.96;mid=(u+v)/2;rad=(v-u)/2;front=-.43
 def nose(a,z):
  r=rad*(1-.036*max(0,z-2.5));return (mid-r*cos(a),front-.86*sin(a),z)
 def stripe(aa,bb,lo,hi,col=WHITE):
  ts=lin(aa,bb,max(5,ceil((bb-aa)*15)));wp([nose(t,lo) for t in ts]+[nose(t,hi) for t in ts[::-1]],col)
 def sideLine(z,y0,y1,w=1):wl([(u,y0,z),(u,y1,z)],w)
 g.group('id="running-gear"')
 for yy in (.75,1.58,7.3,8.13):
  for xw in (v-.24,u+.15):
   wheel=[(xw,yy+.32*cos(a),.32+.32*sin(a)) for a in lin(0,2*pi,41)];wp(wheel,BLACK);wl(wheel[9:29],1.3)
   if detail:wl([(xw,yy+.19*cos(a),.32+.19*sin(a)) for a in lin(.45*pi,1.43*pi,17)],1.1)
 rect(u+.07,.2,2.14,.29,.58,BLACK)
 wl([(u+.05,.3,.29),(u+.05,1.97,.29)],1.4)
 g.end();g.group('id="streetcar"')
 if rev:
  # Low slatted lifeguard projects past the bowed apron. Behind the bars is a lightless underfloor well.
  edge=lin(.15,2.93,40)
  def guard(a,z,lead):return vadd(nose(a,z),(0,-lead,0))
  wp([guard(a,.16,.12) for a in edge]+[guard(a,.64,.03) for a in edge[::-1]],BLACK)
  wl([guard(a,.17,.12) for a in edge[:27]],1.5)
  for a in lin(.27,2.79,18):
   if .25<a<1.48:wl([guard(a,.19,.12),guard(a,.43,.055)],1.2)
  wl([guard(a,.45,.06) for a in edge[:27]],1.6)
 rect(u,front,9.0,.61,2.95,BLACK)
 # shadowed window bank, folding front door and receding belt rail
 for z,w in [(.64,1.7),(.76,.8),(1.62,2.1),(1.68,.7),(2.67,1.5),(2.80,2.0),(2.95,1)]:
  sideLine(z,front,8.94,w)
 for a in lin(.52,8.25,11):
  wl([(u,a,1.69),(u,a,2.59),(u,a+.56,2.59)],1.15)
  if detail:
   wl([(u,a+.028,2.54),(u,a+.028,1.75),(u,a+.56,1.75)],.80)
   wl([(u,a+.13,2.01),(u,a+.13,2.42)],.44)
 for a in (-.37,-.15,.07,.29):
  wl([(u-.008,a,.68),(u-.008,a,2.59)],1.2)
 for ii in (0,2,3,5,8):
  y0=.52+ii*.773
  wp([(u,y0,2.54),(u,y0+.47,2.54),(u,y0+.38,2.48),(u,y0+.05,2.44)])
 if rev:
  # The lower shoulder of the side catches the same reflector as the floor.
  for j in range(75):
   ya=front+(j/75)*3.;yb=ya+.042
   zz=[z for z in lin(.69,1.61,51) if lit((u,ya,z))]
   if len(zz)>1:rect(u,ya,yb,min(zz),max(zz),WHITE)
 # nose body, roof and clipped light receiving planes
 ts=lin(0,pi,56)
 wp([nose(t,.60) for t in ts]+[nose(t,2.92) for t in ts[::-1]],BLACK)
 for j in range(100):
  aa=(j+.04)*pi/100; bb=(j+1.03)*pi/100
  zs=[z for z in lin(.68,1.60,60) if lit(nose(aa,z))]
  if len(zs)>1:
   zmax=max(zs)
   if rev>=2:zmax=min(zmax,min(zs)+.08+.10*max(0,cos(aa-.4)))
   stripe(aa,bb,min(zs),zmax,WHITE)
 for lo,hi,a,b in [(.61,.649,.02,2.82),(.713,.736,.05,2.2),(1.608,1.641,0,2.95),(1.674,1.688,.01,2.64),(2.62,2.646,.00,2.78),(2.794,2.824,0,2.97)]:
  stripe(a,b,lo,hi)
 for a in (.10,.77,1.56,2.34,3.06):
  stripe(a,a+.031,1.66,2.63)
 # Chipped return on the right cab stile; the neighboring panes stay dark.
 for aa,bb in [(0.13,.75),(.82,1.52),(1.62,2.28)]:
  stripe(aa,bb,2.50,2.56)
  wp([nose(aa,2.50),nose(bb,2.50),nose(bb-.08,2.44),nose(aa+.05,2.40)])
 # Unlit central headlamp with the underside of its rim reflecting the working lamp.
 def cabdisk(a,z,r,col,part=(0,2*pi),width=0):
  arc=[nose(a+(r/rad)*cos(t),z+r*sin(t)) for t in lin(*part,41)]
  if width:wl(arc,width,col)
  else:wp(arc,col)
 cabdisk(1.59,1.32,.145,BLACK);cabdisk(1.59,1.32,.145,WHITE,(.62*pi,1.95*pi),2.0)
 cabdisk(1.59,1.32,.108,WHITE,(1.01*pi,1.74*pi),1.0)
 for aa in (.16,.50,.88,2.16):
  wl([nose(aa,1.53),nose(aa,.81)],.65)
 if rev>=2:
  # Longest lower wheel arc crosses the rail-top tangent; the rail is blocked by the iron tyre.
  yw=.75;xw=u+.15
  wl([(xw,yw-.67,0),(xw,yw+.70,0)],2.35)
  rim=[(xw,yw+.317*cos(a),.318+.318*sin(a)) for a in lin(0,2*pi,70)]
  wp(rim,BLACK);wl([(xw,yw+.317*cos(a),.318+.318*sin(a)) for a in lin(.91*pi,1.96*pi,35)],2.05)
  wl([(xw,yw+.236*cos(a),.318+.236*sin(a)) for a in lin(1.15*pi,1.78*pi,22)],1.35)
 # roof crest, trolley pole and roof retainers
 for z,offset,w in [(2.85,.0,2.1),(2.96,.025,1.7),(3.06,.12,.8)]:
  if rev>=2 and z==3.06:continue
  wl([(u+offset,8.9,z),(u+offset,front,z)]+[nose(a,z) for a in lin(0,2.85,45)],w)
 wl([(1.6,2,3.05),(1.6,2.2,3.16),(1.58,6.5,4.90)],1.75)
 if detail:
  wl([(1.62,2.22,3.18),(1.62,3.39,3.71)],2.5)
  # lamp shell, two dark screen panes, bonded ribs, toe plate and cowcatcher
 if detail:car_detail(g,P,nose,rng)
 g.end()
 if rev:
  # Sparse smoke/dust strokes indicate emission without bleaching the field between source and receiver.
  fac=frame[2];origin=(frame[0]+fac*56,frame[1]-fac*98)
  for k in range(35):
   t=rng.uniform(.022,.94);pos=lerp(origin,P(nose(.20,.76)),t)
   px,py=pos[0],pos[1]+rng.uniform(-11,14)*t
   if k%4:g.line([(px,py),(px+1.8+t*3,py+t*.3)],.65)
 if rev>=2:
  ox,oy,ss=frame;g.poly([(ox+ss*5,oy-ss*177),(ox+ss*26,oy-ss*177),(ox+ss*24,oy-ss*163),(ox+ss*9,oy-ss*162)],BLACK)
 inspector(g,frame,detail)
 return g,{'figureHeightPercent':round((frame[2]*190)/562.5*100,2),'lampToApronPixels':round(norm(sub(P(lamp),P(nose(.64,.66)))),1),'terminalPrintScreen':list(map(lambda q:round(q,1),P((.81,.12,0))))}
def raster(svg,png,width):
 subprocess.run(['node',str(HERE/'export.cjs'),str(svg),str(png),str(width)],check=True)
 im=Image.open(png).convert('L').point(lambda k:255 if k>=128 else 0,mode='1');im.save(png)
if __name__=='__main__':
 g,_=render(config['camera'],True,3);svg=Path('drawing.svg');svg.write_text(g.svg());raster(svg,sys.argv[1] if len(sys.argv)>1 else 'output.png',2560)
