"""Projected casting and wheel. All engraving is drawn in the bell's surface coordinates."""
from construction import *
from tower import timber,hardware
rr=random.Random(CFG['seed']+73)
axis=(sin(swing),-cos(swing),0)
ex=(cos(swing),sin(swing),0)
phi=math.atan2(c.n[2],dot(c.n,ex))
longitudinal=dot(c.n,axis)
front=sqrt(1-longitudinal**2)
# Monotone cubic interpolation rounds the waist and keeps the soundbow substantial.
def radius_at(h):
 for i in range(len(profile)-1):
  x,r=profile[i];y,s=profile[i+1]
  if h<=y+1e-7:
   prev=profile[max(0,i-1)];nex=profile[min(len(profile)-1,i+2)]
   k=(s-r)/(y-x);ka=(s-prev[1])/(y-prev[0]);kb=(nex[1]-r)/(nex[0]-x)
   a=0 if k*ka<=0 else math.copysign(min(abs(ka),abs(2*k)),k)
   b=0 if k*kb<=0 else math.copysign(min(abs(kb),abs(2*k)),k)
   t=max(0,min(1,(h-x)/(y-x)))
   return r+(s-r)*(3-2*t)*t*t+(y-x)*(a*t*(1-t)**2-b*t*t*(1-t))
 return profile[-1][1]
def aperture(h):
 slope=(radius_at(h+.001)-radius_at(h-.001))/.002
 return math.acos(max(-.999,min(.999,slope*longitudinal/front)))
def surface(h,t,dr=0):
 a=phi+t*aperture(h)
 return c(radial(h,radius_at(h)+dr,a))
def patch(g,h1,h2,left,right,col,n=80):
 hs=seq(h1,h2,n);left=left if callable(left) else lambda h,v=left:v;right=right if callable(right) else lambda h,v=right:v
 points=[surface(h1,t) for t in seq(left(h1),right(h1),36)]+[surface(h,right(h)) for h in hs]+[surface(h2,t) for t in seq(right(h2),left(h2),36)]+[surface(h,left(h)) for h in hs[::-1]]
 g.poly(points,col,col,.35)
def trace(g,h,a,b,color,w,dr=0):
 nib(g,[surface(h,t,dr) for t in seq(a,b,65)],w,color)
def spoke_point(t,r,z=wheelz):return (pivot[0]+r*cos(t),pivot[1]+r*sin(t),z)
def wheel(g):
 g.group('wheel-felloe-and-spokes')
 for i in range(8):
  a=swing+i*pi/4;timber(g,spoke_point(a,.06),spoke_point(a,R-.02),.115,410+i,P['slate'])
 for z,r,sw,co in [(wheelz-.085,R,.167,ink),(wheelz+.035,R,.15,ink),(wheelz+.05,R,.115,P['stone']),(wheelz+.055,R-.043,.025,P['deep']),(wheelz+.052,R+.045,.020,P['pale'])]:
  points=[c(spoke_point(t,r,z)) for t in seq(0,2*pi,220)];g.line(points,co,sw*c.scale)
 for i in range(18):
  a=i*pi/9+.08;g.line([c(spoke_point(a,R-.07)),c(spoke_point(a+.019,R+.065))],ink,1.6)
  if i%2==0:hardware(g,c(spoke_point(a+.06,R,wheelz+.05)),2.3)
 for color,r,z in [(ink,.31,wheelz),(P['slate'],.27,wheelz+.06),(ink,.16,wheelz+.075)]:
  g.poly([c(spoke_point(t,r,z)) for t in seq(0,2*pi,90)],color)
 # Short exposed shaft between wheel, bearing and the rotating headstock.
 timber(g,(pivot[0],pivot[1],-2.28),(pivot[0],pivot[1],-.12),.245,449,P['deep'])
 g.end()
def headstock(g):
 g.group('iron-strapped-headstock')
 def Q(x,y,z):return c(add(radial(-y,x,0),(0,0,z)))
 def face(h,co):g.poly([Q(*v) for v in h],co,ink,2.2)
 l,r,f,b=-.81,.81,.46,-.44;lo,hi=-.075,.20
 face([(l,hi,b),(r,hi,b),(r,hi,f),(l,hi,f)],P['stone'])
 face([(r,hi,b),(r,lo,b),(r,lo,f),(r,hi,f)],P['slate'])
 face([(l,lo,f),(r,lo,f),(r,hi,f),(l,hi,f)],P['deep'])
 for _ in range(35):
  x=rr.uniform(l,r);y=rr.uniform(lo,hi)
  nib(g,[Q(x,y,f),Q(min(r,x+.13),y+.01,f),Q(min(r,x+.31),y+.006,f)],.90,P['slate'])
 for x in [-.60,-.25,.31,.61]:
  face([(x,lo,f+.01),(x+.082,lo,f+.01),(x+.082,hi,f+.01),(x,hi,f+.01)],ink)
  face([(x,hi,f),(x+.082,hi,f),(x+.082,hi,b),(x,hi,b)],P['slate'])
  hardware(g,Q(x+.04,.09,f+.013),2.15)
 # Cast canons: the daylight holes split the heavy shoulders of the bails.
 for x in [-.44,-.06,.36]:
  pts=[Q(x-.11,-.32,.12),Q(x-.10,-.13,.12),Q(x-.05,-.068,.12),Q(x+.05,-.064,.12),Q(x+.11,-.17,.12),Q(x+.14,-.34,.12)]
  g.line(pts,ink,10);nib(g,pts[:-1],2.6,P['brass'])
 g.end()
def swing_marks(g):
 g.group('arcs-of-motion')
 # Arcs follow the rotation about the actual axle; the leftmost lip leaves the longest wake.
 for i,(h,a,r,st,en,w) in enumerate([(2.51,2.82,1.55,8,28,1.5),(2.55,2.81,1.59,18,33,2.5),(2.61,2.89,1.6,5,19,.8),(2.74,2.73,1.53,26,36,1.25),(2.20,2.84,1.34,13,30,.9)]):
  points=[]
  for t in seq(st,en,45):
   u=math.radians(t)+swing-math.radians(40);x=r*cos(a);y=-h
   points.append(c(add(pivot,(x*cos(u)-y*sin(u),x*sin(u)+y*cos(u),r*sin(a)))))
  nib(g,points,w,P['slate'])
 g.end()
def casting(g):
 g.group('swinging-bell')
 # The lathed shoulder, waist and flared lip have a common apparent contour.
 # Surfaces facing away from the opening are pooled into a broad near-black.
 hs=seq(.21,2.62,140)
 hull=[surface(.21,t) for t in seq(-1,1,70)]+[surface(h,1) for h in hs]+[surface(2.62,t) for t in seq(1,-1,70)]+[surface(h,-1) for h in hs[::-1]]
 g.poly(hull,ink,ink,4.1)
 def wave(h):return .032*sin(h*2.9)+.028*cos(h*4.8)
 def lightBand(h):
  # Distant daylight direction determines the azimuth of the principal bronze reflection.
  lightPhi=math.atan2(light[2],dot(light,ex));return (lightPhi-phi)/aperture(h)
 def strip(l,r,col):
  def T(v,h):return max(-1,min(1,v+wave(h)))
  patch(g,.21,2.62,lambda h:T(l,h),lambda h:T(r,h),col)
 strip(-.974,-.89,P['slate']);strip(-.89,-.685,P['deep']);strip(-.685,-.314,ink);strip(-.314,-.175,P['deep']);strip(-.175,.186,P['bronze']);strip(.186,.63,P['brass']);strip(.63,.89,P['bronze']);strip(.89,.985,P['slate'])
 # Reflected opening: a broken, bowed sweep, interrupted by old bronze.
 patch(g,.39,2.48,lambda h:min(.69,lightBand(h)-.23+.035*sin(h*7)),lambda h:min(.92,lightBand(h)+.046+.03*sin(h*6)),P['glint'])
 for t,a,b,w in [(-.82,.5,1.31,3.0),(-.76,1.72,2.37,1.9),(-.56,.87,1.51,2),(.88,.63,1.28,2),(.96,1.72,2.39,2.3),(-.04,.85,1.98,1.5)]:
  nib(g,[surface(h,t+wave(h)) for h in seq(a,b,65)],w,P['brass'] if t<-.5 else ink)
 # Limited cross-contour banks fan around the shadow, dying into the light.
 for lo,hi,band in [(.77,1.24,-.27),(1.21,1.92,-.22),(1.56,2.22,.84),(.80,1.11,.88),(2.05,2.35,-.29)]:
  n=int((hi-lo)*56*CFG['hatchDensity'])
  for i in range(n):
   h=lo+(hi-lo)*(i+rr.uniform(-.15,.15))/n;u=band+rr.uniform(-.025,.025);length=rr.uniform(.075,.24)*(1.25-.55*sin(pi*i/max(1,n)))
   nib(g,[surface(h+.038*sin(t*pi)+t*.01,u+t*length) for t in seq(0,1,13)],rr.uniform(.63,1.35),ink)
 # Scattered short runs of oxidation and abrasion. Their marks follow the local section.
 for i in range(79):
  h=rr.uniform(.44,2.45);t=rr.uniform(-.92,.92);color=P['glint'] if t<-.30 else P['deep']
  for _ in range(rr.randint(2,8)):
   hh=h+rr.uniform(-.032,.032);tt=t+rr.uniform(-.049,.049);hh2=hh+rr.uniform(.004,.036);dr=rr.uniform(-.015,.016)
   nib(g,[surface(hh,tt),surface((hh+hh2)/2,tt+dr*.8),surface(hh2,tt+dr)],rr.uniform(.55,1.55),color)
 # Crown and soundbow moldings, luminous upper rim and an undercut black edge.
 for h,dh in [(.348,.045),(.521,.021),(.642,.038),(.913,.014),(2.109,.016),(2.188,.032),(2.343,.018),(2.492,.059)]:
  patch(g,h,h+dh,-1,1,ink,8);trace(g,h+.002,-.96,.94,P['glint'],2.25,.004);trace(g,h+dh+.009,-.86,.68,P['brass'],1.65)
 # A cast foliate frieze between the two neck moldings. Draw individual palmettes on the surface.
 for i in range(30):
  a=2*pi*i/30;rel=(a-phi+pi)%(2*pi)-pi
  if abs(rel)>aperture(.79)-.11:continue
  def F(h,v):return c(radial(h,radius_at(h)+.004,a+v*.087))
  pts=[F(.715,0),F(.755,-.33),F(.817,-.16),F(.787,-.60),F(.775,-1),F(.825,-.84),F(.842,-.37),F(.869,0),F(.842,.37),F(.825,.84),F(.775,1),F(.787,.60),F(.817,.16),F(.755,.33)]
  g.poly(pts,P['deep'] if rel>-.4 else P['bronze']);g.line([F(.743,0),F(.782,0),F(.849,0)],P['brass'],.9)
 # Reassert pressure on the silhouette, losing the outline where the sun catches it.
 for side,w in [(-1,3.35),(1,2.65)]:
  nib(g,[surface(h,side) for h in hs],w,ink)
 # Thick, elliptical strike rim and the dark receding cavity.
 oval(g,2.62,1.552,P['brass'],ink,3.8)
 oval(g,2.617,1.479,ink,ink,1.1)
 def rim(r,a,b,h=2.62):return [c(radial(h,r,t)) for t in seq(a,b,90)]
 nib(g,rim(1.52,.68,3.55),3.0,P['glint'])
 nib(g,rim(1.526,3.73,5.74),2.2,P['slate'])
 # Inner wall glances, seen only through the lip.
 d=chain(rim(1.47,0,2*pi))+'Z';clip(g,'mouth-cavity',d)
 g.poly(rim(1.46,phi+1.57,phi+4.68)+[c(radial(2.24,1.22,t)) for t in seq(phi+4.68,phi+1.57,90)],P['deep'])
 for i in range(4):
  nib(g,rim(1.39-i*.045,phi+2.44,phi+4.18,2.57-i*.03),.9,P['slate'])
 g.end()
 # Side-lit clapper under the shell, neck widening into the ball and a short flight.
 # Its stem starts in the throat and is clipped at the back rim.
 def headpos(h):
  return c(add(radial(h,0,0),(-.28*(h-.8),0,.16)))
 start,end=headpos(1.27),headpos(3.05);v=unit(sub(end,start));n=(-v[1],v[0]);ln=math.dist(start,end)
 transform=f'transform="matrix({n[0]} {n[1]} {v[0]} {v[1]} {start[0]} {start[1]})"'
 clip(g,'clapper-visible',d)
 g.group('clapper-stem',transform)
 g.path(f'M-5 0Q-3 {ln*.46} -6 {ln*.78}L-10 {ln-9} 7 {ln-8}Q3 {ln*.57} 5 0Z',P['slate'],ink,2.6)
 nib(g,[(-3,ln*.42),(-1,ln*.59),(-4,ln*.83)],2.35,P['brass']);g.end();g.end()
 g.group('clapper-striker',transform)
 g.path(f'M-6 {ln-21}Q-8 {ln-13} -15 {ln-9}Q-24 {ln+3} -17 {ln+16}Q-11 {ln+24} -5 {ln+24}L-4 {ln+32}Q0 {ln+35} 6 {ln+31}L6 {ln+24}Q19 {ln+20} 21 {ln+8}Q21 {ln-3} 13 {ln-10}Q7 {ln-15} 6 {ln-21}Z',P['slate'],ink,3.5)
 g.path(f'M2 {ln-15}Q6 {ln-7} 10 {ln-1}Q16 {ln+14} 2 {ln+20}Q-6 {ln+23} -13 {ln+18}Q-7 {ln+27} 2 {ln+24}Q20 {ln+21} 20 {ln+5}Q20 {ln-5} 10 {ln-13}Z',ink)
 nib(g,[(-14,ln+10),(-14,ln+2),(-9,ln-4),(-5,ln-6)],3,P['glint']);g.end()
 g.end()
