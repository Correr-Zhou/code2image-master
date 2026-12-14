"""Draw the racemes and folded blades, then add form-following chalk on each floret."""
import math
import numpy as np
from scene import *
from chalk import blend,unit,quad,bezier

def leaf(d,index):
    data=d.leaves[index];r=np.random.default_rng(321+index)
    ts=np.linspace(0,1,55);left,spine,right=leaf_sections(data,ts)
    def surface(t,v):
        l,m,h=leaf_sections(data,np.asarray(t))
        v=np.asarray(v)[...,None]
        return m+np.where(v>=0,(l-m)*v,(h-m)*-v)
    energy=d.light(spine[len(spine)//2]);hero=index==9
    c1=blend((38,62,63),(94,126,102),.28+.58*energy)
    c2=blend((43,72,66),(137,162,126),.31+.60*energy)
    if index in [0,2,5]:c1,c2=c2,c1
    if hero:c1=V(48,81,82);c2=V(158,183,153)
    d.face(np.vstack((left,spine[::-1])),c1,.98,.33)
    d.face(np.vstack((right,spine[::-1])),c2,.98,.45)
    if not d.detail:return
    if hero:
        # A broken mirror of the emitter on the two changing facets of the wet blade.
        for a,b,v in [(.21,.39,-.46),(.45,.61,-.58),(.73,.88,-.63)]:
            u=np.linspace(a,b,17)
            d.face(np.vstack([surface(u,v+.24*np.sin(np.linspace(0,pi,17))),surface(u,v-.12)[::-1]]),(207,217,179),.80,.56)
    for k in range(35 if hero else 19):
        v=r.uniform(-.95,.95);a,b=sorted(r.uniform(.02,.98,2));b=min(b,a+r.uniform(.08,.57))
        t=np.linspace(a,b,20);f=v+.024*np.sin(t*11+k)
        color=blend(c1 if v>0 else c2,(189,191,153) if (k%4) else (16,43,49),r.uniform(.2,.65))
        d.mark(surface(t,f),color,r.uniform(.39,1.9),r.uniform(.24,.70),.82)
    d.mark(spine[5:36],blend(c2,(211,216,179),.42),1.35 if hero else .9,.85)
    if hero:
        d.mark(right[12:26]+UP*.002,(204,218,188),1.65,.94)
        d.mark(right[33:45],(186,204,181),.98,.81)
    for k in range(15 if hero else 7):
        t=r.uniform(.13,.87);v=r.uniform(-.77,.65);p=surface([t],[v])[0]
        size=r.uniform(.72,1.7)*(1.68 if hero and k in (4,7,9) else 1)
        d.bead(d.xy(p),size,.53+.44*d.light(p))

def stalk_part(d,i,lo,hi):
    t=np.linspace(lo,hi,23);pts=np.array([stalk(i,a) for a in t]);xy=d.xy(pts)
    diff=np.gradient(xy,axis=0);n=np.stack([-diff[:,1],diff[:,0]],axis=1);n/=np.linalg.norm(n,axis=1)[:,None]+1.e-10
    width=(2.12-.91*t)*(1+.05*math.sin(i))
    col=blend((62,86,72),(119,145,111),.29+.7*d.light(pts[len(pts)//2]))
    d.c.area(np.vstack((xy+n*width[:,None],(xy-n*width[:,None])[::-1])),col,.98,.39)
    d.c.line(xy+n*(width*.64)[:,None],(44,68,63),.90,.79)
    if d.detail:
        d.c.stroke(xy-n*(width*.65)[:,None],blend(col,(209,202,147),.50),1.54,.76,.71)
        if lo==0:
            d.stip(xy[0],(179,178,135),width[0]*.9,.85,.48,.60)

def bract(d,f):
    p=f.anchor;direction=unit(.7*f.axis+V(.84,.03,.30))
    end=p+direction*.11*f.size
    _,v=frame(direction)
    pts=quad(p,(p+end)/2+.031*v,end,np.linspace(0,1,12))
    outline=np.vstack([pts,quad(end,(p+end)/2-.008*v,p,np.linspace(0,1,12))])
    col=blend((64,88,82),(147,157,123),.31+.69*d.light(p))
    d.face(outline,col,.97,.52)
    if d.detail:d.mark(pts[:10],blend(col,(188,185,145),.39),.80,.87)

def tube(d,f):
    r=np.random.default_rng(f.seed+12);t=np.linspace(0,1,42)
    isbud=f.state=='bud';sp=f.spine(t)
    if isbud:sp+=t[:,None]*f.axis*f.length*.09
    xy=d.xy(sp);diff=np.gradient(xy,axis=0)
    nor=np.stack([-diff[:,1],diff[:,0]],axis=1);nor/=np.linalg.norm(nor,axis=1)[:,None]+1.e-10
    # Width is measured in the current projection, directly from the transverse diameter.
    e=d.xy(f.neck+f.a*.025)-d.xy(f.neck);e2=d.xy(f.neck+f.b*.025)-d.xy(f.neck)
    scale=max(np.linalg.norm(e),np.linalg.norm(e2))/.025
    if isbud:
        rad=f.size*(.004*(1-t)+.0235*np.sin(pi*t**1.28)**.66+.001)
    else:
        rad=f.size*(.011+.007*np.sin(t*pi*.82)+.019*t**4)
    width=rad*scale
    left=xy-nor*width[:,None];right=xy+nor*width[:,None]
    energy=float(d.light(f.neck))
    shade=blend((73,94,108),(154,164,134),energy)
    light=blend((133,151,152),(244,232,198),energy)
    if isbud:
        shade=blend(shade,(142,115,113),.21);light=blend(light,(216,175,156),.24)
    d.c.area(np.vstack([left,right[::-1]]),shade,1,.35)
    if not d.detail:return
    # Uneven broad strokes turn the tube, with a pale membrane over its longitudinal seam.
    for a,b,color in [(-.78,.35,blend(light,shade,.25)),(-.41,.43,light),(.49,.73,blend(shade,(107,133,120),.32))]:
        A=xy+nor*(width*(a+.08*np.sin(t*7)))[:,None]
        B=xy+nor*(width*(b+.06*np.sin(t*10)))[:,None]
        d.c.area(np.vstack((A,B[::-1])),color,.89,.65)
    for k in range(7):
        t0=r.integers(2,25);t1=min(40,t0+r.integers(6,24));v=r.uniform(-.86,.86)
        s=xy+nor*(width*v)[:,None]
        d.c.stroke(s[t0:t1],blend(light,(246,235,211),r.uniform(.2,.56)),r.uniform(.45,1.6),r.uniform(.45,.80),.75)
    if isbud:
        idx=slice(16,40);seam=xy+nor*((-.46+.93*t)*width)[:,None]
        d.c.stroke(seam[idx],blend(shade,(160,108,102),.40),.90,.80)
        d.c.stroke(left[25:38],light,1.1,.79)

def petal(d,f,surface,index):
    r=np.random.default_rng(f.seed*9+index)
    # Two slightly unequal lobes are built from the same curved petal surface.
    t=np.linspace(0,1,31)
    left=surface(t,-1.);right=surface(t,1.)
    outline=np.vstack((left,right[::-1]))
    center=surface(.56,0.)
    du=surface(.56+.01,0.)-surface(.56-.01,0.)
    dv=surface(.56,.1)-surface(.56,-.1);n=unit(np.cross(du,dv))
    if n@(EYE-center)<0:n=-n
    source=unit(LAMP-center);energy=d.light(center)
    lit=np.clip(.40+.59*max(0.,n@source)+.12*(n@UP),.32,1)
    rear=(f.axis@unit(EYE-f.neck))<-.16
    cold=blend((76,98,119),(150,165,174),lit)
    pearl=blend((160,163,156),(254,246,219),lit)
    tone=blend(cold,pearl,.12+.88*min(1,energy*1.16))
    if rear:tone=blend(tone,(159,160,157),.16)
    d.face(outline,tone,1,.30)
    if not d.detail:return
    # Base and one tucked edge stay cool. Powder is drawn lengthwise with the turn,
    # leaving a paper-coloured break between this petal and its neighbour.
    shadow=blend(tone,(87,110,127),.56 if energy>.1 else .40)
    bright=blend(tone,(255,249,225),.16+.78*energy)
    u=np.linspace(0,.70+r.uniform(-.12,.13),22)
    band1=surface(u,-.97+.14*u);band2=surface(u,.38-.95*u)
    d.face(np.vstack([band1,band2[::-1]]),shadow,.88,.55)
    # A short inner reflected plane and transverse raised lip make the flared throat
    # visible from the side as well as from within the open star.
    u=np.linspace(.025,.38,13)
    wed1=surface(u,-.68+.31*u)
    wed2=surface(u,.54-2.35*u)
    d.face(np.vstack((wed1,wed2[::-1])),blend(shadow,(123,126,116),.27),.77,.48)
    u=np.linspace(.15,1.,30)
    band1=surface(u,-.30+.20*np.sin(u*5));band2=surface(u,.70+.23*np.sin(u*4))
    d.face(np.vstack([band1,band2[::-1]]),bright,.82,.70)
    # One pressed broad mark on the projecting half, lifted before the soft edge.
    u=np.linspace(.33,.91,23)
    d.mark(surface(u,.46+.12*np.sin(pi*u)),bright,2.5+1.8*energy,.88,.48)
    for j in range(19):
        a=r.uniform(.05,.83);b=min(.99,a+r.uniform(.1,.60));u=np.linspace(a,b,15)
        v=r.uniform(-.99,.99);delta=r.uniform(-.16,.16)
        ribs=surface(u,v+delta*np.sin(u*pi))
        color=blend(shadow,tone,.17) if j%6==0 else blend(tone,bright,r.uniform(.56,1))
        d.mark(ribs,color,r.uniform(.39,1.8),r.uniform(.29,.82),r.uniform(.63,.92))
    if index%2==0 or lit>.67:
        u=np.linspace(.57+r.uniform(-.2,.1),.98,18)
        d.mark(surface(u,1.),bright,r.uniform(.95,1.65),.93,.59)
    if index%3==0:
        d.mark(surface(np.linspace(.12,.51,12),-.64),blend(shadow,(163,148,129),.20),.89,.75,.65)

def flower(d,f):
    bract(d,f);tube(d,f)
    if f.state=='bud':return
    # The throat lies between the far three and nearer three lobes of the perianth.
    petals=sorted(enumerate(f.petals),key=lambda p:d.cam.depth(p[1](.65,0.)),reverse=True)
    facing=f.axis@unit(EYE-f.neck)
    for j,(idx,surface) in enumerate(petals):
        if j==3 and facing>.01:
            circ=ring(f.neck+.006*f.axis,f.axis,.022*f.size)
            tone=blend((100,119,118),(161,158,116),.26+.74*d.light(f.neck))
            d.face(circ,tone,1,.44)
            if d.detail:
                small=ring(f.neck+.005*f.axis,f.axis,.014*f.size)
                d.face(small,blend(tone,(71,85,88),.46),.9,.56)
                for u,v in [(-.009,.004),(.007,-.005),(.006,.01)]:
                    p=f.neck+u*f.a+v*f.b;end=p+.016*f.axis
                    d.mark([p,end],(201,189,138),1.0,.95);d.stip(d.xy(end),(220,200,143),.89,.96,.45,.85)
        petal(d,f,surface,idx)

def bouquet(d):
    items=[]
    for i in range(len(TIPS)):
        for lo,hi in zip([0,.33,.53,.66,.79,.90],[.33,.53,.66,.79,.90,1.]):
            p=stalk(i,(lo+hi)*.5)
            items.append((d.cam.depth(p),stalk_part,(d,i,lo,hi)))
    for i,data in enumerate(d.leaves):
        p=bezier(*data[0],.5);items.append((d.cam.depth(p),leaf,(d,i)))
    for f in d.flora:
        items.append((d.cam.depth(f.spine(.70)),flower,(d,f)))
    for _,draw,args in sorted(items,key=lambda row:row[0],reverse=True):draw(*args)
