"""Original native vector construction for Public Consultation."""
from math import cos, sin, radians, hypot, pi, sqrt
import json,sys,random
from pathlib import Path
W,H=1000,562.5
INK='#302a30'; IVORY='#fff2ce'; GOLD='#d6a34c'; TIMBER='#874637'; COAT='#34474b'
CAMS={'A':(29,13,65,492,417),'B':(17,15,71,499,426),'C':(39,20,66,479,415),'D':(11,9,69,491,433),'E':(24,24,66,493,420),'F':(34,7,68,484,434)}
def pnt(p):return ' '.join(f'{n:.2f}' for n in p)
def coords(points):return ' '.join(','.join(f'{v:.2f}' for v in q) for q in points)
class Canvas:
 def __init__(self):
  self.lst=[];self.defs=[]
 def raw(self,s):self.lst.append(s)
 def put(self,tag,**k):
  self.raw('<'+tag+' '+' '.join(f'{a.replace("_","-")}="{b}"' for a,b in k.items() if b is not None)+'/>')
 def path(self,s,c='none',edge=INK,w=2,**kw):self.put('path',d=s,fill=c,stroke=edge,stroke_width=w,**kw)
 def poly(self,ps,c,edge=INK,w=2,**kw):self.put('polygon',points=coords(ps),fill=c,stroke=edge,stroke_width=w,**kw)
 def line(self,ps,c=INK,w=2,**kw):self.put('polyline',points=coords(ps),fill='none',stroke=c,stroke_width=w,**kw)
 def el(self,x,y,rx,ry,c,edge='none',w=1,**kw):self.put('ellipse',cx=x,cy=y,rx=rx,ry=ry,fill=c,stroke=edge,stroke_width=w,**kw)
 def group(self,**kw):self.raw('<g '+' '.join(f'{a}="{b}"' for a,b in kw.items())+'>')
 def end(self):self.raw('</g>')
 def clip(self,key,points):
  self.defs.append(f'<clipPath id="{key}"><polygon points="{coords(points)}"/></clipPath>');self.raw(f'<g clip-path="url(#{key})">')
 def svg(self):return f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 {W} {H}" stroke-linecap="round" stroke-linejoin="round"><title>Public Consultation</title><defs>'+''.join(self.defs)+'</defs>'+''.join(self.lst)+'</svg>'
class Space:
 def __init__(self,cam):
  a,e,self.s,self.cx,self.cy=cam;self.a=radians(a);self.e=radians(e)
 def __call__(self,x,y,z):
  return self.cx+self.s*(x*cos(self.a)+z*sin(self.a)),self.cy+self.s*(x*sin(self.a)*sin(self.e)-y*cos(self.e)-z*cos(self.a)*sin(self.e))
 def vec(self,x,y,z):
  a,b=self(x,y,z);return (a-self.cx,b-self.cy)
 def at(self,ps):return [self(*q) for q in ps]
def plane(c,P,ps,col,edge=INK,w=2):c.poly(P.at(ps),col,edge,w)
def rect(c,P,x0,x1,ya,yb,z,col,edge=INK,w=2):
 plane(c,P,[(x0,ya,z),(x1,ya,z),(x1,yb,z),(x0,yb,z)],col,edge,w)
def cuboid(c,P,x0,x1,y0,y1,z0,z1,front,side,top,edge=INK,w=2):
 rect(c,P,x0,x1,y0,y1,z0,front,edge,w)
 plane(c,P,[(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],side,edge,w)
 plane(c,P,[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],top,edge,w)
def local(c,x,y,s=1,angle=0,mirror=1):c.group(transform=f'translate({x:.3f} {y:.3f}) rotate({angle}) scale({s*mirror:.5f} {s:.5f})')
def paper(c,x,y,w=38,angle=0,body=IVORY,detail=True):
 local(c,x,y,w/42,angle)
 c.path('M-21 -12.5 L20.4 -12 Q21 -12 21 -10 L20.6 12.1 -21 12.5 Z',body,INK,1.5)
 c.path('M-20 -11.1 L-1 .3 Q1 1.9 3 .4 L20 -10.6','none','#766747',1.4)
 if detail:
  c.el(.7,1.1,1.95,1.75,'#aa5548','#754739',.55)
  c.path('M.1 .5 q.8 -.7 1.2 0','none','#e5a17a',.57)
 if detail:c.path('M-19 10.4 L-7 1.8 M19 10 L8 2.6','none','#b09c70',.75)
 c.end()
def lightshadow(c,P,rectps,level,opacity=.14,clip=None):
 # Direction toward a left-front high source; intersect the cast ray with the receiver.
 pts=[(x+(y-level)*.60,level,z+(y-level)*.40) for x,y,z in rectps]
 if clip is not None:c.clip('lit-tabletop',P.at(clip))
 c.poly(P.at(pts),'#3b3539','none',0,opacity=opacity)
 if clip is not None:c.end()
class Raised:
 def __init__(self,space,scale=1,offset=0):
  self.space=space;self.scale=scale;self.offset=offset;self.s=space.s;self.e=space.e;self.a=space.a
 def __call__(self,x,y,z):return self.space(x,y*self.scale+self.offset,z)
 def at(self,points):return [self(*q) for q in points]
def treatment(c):
 c.defs.extend([
  '<linearGradient id="brass" x1="0" y1="0" x2="1" y2=".16" gradientUnits="objectBoundingBox"><stop stop-color="#ac7039"/><stop offset=".13" stop-color="#e9b762"/><stop offset=".28" stop-color="#f8d68d"/><stop offset=".52" stop-color="#d5a552"/><stop offset=".68" stop-color="#e7bd6e"/><stop offset="1" stop-color="#bb8640"/></linearGradient>',
  '<linearGradient id="glass" x2=".87" y2="1"><stop stop-color="#e0e7cf"/><stop offset=".44" stop-color="#bad5c7"/><stop offset="1" stop-color="#a6c3b6"/></linearGradient>',
  '<linearGradient id="panel" x1="0" y1="0" x2=".17" y2="1"><stop stop-color="#9e5540"/><stop offset=".52" stop-color="#8c493d"/><stop offset="1" stop-color="#723c33"/></linearGradient>',
  '<linearGradient id="velvet" x1="0" x2="1" y2=".7"><stop stop-color="#536759"/><stop offset=".5" stop-color="#798476"/><stop offset="1" stop-color="#46594e"/></linearGradient>'
 ])
def screenprint(c,seed):
 rng=random.Random(seed)
 for k,col in enumerate(['#563e35','#fff2d4']):
  lines=[]
  for i in range(11500):
   x=rng.random()*1000;y=rng.random()*563;l=rng.uniform(.15,.95)
   lines.append(f'M{x:.1f},{y:.1f}l{l:.1f},-.13')
  c.path(''.join(lines),'none',col,.40,opacity=.079 if k else .061)
def architecture(c,P,formal,alternate=False):
 c.group(id='chamber')
 c.put('rect',width=1000,height=562.5,fill=('#d5d5ba' if formal else '#e7ddc3'))
 # Wall panels, pale plaster over tinted dado; kept quiet around the drop.
 z=7.5 if alternate else 4.2
 rect(c,P,-20,20,0,1.68,z,'#a1aba0','none',0)
 if formal:
  for xx in range(-15,16,2):
   rect(c,P,xx+.15,xx+1.85,2.14,6.9,z,'#d9d7bd','#b4b69e',1)
   rect(c,P,xx+.22,xx+1.78,2.22,6.82,z,'#e1dfc4','#eef0d2',1.4)
   rect(c,P,xx+.12,xx+1.88,.1,1.46,z,'#a8b0a2','#828e86',1.2)
 for y,w,col in [(1.55,3,'#859087'),(1.63,6,'#c4c4ad'),(1.72,2,'#788880'),(1.77,2.3,'#f6e9ce')]:
  c.line(P.at([(-20,y,z),(20,y,z)]),col,w)
 if alternate:
  # Recessed wall bay framing the principal seat; far wall clears the chamber floor and envelope.
  for xx in [-7.6,-3.2,-.3,3.2]:
   rect(c,P,xx,xx+.13,1.82,9,z,'#d6cfb8','none',0)
  # Move the rail away from the entire flight, including the letter at the first exterior seam.
  rect(c,P,-20,20,0,1.79,z,'#c4c8ac' if formal else '#e1d7bd','none',0)
  c.line(P.at([(-20,.30,z),(20,.30,z)]),'#d0c4ab',2)
 if formal and alternate:
  # Carved shallow civic seal in a single panel. Both relief edges follow the rear wall plane.
  ex,ey=P(2.02,4.64,z)
  local(c,ex,ey,.86,5)
  for dx,dy,r,col in [(0,1,43,'#aeb49d'),(-1,-1,41,'#efecd0'),(0,0,38,'#c8cbb1')]:
   c.el(dx,dy,r*.94,r,col,'none')
  c.path('M-14 7 L-14 -11 Q0 -10 9 -16 Q14 -11 23 -11 L21 6 Q19 16 5 22 Q-10 18 -14 7Z','#ced0b5','#a7ae97',1.7)
  c.path('M4 -9 l2.3 6.7 7 .2 -5.6 4.4 1.7 7 -5.4 -4.1 -6.4 3.7 2.1 -6.8 -5.4 -4.9 7 .5Z','#edebce','none')
  for mirror in [-1,1]:
   local(c,1,1,1,0,mirror)
   c.path('M-1 26 Q-28 19 -30 -7','none','#a8b098',1.6)
   for i in range(6):
    t=i/5;xx=-6-23*t;yy=22-27*t*t
    local(c,xx,yy,.8,-15+t*35)
    c.path('M0 0 Q-10 1 -12 -5 Q-4 -5 0 0Z','#adb59c','none')
    c.path('M-1 0 Q-3 -6 0 -10 Q4 -4 -1 0Z','#e6e7c8','none')
    c.end()
   c.end()
  c.end()
 plane(c,P,[(-30,0,-25),(30,0,-25),(30,0,z),(-30,0,z)],'#cfbba0','#a2937d',1)
 if formal:
  for depth in [-8,-4,-1,2]:
   c.line(P.at([(-22,0,depth),(22,0,depth)]),'#b6a58e',1.4)
  for xx in range(-16,18,3):
   c.line(P.at([(xx,0,-11),(xx,0,z)]),'#baa992',1.1)
 c.end()
def bust(c,x,y,s,formal,tilt=-5,mirror=1,smile=1):
 local(c,x,y,s,tilt,mirror)
 # The high-backed, buttoned chamber chair frames the raised head.
 c.path('M-92 128 L-92 -49 Q-90 -83 -53 -86 Q-37 -90 -22 -101 Q-12 -113 1 -110 Q17 -107 28 -96 Q44 -86 66 -85 Q85 -82 86 -57 L86 119Z','#774739',INK,3.4)
 c.path('M-82 116 L-81 -48 Q-77 -73 -52 -75 Q-31 -79 -15 -91 Q-3 -102 8 -95 Q33 -75 56 -75 Q75 -74 75 -50 L75 113Z','url(#velvet)' if formal else '#647670','#c99c58',3)
 if formal:
  for ax,ay in [(-66,-47),(-69,-9),(-65,30),(60,-48),(61,-8)]:
   c.path(f'M{ax-6} {ay-5} l6 5 5 -4 m-5 4 4 5','none','#53655f',1.15)
   c.el(ax,ay,1.5,1.5,'#d2ae70')
 if formal:
  # The leather rises between recessed brass nailheads. The hand-cut crest repeats the smile's arc.
  c.path('M-83 -50 Q-81 -72 -56 -76 Q-31 -79 -16 -93 Q-5 -103 5 -98 Q21 -91 34 -84','none','#edc17a',1.1)
  for xx,yy in [(-77,-58),(-67,-68),(-53,-74),(-38,-79),(-23,-86),(28,-84),(46,-77),(62,-70),(70,-57),(-78,-28),(-78,0),(-78,28),(71,-29),(71,0),(71,28)]:
   c.el(xx,yy,1.55,1.55,'#665641')
   c.el(xx-.35,yy-.55,.76,.76,'#e0bc77')
  for t in range(7):
   c.path(f'M{-83+t*3} {-61-t*1.6} q3 -5 9 -7','none','#483e33',.65)
 # Shoulder girdle and jacket flow from the neck behind the desk top.
 c.path('M-109 142 Q-113 94 -93 76 Q-81 67 -51 59 Q-39 55 -30 44 L18 43 Q31 51 42 60 Q75 66 88 88 Q98 106 106 142 Z',COAT,INK,3.2)
 c.path('M-50 62 Q-40 57 -31 48 L24 48 Q32 59 42 63 L17 125 -7 132 Z','#f8e6bd',INK,2.5)
 c.path('M-18 68 L9 64 18 72 4 82 -1 122 -15 125 -19 112 -7 83 Z','#9e4142',INK,1.7)
 c.path('M-45 59 L-63 67 -70 83 -53 85 -62 93 Q-42 116 -8 140 L-44 69 Z','#4e6260',INK,2)
 c.path('M39 61 L57 70 62 83 46 87 54 94 Q40 114 14 132 L36 74Z','#526663',INK,2)
 if formal:
  c.path('M-33 49 Q-28 39 10 42 Q9 50 22 53 L10 66 Q-4 72 -16 65Z','#c27f61',INK,1.75)
  c.path('M-38 54 L-22 61 -8 68 -19 77 -36 67Z','#fff2cc',INK,1.65)
  c.path('M18 53 L33 59 24 73 7 66Z','#ead7af',INK,1.6)
  c.path('M-70 74 Q-81 79 -89 89 Q-80 85 -75 86 Q-85 96 -89 111 L-104 127 Q-104 93 -91 80Z','#253b40','none')
  for i in range(7):
   c.path(f'M{-64+i*2} {87+i*1.8} l9 8','none','#2f4445',.9)
 # Single visible ear on the near side plane, its root between the brow and nose.
 c.group(transform='translate(0 -10)')
 c.path('M-37 -8 Q-50 -21 -58 -14 Q-68 -9 -63 7 Q-60 20 -49 23 Q-38 25 -34 16 Z','#e3a277',INK,2.9)
 c.path('M-56 -7 Q-47 -14 -42 -1 Q-54 -5 -53 5 Q-52 10 -47 11','none','#965c49',2)
 c.end()
 # A broad forehead narrows at the temples; buoyant cheek and smile swell outward.
 c.path('M-46 -30 Q-47 -51 -31 -65 Q-16 -78 11 -76 Q30 -75 42 -62 Q54 -50 50 -31 Q48 -23 53 -14 Q57 -9 62 -1 Q70 7 59 13 L54 16 Q59 25 54 35 Q46 51 29 58 Q10 68 -13 61 Q-31 56 -40 43 Q-46 33 -43 21 Q-39 9 -44 -3Z','#f0b587',INK,3.2)
 c.path('M-42 18 Q-32 35 -20 39 Q-2 62 24 56 Q7 65 -13 59 Q-34 55 -40 43 Q-46 33 -42 18Z','#d78c69','none',0)
 if formal:
  # Temple, cheek and lower jaw are broad skin planes, and each receives its own line rhythm.
  c.path('M-43 -26 Q-39 -37 -28 -40 Q-35 -22 -29 -13 Q-37 -5 -34 3 Q-41 6 -43 -3Z','#dd9f77','none')
  c.path('M32 -57 Q45 -56 47 -45 Q46 -37 43 -32 Q49 -32 51 -25 Q43 -27 39 -25 Q44 -40 32 -57Z','#e3a37c','none')
  c.path('M-34 1 Q-31 -10 -16 -9 Q-9 -8 -6 -1 Q-18 1 -23 8 Q-29 7 -34 9Z','#e89d7b','none')
  c.path('M38 -4 Q49 -13 56 -4 L61 4 Q57 10 49 10 Q54 1 38 -4Z','#e89e79','none')
  c.path('M-27 41 Q-15 51 7 52 Q23 51 35 45 Q28 57 10 59 Q-11 62 -27 48Z','#efad80','none')
  c.path('M-15 -53 Q-4 -65 12 -65 Q25 -65 33 -60 Q15 -65 2 -58Z','#f7c997','none')
 # Swept silver hair makes one recognisable silhouette in profile.
 c.path('M-47 1 Q-57 -8 -54 -23 Q-68 -29 -72 -43 Q-61 -40 -55 -43 Q-71 -52 -70 -65 Q-55 -56 -47 -61 Q-54 -68 -47 -78 Q-28 -69 -15 -80 Q-2 -91 20 -84 Q31 -89 45 -81 Q55 -75 54 -69 Q66 -66 62 -58 Q57 -49 43 -48 Q28 -47 13 -54 Q-5 -57 -16 -47 Q-20 -35 -31 -30 L-35 -13 Q-36 -6 -44 4Z','#e9e1c7',INK,3.2)
 for dd in ['M-60 -55 Q-42 -42 -22 -58 Q-7 -72 10 -68','M-44 -67 Q-30 -59 -15 -71 Q3 -83 22 -76','M-48 -35 Q-36 -31 -22 -44','M18 -70 Q36 -61 49 -66']:
  c.path(dd,'none','#777b70',1.4 if formal else 1.1)
 if formal:
  c.path('M-64 -60 Q-49 -48 -36 -56 Q-41 -49 -48 -48 Q-56 -49 -64 -56Z','#a5a99b','none')
  c.path('M-53 -39 Q-43 -35 -29 -43 Q-36 -33 -40 -23 L-43 -12 -49 -22Z','#b2b3a4','none')
  c.path('M0 -73 Q18 -84 33 -77 Q40 -76 46 -76 Q37 -71 25 -74 Q11 -78 0 -73Z','#fff4d6','none')
  for dd in ['M-59 -58 Q-44 -47 -29 -59','M-51 -49 Q-41 -47 -31 -53','M-43 -29 Q-40 -34 -36 -36','M8 -76 Q22 -80 34 -76','M26 -56 Q41 -51 52 -57','M-12 -62 Q-3 -71 9 -72']:
   c.path(dd,'none','#858c7e',.86)
  # Ear cavity lies in front of the side hair at brow-to-nose height, behind the cheek contour.
  c.path('M-53 -15 Q-62 -18 -60 -8 Q-58 1 -51 5 Q-54 0 -51 -3 Q-47 -4 -47 -7 Q-50 -12 -54 -9','none','#955c4b',1.65)
  c.path('M-59 -11 Q-60 -17 -54 -18','none','#f7c496',1.0)
 # Lifted brows and upside-down crescent eyes sell the welcome.
 c.path('M-29 -25 Q-20 -40 -6 -35 Q0 -33 -1 -30 Q-1 -27 -10 -29 Q-19 -29 -29 -24Z','#4b4541',INK,1)
 c.path('M23 -32 Q34 -41 43 -34 L45 -28 Q33 -32 23 -27Z','#4b4541',INK,1)
 c.path('M-22 -12 Q-14 -22 -3 -14 M23 -16 Q31 -23 39 -17','none',INK,3)
 c.path('M10 -24 Q16 -24 19 -13 L23 -4 Q30 -2 31 3 Q29 9 17 9 Q12 8 9 6','none',INK,2.7)
 c.path('M-34 1 Q-29 -7 -17 -6 M40 -5 Q48 -6 53 1','none','#b46d52',2)
 if formal:
  c.path('M-30 -23 Q-24 -29 -18 -30','none','#3e3b39',1)
  c.path('M-21 -11 Q-14 -18 -5 -13','none','#fbce99',1)
  c.path('M23 -15 Q31 -22 38 -16','none','#ffce9d',1)
  c.path('M13 -23 Q18 -19 19 -10 L25 -.2 Q31 1 30 4 Q26 7 17 6 Q23 5 22 2 Q17 1 16 -4Z','#d78f6d','none')
  c.path('M-36 -3 Q-30 -10 -23 -10 M48 -7 q5 -1 8 3','none','#b16c54',1.25)
  for k in range(5):
   c.path(f'M{-31+k*2} {2-k*.65} q.6 -1.6 2 -2.3','none','#be7c60',.7)
 c.group(transform=f"translate(8 0) scale({smile} 1) translate(-8 0)")
 # The mouth stretches farther than either eyebrow; tooth-row stays one white crescent.
 c.path('M-35 9 Q-20 19 0 18 Q24 17 46 5 Q51 2 52 5 Q54 11 48 23 Q33 46 10 47 Q-17 48 -30 28 Q-36 19 -35 9Z','#633e39',INK,2.9)
 c.path('M-32 12 Q2 30 49 8 Q44 21 36 26 Q12 33 -6 30 Q-23 28 -32 12Z','#fff7db',INK,1.5)
 c.path('M-13 37 Q5 36 11 41 Q16 34 30 33 Q17 46 5 45 Q-4 45 -13 37Z','#c77468','none',0)
 c.path('M-31 8 Q-36 5 -39 10 M47 5 Q52 0 55 4 M-18 46 Q-4 56 12 54','none','#9e5e47',1.65)
 c.end()
 if formal:
  for dd in ['M-23 -47 Q-16 -53 -6 -53','M6 -44 Q20 -46 28 -43','M-27 -8 Q-20 -12 -13 -9','M31 -11 Q36 -14 42 -11','M-31 28 Q-26 35 -23 36','M-27 30 l5 5','M-6 57 Q4 60 12 58','M42 27 l-3 4','M-83 84 Q-93 102 -92 115','M-47 102 l18 20','M68 88 q7 10 10 22']:
   c.path(dd,'none','#826c59' if '8' not in dd[:4] else '#52635e',1.15)
  for xp in [-12,-1,12,24,34]:
   c.path(f'M{xp} {round(21-.002*(xp-4)**2)} q1.3 3 1.6 4','none','#b9a78a',.75)
  c.path('M-34 16 Q-27 33 -14 39 M34 30 Q45 23 48 17','none','#824a40',.9)
  c.path('M-13 52 Q7 59 24 53','none','#f6c18e',1.5)
  # A ceremonial collar of linked gilt discs sags under gravity across the lapels.
  c.path('M-72 70 Q-38 121 8 126 Q42 124 59 82','none','#d0a55c',4)
  for t in [0,.10,.20,.30,.40,.50,.60,.70,.80,.90,1.]:
   px=(1-t)**2*-71+2*(1-t)*t*7+t*t*59;py=(1-t)**2*71+2*(1-t)*t*165+t*t*82
   c.el(px,py,3.4,2.65,'#e2ba70',INK,.7)
 c.end()
def gavel(c,P,detail):
 # The head and handle lie on the upper surface. Bands wrap the turned striking faces.
 c.group(id="presiding-gavel")
 x,y=P(-6.12,2.145,-.34)
 shadow=[(-6.48,2.29,-.55),(-6.23,2.28,-.54),(-5.94,2.20,-.19),(-4.88,2.10,-.15),(-4.85,2.05,-.04),(-5.99,2.16,-.08),(-6.03,2.27,.10),(-6.29,2.26,.12)]
 lightshadow(c,P,shadow,1.99,.25)
 local(c,x,y,P.s*.015,7)
 c.path('M0 -3 Q15 -5 28 -4 L69 -6 Q76 -6 76 -2 Q75 2 68 2 L28 0 Q18 1 9 2 L1 3Z','#9f6745',INK,1.8)
 # Turned walnut head. The collars are wider than the neck, and the striking face has end grain.
 local(c,1,0,1,-26)
 c.path('M-10 -16 Q-10 -18 -7 -18 L7 -18 Q10 -18 10 -16 L10 -13 Q10 -11 7 -11 L5.7 -8 Q8 -4 8 0 Q8 4 5.7 8 L7.2 11 Q10 11 10 13 L10 16 Q10 18 7 18 L-7 18 Q-10 18 -10 16 L-10 13 Q-10 11 -7 11 L-5.7 8 Q-8 4 -8 0 Q-8 -4 -5.7 -8 L-7 -11 Q-10 -11 -10 -13Z','#87533b',INK,2)
 c.path('M-6.3 -8 Q0 -6.6 6.3 -8 L6 -5 Q0 -3.9 -6 -5Z M-6.2 5 Q0 6.8 6.2 5 L6.3 8 Q0 9.8 -6.3 8Z','#dca957','#795739',.78)
 c.path('M-8 -14 Q0 -12.2 8 -14 M-8 13 Q0 14.6 8 13','none','#d1a06b',.9)
 c.el(0,-16.4,8.3,1.65,'#b07b4e','#6a4b36',.65)
 c.path('M-3 -3 Q-4 0 -3 3','none','#bc8655',1.1)
 c.end()
 if detail:c.path('M24 -2 Q43 -3 65 -4','none','#dec196',1)
 c.end();c.end()
def endlip(c,P,out):
 # Actual sleeve aperture drawn from outer and inner rim in the same terminal plane.
 pm=lambda u,v,y:P(out+.47*u-.883*v,y,4.68+.883*u+.47*v)
 lips=[pm(-.23,-.42,1.94),pm(.23,-.42,1.94),pm(.23,.42,1.94),pm(-.23,.42,1.94)]
 c.poly(lips,'#93ada0','#314b49',1.55)
 inside=[pm(-.16,-.32,1.94),pm(.16,-.32,1.94),pm(.16,.32,1.94),pm(-.16,.32,1.94)]
 c.poly(inside,'#2d4544','#526960',.85)
 c.line([inside[2],inside[3],inside[0]],'#d6d9b8',.8)
def desk(c,P,formal,xend=1.37):
 c.group(id='mahogany-dais')
 xl=-7.85;zt=-1.13;zb=1.30
 lightshadow(c,P,[(xl,1.97,zt),(xend,1.97,zt),(xend,1.97,zb),(xl,1.97,zb)],0,.19)
 cuboid(c,P,xl+.03,xend-.025,.06,.17,zt+.035,zb-.035,'#593c34','#493732','#ae7658')
 cuboid(c,P,xl+.14,xend-.13,.12,1.90,zt+.13,zb-.13,TIMBER,'#603f36','#9e6250')
 if formal:
  widths=[xl+.31,-5.25,-2.29,xend-.30]
  for a,b in zip(widths[:-1],widths[1:]):
   z=zt+.11
   rect(c,P,a+.09,b-.09,.29,1.59,z,'#af6950','#513e37',2.8)
   rect(c,P,a+.16,b-.16,.37,1.51,z,'#643e36','#d29164',1.2)
   rect(c,P,a+.24,b-.24,.43,1.45,z,'url(#panel)','#493a35',1.2)
   ps=P.at([(a+.24,.43,z),(b-.24,.43,z),(b-.24,1.45,z),(a+.24,1.45,z)])
   c.clip('mahogany-grain-'+str(widths.index(a)),ps)
   rng=random.Random(159+widths.index(a))
   for j in range(28):
    base=rng.uniform(.40,1.54);start=rng.uniform(a-.20,b-.15);endx=start+rng.uniform(.23,2.4)
    seg=[]
    for t in range(11):
     xx=start+(endx-start)*t/10
     vv=base+.017*sin(4.6*xx+j*.3)+.013*sin(8.4*xx+j*.7)
     seg.append(P(xx,vv,z))
    c.line(seg,'#c88862' if j%3==0 else '#653d33',rng.uniform(.4,1.0),opacity=.42)
   c.end()
   # A pair of toned grain strokes stays with its recessed field.
   for k in [0,1]:
    q=P.at([(a+.42,.69+k*.32,z),((a+b)/2,.72+k*.30,z),(b-.42,.70+k*.32,z)])
    c.line(q,'#a26349',.9)
  # The return panel has the same rails and stiles and ends at the rear corner.
  x=xend-.122
  for u,v,col in [(.23,1.68,'#a36247'),(.31,1.59,'#674237')]:
   plane(c,P,[(x,u,zt+.28),(x,u,zb-.32),(x,v,zb-.32),(x,v,zt+.28)],col,'#513a33',1.45)
 cuboid(c,P,xl,xend,1.72,1.83,zt+.025,zb-.025,'#d39b65','#936642','#d7ae79')
 cuboid(c,P,xl-.045,xend+.045,1.83,1.99,zt,zb,'#784c39','#624336','#c89368')
 c.line(P.at([(xl,1.945,zt),(xend,1.945,zt),(xend,1.945,zb)]),'#ecc797',1.75)
 c.end()
def laurel(c,x,y,sc=1):
 local(c,x,y,sc)
 for sg in [-1,1]:
  local(c,0,0,1,0,sg)
  c.path('M0 10 Q-13 9 -20 -7','none','#77532f',1.25)
  for xx,yy,ra in [(-4,9,-32),(-10,6,-15),(-15,1,1),(-18,-5,18)]:
   local(c,xx,yy,1,ra);c.path('M0 0 Q-8 0 -9 -5 Q-2 -5 0 0Z','#98723b','none',0);c.end()
  c.end()
 c.path('M0 -10 2.5 -3 10 -2 4 2 6 9 0 5 -6 9 -4 2 -10 -2 -2.5 -3Z','#ffe0a0','#886735',1.1)
 c.end()
def route(P,out=4.5):
 # Shared tangent offsets define a glass channel and the terminal vertical sleeve.
 return [(.03,3.42,0),(1.02,2.96,0),(out-.36,2.29,0),(out-.13,2.20,0),(out,2.09,0),(out,1.96,0)]
def channel(c,P,formal,out,reorg=False):
 ctr=route(P,out);a=.42;b=.23
 if reorg:
  # Longer assembly travels backwards across the chamber as well as right.
  ctr=[(.03,3.97,0),(1.075,3.51,0),(1.34,3.43,.23),(out-.30,2.30,4.29),(out-.08,2.19,4.56),(out,2.08,4.68),(out,1.94,4.68)]

 # Faces defined by offsets perpendicular to the local tangent, including the elbow.
 normals=[]
 for i,(x,y,z) in enumerate(ctr):
  j=max(0,i-1);k=min(len(ctr)-1,i+1);dx=ctr[k][0]-ctr[j][0];dy=ctr[k][1]-ctr[j][1];l=hypot(dx,dy);normals.append((-dy/l,dx/l))
 def rail(i,h,z):
  x,y,zc=ctr[i];nx,ny=normals[i]
  if reorg:
   j=max(0,i-1);k=min(len(ctr)-1,i+1)
   dx=ctr[k][0]-ctr[j][0];dy=ctr[k][1]-ctr[j][1];dz=ctr[k][2]-ctr[j][2]
   hlen=hypot(dx,dz);ll=hypot(hlen,dy)
   if i==1:dx,dy,dz=1,-.41,0;hlen=1;ll=hypot(1,dy)
   ux,uz=(dx/hlen,dz/hlen) if hlen>1e-6 else (.47,.883)
   return P(x-uz*z-ux*dy/ll*h,y+hlen/ll*h,zc+ux*z-uz*dy/ll*h)
  return P(x+nx*h,y+ny*h,zc+z)
 c.group(id='glass-conduit')
 for i in range(1,len(ctr)-1):
  for h1,h2,z1,z2,color in [(b,b,-a,a,'#d3e7d9'),(-b,-b,-a,a,'#80a7a2')]:
   c.poly([rail(i,h1,z1),rail(i+1,h1,z1),rail(i+1,h2,z2),rail(i,h2,z2)],color,'none',0,opacity=.66)
  c.poly([rail(i,b,-a),rail(i+1,b,-a),rail(i+1,-b,-a),rail(i,-b,-a)],'#b8d7c9','none',0,opacity=.44)
 # Papers behind the near face, with the length direction following the slope.
 x=2.42;y=2.96+((x-1.02)/(out-.36-1.02))*(2.29-2.96)
 if reorg:
  center=tuple(.48*u+.52*v for u,v in zip(ctr[2],ctr[3]))
  q=P(*center);nxt=P(*ctr[3])
 else:q=P(x,y,-.03);nxt=P(x+.55,y-.55*.67/(out-1.38),-.03)
 angle=__import__('math').degrees(__import__('math').atan2(nxt[1]-q[1],nxt[0]-q[0]))
 paper(c,*q,P.s*.51,angle,'#f7eccb',formal)
 if formal:
  k=P(*tuple(.16*u+.84*v for u,v in zip(ctr[2],ctr[3]))) if reorg else P(out-.6,2.33,-.01);paper(c,*k,P.s*.35,angle+6,'#f1d9ad')
 for h,z,col,width in [(b,a,'#506b67',1.4),(-b,a,'#78928a',1),(b,-a,'#345958',2.2),(-b,-a,'#315552',2.3)]:
  c.line([rail(i,h,z) for i in range(1,len(ctr))],col,width)
 if formal:
  for h,z in [(.15,-a),(-.16,-a)]:
   c.line([rail(i,h,z) for i in ([1,2,3,4] if reorg else [1,2,3])],'#f9f8dc',1.7,opacity=.85)
  # Small pairs of diagonal specular strokes on the face of the glass.
  for f in [.14,.80]:
   p1=rail(2 if reorg else 1,-b,-a);p2=rail(3 if reorg else 2,-b,-a)
   xx=p1[0]+(p2[0]-p1[0])*f;yy=p1[1]+(p2[1]-p1[1])*f
   c.line([(xx,yy-4),(xx+7,yy-15)],'#f8f6df',1.7);c.line([(xx+5,yy-3),(xx+9,yy-10)],'#f9f6df',1)
 if reorg:
  # Brass exit escutcheon fixed to the right pane, with its clear center open.
  for h1,h2 in [(b+.065,b-.012),(-b+.012,-b-.065)]:
   c.poly([rail(1,h1,-a-.08),rail(1,h1,a+.08),rail(1,h2,a+.08),rail(1,h2,-a-.08)],'#cd9c55','#685637',1.15)
  for z1,z2 in [(-a-.08,-a+.012),(a-.013,a+.08)]:
   c.poly([rail(1,b,z1),rail(1,-b,z1),rail(1,-b,z2),rail(1,b,z2)],'#d9b267','#685637',1.05)
 # Collar at actual terminal opening, leaving real gravity gap beneath.
 j=len(ctr)-1
 end=[rail(j,b,-a),rail(j,b,a),rail(j,-b,a),rail(j,-b,-a)]
 c.poly(end,'#55716a',INK,1.7)
 xx=sum(p[0] for p in end)/4; yy=sum(p[1] for p in end)/4
 c.poly([(xx+(u-xx)*.77,yy+(v-yy)*.70) for u,v in end],'#364c49','none',0)
 c.end()
def box(c,P,formal):
 c.group(id='ceremonial-suggestion-box')
 x0,x1=-1.13,1.08;z0,z1=-.62,.64;y0,yt=1.99,3.85
 lightshadow(c,P,[(x0,yt,z0),(x1,yt,z0),(x1,yt,z1),(x0,yt,z1)],y0,.19,[(-7.895,y0,-1.13),(1.415,y0,-1.13),(1.415,y0,1.3),(-7.895,y0,1.3)])
 cuboid(c,P,x0-.05,x1+.04,y0,y0+.10,z0-.04,z1+.04,'#96693b','#76563a','#efc97c')
 cuboid(c,P,x0,x1,y0+.10,yt-.08,z0,z1,'#e3b665','#b79458','#dcb975')
 # Large glass front; the chrome entry throat joins the interior inclined guide.
 rect(c,P,x0+.12,x1-.10,2.56,yt-.17,z0-.01,'#b3cfc0','#795f3c',2.25)
 rect(c,P,x0+.17,x1-.15,2.61,yt-.22,z0-.021,'url(#glass)' if formal else '#c9d8bd','#f5dfa4',1.5)
 plane(c,P,[(x1,2.53,z0+.11),(x1,2.53,z1-.1),(x1,yt-.18,z1-.1),(x1,yt-.18,z0+.11)],'#9eb4a5','#775e3e',1.5)
 def planar(points,color,edge=INK,w=1.4):plane(c,P,[(x,y,-.06) for x,y in points],color,edge,w)
 planar([(-.52,3.80),(-.52,3.52),(-.37,3.39),(1.08,2.66),(1.08,2.77),(-.26,3.45),(-.38,3.54),(-.38,3.80)],'#708e81','#53695d',1.1)
 planar([(.22,3.79),(.23,3.56),(1.08,3.22),(1.08,3.17),(.13,3.52),(.10,3.79)],'#c0dacc','#68796b',1.1)
 p=P(.30,3.32,-.08);paper(c,*p,P.s*.49,25,'#fff2cc',formal)
 # A low opaque band, cornice and two pillars define the display case.
 for x in [x0,x1-.095]:
  rect(c,P,x,x+.095,2.09,yt-.04,z0-.03,'#d6a455','#80623c',1.2)
  if formal:rect(c,P,x+.014,x+.035,2.11,yt-.06,z0-.038,'#ffe1a1','none',0)
 rect(c,P,x0+.1,x1-.09,2.14,2.57,z0-.035,'url(#brass)' if formal else '#dba64f','#ad7c3f',1.2)
 p=P(-.02,2.37,z0-.05);laurel(c,*p,P.s*.0095)
 cuboid(c,P,x0-.065,x1+.065,yt-.13,yt,z0-.07,z1+.07,'#b48443','#846539','#f2cd86')
 cuboid(c,P,x0-.025,x1+.025,yt,yt+.07,z0-.035,z1+.035,'#edc47b','#a98248','#f4d18d')
 # Slot oriented across the box width, paper vanishes exactly at its near rim.
 slz=-.10; sx=-.25
 plane(c,P,[(sx-.57,yt+.076,slz-.115),(sx+.57,yt+.076,slz-.115),(sx+.57,yt+.076,slz+.115),(sx-.57,yt+.076,slz+.115)],'#4c4538','#806139',2)
 def envpt(u,v):return P(sx+u-.18*v,yt+.077+v,slz)
 pts=list(map(lambda q:envpt(*q),[(-.41,.00),(.41,0),(.41,.47),(-.41,.47)]));c.poly(pts,IVORY,INK,1.9)
 c.line([envpt(-.40,.46),envpt(.01,.19),envpt(.4,.46)],'#867453',1.25)
 c.line([envpt(-.42,.005),envpt(.42,.005)],'#514936',2)
 if formal:
  for xx in [x0+.06,x1-.05]:
   for yy in [2.19,3.60]:
    u,v=P(xx,yy,z0-.065);c.el(u,v,1.7,1.6,'#634e33');c.el(u-.35,v-.45,.55,.55,'#fff1b9')
  for yy in [2.15,2.21,2.51,2.55]:
   c.line(P.at([(x0+.14,yy,z0-.04),(x1-.13,yy,z0-.04)]),'#f4d394' if yy in [2.15,2.51] else '#a27645',.95)
  for edge in [x0+.08,x1-.06]:
   for qx in [edge-.015,edge+.016]:
    c.line(P.at([(qx,2.23,z0-.048),(qx,3.55,z0-.048)]),'#fbe2a8',.9)
  for xx in [-.74,.62]:
   c.line(P.at([(xx,3.18,z0-.052),(xx+.19,3.44,z0-.052)]),'#f6edcb',2.3)
 c.end()
def basket(c,P,formal,out,full=1,z=0):
 c.group(id='wastebasket-and-dropped-correspondence')
 r=.86; h=.82
 xbot,ybot=P(out,0,z); x,y=P(out,h,z); w=P.s*r; dep=P.s*r*sin(P.e)*.89
 # Ground shadow shares scene light vector.
 c.el(xbot+17,ybot+2,w*.98,dep*.9,'#756c5b',opacity=.24)
 c.path(f'M{x-w} {y} Q{x-w*.93} {y+(ybot-y)*.52} {xbot-w*.71} {ybot} C{xbot-w*.50} {ybot+dep*.92} {xbot+w*.50} {ybot+dep*.92} {xbot+w*.71} {ybot} L{x+w} {y} Z','#95785c',INK,2.4)
 c.el(x,y,w,dep,'#4e5049',INK,2.2)
 # Two overlapping fans of old envelopes, sometimes folded or cocked on an edge.
 for i,(a,b,ww,ang) in enumerate([(-.61,-.11,.59,-24),(-.39,-.18,.59,17),(-.08,-.13,.67,-12),(.15,-.18,.55,31),(.49,-.14,.67,12),(.62,-.08,.47,-19),(.25,-.09,.50,-15),(-.30,-.05,.65,3)]):
  paper(c,x+w*a,y+P.s*b,P.s*ww,ang,['#d9c199','#efe0b4','#e6cda6','#f2dcab'][i%4],formal)
 if formal:
  # Two crumpled submissions break the clean envelope rhythm at the edges of the heap.
  for xx,yy,ss,rot in [(-.65,-.06,.49,9),(.54,-.05,.40,-10)]:
   local(c,x+w*xx,y+P.s*yy,P.s*.013*ss,rot)
   c.path('M-21 -4 L-15 -14 -5 -11 0 -17 10 -12 14 -4 21 0 15 8 3 10 -10 7 -16 10Z','#ddcba6',INK,1.7)
   c.path('M-14 -11 L-9 -4 -16 2 M-6 -10 l7 9 -3 8 M9 -10 L5 -4 14 3','none','#9b876c',1.33)
   c.end()
 # The forward section of the rim covers the bottoms of the letters.
 c.path(f'M{x-w} {y} C{x-w*.52} {y+dep*1.3} {x+w*.52} {y+dep*1.3} {x+w} {y} L{x+w-1} {y+4} C{x+w*.50} {y+dep*1.3+5} {x-w*.52} {y+dep*1.3+5} {x-w+1} {y+4}Z','#c59f72',INK,1.6)
 if formal:
  # Woven lattice belongs to the basket's tapered hull; front fibers swell around its volume.
  top=y+dep*.98+5;bt=ybot+dep*.5-2
  for side in [-1,1]:
   for n in range(-12,13):
    ax=n*w*.19; b=ax+side*w*.73
    xA,xB=x+ax,x+b
    # Clip linear fiber against moving tapered boundaries.
    valid=[i/70 for i in range(71) if abs((1-i/70)*ax+i/70*b)<w*(.96-.25*i/70)]
    if not valid:continue
    pts=[]
    for t in [valid[0],(valid[0]+valid[-1])/2,valid[-1]]:
     uu=(1-t)*ax+t*b;v=(1-t)*top+t*bt-dep*.66*(uu/w)**2
     pts.append((x+uu,v))
    c.line(pts,'#675d4e' if side==1 else '#c4a07a',1.6)
  c.path(f'M{xbot-w*.71} {ybot-2} Q{xbot} {ybot+dep*1.2} {xbot+w*.71} {ybot-2}','none','#d3af7d',2.4)
 # Falling envelope is on the gravitational vertical through the opening.
 f=P(out,1.51,z);paper(c,*f,P.s*.41,-16,'#fff3ce',formal)
 c.end()
def tableau(cam='B',formal=False,reorg=False,params=None):
 params=params or {}; P=Space(CAMS[cam]); P.cx+=15; c=Canvas()
 if formal:treatment(c)
 if reorg:
  P.cx+=2; P.cy+=25
 out=4.7 if not reorg else params.get("outletX",3.87)
 architecture(c,P,formal,reorg)
 chairX=-3.63 if not reorg else -4.0
 bx,by=P(chairX,3.51 if not reorg else 3.90,1.54)
 bust(c,bx,by,P.s*.0143 if not reorg else params.get('portraitScale',P.s*.0168),formal,-4 if not reorg else -7,smile=params.get('smileWidth',1))
 if reorg:
  # Floor inset ties the rear corner to the bay farther back; converging seams continue behind basket.
  for zz in [1.45,4.75]:
   c.line(P.at([(-14,.004,zz),(15,.004,zz)]),'#b59e84',1.2)
  for xx in [1.47,4.98]:
   c.line(P.at([(xx,.006,-8),(xx,.006,7.5)]),'#baa58d',1.1)
 dP=Raised(P,scale=2.54/1.99) if reorg else P
 bP=Raised(P,offset=.55) if reorg else P
 basket(c,P,formal,out,z=4.68 if reorg else 0)
 desk(c,dP,formal)
 if reorg:gavel(c,dP,formal)
 box(c,bP,formal)
 channel(c,P,formal,out,reorg)
 if reorg:endlip(c,P,out)
 if formal:screenprint(c,params.get("paperGrainSeed",3411))
 return c,P,out
if __name__=='__main__':
 cam=sys.argv[1] if len(sys.argv)>1 else 'B'
 cv,p,out=tableau(cam,'--formal' in sys.argv,'--revision' in sys.argv)
 Path(sys.argv[2]).write_text(cv.svg())
