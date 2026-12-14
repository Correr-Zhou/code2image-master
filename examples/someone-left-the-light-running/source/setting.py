"""Local drawing on the bay structure, glass, curved enamel, concrete and iron."""
from math import *
from ink import nib,sliver
def build_shed(g,P,rng):
 w='#fff';b='#000'
 def poly(points,c=w):g.poly([P(v) for v in points],c)
 def line(points,weight=1,c=w):g.line([P(v) for v in points],weight,c)
 def nib3(a,z,weight,c=w,sag=0):sliver(g,P(a),P(z),weight,c,sag)
 # Riveted shed stanchions. Let the near flange swallow parts of the glazing behind.
 for i,yy in enumerate([14,10,6,2,-2]):
  xx=-3.76
  quad=[(xx-.13,yy,0),(xx-.13,yy,3.70),(xx+.05,yy,3.70),(xx+.05,yy,0)]
  poly(quad,b);nib3((xx+.05,yy,.04),(xx+.05,yy,3.67),1.1+.58*i)
  poly([(xx,yy,3.57),(xx+.53,yy,3.87),(xx+.06,yy,3.19)],b)
  line([(xx+.1,yy,3.25),(xx+.45,yy,3.81)],.9)
  poly([(xx-.10,yy,3.66),(-1.94,yy,5.48),(-1.83,yy,5.40),(xx+.11,yy,3.54)],b)
  nib3((xx+.07,yy,3.6),(-1.89,yy,5.40),2.1)
  nib3((xx+.07,yy,3.63),(-1.94,yy,5.50),.7)
  for v in [.14,.22,1.11,1.24,3.31,3.43]:
   x,y=P((xx+.015,yy,v));g.ellipse(x,y,.65+i*.13,.64+i*.16)
  if i in (1,3,4):
   for j in range(18):
    z=rng.uniform(.35,3.33);nib3((xx-.05,yy,z),(xx+.02,yy,z+.04+rng.random()*.04),.63)
  # Cast floor plate visible at base on the shared plane.
  poly([(xx-.23,yy-.17,.02),(xx+.2,yy-.17,.02),(xx+.20,yy+.18,.02),(xx-.22,yy+.18,.02)],b)
  nib3((xx-.18,yy-.17,.03),(xx+.2,yy-.17,.03),1.25)
 # End wall includes a closed, double leaf carhouse door. Broken, narrow shoulder cuts keep it distant.
 yy=14.2
 for xx0,xx1 in [(-3.65,-1.74),(-1.68,.20)]:
  poly([(xx0,yy,0),(xx1,yy,0),(xx1,yy,3.45),(xx0,yy,3.45)],b)
  line([(xx0,yy,.13),(xx0,yy,3.47),(xx1,yy,3.47)],.85)
  for z in [.21,2.05,2.12,2.87]:
   nib3((xx0+.03,yy,z),(xx1-.04,yy,z),1.0)
  for q in range(5):
   xx=xx0+.09+q*.35
   line([(xx,yy,2.12),(xx,yy,2.78),(xx+.28,yy,2.78)],.68)
   if q in (0,1):poly([(xx+.03,yy,2.73),(xx+.26,yy,2.73),(xx+.12,yy,2.69),(xx+.03,yy,2.55)])
  nib3((xx0+.08,yy,.31),(xx1-.16,yy,1.96),1.3)
  for q in range(16):
   xx=rng.uniform(xx0+.1,xx1-.15);z=rng.uniform(.36,1.8)
   nib3((xx,yy,z),(xx+.01,yy,z+rng.uniform(.08,.55)),.64)
 # Empty maintenance bench and a loop of hose at the end wall.
 for xx in (-2.8,-1.65):
  nib3((xx,12.75,.04),(xx,12.75,.74),1)
 poly([(-2.94,12.66,.76),(-1.50,12.66,.76),(-1.49,12.98,.76),(-2.94,12.98,.76)],b)
 nib3((-2.93,12.66,.76),(-1.49,12.66,.76),1.6)
 for j in range(3):
  line([(-2.0+(.14+j*.027)*cos(t),13.98,1.38+(.22+j*.034)*sin(t)) for t in [pi+j*.15+i*.15 for i in range(25)]],.66)
 # Overhead trolley contact wire and its small porcelain isolators.
 for yy in (-.4,4.9,10.15):
  line([(-3.4,yy,4.50),(.1,yy,4.30),(1.57,yy,4.23),(5.6,yy,4.48)],.48)
  px,py=P((1.57,yy,4.24));sliver(g,(px-3,py-1),(px+3,py+1),1.3)
 nib3((1.57,-2.6,4.21),(1.57,13.7,4.21),.82)
 # Spare brick and conduit catches at the rear. Broad black intervals separate small groups.
 for row in range(6):
  z=3.58+row*.113
  for j in range(10):
   xx=-3.5+j*.4+(row%2)*.2
   if rng.random()<.33:nib3((xx,yy+4,z),(xx+.21+rng.random()*.16,yy+4,z),.7)
def car_detail(g,P,nose,rng):
 w='#fff';b='#000';u=.30
 def ink3(a,z,weight,c=w,sag=0):sliver(g,P(a),P(z),weight,c,sag)
 def line(points,weight,c=w):g.line([P(v) for v in points],weight,c)
 def poly(points,c=w):g.poly([P(v) for v in points],c)
 # Steel front apron carries the grazing return in narrow ribs and broken reflected grease.
 for j in range(100):
  a=rng.uniform(.14,2.75);z=rng.uniform(.72,.88);p=P(nose(a,z))
  if .4<a<1.25 or 2.32<a:
   q=P(nose(a+rng.uniform(.018,.15),z+rng.uniform(-.012,.002)))
   sliver(g,p,q,.7+rng.random()*.9,b)
 for a in (.12,.44,.83,1.10,2.28,2.70,2.96):
  for z in (.86,1.04,1.47):
   x,y=P(nose(a,z));g.ellipse(x,y,.67,.65)
 # Rolled bronze headlamp hood in the middle of the bow, unlit dark lens, surrounding socket screws.
 a0=1.59;z0=1.32
 for r,start,end,wd in [(.195,.72,1.57,3.8),(.191,1.64,1.93,1.4),(.17,.07,.83,1.4),(.135,1.12,1.74,1.3),(.11,1.45,1.82,.9)]:
  pts=[P(nose(a0+r/1.33*cos(t*pi),z0+r*sin(t*pi))) for t in [start+(end-start)*j/40 for j in range(41)]]
  nib(g,pts,wd)
 for i in range(7):
  a=a0-.061+i*.016;ink3(nose(a,1.267),nose(a+.024,1.297),.6)
 # Cab windshield: sparse reflections of shed panes, wipers and one mullion bracket. Nothing glows inside.
 for ca,cb in [(.12,.73),(.84,1.51),(1.66,2.26),(2.39,3.0)]:
  for j in range(10):
   a=ca+.036+j*(cb-ca)/11;z=2.425+rng.uniform(-.02,.05)
   q=[nose(a,z),nose(a+.02,z),nose(a+.106,2.55),nose(a+.093,2.55)]
   poly(q,b)
  if ca<1.7:
   poly([nose(ca+.055,2.51),nose(ca+.19,2.50),nose(ca+.10,2.26),nose(ca+.033,2.19)])
   for j in range(12):
    aa=ca+.025+j*.010
    ink3(nose(aa,2.20+j*.004),nose(aa+.10,2.42+j*.003),.63)
   line([nose(ca+.04,1.72),nose(cb-.03,1.72),nose(cb-.03,2.29)],.7)
 for j in range(2):
  a=.86+j*.83
  ink3(nose(a,1.80),nose(a+.33,2.11),1.35)
  ink3(nose(a+.27,2.03),nose(a+.39,2.20),2.25)
  px,py=P(nose(a,1.80));g.ellipse(px,py,1.25,1.02)
 for a in (0,.78,1.57,2.35):
  for z in (1.76,2.55):
   px,py=P(nose(a+.013,z));g.ellipse(px,py,1.22,1.0)
 # Isolated hatch runs turn around the rim. Their ends break instead of sheathing the whole roof in glitter.
 for j in range(86):
  a=rng.uniform(.06,2.91);z=rng.uniform(2.817,2.87)
  if .58<a<.95 or 1.48<a<2.22:continue
  ink3(nose(a,z),nose(a+.042+rng.random()*.02,z+.026),.64+rng.random()*.50)
 # Side glazing: compressed posts, sliding catches, two empty dark seats behind the near panes.
 for i in range(10):
  ya=.52+i*.773
  for dz in (1.70,2.57):ink3((u,ya,dz),(u,ya+.46,dz),1.05)
  for j in range(rng.randint(3,8)):
   y=ya+rng.uniform(.05,.37)
   ink3((u,y,2.39),(u,y+.09,2.56),.48)
  if i in (1,2,4):line([(u,ya+.06,1.84),(u,ya+.12,1.90),(u,ya+.35,1.90),(u,ya+.45,1.85)],.75)
 # Folding door glazed uppers, grab bars, folding tread and jamb. Low side panels are broad enamel.
 for y in [-.35,-.12,.11]:
  line([(u-.012,y,1.63),(u-.012,y,2.53),(u-.012,y+.15,2.53)],.8)
  ink3((u-.015,y,.87),(u-.015,y,1.43),1.15)
 for z in (.565,.603,.64):ink3((u-.088,-.44,z),(u-.088,.46,z),1.75)
 for z in (1.04,1.47):
  line([(u,-.4,z),(u-.05,-.4,z),(u-.05,-.4,z+.12)],1.25)
 for i in range(7):
  yy=.64+i*1.12
  line([(u,yy,1.47),(u,yy,.87),(u,yy+.89,.87)],.59)
  for q in range(2):
   px,py=P((u,yy+.08,1.45-q*.50));g.ellipse(px,py,.8,.68)
 for j in range(45):
  yy=rng.uniform(.52,4.86);z=rng.uniform(.68,.95)
  if yy<1.33 or yy>3.70:ink3((u,yy,z),(u,yy+.22,z+.016),.63)
 # Worn guard rods and one set of leaf springs behind the near wheel.
 for i in range(4):
  yy=.32+i*.035;zz=.44+i*.026
  line([(u-.015,yy,zz+.02),(u-.015,.74,zz-.023),(u-.015,1.22,zz+.04)],.72)
def floor_details(g,P,rng,lit,lamp,cam):
 from math import sin
 def mark(a,b,width,c='#fff'):sliver(g,P((a[0],a[1],.005)),P((b[0],b[1],.005)),width,c)
 # Slab joints and localized seams, reserved beside the footprints.
 for y,x0,x1 in [(-2.72,-4.0,-2.75),(-2.71,-1.75,-.30),(.63,-3.75,-2.1),(3.56,-3.7,.15),(6.30,-3.43,-.43)]:
  mark((x0,y),(x1,y+.013),.75)
 for y in [-3.33,-2.0,-.66,.72,2.11,3.51]:
  for x in (.43,2.70):
   if y<-.6:
    mark((x-.115,y),(x+.095,y+.007),1.2)
    mark((x-.105,y+.032),(x-.06,y+.055),.7)
 # Glint field from mirror-image lamp, irregularly broken by floor texture.
 z=-lamp[2];t=-cam.eye[2]/(z-cam.eye[2]);cx=cam.eye[0]+(lamp[0]-cam.eye[0])*t;cy=cam.eye[1]+(lamp[1]-cam.eye[1])*t
 for k in range(600):
  x=rng.gauss(cx+.35,.90);y=rng.gauss(cy+1.18,.99)
  px,py=P((x,y,0))
  if 15<px<980 and 320<py<558 and (sin(x*17+y*6)+sin(3*y+x*6)>.58):
   mark((x,y),(x+rng.uniform(.018,.14),y+rng.uniform(-.012,.004)),rng.uniform(.44,1.2),'#000' if lit((x,y,0)) else '#fff')
