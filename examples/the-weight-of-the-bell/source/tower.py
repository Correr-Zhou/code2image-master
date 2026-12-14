"""Skyline, voussoirs, joinery and platform. Timber marks live on their own faces."""
from construction import *
rng=random.Random(CFG['seed'])
def sky(g):
 g.group('sky-and-distant-roofs')
 g.path('M0 0H1280V720H0Z',paper)
 # A few spreading banks of cloud. The small silhouettes below measure the distance to ground.
 g.path('M-10 402Q47 401 87 382Q111 373 139 377Q161 348 186 354Q211 315 250 334Q270 340 281 357Q316 349 337 370Q359 372 396 382Q300 379 275 393Q198 391 174 398Z',P['pale'])
 g.path('M929 147Q967 148 985 138Q1002 123 1024 128Q1034 105 1057 107Q1070 86 1095 97Q1110 104 1113 115Q1139 104 1153 122Q1198 124 1222 137Q1140 133 1116 144Q1052 140 1014 151Z',P['pale'])
 g.path('M876 476Q942 471 981 449Q1009 426 1034 430Q1063 385 1102 401Q1123 406 1130 423Q1160 415 1182 437Q1204 438 1248 458Q1195 454 1131 465Q1041 454 993 477Z',P['pale'])
 for d in ['M940 155q61 2 96 -8q-11 7 -38 9Z','M977 479q43 -1 74 -7q-16 8 -43 9Z','M169 403q63 -1 120 -9q-16 7 -63 10Z']:g.path(d,P['mist'])
 g.path('M0 634Q107 616 184 617T353 601Q419 604 480 595T600 591Q662 578 730 579T864 557Q946 534 990 543Q1052 534 1118 548Q1190 542 1280 510V720H0Z','#d8d6c3')
 g.path('M0 641Q185 632 270 621T447 616Q663 599 741 590Q825 583 901 573Q982 557 1043 561T1280 550V720H0Z','#c8cbba')
 # Distant town, clustered by roof height with a few steeples to break the shallow valley.
 for layer in range(2):
  rr=random.Random(214+layer);x=-30
  while x<1290:
   w=rr.uniform(16,50)*(1.16 if layer else .82);base=643+19*layer-43*x/1280+8*sin(x*.012);h=rr.uniform(8,22)*(1+.44*layer);pitch=rr.uniform(6,17);a=rr.uniform(.22,.70)
   face=P['mist'] if not layer else '#a7ad9f';roof='#b0b8a8' if not layer else '#8f998d'
   g.poly([(x,base),(x,base-h),(x+w*a,base-h-pitch),(x+w,base-h),(x+w,720),(x,720)],face)
   g.poly([(x-2,base-h),(x+w*a,base-h-pitch),(x+w*.81,base-h-pitch+1),(x+w+1,base-h)],roof)
   if layer and w>30:
    g.poly([(x+w*.72,base-h-pitch+4),(x+w*.72,base-h-pitch-4),(x+w*.80,base-h-pitch-4),(x+w*.80,base-h-pitch+5)],roof)
    for j in range(2):g.path(f'M{x+6+j*8:.2f} {base-h+5:.2f}v4h2v-5Z',roof)
   x+=w+rr.uniform(-3,2)
 for x,y,s in [(218,624,.55),(550,625,.84),(861,603,.61),(1104,592,.85),(1151,586,.4)]:
  g.group(f'distant-spire-{x}',f'transform="translate({x} {y}) scale({s})"')
  g.path('M-14 27v-43l-4 -2 7 -6 7 -31 3 -22 1 -10 1 10 4 26 6 28 5 6 -4 2v42Z','#9ea798')
  g.path('M0 -71l4 27 7 22 -11 4Z M2 -15l5 -3v12H2Z','#858f84');g.end()
 # Swifts: unequal, folded wings cut into the light in the opening.
 for x,y,sz,ang in [(1043,397,.75,-7),(1083,379,.51,-19),(1116,392,.35,11),(536,349,.31,12)]:
  g.group(f'swift-{x}',f'transform="translate({x} {y}) rotate({ang}) scale({sz})"')
  g.path('M-27 -4Q-13 -5 -3 2Q0 -1 4 0Q13 -10 28 -15Q15 -6 10 2L5 4 2 8 1 5 -4 6 -9 3Q-18 -2 -27 -4Z',P['slate']);g.end()
 g.end()
def opening(z,r=4.90):
 return [c((-.8-r,-5,z))]+[c((-.8+r*cos(a),2.30+r*.80*sin(a),z)) for a in seq(pi,0,115)]+[c((-.8+r,-5,z))]
def masonry(g):
 g.group('tower-masonry');z=-1.99;r=4.90
 # Recessed splays and the end return give the daylight arch real thickness.
 for zz,rr,color in [(-3.35,r-.08,P['slate']),(-2.86,r-.03,P['stone'])]:
  d='M-2000 -1800H3500V2500H-2000Z '+chain(opening(zz,rr))+'Z'
  g.emit(f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>')
  g.line(opening(zz,rr),ink,2.4)
 d='M-2000 -1800H3500V2500H-2000Z '+chain(opening(z,r))+'Z'
 g.emit(f'<defs><clipPath id="in-wall"><path d="{d}" clip-rule="evenodd"/></clipPath></defs><g clip-path="url(#in-wall)">')
 g.path('M0 0H1280V720H0Z',ink)
 def projectwall(x,y):return c((x,y,z))
 rr=random.Random(719); row=-2;idx=0
 while row<8:
  ht=rr.uniform(.44,.67);left=-12+rr.uniform(-.8,.0)
  while left<9:
   wid=rr.uniform(.8,1.70);x=left+.011;y=row+.015;w=wid-.02;h=ht-.026
   # Dressed face and an irregular bevel, projected against a common wall plane.
   coords=[(x+.02,y),(x+w*.47,y+.012),(x+w-.03,y),(x+w,y+.03),(x+w-.007,y+h-.055),(x+w-.067,y+h),(x+.04,y+h-.007),(x,y+h-.04)]
   pts=[projectwall(a,b) for a,b in coords];col=rr.choice(['#aaa999','#aaa696','#999b8e','#a4a493','#b2af9b'])
   g.poly(pts,col)
   g.poly([projectwall(x,y),projectwall(x+w,y),projectwall(x+w-.05,y+.034),projectwall(x+.063,y+.05),projectwall(x+.018,y+h-.015)],P['slate'])
   g.line([projectwall(x+.04,y+h-.025),projectwall(x+w*.69,y+h-.024),projectwall(x+w-.08,y+h-.036)],P['pale'],1.15)
   # Tool marks gather along the sheltered ends, leaving broad undisturbed blocks.
   for i in range(rr.randint(9,23)):
    a=x+w*rr.random();b=y+.027+h*(rr.random()**3)*.89;dx=rr.uniform(.012,.09);dy=rr.uniform(.009,.045)
    nib(g,[projectwall(a,b),projectwall(a+dx*.43,b+dy*.25),projectwall(a+dx,b+dy)],rr.uniform(.55,1.5),P['slate'])
   if rr.random()<.17:
    v=x+rr.uniform(.22,.8)*w
    g.poly([projectwall(v,y+h),projectwall(v-.021,y+h*.82),projectwall(v+.051,y+h*.74),projectwall(v+.045,y+h*.47),projectwall(v+.074,y+h*.76),projectwall(v-.006,y+h*.83),projectwall(v+.025,y+h)],ink)
   left+=wid;idx+=1
  row+=ht
 g.end()
 # Individual voussoirs around the cut edge, with shadow under the lip.
 for i in range(25):
  a=i*pi/25+.002;b=(i+1)*pi/25-.0025;R0=r+.56+.05*sin(i*2.1)
  def edge(rad,angs):return [c((-.8+rad*cos(t),2.3+rad*.8*sin(t),z+.008)) for t in angs]
  p=edge(r,seq(a,b,6))+edge(R0,seq(b,a,6));g.poly(p,rr.choice([P['stone'],'#b8b5a0','#a4a697']),ink,1.45)
  g.line(edge(r+.045,seq(a+.002,b-.003,6)),P['pale'],2)
  for _ in range(12):
   t=rr.uniform(a,b);e=rr.uniform(r+.09,R0-.08);nib(g,edge(e,seq(t,min(b,t+.014),4)),.95,P['slate'])
 for sg in [-1,1]:
  x=-.8+sg*r
  for j in range(-5,1):
   y=2.30+j*.57
   p=[c((x,y,z)),c((x+sg*.55,y,z)),c((x+sg*.55,y+.55,z)),c((x,y+.55,z))]
   if j<0:
    g.poly(p,'#b3af9d',ink,1.8)
    g.line([c((x+sg*.033,y+.04,z)),c((x+sg*.033,y+.51,z))],P['paper'],1.5)
 # A strong lost edge on the near jamb; discontinuous scratches never cross daylight.
 g.line(opening(z,r),ink,3.7)
 g.end()
def timber(g,A,B,width,ident,base=None,grain=True):
 """A squared beam with a beveled face and heritable grain direction, in picture space."""
 rr=random.Random(ident);p=c(A);q=c(B);dx=sub(q,p);L=math.hypot(*dx);h=width*c.scale
 th=math.degrees(math.atan2(dx[1],dx[0]));g.group('timber-'+str(ident),f'transform="translate({fmt(p)}) rotate({th})"')
 body=f'M-1 {-h*.52:.3f}L{L*.48:.3f} {-h*.51:.3f}L{L:.3f} {-h*.49:.3f}V{h*.51:.3f}L{L*.34:.3f} {h*.54:.3f}L-1 {h*.50:.3f}Z'
 g.path(body,base or P['deep'],ink,2.5)
 g.path(f'M0 {-h*.49}L{L} {-h*.5}v{h*.15}l{-L*.16} {-h*.019} -{L*.62} {h*.045}L0 {-h*.31}Z',P['stone'])
 g.path(f'M0 {h*.27}Q{L*.48} {h*.20} {L} {h*.34}V{h*.52}H0Z',ink)
 if grain:
  clip(g,'wood-face-'+str(ident),body)
  for i in range(int(L/4)):
   x=rr.uniform(0,L);y=rr.uniform(-h*.42,h*.31);w=rr.uniform(5,75);dy=rr.uniform(-1.8,1.8)
   nib(g,[(x,y),(x+.34*w,y+dy*.4),(x+.72*w,y+dy),(x+w,y+dy*.55)],rr.uniform(.4,1.8),rr.choice([P['slate'],ink,P['stone']]))
  for i in range(max(1,int(L/172))):
   x=rr.uniform(18,L-8);y=rr.uniform(-h*.20,h*.22);v=rr.uniform(5,11)
   g.path(f'M{x-v*3} {y+2}q{v*2} -2 {v*2.5} -4q{v} -6 {v*2} 0q{v} 3 {v*3.8} 2q-{v*3.5} 1 -{v*4.4} -1q-{v} -4 -{v*1.8} 0Z',ink)
  g.end()
 g.end()
def hardware(g,p,r):
 x,y=p;g.ellipse((x+1,y+2),r*1.08,r,ink);g.ellipse(p,r,r*.91,P['slate'],ink,1)
 nib(g,[(x-r*.76,y),(x-r*.45,y-r*.57),(x+r*.44,y-r*.62)],1.4,P['pale'])
def truss(g):
 g.group('oak-frame-and-bearings')
 timber(g,(-8.8,.83,-2.01),(-2.6,4.69,-2.01),.34,112)
 timber(g,(-10.1,4.75,-2.02),(.85,4.75,-2.02),.46,291)
 timber(g,(-7.15,-.2,-2.0),(-7.15,4.80,-2.0),.42,292)
 for a in [(-6.8,2.09,-2.0),(-2.73,4.64,-2.0),(-2.55,4.75,-2.0),(-5.91,4.76,-2.0),(-5.7,4.76,-2.0)]:hardware(g,c(a),4)
 g.end()
def platform(g):
 g.group('ringing-gallery')
 l,r,f,b=-8.55,-1.51,-.49,-2.05
 timber(g,(-5.46,-2.20,f-.17),(-2.12,-.18,f-.17),.32,314)
 timber(g,(l,-.20,b),(r,-.20,b),.26,316)
 # The contact at the boots is set by the same Y=0 deck plane as the rope hand targets.
 deck=[c(t) for t in [(l,0,b),(r,0,b),(r,0,f),(l,0,f)]]
 g.poly(deck,P['stone'],ink,1.8)
 for i in range(24):
  xx=l+i*.32;g.line([c((xx,0,b)),c((xx,0,f))],ink,.85)
 clip(g,'deck-shadow',chain(deck)+'Z')
 pose=body()
 def shadow(p):return c(sub(p,mul(light,p[1]/light[1])))
 for hip,knee,ank in [('hip','nearKnee','ankle'),('hipFar','farKnee','ankleFar')]:
  g.line([shadow(pose[i]) for i in (hip,knee,ank)],ink,13)
 g.end()
 timber(g,(l,-.14,f),(r,-.14,f),.28,319)
 end=[c(t) for t in [(r,0,b),(r,0,f),(r,-.28,f),(r,-.28,b)]]
 g.poly(end,P['deep'],ink,2)
 for z in seq(f,b,5)[1:-1]:
  g.line([c((r,-.017,z)),c((r,-.22,z))],P['slate'],1.2)
 for xx in [-6.2,-3.9,-2.01]:hardware(g,c((xx,-.14,f)),3.1)
 g.end()
