"""Insulated walls, evaporator, pails, shelving and the emergency torch."""
import numpy as np
from PIL import Image
from math import sin,cos,pi
from scene import *
from chalk import blend,unit,bezier,quad

def wall(d):
    c=d.c;r=d.rng
    # Large, uneven charcoal scumbles pressed into the blue paper.
    w,h=c.w,c.h;y,x=np.mgrid[0:h,0:w];x=x/w;y=y/h
    cool=np.exp(-((x-.37)/.48)**2-((y-.38)/.48)**2)
    weight=np.clip(.22+.28*y+.22*(1-cool)+.077*c.mottle,0,1)
    c.rgb+=(np.array([13,20,36])-c.rgb)*weight[:,:,None]
    # A thin, rubbed patch of cool pastel behind the bouquet separates its silhouette.
    cloud=np.exp(-((x-.48)/.42)**2-((y-.17)/.30)**2)
    c.rgb+=cloud[:,:,None]*np.array([1.3,4.1,5.2])
    if d.detail:
        for k in range(335):
            x,y=r.uniform(-80,FRAME_W+20),r.uniform(-70,510)
            length=r.uniform(9,130);direction=r.choice([-.53,.33,1.39])
            vec=V(cos(direction),sin(direction))*length
            col=r.choice([[91,116,128],[79,102,105],[26,38,52],[120,129,134],[40,54,65]])
            c.stroke([V(x,y),V(x,y)+vec],col,r.uniform(1.3,15),r.uniform(.03,.14),.95)
    for x in [-3.86,-2.7,-1.76,-.48,.77,2.07,3.32,4.57]:
        p=V(x,1.85,-.47);q=V(x,1.85,3.1)
        d.line([p,q],(17,29,39),2.4,.66)
        d.mark([p+V(.013,0,0),q+V(.013,0,0)],(109,130,137),1.4,.46)
    floor=[V(-4,-4,BOTTOM),V(7,-4,BOTTOM),V(7,1.84,BOTTOM),V(-4,1.84,BOTTOM)]
    d.face(floor,(29,40,51),.93,.35)
    d.mark([floor[-1]+UP*.023,floor[-2]+UP*.023],(101,115,120),3,.46)
    for x in [-2.9,-1.3,.15,1.63,3.04]:
        d.line([V(x,-3,BOTTOM),V(x,1.84,BOTTOM)],(18,33,43),2,.65)
    for y in [-1.4,.1,1.55]:
        d.line([V(-4,y,BOTTOM),V(4,y,BOTTOM)],(64,75,81),1.3,.48)
    if d.detail:
        for _ in range(240):
            x,y=r.uniform(-2.6,3.5),r.uniform(-1.8,1.72)
            p=V(x,y,BOTTOM);v=V(r.uniform(.025,.39),r.uniform(-.02,.055),0)
            d.mark([p,p+v],r.choice([[110,131,133],[79,102,109],[13,31,39]]),r.uniform(.5,3.8),r.uniform(.12,.38),.85)
        # Condensed streaks on the metal panel just under the refrigeration unit.
        for i in range(100):
            x=r.normal(-1.13,.53) if i<74 else r.uniform(-2.,2.45)
            z=r.uniform(.31,1.61);p=V(x,1.84,z)
            size=r.uniform(.36,1.57)*(1.4 if i%13==0 else 1)
            d.bead(d.xy(p),size,.10,r.uniform(3,18) if i%4==0 else 0)
    cooler(d)

def cooler(d):
    # Two covered fans behind a partly cropped, low-contrast evaporator grille.
    x0,x1=-2.37,-.64;z0,z1=1.44,2.04;y=1.57
    front=[V(x0,y,z0),V(x1,y,z0),V(x1,y,z1),V(x0,y,z1)]
    d.face([p+V(.025,.12,-.055) for p in front],(18,29,39),.86)
    d.face([front[0],front[1],front[1]+V(0,.18,-.05),front[0]+V(0,.18,-.05)],(26,39,49))
    d.face(front,(57,71,81),.89,.62)
    d.mark(front[:2],(133,150,153),2.4,.55)
    inner=[V(x0+.06,y-.003,z0+.075),V(x1-.06,y-.003,z0+.075),V(x1-.06,y-.003,z1-.06),V(x0+.06,y-.003,z1-.06)]
    d.face(inner,(23,37,47))
    for x in [-1.88,-1.14]:
        a=V(x,y-.011,z0+.30)
        for j in range(5):
            theta=j*2*pi/5
            u=V(cos(theta),0,sin(theta));v=V(-sin(theta),0,cos(theta))
            pts=list(quad(a+u*.035,a+v*.025+u*.23,a+v*.08+u*.19,np.linspace(0,1,15)))+list(quad(a+v*.08+u*.19,a+v*.14+u*.06,a+u*.035,np.linspace(0,1,15)))
            d.face(pts,(55,71,77),.79)
        for rad in [.038,.143,.205,.218]:
            ell=ring(a,V(0,1,0),rad)
            d.line(ell,(65,81,88),1.0,.75)
        for j in range(4):
            theta=j*pi/2+.38;v=V(cos(theta),0,sin(theta))
            d.mark([a+v*.032,a+v*.206],(95,102,105),1.1,.61)
    for i in range(10):
        p=inner[0]+UP*(.031+i*.046)
        d.line([p,p+V(x1-x0-.12,0,0)],(67,83,90),1.3,.79,.53)
    if d.detail:
        r=d.rng
        for _ in range(74):
            x=r.uniform(x0+.02,x1-.016);z=r.uniform(z0,z0+.074)
            d.mark([V(x,y-.012,z),V(x+r.uniform(.02,.09),y-.012,z+.003)],(131,148,153),r.uniform(.8,2),r.uniform(.15,.47))
        for xx in [x0+.035,x1-.036]:
            for zz in [z0+.04,z1-.04]:
                d.stip(d.xy(V(xx,y-.014,zz)),(20,35,44),1.7)
        pipe=bezier(V(x1+.035,y,z0+.13),V(x1+.23,y,z0+.11),V(x1+.15,y,z0-.15),V(x1+.15,1.84,z0-.16),np.linspace(0,1,39))
        d.line(pipe,(22,32,43),6,.82);d.mark(pipe+UP*.011,(101,111,111),1.8,.70)

def strut(d,p,q,w=7,rust=False):
    d.line([p,q],(23,33,41),w,.99,.25)
    offset=V(.004,0,.012)
    d.mark([p+offset,q+offset],(100,116,120),max(.8,w*.17),.68,.59)
    if d.detail and rust:
        for _ in range(12):
            s=d.rng.random();piece=blend(p,q,s)
            d.mark([piece,blend(p,q,min(1,s+d.rng.uniform(.008,.05)))],(127,111,93),w*.33,d.rng.uniform(.39,.70),.7)

def shelf(d):
    x0,y0,z=RACK;x1,y1=RACK_END
    for x in [x0,x1]:
        strut(d,V(x,y1,BOTTOM),V(x,y1,z),8)
    for level in [-.03,z]:
        surface=[V(x0,y0,level),V(x1,y0,level),V(x1,y1,level),V(x0,y1,level)]
        d.face(surface, (34,48,58) if level>0 else (26,39,48),.93,.50)
        d.c.clip=d.c.bounds_mask(d.xy(surface))
        if d.detail:
            for k in range(130):
                x=d.rng.uniform(x0,x1);y=d.rng.uniform(y0,y1)
                p=V(x,y,level)
                d.mark([p,p+V(d.rng.uniform(.015,.22),.007,0)],(125,144,147),d.rng.uniform(.6,2.1),d.rng.uniform(.10,.24),.8)
        d.c.clip=None
        for y in [y0+.016,y1-.02]:
            strut(d,V(x0,y,level+.004),V(x1,y,level+.004),6.6,True)
        for j,x in enumerate(np.arange(x0+.11,x1,.135)):
            a=V(x,y0+.028,level+.007);b=V(x,y1,level+.007)
            d.line([a,b],(20,34,43),3.2,.82)
            d.mark([a+V(.007,0,.004),b+V(.007,0,.004)],(81,99,107),1.35,.56)
        strut(d,V(x0,y0,level),V(x0,y1,level),8.0,True)
        front=[surface[0],surface[1],surface[1]-UP*.064,surface[0]-UP*.064]
        d.face(front,(26,37,45),.99,.40)
        d.mark(front[:2],(108,122,122),2.1,.83)
        if level>0:
            # Project the low leaves and raceme outlines along light rays to the shelf.
            outlines=[]
            for leaf in d.leaves:
                p,m,q=leaf_sections(leaf,np.linspace(0,1,23));outlines.append(np.vstack([p,q[::-1]]))
            for flower in d.flora:
                outlines.append(np.array([flower.anchor,flower.neck+.032*flower.a,flower.neck-.032*flower.a]))
            d.flat_shadow(outlines,level+.008,(x0,x1,y0,y1))
    for x in [x0,x1]:
        p=V(x,y0,BOTTOM);q=V(x,y0,z)
        d.face([p,p+V(.064,0,0),q+V(.064,0,0),q],(31,45,52))
        strut(d,p,q,5.2,True)
        for zz in np.arange(BOTTOM+.07,z-.016,.111):
            a=V(x+.035,y0-.003,zz)
            d.line([a,a+UP*.036],(14,26,34),2.6,.94,.28)
        strut(d,V(x,y0,z-.24),V(x,y0+.32,z-.033),4)
    if d.detail:
        for x in np.arange(x0+.06,2.8,.44):
            p=d.xy(V(x,y0-.002,z-.033));d.stip(p,(12,26,34),1.55);d.stip(p+[-.46,-.51],(129,145,145),.64)
        for _ in range(75):
            x=d.rng.uniform(x0,2.6);y=d.rng.uniform(y0,y0+.45);p=V(x,y,z+.01)
            d.bead(d.xy(p),d.rng.uniform(.43,1.36),d.light(p)*.70)

def metal_pail(d,cx,cy,z,r,height,main=False):
    col_dark=V(29,43,53) if main else V(32,44,54)
    col_mid=V(100,118,125) if main else V(76,92,100)
    z0=z-height
    # Draw far panels first; the near panels occlude them on the body.
    theta=np.linspace(0,2*pi,97)
    def shell(a,t):
        rad=r*(.735+.265*t)
        return V(cx+cos(a)*rad,cy+sin(a)*rad,z0+height*t)
    panels=sorted(range(96),key=lambda j:d.cam.depth(shell(theta[j],.5)),reverse=True)
    def value(a):
        shining=(.30+.24*cos(a+2.45)+.20*cos(a*3+.8)+.11*cos(a*6+1))
        return np.clip(shining,0,1)
    for j in panels:
        a,b=theta[j:j+2];m=(a+b)/2
        col=blend(col_dark,col_mid,value(m))
        d.face([shell(a,0),shell(b,0),shell(b,1),shell(a,1)],col,1,.17 if main else .31)
    front=math.atan2(EYE[1]-cy,EYE[0]-cx)
    if d.detail:
        rgen=d.rng
        # Side rub follows the pail taper; long, soft fields precede its scratches.
        if main:
            for i in range(45):
                a=front+rgen.uniform(-1.48,1.48);w=rgen.uniform(.05,.23)
                v=rgen.uniform(.03,.70);v2=min(.97,v+rgen.uniform(.18,.63))
                path=[shell(a,v),shell(a+w,v+.011),shell(a+w*.84,v2),shell(a+.007,v2-.024)]
                col=rgen.choice([[91,113,128],[53,73,90],[111,123,124],[72,85,89],[32,47,63]])
                d.face(path,col,rgen.uniform(.16,.39),.84)
        for k in range(300 if main else 63):
            a=front+rgen.uniform(-1.51,1.51);t=rgen.random()
            p=shell(a,t);length=rgen.uniform(.01,.23)
            col=rgen.choice([[145,155,152],[174,174,159],[63,74,90],[30,43,53],[125,138,145]])
            d.mark([p,shell(a+rgen.normal(0,.012),min(.995,t+length))],col,rgen.uniform(.6,4.6) if k%6 else rgen.uniform(5,10),rgen.uniform(.10,.40),.84)
        for tz in ([.055,.11,.57,.90,.945] if main else [.07,.91]):
            a=front-pi/2+.05;b=front+pi/2-.05
            line=[shell(k,tz) for k in np.linspace(a,b,86)]
            d.line(line,(33,47,57),2,.66)
            d.mark(np.asarray(line)+UP*.008,(133,144,143),2.4,.67)
        for k in range(145 if main else 15):
            a=front+rgen.uniform(-1.43,1.44);t=rgen.uniform(.07,.97)
            if main and k<56:t=rgen.uniform(.68,.96)
            p=shell(a,t);size=rgen.uniform(.46,1.24)*(1.85 if k%13==0 and main else .95)
            d.bead(d.xy(p),size,.22+.56*d.light(p),rgen.uniform(2,9) if main and k%8==0 else 0)
    # Rolled mouth, inward taper and the level black-green ellipse of the water.
    lip=horizontal_ring(cx,cy,z,r);d.face(lip,(30,45,52),1,.18)
    inner=horizontal_ring(cx,cy,z-.013,r*.947)
    d.face(inner,(19,35,42),1,.33)
    d.c.clip=d.c.bounds_mask(d.xy(inner))
    water=horizontal_ring(cx,cy,z-.115*height,r*.949)
    d.face(water,(34,53,58),.96,.52)
    for k in range(5 if main else 2):
        d.mark(horizontal_ring(cx+.008*k,cy,z-.115*height,r*(.88-.022*k),2.93+.4*k,4.15+.24*k,n=26),(111,136,137),1.5,.51)
    d.c.clip=None
    d.line(lip,(36,49,54),4 if main else 2.7,.98,.27)
    for a,b,col,w in [(0,2.40,(128,143,143),2.7),(2.46,4.6,(154,165,159),3),(4.73,6.28,(99,119,123),2.2)]:
        d.mark(horizontal_ring(cx,cy,z+.007,r,a,b),col,w if main else w*.65,.82)
    if main:
        left=shell(front-1.12,.86);right=shell(front+1.20,.86)
        # Hanging galvanized bail follows the body forward and down.
        handle=bezier(left,left+V(-.13,-.30,-.86),right+V(-.05,-.31,-.80),right,np.linspace(0,1,64))
        d.line(handle,(22,34,42),3.6,.94,.39)
        d.mark(handle[4:42]+UP*.004,(135,145,143),1.65,.80)
        for point in [left,right]:
            xy=d.xy(point);d.stip(xy,(43,55,58),3.7,.97);d.stip(xy+[-.7,-.8],(147,154,146),1.55)
        if d.detail:
            # Creased florist's inventory tag hanging from the bail lug.
            px=d.xy(left);tag=px+np.array([[7,9],[30,5],[38,28],[13,33]])
            d.c.line([px,px+[-2,7],tag[0]+[4,2],px+[1,1]],(146,138,113),.85,.71)
            d.c.area(tag,(147,137,109),.90,.62);d.c.stroke(tag[2:4],(202,186,145),1.4,.81)
            for shift,ln in [(10,12),(14,9),(18,15)]:
                p=tag[0]+[5,shift-5];d.c.stroke([p,p+[ln,-2]],(67,74,66),.89,.84)

def crate(d):
    x0,x1,y0,y1,z=CRATE_TOP
    top=[V(x0,y0,z),V(x1,y0,z),V(x1,y1,z),V(x0,y1,z)]
    d.solid([top[1],top[2],top[2]-UP*.78,top[1]-UP*.78],(28,39,45))
    d.solid([top[0],top[1],top[1]-UP*.82,top[0]-UP*.82],(31,42,48))
    d.solid(top,(38,48,53))
    d.face([top[1],top[2],top[2]-UP*.78,top[1]-UP*.78],(28,39,46),1,.35)
    d.face([top[0],top[1],top[1]-UP*.82,top[0]-UP*.82],(32,43,49),1,.36)
    d.face(top,(39,51,55),.98,.47)
    for y in np.linspace(y0+.03,y1-.025,5):
        d.line([V(x0,y,z+.002),V(x1,y,z+.002)],(23,37,43),2.1,.85)
    if d.detail:
        d.c.clip=d.c.bounds_mask(d.xy(top))
        for i in range(120):
            x=d.rng.uniform(x0,x1);y=d.rng.uniform(y0,y1);p=V(x,y,z+.003)
            d.mark([p,p+V(d.rng.uniform(.02,.32),.004,0)],(113,118,108),d.rng.uniform(.4,1.9),d.rng.uniform(.12,.37),.79)
        d.c.clip=None
        for v in [.2,.42,.67]:
            d.line([top[1]-UP*v,top[2]-UP*v],(16,29,38),2.5,.85)
    d.mark(top[:2],(101,112,108),2.1,.65)

def atmosphere(d):
    # Integrate luminous chalk veil along sight rays, stopped at actual pail, shelf,
    # wall and floor intersections. Geometry and the emitter are shared with local light.
    c=d.c;sw=512;sh=round(sw*FRAME_H/FRAME_W)
    ray=d.cam.view_rays(sw,sh)
    end=np.full((sh,sw),13.)
    for dim,value in [(2,BOTTOM),(1,1.84)]:
        t=(value-EYE[dim])/(ray[:,:,dim]+1e-10);end=np.minimum(end,np.where(t>0,t,15))
    rack_top=(RACK[0],RACK_END[0],RACK[1],RACK_END[1])
    for z,box in [(RACK[2],rack_top),(CRATE_TOP[4],CRATE_TOP[:4])]:
        t=(z-EYE[2])/ray[:,:,2];p=EYE+ray*t[:,:,None];x0,x1,y0,y1=box
        valid=(p[:,:,0]>x0)&(p[:,:,0]<x1)&(p[:,:,1]>y0)&(p[:,:,1]<y1)
        end=np.minimum(end,np.where(valid,t,15.))
    cx,cy,z,r=BUCKET
    aa=ray[:,:,0]**2+ray[:,:,1]**2;bb=2*(ray[:,:,0]*(EYE[0]-cx)+ray[:,:,1]*(EYE[1]-cy))
    cc=(EYE[0]-cx)**2+(EYE[1]-cy)**2-r*r
    disc=bb*bb-4*aa*cc;t=(-bb-np.sqrt(np.maximum(0,disc)))/(2*aa)
    zz=EYE[2]+ray[:,:,2]*t
    end=np.minimum(end,np.where((disc>0)&(zz<z)&(zz>BOTTOM),t,15.))
    depth=np.zeros((sh,sw))
    for step in np.linspace(3.1,9.4,104):
        p=EYE+ray*step;v=p-LAMP;axial=v@LIGHT_DIR
        radius=np.linalg.norm(v-axial[:,:,None]*LIGHT_DIR,axis=2)
        spread=.045+np.maximum(0,axial)*d.par['beam_spread']*.85
        # The short path near the lens still scatters strongly: the intensity
        # there is higher than in the broadened distant cross section.
        distance=np.maximum(0,axial)
        core=np.exp(-1.5*(radius/spread)**4)
        spill=.22*np.exp(-1.8*(radius/(spread*1.52))**2)
        strength=(core+spill)*np.exp(-distance*.33)*np.clip(axial/.024,0,1)/(.18+distance)**1.13
        depth+=strength*(step<=end)*.061
    field=np.asarray(Image.fromarray(depth.astype('float32')).resize((c.w,c.h),Image.Resampling.BICUBIC))
    amount=field*(.91+.16*c.mottle)
    c.rgb+=amount[:,:,None]*np.array([178,183,147])*d.par['beam_strength']

def torch(d):
    # Rubberized body, three stepped metal collars, a warm lens and a wrist strap.
    axis=LIGHT_DIR;u,v=frame(axis)
    parts=[(-.46,.039),(-.444,.050),(-.395,.052),(-.38,.046),(-.185,.046),(-.154,.049),(-.088,.076),(-.025,.079),(0,.071)]
    uphi=unit(UP-axis*(UP@axis))
    for k,((t0,r0),(t1,r1)) in enumerate(zip(parts,parts[1:])):
        col=V(45,55,58) if k not in [2,3] else V(88,83,68)
        n=35
        cells=sorted(range(n),key=lambda j:d.cam.depth(LAMP+axis*t0+(cos(2*pi*j/n)*u+sin(2*pi*j/n)*v)*r0),reverse=True)
        for j in cells:
            a,b=j*2*pi/n,(j+1)*2*pi/n
            na=cos(a)*u+sin(a)*v;nb=cos(b)*u+sin(b)*v
            amt=max(0,na@uphi)*.48
            d.face([LAMP+axis*t0+r0*na,LAMP+axis*t1+r1*na,LAMP+axis*t1+r1*nb,LAMP+axis*t0+r0*nb],blend(col*.65,col+[45,52,50],amt),1,.28)
    for t,r in [(-.437,.05),(-.40,.054),(-.174,.051),(-.086,.076),(-.055,.08),(-.031,.08)]:
        ell=ring(LAMP+axis*t,axis,r)
        d.line(ell,(27,36,40),1.3,.81);d.mark(ell[9:28],(165,175,162),1.4,.89)
    glass=ring(LAMP+axis*.002,axis,.069)
    d.face(glass,(184,206,186),.95,.42)
    d.mark(glass[12:43],(254,245,202),2.2,.98,.39)
    if d.detail:
        for t in np.linspace(-.38,-.197,12):
            ell=ring(LAMP+axis*t,axis,.0475);d.mark(ell[2:26],(115,117,96),1.07,.64)
        switch=LAMP-axis*.21+uphi*.047
        d.mark([switch-axis*.024,switch+axis*.024],(21,33,38),4.1,.96)
        d.mark([switch-axis*.018+UP*.006,switch+axis*.012+UP*.006],(131,133,120),1.5,.80)
        p=LAMP-axis*.447;curve=bezier(p,p+V(-.11,-.21,-.04),p+V(-.40,-.24,-.06),p+V(-.29,-.06,-.06),np.linspace(0,1,31))
        curve2=quad(curve[-1],p+V(-.01,-.04,-.14),p,np.linspace(0,1,20))
        d.line(np.vstack([curve,curve2]),(22,33,40),2.8,.92);d.mark(curve[6:29],(101,111,111),.9,.69)
