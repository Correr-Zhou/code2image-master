from math import sin,cos,pi,atan2,degrees,hypot
from random import Random
from pathlib import Path
import sys,json
settings=json.loads((Path(__file__).parent/"parameters.json").read_text())
R=Random(settings["geometrySeed"])
S=[]
ink='#412c29'; blue='#26466a'; pale='#a6c3bd'; red='#963d41'; coral='#c67162'; gold='#d5a94f'; cream='#ead6a9'; green='#51694f'; plum='#653e50'
ink,blue,red,coral,gold,green=(settings['palette'][key] for key in ('ink','sapphire','vermilion','rose','gilt','leaf'))
def el(s): S.append(s)
def g(s): el('<g '+s+'>')
def end():el('</g>')
def path(d,f='none',s=ink,w=1,more=''):
 el(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {more}/>')
def line(x,y,X,Y,col=ink,w=1):path(f'M{x},{y}L{X},{Y}',s=col,w=w)
def circle(x,y,r,f,s='none',w=0):el(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>')
def box(x,y,w,h,f,s='none',sw=0):
 el(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def tr(x,y,scale=1,rot=0):g(f'transform="translate({x} {y}) rotate({rot}) scale({scale})"')
def star(x,y,r,col=gold):
 pts=[(x+cos(i*pi/4)*r*(.27 if i%2 else 1),y+sin(i*pi/4)*r*(.27 if i%2 else 1)) for i in range(8)]
 path('M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'Z',col,'none',0)
# Original broad-nib alphabet. Each stroke is a swept oblique nib with angular feet.
A={
'a':(6,['1,3 3,1 5,2 5,8 6,9','5,3 3,3 1,5 1,8 2,9 5,7']),
'b':(6,['1,-3 2,-4 2,8 4,9 6,7 6,2 5,1 2,3']),
'c':(5,['5,2 3,1 1,3 1,7 3,9 5,8']),
'd':(6,['3,-3 5,-1 5,8 3,9 1,8 1,4 3,2 5,3']),
'e':(5.5,['1,5 5,3 3,1 1,3 1,7 3,9 5,8']),
'f':(4.8,['1,13 2,11 2,-1 4,-3 6,-2','0,3 5,3']),
'g':(6.5,['5,2 3,1 1,3 1,7 3,8 5,6','5,2 6,4 6,10 4,13 1,12']),
'h':(6.5,['1,-3 2,-4 2,8 3,9','2,3 5,1 6,2 6,8 5,11']),
'i':(3,['1,2 2,3 2,8 3,9','2,-.5 2.8,-1.3']),
'k':(6,['1,-3 2,-4 2,8 3,9','2,5 5,1 6,2 2,5 6,9']),
'l':(3.5,['1,-3 2,-4 2,8 3.5,9']),
'm':(10,['0,2 1,1 2,2 2,8 3,9','2,3 4.5,1 5.5,2 5.5,8 6.5,9','5.5,3 8,1 9,2 9,8 10,9']),
'n':(7,['0,2 1,1 2,2 2,8 3,9','2,3 5,1 6,2 6,8 7,9']),
'o':(6,['3,1 1,3 1,7 3,9 5.5,7 5.5,3 3,1']),
'p':(6.5,['0,2 1,1 2,2 2,13','2,3 4,1 6,2 6,7 4,9 2,8']),
'q':(6,['5,2 3,1 1,3 1,7 3,9 5,7','5,2 5,12 6,13']),
'r':(5,['0,2 1,1 2,2 2,8 3,9','2,3 4,1 5,2']),
's':(5.5,['5,2 3,1 1,3 2,5 4,6 5,7 3,9 1,8']),
't':(4.5,['2,-1 2,7 3,9 5,8','0,2 5,2']),
'u':(7,['0,2 1,1 2,2 2,8 3,9 6,7','6,1 6,8 7,9']),
'v':(6.5,['0,2 1,1 2,2 2,8 3,9 6,6 6,2 5,1']),
'x':(5.8,['0,1 2,2 5,8 6,9','5,1 4.5,3 1,9']),
'y':(6.5,['0,2 1,1 2,2 2,7 4,8 6,6','6,1 6,9 3,13 1,12']),
'D':(9,['1,-2 3,-3 6,-2 9,1 9,5 7,8 4,9 1,8','3,-2 3,8']),
'L':(8,['1,-2 4,-3 5,-2 4,0 3,7 1,9 5,8 8,9']),
'O':(9,['5,-3 2,-1 1,2 1,6 4,9 7,8 9,5 9,1 7,-2 5,-3']),
'.':(1.9,['1,8 1,9']),',':(2,['1,8 1,9 0,11']),':':(2,['1,3 1,4','1,8 1,9']), ' ': (3.7,[])}
def lettering(x,y,text,k=1,col=ink):
 tr(x,y,k);offset=0
 for ch in text:
  adv,strokes=A[ch]
  for st in strokes:
   pts=[(float(p.split(',')[0])+offset,float(p.split(',')[1])) for p in st.split()]
   for (a,b),(c,d) in zip(pts,pts[1:]):
    path(f'M{a-.83:.2f},{b+.45:.2f}l1.66,-.9L{c+.83:.2f},{d-.45:.2f}l-1.66,.9Z',col,'none',0)
  offset+=adv+1.15
 end()
def rule(x,y,w,n,step=20):
 for i in range(n):line(x,y+i*step,x+w,y+i*step,'#c4ab87',.6)
 for a in [x-4,x,x+w,x+w+3]:line(a,y-step+3,a,y+(n-1)*step+6,'#c0a37d',.55)
def tether(ax,ay,bx,by):
 d=f'M{ax},{ay} Q{(ax+bx)/2},{(ay+by)/2+1} {bx},{by}'
 path(d,s=ink,w=4.5);path(d,s='#b8634c',w=2.7);path(f'M{ax-4},{ay-3}q9,11 11,4t-6,-8q-6,6 2,13',s=ink,w=1.5)
def begin():
 el('<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 1280 720"><title>The Hare That Stole the Moon</title>')
 el('<defs><linearGradient id="leafgold" x1="0" x2="1" y1="0" y2=".8"><stop stop-color="#a47834"/><stop offset=".19" stop-color="#eac578"/><stop offset=".37" stop-color="#e2b862"/><stop offset=".47" stop-color="#f6dc96"/><stop offset=".72" stop-color="#c89745"/><stop offset="1" stop-color="#d9b065"/></linearGradient><linearGradient id="fold"><stop stop-color="#e6d6b4"/><stop offset=".46" stop-color="#d3bd96"/><stop offset=".5" stop-color="#ad987b"/><stop offset=".56" stop-color="#d4c09f"/><stop offset="1" stop-color="#e9daba"/></linearGradient></defs>')
 box(0,0,1280,720,'#e7d7b3');box(640,0,640,720,'#e9daba');box(612,0,56,720,'url(#fold)')
 for xx in (17,1262):line(xx,12,xx,707,'#c7b490',.6)
A.update({'I':(4,['1,-2 4,-3 3,0 3,7 1,9 4,8']), 'T':(9,['0,-1 2,-3 6,-2 9,-3','5,-2 5,7 3,9 7,8']), 'C':(8,['8,-1 5,-3 2,-1 1,2 1,6 4,9 7,8 8,6']), 'A':(9,['0,9 2,7 6,-3 7,-2 8,7 9,9','2,4 8,4']), 'E':(8,['8,-2 6,-3 2,-2 2,7 4,9 8,7','2,2 6,2']), 'S':(7,['7,-2 4,-3 1,-1 1,1 6,5 6,7 3,9 0,7']), 'F':(7,['0,-1 3,-3 7,-2','3,-2 3,8 1,9','2,2 6,2']), 'V':(8,['0,-2 2,-3 3,0 4,7 5,9 8,-1 7,-3']), '?':(4,['0,1 2,-1 4,0 4,2 2,4 2,5','2,8 2,9'])})
def action_hare(x,y,k):
 g('id="tugging-hare"');tr(x,y,k)
 path('M63,23 C60,39 49,51 46,61 L37,79 Q34,84 27,83 L21,82 Q19,80 25,77 L29,73 39,47 44,26Z','#b59a7c',ink,1.8)
 path('M120,18 Q155,31 153,52 Q155,61 180,61 Q190,60 193,67 Q188,71 176,69 L147,68 Q137,66 133,60 L124,48Z','#b09475',ink,1.9)
 path('M143,-10 Q154,-27 163,-22 Q170,-17 166,-9 Q161,0 149,0Z','#e0ccab',ink,2)
 body='M-1,0 Q3,-9 14,-14 Q24,-20 32,-19 Q39,-31 54,-50 Q65,-64 75,-76 Q82,-81 81,-72 Q76,-54 56,-30 L49,-19 Q56,-28 69,-39 Q85,-54 99,-57 Q109,-60 103,-50 Q90,-31 60,-14 L53,-7 C65,-6 70,-11 79,-19 C96,-34 119,-39 137,-32 C153,-27 159,-13 158,4 C157,20 149,30 141,36 Q133,43 136,50 L156,63 Q166,73 182,73 Q193,73 191,79 Q185,84 170,82 Q157,80 145,74 L116,62 Q103,56 101,43 C92,47 83,49 72,45 Q63,44 54,36 Q50,39 43,49 Q34,62 23,72 L19,79 Q15,84 5,85 Q-4,85 -3,82 Q-2,78 8,75 Q20,57 27,43 Q30,37 32,29 C31,19 26,15 17,12 Q6,12 1,7 L-2,5Z'
 path(body,'#d6bb91',ink,2.3)
 hair_body(body)
 path(body,'none',ink,1.75)
 path('M35,-19 Q53,-49 74,-70 Q65,-48 46,-22Z','#b37b6c',ink,.85)
 path('M51,-14 Q77,-41 99,-51 Q85,-31 58,-16Z','#bd8471',ink,.8)
 path('M9,-6 Q17,-14 25,-9 Q20,-1 13,-3Z','#f5dfb8',ink,1.5);circle(17.8,-7.1,3,ink)
 path('M0,0 Q3,-3 6,-1 L4,4 L1,4Z',ink,'none')
 path('M-1,5 Q6,8 13,5 M102,44 Q100,28 110,15 Q117,5 130,5 M54,36 Q60,24 62,14',s=ink,w=1.35)
 hare_finish();end();end()

RING = 'M-4,-81 C-41,-81 -66,-45 -68,0 C-70,42 -53,75 -17,83 C20,92 56,70 68,33 C81,-7 72,-52 42,-71 C26,-81 9,-84 -4,-81 Z M8,-59 C31,-60 46,-39 46,-10 C47,24 32,57 10,62 C-13,69 -34,53 -36,26 C-42,-6 -26,-53 8,-59 Z'
from math import sqrt
def ivy(x,y,k,angle,fill,flip=1):
    tr(x,y,k,angle);g(f'transform="scale(1 {flip})"')
    path('M0,0 C4,-4 7,-5 10,-7 Q10,-13 15,-19 Q16,-14 18,-11 Q21,-14 27,-16 Q25,-10 23,-7 Q27,-8 32,-5 Q25,-3 22,1 Q20,5 14,4 Q10,2 9,0 Q4,1 0,0Z',fill,ink,1.05)
    path('M3,-.5 Q16,-3 25,-12 M12,-3 L15,-11 M14,-2 Q20,0 23,-3',s=cream,w=.8)
    end();end()

def acanthus(x,y,k=1,angle=0,fill=blue,flip=1):
    tr(x,y,k,angle);g(f'transform="scale(1 {flip})"')
    path('M0,0 C12,-4 13,-16 17,-26 C20,-36 26,-41 33,-44 Q28,-36 31,-29 Q35,-36 44,-36 Q36,-29 38,-23 Q43,-26 49,-23 Q39,-18 35,-12 Q34,-8 41,-8 Q30,-3 23,-6 Q21,0 12,-1 Q5,-1 0,0Z',fill,ink,1.4)
    path('M1,0 Q14,-4 20,-19 Q24,-31 30,-36 M12,-3 Q23,-6 29,-13 M22,-13 Q30,-14 38,-20 M23,-21 L25,-29',s='#eddbab',w=.95)
    path('M4,-2 Q14,-6 18,-18',s=gold,w=1.5);end();end()

def poppy(x,y,k,col):
    tr(x,y,k)
    for a in range(0,360,72):
        g(f'transform="rotate({a})"');path('M0,1 Q-8,-2 -7,-9 Q-4,-14 0,-10 Q5,-14 8,-9 Q8,-4 0,1Z',col,ink,.85)
        path('M-4,-8 L-1,-3 M4,-8 L1,-3',s=cream,w=.7);end()
    circle(0,0,3.4,'url(#leafgold)',ink,.7);circle(-.7,-.7,1.05,cream);end()

def filament(d,c=ink,w=1.45):
    path(d,s=c,w=w)
def scroll(x,y,k,ang,flip=1):
    tr(x,y,k,ang);g(f'transform="scale(1 {flip})"')
    filament('M0,0 C13,-1 15,-13 11,-17 C7,-22 1,-19 1,-15 C1,-12 4,-11 6,-13',ink,1.)
    circle(5.8,-13.2,1.5,gold,ink,.5);end();end()

def vine(d,wide=4):
    filament(d,ink,wide+2);filament(d,'#c69d53',wide);filament(d,'#f1d899',max(.7,wide*.18))

def berry(x,y,k=1):
    tr(x,y,k)
    path('M0,0 Q-8,0 -6,8 Q-4,14 0,16 Q6,11 8,5 Q8,0 0,0Z',red,ink,1)
    path('M-6,1 L-2,-2 L0,-5 L2,-1 L7,-2 L4,2 L1,1 L0,5 L-2,1Z',green,ink,.65)
    for u,v in [(-3,4),(4,4),(0,7),(-3,9),(2,11),(0,13)]:line(u,v,u+.5,v+1.4,cream,.85)
    end()
def pearl(x,y,r=1.6):
    circle(x,y,r,cream,ink,.45);circle(x-r*.25,y-r*.27,r*.35,'#fff0bb')

def sprig(x,y,k,ang,scheme=0):
    tr(x,y,k,ang);pal=[blue,red,green,'#829890']
    vine('M0,0 C16,-9 27,-15 43,-23 Q60,-31 72,-46',1.4)
    for i,(u,v,a,fl) in enumerate([(12,-7,-40,1),(22,-13,38,-1),(30,-17,-43,1),(39,-22,29,-1),(51,-29,-35,1),(60,-35,19,-1)]):
        ivy(u,v,.49+(i%2)*.075,a,pal[(i+scheme)%4],fl)
    scroll(68,-42,.52,-46)
    if scheme%2:berry(70,-46,.44)
    else:circle(71,-46,2.7,'url(#leafgold)',ink,.75)
    end()
def left_garden():
    g('id="left-foliate-border"')
    vine('M99,581 C91,508 95,437 94,374 L94,194 Q94,148 110,113 C121,86 151,89 193,92 Q246,95 278,82 C313,67 336,62 360,69',4.8)
    vine('M95,579 C95,610 126,630 166,625 C217,620 251,600 297,610 C334,619 365,630 412,613',3)
    # paired fillets and tiny enamel panels breaking the bar into measured intervals
    for y,z in [(190,271),(298,378),(410,488),(504,558)]:
        box(89.5,y,9,z-y,blue,ink,1.2);line(92,y+2,92,z-2,cream,.85)
        for yy in range(y+9,z-3,12):path(f'M94,{yy-3}l2.1,3 -2.1,3 -2.1,-3Z',gold,'none')
    for xx,yy,k,ang,scheme in [(102,142,.95,-86,1),(96,224,.8,-107,1),(94,322,.86,-96,0),(94,401,.8,-110,1),(94,479,.83,-107,0),(95,544,.88,-99,1),(102,599,1.12,142,1),(153,625,.95,75,0),(212,617,.98,31,1),(271,607,.91,29,0),(339,622,.76,18,1),(130,96,.86,-45,1),(187,92,.84,-17,0),(239,94,1,9,1),(286,80,.9,7,0)]:
        sprig(xx,yy,k,ang,scheme)
    for i,(x,y,k,a,flip) in enumerate([(110,114,.8,210,1),(95,270,.73,90,1),(94,386,.74,90,1),(94,558,.68,90,1),(114,616,.86,175,1),(183,622,.62,-6,-1),(310,613,.63,32,-1),(148,93,.67,5,-1),(265,89,.59,-12,-1)]):
        acanthus(x,y,k,a,[red,blue,green][i%3],flip)
    for x,y,k,c in [(102,128,.69,red),(94,290,.55,coral),(95,497,.54,red),(125,619,.81,red),(247,611,.56,blue),(213,92,.6,red),(351,69,.44,coral)]:poppy(x,y,k,c)
    # Golden buds, torsion and fine curling shoots terminate separate foil stalks.
    for x,y,ang in [(95,247,116),(97,417,85),(95,530,113),(179,624,13),(227,615,-20),(294,611,21),(116,106,173),(248,92,0),(327,66,6)]:
        scroll(x,y,.82,ang)
    end()
def actionbar():
    g('id="bending-foliate-bar"')
    d='M699,175 L699,309 C699,374 731,403 781,428 C850,462 938,450 1010,441 C1072,432 1140,426 1174,430 Q1198,432 1226,447 Q1245,445 1252,428'
    vine(d,4)
    # Foliage gathers toward the direction of pull and leaves bare contacts below the toes.
    for i,(x,y,a,k) in enumerate([(700,324,74,.56),(710,370,60,.7),(740,404,54,.68),(784,429,40,.79),(824,444,36,.68),(864,450,17,.65),(908,449,25,.67),(953,447,7,.62),(1037,437,18,.56),(1090,432,-1,.7),(1227,447,-33,.56)]):
        acanthus(x,y,k,a,[blue,red,green][i%3],-1 if i%3 else 1)
    for i,(x,y,ang,k) in enumerate([(710,365,118,.64),(755,414,92,.7),(795,435,74,.65),(841,446,62,.78),(891,451,54,.72),(937,446,48,.67),(1028,438,55,.6),(1081,432,49,.55),(1135,429,39,.57),(1235,444,-47,.47)]):
        sprig(x,y,k,ang,i)
    poppy(761,418,.58,coral);poppy(925,447,.44,blue);poppy(1070,434,.46,red)
    for x,y,a in [(741,403,29),(820,440,28),(904,451,14),(1057,435,0),(1130,430,9)]:scroll(x,y,.6,a,-1)
    end()
def wren(x,y,k):
    tr(x,y,k)
    path('M0,15 L4,7 Q3,-1 11,-9 Q17,-14 23,-10 Q27,-8 26,-4 L34,-4 L26,-1 Q24,9 16,13 Q8,17 3,16L-6,20Z','#86765c',ink,1.2)
    path('M1,10 L-8,4 -10,-4 -1,1 4,5Z',blue,ink,1)
    path('M5,11 Q9,1 18,1 Q16,10 6,12Z','#536e71',ink,.8)
    for i in range(4):line(7+i,10,13+i*1.3,3.6,cream,.5)
    circle(21,-6,1.5,ink);circle(21.3,-6.3,.45,cream)
    path('M9,14 L9,20 L5,21 M12,14 L14,19 L18,18',s=ink,w=.85);end()
def snail(x,y,k):
    tr(x,y,k)
    path('M-15,0 Q-16,-7 -8,-13 Q2,-17 7,-9 Q11,-3 8,1 Q0,5 -8,2Z','url(#leafgold)',ink,1.1)
    path('M5,-2 Q6,-10 -3,-10 C-11,-10 -13,-2 -6,0 Q0,1 1,-4 Q1,-7 -4,-6',s=ink,w=1)
    path('M-20,3 Q-12,0 -7,1 Q5,5 14,-5 Q20,-6 19,-2 L21,1 Q19,3 13,2 Q3,10 -9,7Z',green,ink,.9)
    line(17,-4,18,-10,ink,.9);line(20,-3,24,-8,ink,.8);circle(18,-10,1.2,ink);circle(24,-8,1,ink);end()
def finial(x,y,k=1):
    tr(x,y,k);vine('M0,0 Q31,1 54,6 C78,12 93,8 109,0',1.55)
    ivy(18,1,.43,-7,blue);ivy(34,4,.38,13,red,-1);scroll(54,6,.61,29,-1)
    ivy(69,8,.4,20,green,-1);poppy(89,8,.37,red);ivy(101,4,.32,-13,blue);end()
def tree(x,y,k,leaves):
    tr(x,y,k)
    path('M-1,1 Q-1,-13 -5,-18 L0,-15 L3,-23 L3,-14 L8,-18 L4,-11 L2,1Z','#7f6850',ink,.8)
    for xx,yy,rr in [(-5,-17,5),(5,-17,5),(0,-25,5),(-2,-20,6)]:
        path(f'M{xx-rr},{yy} q-2,-4 0,-6 q1,-4 4,-3 q3,-3 5,1 q6,0 4,5 q3,5 -3,6 q-6,2 -10,-3Z',leaves,ink,.75)
        path(f'M{xx-2},{yy-3}q2,-3 4,-2',s=cream,w=.7)
    end()

def tower(xx,base,ww,hh,kind,roof):
    tr(xx,base,1);y=-hh
    if kind=='round':
        path(f'M0,0 V{y} Q{ww*.5},{y-4} {ww},{y} V0Z','#c8ad87',ink,1.45)
        path(f'M{ww*.65},{y}Q{ww*.81},{y-1} {ww},{y} V0 H{ww*.65}Z','#a58d74','none')
    else:
        path(f'M0,0V{y} L{ww*.75},{y-2}L{ww},{y+2}V0Z','#d8c3a0',ink,1.4)
        path(f'M{ww*.73},0V{y-2} L{ww},{y+2}V0Z','#a48a74',ink,.55)
    for j in range(1,int(hh/8)):
        yy=-j*8
        for i in range(3):
            xx=(i+(j%2)*.5)*ww/3;le=min(ww/4.5,ww-xx-1.2)
            if le>1:path(f'M{xx+1},{yy}h{le}m-{le*.35},0v-2.7',s='#907b66',w=.55)
    if kind=='battled':
        for i in range(4):box(i*(ww-2)/4,y-5,ww/6,5,'#c8ad87',ink,.8)
        line(-1,y+3,ww+1,y+3,cream,.8)
    else:
        peak= y-ww*(1.05 if kind=='round' else .8)
        path(f'M-3,{y}L{ww*.55},{peak}L{ww+3},{y+1}Q{ww*.5},{y+4} -3,{y}Z',roof,ink,1.4)
        path(f'M{ww*.55},{peak+2}L{ww*.40},{y}L-1,{y}Z','#ad7369','none')
        for i in range(1,5):
            line(ww*.55,peak+3,ww*i/5,y-.6,'#ecd1a5',.54)
        line(ww*.55,peak,ww*.55,peak-7,ink,.85)
        circle(ww*.55,peak-7,1.35,gold,ink,.5)
    for u in ([ww*.22,ww*.64] if ww>16 else [ww*.35]):
        path(f'M{u},{y+21}v-7q1.7,-6 3.4,0v7Z',ink,cream,.55)
    end()

def town(x,y,k):
    tr(x,y,k);g('id="walled-town"')
    outline='M0,175 V79 C0,42 40,14 70,17 Q105,11 135,-11 Q165,11 200,17 C230,14 270,42 270,79 V175 Z'
    path(outline,blue,ink,3.7);el(f'<clipPath id="townclip"><path d="{outline}"/></clipPath>')
    g('clip-path="url(#townclip)"')
    for j in range(-1,9):
        for i in range(17):
            xx=4+i*17+(j%2)*8.5;yy=6+j*14
            if j%3==0 and i%3==0:
                star(xx,yy,3.5,gold);circle(xx,yy,.68,cream)
            elif i%3==1:circle(xx,yy,.72,'#d2b17a')
            else:star(xx,yy,1.8,'#b8b9aa')
    for i in range(3):
        xx=[8,104,199][i];yy=[63,36,48][i]
        path(f'M{xx},{yy}q11,-3 12,-6q3,-5 6,-1q6,-8 11,-1q3,0 5,4l16,2q-25,2 -50,2Z','#6c858f',ink,.6)
    path('M-5,139 Q35,89 55,82 Q68,72 82,96 Q98,77 111,64 Q118,60 131,74 L144,88 Q167,67 191,56 Q201,52 216,73 Q239,57 277,78 V178 H-5Z','#8e9e9b',ink,1.1)
    for xx,yy in [(55,82),(113,65),(194,57),(241,66)]:
        path(f'M{xx-18},{yy+21}q12,-15 18,-21l4,7 -5,-1 -7,7 -1,-2Z','#cfc9a9','none')
        path(f'M{xx+2},{yy+3}q2,7 7,13m-8,-4l-8,8',s='#6f807e',w=.7)
    path('M-4,152 Q34,109 60,115 Q112,76 134,111 Q162,88 200,127 Q227,95 276,91 V190 H-4Z','#667e68',ink,1.2)
    for a,b,k0 in [(20,132,.76),(34,126,.85),(54,119,.68),(75,114,.73),(160,107,.67),(200,126,.85),(239,108,.87),(257,104,.84)]:tree(a,b,k0,'#70806a')
    for tx,base,ww,hh,kind,rg in [(43,141,22,44,'round','#82545a'),(71,141,33,41,'house','#7f4e58'),(113,135,13,67,'round',plum),(133,133,18,47,'battled',plum),(153,130,22,59,'round','#765064'),(179,135,33,38,'house','#77525e'),(217,142,17,43,'battled',red)]:
        tower(tx,base,ww,hh,kind,rg)
    path('M36,147V126L89,113L105,119L157,107L202,116L233,110V141Z','#c3ad91',ink,1.3)
    for i in range(4):
        xx=37+i*12;yy=126-i*2.8;box(xx,yy-4,5,4,'#cfb99a',ink,.8)
    for i in range(11):
        xx=106+i*11.4;yy=119-(xx-105)*.226 if xx<157 else (107+(xx-157)*.2 if xx<202 else 116-(xx-202)*.19)
        box(xx,yy-4,4.6,4.3,'#d3c0a2',ink,.65)
    for i in range(18):
        xx=42+10*i;yy=128+(i%4)*.9
        line(xx,yy,xx+6.1,yy,'#968176',.7);line(xx+3,yy,xx+3,yy-2.4,'#998172',.55)
    # Gatehouse jambs, depressed pointed arch, two battlemented turrets.
    tower(79,148,11,27,'battled',red);tower(111,145,10,28,'battled',red)
    path('M89,148 V128 L100,123 L112,128 V146Z','#d3bd9b',ink,1)
    path('M94,147 V135 Q97,130 101,128 Q106,132 107,135 V147Z',ink,cream,.85)
    path('M3,165 Q49,124 83,141 Q101,147 104,146 Q143,119 176,137 Q205,119 233,121 Q252,118 274,124 V185 H0Z','#87926f',ink,1.1)
    path('M99,144 Q125,150 96,158 Q76,165 86,177 L111,177 Q99,169 113,162 Q146,149 105,144Z','#c6b694',ink,.7)
    for i in range(57):
        xx,yy=R.uniform(0,275),R.uniform(143,175)
        if 77<xx<125: continue
        path(f'M{xx},{yy}q2,-3 4,-3m-3,2q2,-1 4,0',s='#566e55',w=.65)
    for xx,yy,k0 in [(21,158,.58),(199,151,.69),(233,141,.6),(254,146,.88)]:tree(xx,yy,k0,'#657955')
    end();path(outline,'none',gold,3);path(outline,'none',ink,.7)
    for i in range(39):pearl(4+i*6.9,179,1.1)
    end();end()
def hair_body(body):
    el(f'<clipPath id="pelt"><path d="{body}"/></clipPath>')
    g('clip-path="url(#pelt)"')
    path('M-5,4 Q10,8 20,4 Q34,3 44,-4 Q57,-5 65,-6 Q54,9 44,15 Q38,25 44,32 Q45,38 35,50 Q24,69 18,77 Q13,84 -5,85 L13,56 20,25 3,11Z','#efe0b9','none')
    path('M40,13 Q61,5 74,-8 Q89,-22 112,-28 Q129,-32 150,-23 Q163,-10 162,5 Q153,-9 141,-10 Q112,-15 94,1 Q81,10 74,24 Q71,37 61,40 L48,32 Q53,20 62,9 Q48,17 40,13Z','#a98160','none')
    path('M63,32 Q69,0 100,-13 Q123,-25 151,-16 Q139,-22 123,-22 Q94,-24 79,-8 Q65,7 63,32Z','#c4a07a','none')
    path('M104,45 Q96,26 109,10 Q119,-4 137,-4 Q147,-4 156,5 Q141,-2 128,8 Q112,22 115,35 Q118,51 132,58 L151,68 134,65 113,56Z','#b68e6c','none')
    path('M63,39 Q72,31 79,16 Q83,9 89,7 Q83,24 85,36 Q93,37 100,32 Q101,41 101,43 Q82,55 63,43Z','#ead8b0','none')
    path('M130,56 Q139,64 156,73 L179,77 193,75 L196,84 166,89Z','#ead7b1','none')
    path('M1,0 Q7,-15 23,-16 Q34,-17 45,-19 Q44,-15 39,-10 Q31,-13 24,-11 Q11,-12 4,-1Z','#a17d60','none')
    # Groups of pen flicks turn over shoulder, spine and quadriceps; each ends in a fine point.
    for cx,cy,rx,ry,start,count in [(38,6,14,7,155,32),(68,7,11,18,115,49),(100,-10,24,12,159,100),(130,-16,20,9,175,57),(135,20,17,17,123,86),(122,43,13,11,62,39),(39,44,5,16,103,20)]:
        for i in range(count):
            th=R.uniform(0,2*pi);rr=sqrt(R.random());xx=cx+rx*rr*cos(th);yy=cy+ry*rr*sin(th)
            a=(start+15*sin(th)+(xx-cx)*.45)*pi/180;length=R.uniform(2.0,6.5);dx=length*cos(a);dy=length*sin(a)
            tone=R.choice(['#9d775b','#a58162','#e7cea4','#e8d3aa','#b49672'])
            path(f'M{xx:.2f},{yy:.2f}q{dx*.55:.2f},{dy*.25-.4:.2f} {dx:.2f},{dy:.2f}q{-dx*.49:.2f},{-dy*.25+.8:.2f} {-dx:.2f},{-dy:.2f}Z',tone,'none')
    for xx,yy in [(11,6),(13,8),(16,5),(19,7)]:circle(xx,yy,.62,ink)
    end()
def hare_finish():
    path('M4,4 Q13,2 19,0 M16,-14 Q21,-17 29,-14 M23,-2 Q31,-4 35,-7 M31,13 Q39,13 43,10 M71,13 Q72,0 81,-6 M116,7 Q126,-3 137,0 M123,49 Q126,54 132,57',s='#785940',w=.79)
    for xx,yy,dx,dy in [(7,7,-14,2),(9,9,-15,4),(14,10,-13,6),(17,9,-11,8)]:
        path(f'M{xx},{yy}q{dx*.54},{dy*.1} {dx},{dy}',s='#725342',w=.58)
    for xx,yy in [(3,81),(7,82),(11,82),(181,78),(185,77),(175,66)]:
        path(f'M{xx},{yy}q3,-3 5,-2',s='#725743',w=.7)
    circle(16.9,-8,.72,cream)
    for i in range(12):
        t=i/12
        path(f'M{38+33*t},{-24-39*t}l{2+t},-4',s='#e5bb9b',w=.7)
    path('M51,-14 Q76,-36 94,-47 M37,-21 Q50,-45 70,-64',s='#f6d9aa',w=.85)
    path('M148,-9 q4,-8 9,-11 m-3,8 q5,-5 8,-6 m-5,9 q3,-3 5,-3',s='#ae926f',w=.9)

def stamped_ring(cx,cy,scale=1,rot=0):
    tr(cx,cy,scale,rot);g('id="burnished-loose-capital"')
    d=RING
    path(d,'#a55a42',ink,3.3,'fill-rule="evenodd"')
    g('transform="translate(-.6 -1.4)"')
    path(d,'url(#leafgold)','#78532c',1.2,'fill-rule="evenodd"')
    el(f'<clipPath id="giltclip"><path d="{d}" clip-rule="evenodd"/></clipPath>')
    g('clip-path="url(#giltclip)"')
    # Overlapping leaves carry straight cut edges, bruised joins and extremely narrow glints.
    for dr,col in [('M-70,-75 L-37,-93 L69,-16 L61,0Z','#e8c46e'),('M-66,-35 L-59,-46 L61,45 L51,51Z','#f4d794'),('M-84,21 L-68,-3 39,76 7,90Z','#cc9d4c'),('M2,-86 L33,-82 78,-48 73,-30Z','#bc8c43'),('M-54,61 L-29,43 36,88 15,97Z','#e7c370')]:
        path(dr,col,'none',0, 'opacity=".62"')
    for i in range(500):
        xx,yy=R.uniform(-74,73),R.uniform(-87,87)
        path(f'M{xx:.2f},{yy:.2f}l{R.uniform(.1,1.4):.2f},{R.uniform(-.4,.25):.2f}',s=R.choice(['#f6dc9f','#9e783d','#daaf5a']),w=R.uniform(.25,.65))
    # Circumferential tooling: alternate a five-petal punch and dot groups on the changing ductus.
    for i in range(29):
        a=2*pi*i/29+.05
        xx=54.5*cos(a)+5*sin(a);yy=71.2*sin(a)
        if i%3==0:
            for j in range(5):
                t=2*pi*j/5;circle(xx+2.3*cos(t),yy+2.3*sin(t),1.2,'none','#98733a',.55)
            circle(xx,yy,.75,'#f0d798')
        else:
            circle(xx,yy,1.65,'none','#97743c',.56);circle(xx-.3,yy-.4,.55,'#f9de96')
    end();end();end();end()

def plate(x,y,w,h):
    g('id="initial-field"')
    box(x,y,w,h,'#aa6350',ink,1.5)
    box(x+2.8,y+2.8,w-5.6,h-5.6,'url(#leafgold)',ink,.85)
    box(x+7,y+7,w-14,h-14,blue,ink,1)
    box(x+10,y+10,w-20,h-20,'none','#9facc0',.65)
    for j in range(9):
        for i in range(9):
            xx=x+12+i*17+(j%2)*7;yy=y+14+j*19
            if xx>x+w-10 or yy>y+h-10: continue
            if (i+j)%3==1:
                path(f'M{xx},{yy-2.2}q2,2 2.2,2.2q-2,1.3 -2.2,2.3q-1.2,-1.5 -2.1,-2.3Z','#caa65d','none')
            else:circle(xx,yy,.8,'#d0aa67')
    # Distinctive filigree within the counter and corner compartments.
    for u,v,ang in [(x+13,y+15,0),(x+w-13,y+15,90),(x+w-13,y+h-15,180),(x+13,y+h-15,270)]:
        tr(u,v,.66,ang)
        path('M0,38 Q5,16 21,7 Q35,1 42,4 M5,16 Q20,20 18,12 Q17,7 13,10',s=gold,w=1.4)
        ivy(1,30,.54,-68,coral);ivy(13,12,.46,-45,pale);end()
    end()

def ruling_marks():
    for x,y,num,step in [(514,195,2,22),(514,471,6,25),(1176,177,5,23),(1167,512,4,25)]:
        for i in range(num):
            yy=y+i*step;path(f'M{x-1.5},{yy+.5}l2.6,-1.2',s='#967b60',w=.75)
    # A few transverse hair-follicle constellations occur toward the fore-edges.
    for x,y in [(16,134),(25,458),(471,659),(601,72),(645,604),(1245,158),(1250,568),(695,670)]:
        for i in range(14):
            xx=x+R.gauss(0,7); yy=y+R.gauss(0,10)
            path(f'M{xx:.2f},{yy:.2f}l{R.uniform(.2,1.1):.2f},.2',s='#af9c81',w=.45)

def rubricleft():
    g('id="left-rubric"')
    lettering(131,140,settings['rubric'],2.9,red)
    path('M133,131 Q121,130 122,124 Q124,121 129,125 M137,157 Q135,172 121,170 Q109,168 110,162 Q111,156 119,158 Q124,159 124,163',s=red,w=.9)
    path('M138,160 Q129,177 111,169 M137,145 Q123,138 120,143 Q117,146 122,148',s=red,w=.72);end()

def tiny_line_end(x,y,k=.6):
    tr(x,y,k);path('M0,0 Q6,-5 13,-2 L45,-2 L51,1 L46,4 L13,3 Q5,6 0,0Z',blue,ink,.8)
    path('M4,.5q6,-2 12,-.5h23m-20,0l3,1.1 3,-1.5m16,.5l3,1 2,-1',s=cream,w=.85)
    circle(47,1,1.15,gold);end()
def left_page():
    g('id="left-folio"')
    rule(132,205,371,2,22);rule(132,472,371,6,25)
    left_garden();rubricleft()
    # thin subsidiary flourishes visually connect the rubric, vignette and bas-de-page.
    finial(144,201,.87);finial(371,201,-.72)
    town(177,238,1.03)
    lines=['Lepus nocte per prata ibat.','In libro aperto formam lunae','vidit. Tum ad litteram auream','accessit. Caelum omne tacebat.']
    for i,t in enumerate(lines):lettering(135,464+25*i,t,1.49)
    tiny_line_end(441,552,.64);wren(170,604,.91);snail(350,610,.62)
    end()
def right_margins():
    g('id="right-marginal-flourishes"')
    vine('M713,137 Q699,124 706,109 Q710,94 737,89 C769,83 788,91 823,92 C853,94 868,84 884,71',1.8)
    for x,y,k,a,flip,c in [(706,112,.53,181,1,blue),(716,100,.40,-32,1,red),(737,89,.43,-1,-1,green),(762,88,.55,-25,1,blue),(789,91,.43,18,-1,coral),(833,92,.48,9,-1,blue),(866,84,.44,-11,1,red)]:ivy(x,y,k,a,c,flip)
    poppy(815,92,.46,red);scroll(880,75,.65,-37);star(889,67,3.3,gold)
    # Small flourish at end of the fable, with a single red berry and a triad of gold dots.
    finial(760,581,1.12);sprig(837,586,.59,9,2)
    end()
def revised():
    ruling_marks();left_page()
    g('id="right-folio"')
    right_margins()
    rule(705,177,458,5,23);plate(698,138,164,185)
    tr(783,230,1.02,-7)
    path(RING,'#c0ab85','#aa8c65',.7,'fill-rule="evenodd"')
    el(f'<clipPath id="reserveclip"><path d="{RING}" clip-rule="evenodd"/></clipPath>')
    g('clip-path="url(#reserveclip)"')
    for i in range(148):
        xx,yy=R.uniform(-75,75),R.uniform(-80,82)
        path(f'M{xx:.2f},{yy:.2f}l{R.uniform(.8,8):.2f},-1.7',s=R.choice(['#a08c71','#d7c4a1','#d6bf95']),w=R.uniform(.35,.8))
    end();end()
    for i,t in enumerate(['luna, mecum veni, ait lepus.','Littera sum, respondit illa.']):lettering(869,158+23*i,t,1.44)
    actionbar()
    stamped_ring(860,326,1.02,18)
    tether(915,324,992,350);action_hare(992,344,1.14)
    rule(749,512,403,4,25)
    for i,t in enumerate(['At lepus aurum ad silvam','traxit. Et sidera riserunt.']):lettering(751,495+25*i,t,1.65)
    tiny_line_end(1029,536,.72);end()

if __name__ == '__main__':
    begin(); revised(); el('</svg>')
    Path(sys.argv[1]).write_text(''.join(S))
