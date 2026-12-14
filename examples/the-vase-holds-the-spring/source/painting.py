"""Native geometry of The Vase Holds the Spring. Measures use unfolded-screen coordinates."""
import math as M, random, json, sys, subprocess
from pathlib import Path
from xml.sax.saxutils import escape
P = Path(__file__).resolve().parent
rng=random.Random(1)
detailed=False
defs=[]
nuid=0
def uid(s):
 global nuid
 nuid+=1
 return f'{s}{nuid}'
def path(d,fill='none',stroke='none',sw=1,extra=''):
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def group(items,t='',extra=''):
 return f'<g transform="{t}" {extra}>{"".join(items)}</g>'
def ell(x,y,rx,ry,col,stroke='none',sw=1):
 return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" stroke="{stroke}" stroke-width="{sw}"/>'
def rect(x,y,w,h,c,ext=''):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {ext}/>'
def grad(name,stops,vertical=True):
 x,y=('0%','100%') if vertical else ('100%','10%')
 defs.append(f'<linearGradient id="{name}" x1="0%" y1="0%" x2="{x}" y2="{y}">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in stops)+'</linearGradient>')
 return f'url(#{name})'
def init_defs():
 global defs,nuid
 defs=[];nuid=0
 colors=[['#e5a092','#c66057','#913f48'],['#ece3c1','#c2c7ac','#528f86'],['#edbb6d','#d3964b','#af653e'],['#e88964','#d45d46','#933e38'],['#e9c7b4','#d9958d','#a95860']]
 if detailed:colors=[['#f4dbc1','#bf5361','#87364a'],['#e8e1c4','#a5c6ae','#367c73'],['#f1dec0','#d8a549','#a56f37'],['#e8a367','#cf553a','#973c32'],['#e9cfc0','#c0807b','#9d5660']]
 for i,c in enumerate(colors):
  if detailed:
   grad(f'w{i}',[(0,c[1]),(.47,c[1]),(1,c[2])])
  grad(f'p{i}',[(0,c[0]),(.38,c[0]),(1,c[2])])
  grad(f'q{i}',[(0,c[0]),(.62,c[1]),(1,c[2])])
 for i,(light,dark) in enumerate([('#88a489','#386b60'),('#5d8e78','#2f5d56'),('#96a174','#5b755b'),('#bea16c','#9a774b'),('#78a090','#466f68')]):
  grad(f'l{i}',[(0,light),(.69,dark),(1,dark)])
 grad('bottle',[(0,'#7c9c9b'),(.13,'#c7ceba'),(.36,'#e9dfbd'),(.63,'#ece1c1'),(.84,'#b9c7b7'),(1,'#7c9c99')],False)
 grad('stone',[(0,'#688a80'),(.28,'#486e71'),(.68,'#365668'),(1,'#344f62')],False)
 grad('rocklight',[(0,'#486b6f'),(.52,'#84a18c'),(1,'#617f73')],False)
 grad('feather',[(0,'#36575b'),(.53,'#46676a'),(1,'#81928a')])
 grad('chest',[(0,'#d39e6a'),(.5,'#ddbb83'),(1,'#d5c3a0')])
 return colors
def blossom(x,y,s,tilt,k,seed,side=0):
 rr=random.Random(seed); colors=[['#eeb3a2','#c46e69','#933f47'],['#e8e6cf','#a9c1b2','#49877c'],['#f1ca85','#d09350','#976a44'],['#ebad82','#cf694e','#99473e'],['#edcfc2','#cf998e','#995c61']][k]
 out=[]
 for tier,(count,dist,rad,wid) in enumerate([(9,11,44,21),(7,6,32,17),(5,3,22,13)]):
  for i in range(count):
   ang=360*(i+.1*tier)/count+rr.uniform(-9,9)
   r=rad*rr.uniform(.83,1.08); w=wid*rr.uniform(.82,1.14)
   contour=f'M 0,4 C {-w*.27},-3 {-w*.94},{-r*.32} {-w},{-r*.71} C {-w*1.02},{-r*.88} {-w*.83},{-r*.94} {-w*.67},{-r*.86} C {-w*.48},{-r*1.08} {-w*.27},{-r*1.08} {-w*.1},{-r*.96} C {w*.14},{-r*1.12} {w*.42},{-r*1.11} {w*.53},{-r*.95} C {w*.85},{-r*1.06} {w*1.02},{-r*.89} {w*.91},{-r*.69} C {w*.75},{-r*.36} {w*.41},-2 0,4 Z'
   l=[path(contour,f'url(#{"p" if i%3 else "q"}{k})',colors[2],.85)]
   if detailed:
    rim=['#efc8ad','#eee4c8','#eed9ac','#db824e','#e4bfae'][k]
    l=[path(contour,rim,['#a66c68','#829d88','#b79867','#b46946','#ac7870'][k],.78)]
    body=f'M 0,4 C {-w*.32},-2 {-w*.77},{-r*.27} {-w*.88},{-r*.63} C {-w*.95},{-r*.84} {-w*.60},{-r*.97} {-w*.37},{-r*.81} Q {-w*.06},{-r*1.035} {w*.27},{-r*.88} Q {w*.65},{-r*1.01} {w*.76},{-r*.78} C {w*.91},{-r*.49} {w*.28},-1 0,4Z'
    l.append(path(body,f'url(#w{k})',extra=f'opacity="{.89 if k in (0,3) else .75}"'))
    l+= [path(f'M {-w*.89},{-r*.73} Q {-w*.82},{-r*.89} {-w*.66},{-r*.81} Q {-w*.42},{-r*1.04} {-w*.14},{-r*.91} Q {w*.23},{-r*1.08} {w*.5},{-r*.9}',stroke=colors[0],sw=1.3)]
    for a in (-.53,-.31,.13,.43):
     l.append(path(f'M {a*w*.2},-3 Q {a*w*.83},{-r*.41} {a*w*1.16},{-r*(.70+rr.random()*.16)}',stroke=colors[2],sw=.48,extra='opacity=".59"'))
   out.append(group(l,f'rotate({ang}) translate(0,{-dist}) rotate({rr.uniform(-6,6)})'))
 for i in range(24 if detailed else 7):
  a=rr.random()*6.28;u=rr.uniform(2,10); xx=M.cos(a)*u; yy=M.sin(a)*u*.72
  if detailed:out.append(path(f'M 0,1 Q {xx*.5},{yy+2} {xx},{yy}',stroke='#966b46',sw=.7))
  out.append(ell(xx,yy,1.4,1.1,'#e6bb65'))
 return group(out,f'translate({x} {y}) rotate({tilt}) scale({s} {s*(.77 if side else .88)})')
def leaf(x,y,deg,sz,k,flip,rr):
 # Tips are asymmetric, lobed like a peony leaf; the spine is continuous.
 d='M 0,0 C -3,-6 -7,-8 -8,-15 Q -12,-23 -15,-25 Q -9,-26 -7,-24 Q -9,-33 -12,-38 Q -5,-35 -4,-32 Q -5,-41 1,-51 Q 2,-44 5,-38 Q 10,-44 14,-46 Q 11,-34 9,-29 Q 16,-33 20,-36 Q 15,-23 11,-17 Q 8,-7 0,0 Z'
 if detailed:
  d='M 0,0 Q -7,-8 -7,-16 Q -13,-20 -15,-28 Q -11,-27 -7,-24 Q -12,-33 -11,-39 Q -6,-36 -3,-32 Q -6,-42 1,-52 Q 3,-45 6,-39 Q 11,-47 15,-49 Q 15,-39 10,-28 Q 17,-35 20,-35 Q 18,-22 10,-15 Q 8,-7 0,0Z'
 out=[path(d,f'url(#l{k})','#4a6556' if k!=3 else '#866948',.65),path('M 0,-1 Q 4,-15 2,-37 Q 2,-44 1,-49',stroke='#d3bd80' if k!=3 else '#ded0a1',sw=.7)]
 if detailed:
  dark=['#567f66','#3c7664','#778b5b','#ad8b51','#568977'][k]
  out.insert(1,path('M 0,0 Q 1,-15 1,-26 Q 0,-41 1,-49 Q -4,-39 -2,-31 L -8,-36 Q -8,-29 -5,-24 Q -10,-27 -13,-26 Q -11,-20 -6,-15 Q -4,-6 0,0Z',dark,extra='opacity=".67"'))
  for y0,y1,x1 in [(-8,-22,-9),(-13,-29,12),(-19,-34,-6),(-23,-37,6),(-4,-14,7)]:
   out.append(path(f'M 1,{y0} Q {x1*.6},{y0-3} {x1},{y1}',stroke='#b0ae7d',sw=.48))
 return group(out,f'translate({x} {y}) rotate({deg}) scale({sz*flip} {sz})')
def cubic(a,b,c,d,t):
 return tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in (0,1))
def woody(a,b,c,d,w):
 curve=f'M {a[0]},{a[1]} C {b[0]},{b[1]} {c[0]},{c[1]} {d[0]},{d[1]}'
 out=[path(curve,stroke='#5e5640',sw=w),path(curve,stroke='#987853',sw=w*.63)]
 if detailed and w>3:
  rr=random.Random(round(a[0]+b[1]+c[1]+d[0]))
  for j in range(int(w*1.3)):
   t=rr.uniform(.07,.92);xx,yy=cubic(a,b,c,d,t)
   out.append(ell(xx+rr.uniform(-1,1),yy,rr.uniform(.5,1.35),rr.uniform(.35,.75),'#665b44'))
  out.append(path(curve,stroke='#b09465',sw=w*.17,extra='stroke-dasharray="14 2 5 3 22 9"'))
 return ''.join(out)
def shoot(a,b,c,d,w,seed,count=5):
 rr=random.Random(seed);out=[woody(a,b,c,d,w)]
 for i in range(count):
  t=.19+.68*(i+.48)/count+rr.uniform(-.03,.03)
  x,y=cubic(a,b,c,d,t); tx,ty=cubic(a,b,c,d,min(1,t+.02))
  direct=M.degrees(M.atan2(tx-x,y-ty))
  side=(-1 if (i+seed)%2 else 1); angle=direct+side*rr.uniform(38,83)
  size=rr.uniform(.53,.83)
  # A compound trifoliolate unit shares a single petiole.
  L=26*size;ex=x+M.sin(M.radians(angle))*L;ey=y-M.cos(M.radians(angle))*L
  out.append(path(f'M {x},{y} Q {(x+ex)/2+2},{(y+ey)/2} {ex},{ey}',stroke='#7a7853',sw=1.35))
  tone=rr.choices([0,1,2,3,4],weights=[3,4,3,1.7,2])[0]
  for j,off in enumerate([-35,38,2]):
   f=1 if j==2 else .63
   out.append(leaf(ex if j==2 else x+(ex-x)*.62,ey if j==2 else y+(ey-y)*.62,angle+off,size*f*(.9+rr.random()*.32),tone if j!=1 else (tone+1)%5,side if j!=1 else -side,rr))
 return ''.join(out)
def jar(x,y,s):
 body='M -21,-137 C -22,-130 -18,-123 -21,-117 C -27,-100 -52,-98 -62,-78 C -77,-49 -61,-23 -43,-5 L -42,0 Q 0,7 42,0 L 43,-6 C 63,-25 76,-54 62,-79 C 52,-98 27,-101 21,-118 Q 18,-125 22,-137 Z'
 out=[path(body,'url(#bottle)','#596d69',2.0)]
 clip=uid('vase');defs.append(f'<clipPath id="{clip}">{path(body,"white")}</clipPath>')
 cobalt='#52797e'
 out+= [path('M -61,-85 Q 0,-67 61,-85 M -55,-91 Q 0,-78 55,-91 M -44,-6 Q 0,3 44,-6',stroke=cobalt,sw=1.2),ell(0,-136,23,4.1,'#79958e','#506563',1.1),path('M -22,-136 Q 0,-131 22,-136 L 21,-132 Q 0,-128 -21,-132 Z','#cbd0b8','#557776',.7)]
 if detailed:
  decor=[]
  # Cobalt underglaze plum sprays grow asymmetrically around the belly.
  decor+=[path('M -74,-15 C -47,-20 -35,-41 -16,-44 C 2,-47 7,-53 18,-70 M -55,-26 Q -45,-49 -51,-65 M -24,-42 Q -22,-61 -6,-68 M -11,-45 Q 5,-39 20,-48 M 13,-59 Q 33,-56 42,-72',stroke=cobalt,sw=2)]
  for xx,yy,k in [(-50,-63,.7),(-39,-37,.86),(-23,-55,.96),(-6,-68,.72),(16,-67,.8),(3,-44,.65),(21,-50,.67),(40,-69,.7),(-55,-31,.74)]:
   ss=[]
   for a in [8,78,155,225,300]:
    ss.append(group([path('M 0,0 Q -6,-2 -5,-6 Q -3,-9 0,-7 Q 4,-10 5,-6 Q 5,-2 0,0Z','#789291',cobalt,.6)],f'rotate({a})'))
   ss.append(ell(0,0,1.4,1.4,'#476970'))
   decor.append(group(ss,f'translate({xx} {yy}) scale({k})'))
  for i in range(15):
   xx=-59+i*8.6;yy=-86+7*(1-(xx/62)**2)
   decor.append(path(f'M {xx-4},{yy} q 2,5 4,6 q 2,-1 4,-6 M {xx-1},{yy-1} q 1,4 2,4',stroke=cobalt,sw=.8))
  for xx in range(-48,51,6):
   decor.append(path(f'M {xx},-4 q -1,-5 2,-7 q 2,4 2,7',stroke=cobalt,sw=.55))
  out.append(group(decor,extra=f'clip-path="url(#{clip})"'))
 return group(out,f'translate({x} {y}) scale({s})')
def rock(x,y,s,flip=1):
 silhouette='M -87,-3 Q -99,-18 -92,-39 Q -88,-49 -92,-64 Q -103,-85 -92,-95 Q -82,-105 -65,-104 Q -49,-103 -48,-119 Q -45,-132 -51,-145 Q -60,-169 -42,-178 Q -23,-185 -17,-204 Q -8,-226 11,-220 Q 27,-215 20,-197 Q 12,-180 23,-174 Q 29,-170 39,-179 Q 55,-195 61,-180 Q 65,-170 53,-153 Q 36,-130 49,-114 Q 54,-105 69,-111 Q 94,-122 97,-103 Q 98,-93 81,-72 Q 64,-53 67,-42 Q 70,-30 86,-31 Q 101,-32 105,-20 Q 110,-5 91,-1 Q 71,0 61,7 Q 44,17 23,8 Q 9,2 -9,12 Q -31,25 -47,12 Q -62,0 -72,6 Q -83,10 -87,-3 Z'
 holes=' M -29,-104 C -33,-118 -16,-132 -15,-145 C -12,-158 0,-161 4,-151 C 9,-138 -2,-127 -3,-116 C -6,-100 -23,-89 -29,-104 Z M 9,-47 C 13,-59 28,-65 36,-76 Q 54,-93 55,-77 Q 54,-62 40,-50 Q 17,-25 9,-35Z M -65,-54 C -74,-62 -66,-80 -58,-83 Q -48,-86 -50,-74 Q -51,-60 -58,-54Z'
 clip=uid('rock');defs.append(f'<clipPath id="{clip}">'+path(silhouette+holes,'white',extra='clip-rule="evenodd" fill-rule="evenodd"')+'</clipPath>')
 out=[path(silhouette+holes,'url(#stone)','#4e655e',1.6,'fill-rule="evenodd"')]
 ridges=['M -82,2 Q -96,-32 -75,-57 Q -62,-72 -76,-92 Q -80,-103 -64,-104 Q -44,-105 -36,-127 Q -33,-139 -37,-154 Q -43,-165 -24,-177 Q -5,-189 -6,-203 Q -2,-217 10,-218 Q -6,-189 -1,-182 Q 8,-170 -10,-162 Q -30,-154 -27,-135 Q -21,-119 -42,-103 Q -57,-89 -50,-78 Q -39,-67 -54,-54 Q -83,-28 -74,-4 Z','M -35,15 Q -44,-2 -26,-25 Q -14,-42 -24,-57 Q -35,-78 -16,-97 Q 0,-113 5,-133 Q 8,-148 20,-153 Q 41,-162 50,-179 Q 63,-187 56,-171 Q 44,-143 27,-139 Q 19,-135 20,-117 Q 18,-99 0,-80 Q -14,-65 -1,-51 Q 13,-34 -8,-12 L -22,13 Z','M 9,10 Q 23,-7 42,-16 Q 60,-31 53,-46 Q 47,-60 70,-78 Q 87,-92 87,-108 Q 100,-111 92,-94 Q 87,-80 75,-65 Q 60,-49 66,-39 Q 73,-18 53,-10 Q 35,-2 34,11 Z']
 out.append(group([path(d,'url(#rocklight)','#4e6d68',.8) for d in ridges],extra=f'clip-path="url(#{clip})"'))
 if detailed:
  marks=[]; rr=random.Random(751)
  for d in ridges:
   marks.append(path(d,stroke='#3e656b',sw=3.0,extra='stroke-dasharray="38 12 9 6 20 5" opacity=".62"'))
  for ax,ay,tilt,length in [(-78,-12,-12,40),(-18,-165,28,35),(-23,-32,20,28),(29,-121,12,29),(20,-13,44,39),(-64,-86,26,23),(11,-176,27,23),(53,-49,24,30)]:
   for j in range(5):
    px=ax+j*2.5;py=ay+j*.8
    marks.append(group([path(f'M 0,0 Q -6,{-length*.28} 1,{-length*.6} Q 5,{-length*.85} 3,{-length}',stroke=['#587873','#809784','#526e69','#8d9a7f','#617e77'][j],sw=rr.uniform(.7,1.4))],f'translate({px} {py}) rotate({tilt})'))
  for d in ridges:marks.append(path(d,stroke='#b3b195',sw=.62,extra='stroke-dasharray="8 5 3 7"'))
  # small pigment granules cluster on ridges and around grotto openings
  for cx,cy,n,rx,ry in [(-73,-97,84,19,6),(-15,-172,70,24,7),(70,-99,75,16,8),(-64,-10,86,27,6),(-10,-78,96,18,10),(25,-145,70,15,6),(29,2,85,27,6),(-26,-34,63,12,9)]:
   for i in range(n):
    xx=rr.gauss(cx,rx*.53);yy=rr.gauss(cy,ry*.58)-.35*(xx-cx)
    k=rr.choice(['#9fa36c','#b6a362','#607d69','#385d60','#798d69'])
    marks.append(ell(xx,yy,rr.uniform(.35,1.9),rr.uniform(.35,1.4),k))
  out.append(group(marks,extra=f'clip-path="url(#{clip})"'))
 return group(out,f'translate({x} {y}) scale({s*flip} {s})')
def bird(x,y,s,flip,raised=False):
 # Ground anchor y is the twig top. Long toes hook around it, each shin meets the belly.
 out=[]
 for xx in [-8,5]:
  out.append(path(f'M {xx-2},-15 Q {xx+1},-7 {xx},-1 Q {xx+4},-3 {xx+7},0 M {xx},-1 Q {xx-4},-3 {xx-7},2 M {xx+1},0 Q {xx+2},4 {xx+4},2',stroke='#655947',sw=1.6))
 out += [path('M -9,-26 C -21,-23 -40,-13 -58,-2 Q -75,7 -81,18 Q -63,18 -40,5 Q -20,-5 -4,-14 Z','#547071','#4b5951',1.1),path('M -17,-22 Q -56,3 -78,14 Q -65,16 -48,7 L -8,-13Z','#78908b','#4a6764',.7),path('M -6,-39 C -16,-39 -24,-33 -29,-25 Q -22,-12 -12,-10 Q 4,-3 15,-13 Q 25,-23 23,-36 C 23,-47 25,-53 19,-57 Q 7,-65 0,-54 Q -3,-48 -6,-39Z','url(#chest)','#675f4b',1.15)]
 out.append(path('M -9,-39 Q 4,-43 9,-34 Q 7,-25 -6,-20 Q -17,-15 -32,-15 Q -26,-28 -9,-39Z','url(#feather)','#495e59',1.05))
 out += [path('M -1,-49 Q -1,-64 13,-64 Q 23,-65 27,-56 Q 30,-44 20,-39 Q 13,-36 6,-41 Q 4,-47 -1,-49Z','#9a704e','#695944',.95),path('M 0,-54 Q 5,-67 17,-64 Q 24,-63 26,-58 Q 16,-61 9,-55 Q 4,-52 0,-54Z','#505d51'),path('M 5,-50 Q 11,-56 20,-57 Q 15,-52 14,-49 Q 10,-45 6,-46Z','#e3d2ac'),path('M 21,-51 L 34,-52 L 24,-47 Z','#555d50','#5c5a49',.6),ell(20,-55,2.5,2.5,'#ede0ae'),ell(20.5,-55,1.75,1.85,'#3c4541'),ell(20.9,-55.6,.52,.52,'#f3e3be')]
 if detailed:
  for i in range(6):
   out.append(path(f'M {6-i*2},{-35+i*.55} Q {-1-i*3},{-24+i*.56} {-24-i*1.25},{-18+i*.5}',stroke='#c4b78e',sw=.61))
  for i in range(8):
   xx=-10+(i%4)*3;yy=-34+i//4*3
   out.append(path(f'M {xx},{yy} q 1.5,2.4 3,.4',stroke='#c5b995',sw=.76))
  rr=random.Random(46)
  for i in range(36):
   xx=rr.uniform(6,17);yy=rr.uniform(-40,-17)
   if xx>15 and yy>-21:continue
   out.append(path(f'M {xx},{yy} q 1,1.8 -.4,3.2',stroke='#9b876a',sw=.6))
  for i in range(3):out.append(path(f'M {-13-i*3},{-19+i*2} Q -45,2 {-72-i*2},{12+i*1.15}',stroke='#b7b396',sw=.63))
 return group(out,f'translate({x} {y}) scale({s*flip} {s})')
def bud(x,y,s,ang,k):
 return group([path('M -5,10 Q -18,-2 -11,-15 Q -9,-20 -2,-16 Q 5,-22 10,-15 Q 17,-4 4,9Z',f'url(#q{k})','#8b7158',1),path('M -1,13 Q -15,13 -14,-2 Q -11,4 -7,3 Q -9,-6 -5,-7 Q -5,2 0,6 Q 2,2 3,-3 Q 8,7 13,0 Q 11,10 2,12Z','#66836b','#59715c',.8)],f'translate({x} {y}) rotate({ang}) scale({s})')
def turning_cup(x,y,scale,k):
 # Three staggered ranks turn from the flower's broad calyx to its loosened outer lip.
 rr=random.Random(432); rows=[]
 for row,petals in enumerate([
  [(-24,-1,-45,34,12),(-15,-6,-17,39,15),(0,-8,6,40,14),(14,-7,30,41,15),(21,-2,61,41,14)],
  [(-17,5,-60,28,14),(-10,5,-24,31,14),(3,5,13,32,13),(15,2,43,32,14),(24,-1,71,33,12)],
  [(-13,8,-65,24,12),(-6,9,-26,27,14),(7,9,18,26,13),(17,6,52,26,13)]]):
  for xx,yy,ang,r,w in petals:
   d=f'M 0,6 C {-w},1 {-w*1.4},{-r*.54} {-w},{-r*.83} Q {-w*.8},{-r*1.14} {-w*.35},{-r*.92} Q 0,{-r*1.15} {w*.4},{-r*.94} Q {w*1.04},{-r*1.08} {w},{-r*.71} Q {w*.98},{-r*.26} 0,6Z'
   seg=[path(d,f'url(#q{k})','#a14a4e',.95)]
   if detailed:
    for a in (-.65,-.31,.22,.58):seg.append(path(f'M 0,3 Q {a*w},{-r*.35} {a*w*1.4},{-r*.81}',stroke='#ab6260',sw=.55))
   rows.append(group(seg,f'translate({xx} {yy}) rotate({ang})'))
 if detailed:
  for row in range(2):
   for i in range(6):
    xx=-12+i*4+row*1.5; yy=-4-row*4+M.sin(i)*2
    rows.append(ell(xx,yy,.9,1.4,'#e5b76d'))
 rows.extend([path('M -18,7 Q -13,8 -12,4 Q -8,12 -2,10 Q 1,7 1,3 Q 5,10 13,6 Q 8,18 -3,16 Q -12,15 -18,7Z','#68886b','#58745e',.8)])
 return group(rows,f'translate({x} {y}) rotate(19) scale({scale})')
def freepetal(x,y,s,ang,k):
 return group([path('M -13,2 Q -20,-3 -19,-8 Q -19,-15 -13,-12 Q -9,-19 -5,-14 Q -1,-18 4,-11 Q 8,-4 18,-1 Q 10,7 0,7 Q -7,8 -13,2Z',f'url(#q{k})','#9e6256',.85),path('M -15,-9 Q -7,-3 11,1 M -8,-11 Q -5,-4 0,-2',stroke='#dbb09c',sw=.76)],f'translate({x} {y}) rotate({ang}) scale({s})')
# Each primary trajectory has its two control points, endpoint, stem width, leaf density,
# flower color/size and head turn. Child shoots can emerge from any rooted branch.
def composition(style,wind):
 if style in ('arc','sweep'):
  vx,vy,vs=310,573,1.25; rx,ry,rs=820,565,.84
  branches=[
  [(310,408),(322,356),(301,246),(329,164),6,5,0,1.21,12],
  [(304,343),(276,316),(245,277),(189,276),5,4,1,1.02,-12],
  [(302,314),(264,250),(244,190),(206,159),3.5,4,2,.63,5],
  [(313,389),(362,353),(401,249),(463,205),7,5,3,1.34,-7],
  [(371,319),(383,312),(416,319),(448,296),3.3,4,4,.80,13],
  [(417,253),(449,204),(470,146),(508,120),3.2,4,1,.72,14],
  [(320,395),(427,341),(508,271),(603,252),7.3,6,1,1.07,16],
  [(485,299),(535,290),(558,331),(614,308),3.7,4,2,.77,21],
  [(549,266),(609,259),(672,170),(748,176),4.4,6,0,1.09,21],
  [(645,227),(665,191),(643,146),(660,120),2.4,3,3,-.90,4],
  [(310,399),(250,374),(231,341),(174,356),3.7,4,3,.70,-17],
  [(812,535),(842,474),(887,424),(939,403),4.3,4,2,.77,-9],
  [(842,471),(868,454),(873,410),(860,384),2.6,2,4,-.8,-10],
  [(120,549),(114,502),(98,466),(107,438),2.8,3,1,-.85,-14]]
  # Both birds are planted on the same branched bough rooted behind the stone.
  perches=[((820,536),(779,463),(716,406),(672,401)),((752,442),(785,397),(847,324),(930,310))]
  bp=[(0,.91,.99,1),(1,.77,1.00,-1)]
  winds=(748,176);small=(118,558,.29,-1)
 else:
  vx,vy,vs=587,569,1.24;rx,ry,rs=298,556,.93
  branches=[
  [(585,403),(571,309),(523,215),(466,144),7,6,0,1.25,-12],
  [(550,296),(490,292),(463,247),(408,241),4.1,4,1,.93,-20],
  [(516,230),(512,190),(526,135),(511,107),3,3,3,-.87,0],
  [(579,397),(531,360),(468,341),(429,354),5,5,2,.86,-20],
  [(587,398),(617,307),(672,239),(674,166),7,6,3,1.20,14],
  [(633,291),(685,291),(716,244),(743,242),4.1,4,1,.99,12],
  [(674,205),(703,173),(730,135),(769,125),3.5,3,0,.77,-3],
  [(599,400),(660,368),(735,349),(791,343),5,5,2,.94,10],
  [(750,350),(794,324),(800,288),(830,274),3,3,4,-.78,0],
  [(288,530),(256,433),(196,362),(203,291),4.2,5,4,.78,-10],
  [(252,435),(222,419),(163,424),(143,410),3,3,1,-.7,-10]]
  perches=[((303,517),(318,441),(377,393),(433,389)),((306,511),(264,447),(195,391),(133,375))]
  bp=[(0,.73,.99,-1),(1,.73,.96,1)]
  winds=(769,125);small=(995,563,.33,-1)
 if style=='sweep':
  branches[8]=[(549,266),(644,222),(719,285),(824,203),5.5,8,0,1.14,30]
  branches[9]=[(677,254),(701,234),(697,191),(726,165),3.4,3,3,-.96,25]
  branches[7]=[(485,299),(536,302),(564,351),(624,333),4.3,4,2,.81,20]
  winds=(824,203)
 out=[]
 # Soft earth bank stitched between subjects by changes in height, not a stage line.
 out.append(path('M 0,573 Q 75,550 137,556 Q 243,567 321,562 Q 389,561 476,571 Q 569,586 644,568 Q 725,545 824,553 Q 900,570 989,562 Q 1116,554 1200,565 L 1200,630 L 0,630Z','#baa477',extra='opacity=".53"'))
 if detailed:
  rr=random.Random(5051)
  # Sparse tufts bind the jar foot, rock base and near-bank rhythm.
  for ax,ay,size in [(74,552,.43),(144,563,.55),(184,568,.33),(348,575,.25),(399,574,.39),(700,564,.36),(765,573,.53),(930,572,.59),(1020,579,.31),(1073,567,.28)]:
   blades=[]
   for j in range(rr.randint(5,10)):
    ex=rr.uniform(-21,27);ey=-rr.uniform(6,29)
    blades.append(path(f'M 0,1 Q {ex*.76},{ey*1.14} {ex},{ey} Q {ex*.53},{ey*.93} 0,1Z',rr.choice(['#8e8860','#9f996e','#788569'])))
   out.append(group(blades,f'translate({ax} {ay}) scale({size})'))
  for i in range(145):
   xx=rr.uniform(10,1190);yy=rr.uniform(565,626)
   if M.sin(xx*.016+yy*.08)>.54:continue
   out.append(path(f'M {xx},{yy} q 3,-2 {rr.uniform(5,15)},-1',stroke='#948561',sw=rr.uniform(.38,.83),extra='opacity=".64"'))
 out.append(rock(*small))
 stems=[];tops=[]
 for i,(a,b,c,d,sw,n,k,s,angle) in enumerate(branches):
  stems.append(shoot(a,b,c,d,sw,i+33,n))
  tops.append(turning_cup(*d,s,k) if style=="sweep" and i==8 else blossom(*d,s,angle,k,i+55,i%4==2) if s>0 else bud(*d,-s,angle,k))
 out+= [group(stems,extra='id="peony-stems-and-leaves"')]
 for ix,(a,b,c,d) in enumerate(perches):
  out.append(woody(a,b,c,d,6.4-ix*1.6))
  for j,t in enumerate([.22,.54,.88]):
   px,py=cubic(a,b,c,d,t);side=1 if ix==1 else -1
   end=(px+side*(18+j*8),py-(16+j*3))
   out.append(woody((px,py),(px+side*10,py-6),(end[0]-side*3,end[1]+9),end,2.1))
   for n in range(2):
    out.append(leaf(*end,side*(42+n*46),.38+.08*n,1 if j%2 else 2,side,None))
 for i,t,s,f in bp:
  px,py=cubic(*perches[i],t)
  out.append(bird(px,py-1,s,f))
 out.extend([group(tops,extra='id="peony-corollas"'),rock(rx,ry,rs),jar(vx,vy,vs)])
 wx,wy=winds
 # Snapshot of petals leaving a flower in a steady crosswind with settling and lift.
 for i,(t,s,rot) in enumerate([(.26,.42,23),(.51,.64,-6),(.83,.47,-34),(1.13,.66,19)]):
  px=wx+48+wind*296*t
  py=wy+2-86*t+61*t*t+12*M.sin(5*t)
  if style=='sweep':
   t,scale,rot=[(.075,.54,-26),(.24,.48,-52),(.58,.71,-82),(1.04,.59,31)][i]
   px=wx+49+wind*305*t
   py=wy-11-80*M.sin(t*3.1)-16*t+23*t*t
   s=scale
  out.append(freepetal(px,py,s,rot,0 if i!=2 else 4))
 return group(out,extra='id="painted-silk"')
def make_svg(settings,formal=False):
 global detailed
 detailed=formal;init_defs()
 mode=settings['layout']; painting=composition(mode,settings['wind'])
 defs.append(painting)
 a=M.radians(settings['angle']); elev=M.radians(settings['elevation']); zoom=settings['cameraScale']
 # Six rigid hinged leaves, 200 units wide and 625 units tall.
 hinges=[(0,0)]
 for j in range(6):
  g=M.radians(12 if j%2==0 else -12)
  X,Z=hinges[-1]; hinges.append((X+200*M.cos(g),Z+200*M.sin(g)))
 mx=hinges[-1][0]/2; mz=sum(p[1] for p in hinges)/7
 def project(u,v):
  k=min(5,max(0,int(u//200)));t=(u-k*200)/200
  X=hinges[k][0]*(1-t)+hinges[k+1][0]*t-mx
  Z=hinges[k][1]*(1-t)+hinges[k+1][1]*t-mz
  return (600+zoom*(X*M.cos(a)-Z*M.sin(a)),337.5+zoom*((v-337.5)*M.cos(elev)+(X*M.sin(a)+Z*M.cos(a))*M.sin(elev)))
 direct=mode=='fan'
 if direct:project=lambda u,v:(u,v)
 face=[]
 for i in range(6):
  u=i*200; p0=project(u,0); px=project(u+200,0);py=project(u,1)
  A=(px[0]-p0[0])/200;B=(px[1]-p0[1])/200;C=py[0]-p0[0];D=py[1]-p0[1]
  tf=f'matrix({A} {B} {C} {D} {p0[0]-A*u} {p0[1]-B*u})'
  clip=uid('panel');defs.append(f'<clipPath id="{clip}">'+rect(u+2,38,196,585,'white')+'</clipPath>')
  facecolor=('#cbb793','#d5c29f','#d5c19e','#cfbb94','#d1c09b','#d4c29e')[i]
  content=[rect(u,14,200,647,'#66574d'),rect(u+1,17,198,641,'#45575c'),rect(u+3,21,194,633,'#626d69'),rect(u+2,29,196,616,'#a68d6d'),rect(u+2,33,196,605,'#d6c4a3'),rect(u+2,40,196,584,facecolor)]
  content.append(f'<use href="#painted-silk" xlink:href="#painted-silk" clip-path="url(#{clip})"/>')
  if detailed:
   for sy,h in [(19,10),(640,10)]:
    for j in range(4):
     for k in range(11):
      cx=u+5+18*k+(j%2)*8;cy=sy+j*2.3
      if cx>u+196:continue
      content.append(path(f'M {cx-4},{cy} q 2,-1 4,-.2 q 2,1 4,-.2',stroke='#a5a58a',sw=.45,extra='opacity=".39"'))
  # Support illumination computed from each screen plane's actual left/right slope.
  slope=(hinges[i+1][1]-hinges[i][1])/200
  content.append(rect(u+2,40,196,584,'#554c43',f'opacity="{.040 if slope>0 else .005}"'))
  content.append(rect(u+198.7,15,1.3,645,'#594f43','opacity=".78"'))
  face.append(group(content,tf))
 metrics={'painted_panel_widths':[round(project(200*(i+1),325)[0]-project(200*i,325)[0],1) for i in range(6)],'jar_center':list(map(lambda x:round(x,1),project(310 if mode in ('arc','sweep') else 587,490))),'petal_run_projected_px':round(project(1130,160)[0]-project(748,176)[0],1)}
 bg=rect(0,0,1200,675,'#827762')
 return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2560" height="1440" viewBox="0 0 1200 675"><defs>'+''.join(defs)+'</defs>'+bg+''.join(face)+'</svg>'),metrics
def raster(svg,output,width):
 subprocess.run(['node',str(P/'raster.cjs'),str(svg),str(output),str(width)],check=True)
if __name__=='__main__':
 settings=json.load(open(P/'parameters.json')); svg,measure=make_svg(settings,True);Path('artwork.svg').write_text(svg)
 raster('artwork.svg','raw.png',settings['width'])
