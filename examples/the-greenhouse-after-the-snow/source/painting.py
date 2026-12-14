"""Hand-painted forms and medium-scale observations for the final image."""
import math
import random
import numpy as np
from wax import mix
from scene import *
K=lambda a:np.array(a,dtype=float)
def bez(a,b,c,d,n=18):
    a,b,c,d=map(K,[a,b,c,d])
    return [(1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d for t in np.linspace(0,1,n)]
def smooth(points,n=6):
    p=list(map(K,points));out=[]
    for i in range(len(p)-1):
        a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(i+2,len(p)-1)]
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
    return out+[p[-1]]
def snow_country(s):
    # A far, bare shelterbelt broken by white fields, with a few recognizable willow stems.
    rr=random.Random(441);quiet=[(0,221),(86,215),(165,206),(247,202),(340,193),(455,189),(544,179),(679,183),(765,169),(900,155),(1000,146)]
    def band(top,bottom,c,pal,ang,u,d):
        s.patch(smooth(top)+smooth(bottom)[::-1],c,pal,ang,u,d)
    band(quiet,[(0,263),(180,244),(370,239),(570,221),(720,207),(1000,181)],'#a7b9cb',['#abbfcd','#92a8bf','#c0cbd4'],-6,26,.8)
    def tree(x,y,h,depth,slant,palette):
        p=K([x,y]);q=p+K([slant,-h])
        t=bez(p,p+[slant*.44,-h*.50],q+[-slant*.35,h*.20],q,7)
        s.line(t,rr.choice(palette),.52 if depth<3 else .84,.50)
        if depth==0:return
        for amount,sign in [(.43,-1),(.69,1),(.84,-1)]:
            node=t[round(amount*6)]; angle=rr.uniform(.36,.76)*sign
            tree(node[0],node[1],h*rr.uniform(.32,.53),depth-1,h*angle,palette)
    for x in [8,15,33,141,153,168,176,331,343,349,560,573,659,670,680,840,849,865,930,941,952]:
        y=np.interp(x,[p[0] for p in quiet],[p[1] for p in quiet])+rr.uniform(8,20)
        tree(x,y,rr.uniform(15,42),2,rr.uniform(-5,6),['#92a4ad','#a0aeb1','#91a3b1'])
    # Broad snow planes, crest lines and folded blue drifts.
    band([(0,251),(58,245),(129,241),(184,230),(237,227),(298,232),(373,224),(420,207),(495,200),(583,208),(640,203),(700,188),(805,184),(893,174),(1000,161)],
         [(0,353),(142,334),(290,301),(437,291),(600,270),(792,271),(1000,245)],'#d7dfe0',['#c5cfde','#eff0df','#b8c9d9','#d7deeb'],-10,28,.72)
    band([(0,280),(60,262),(109,258),(172,261),(229,261),(304,248),(376,239),(447,216),(497,210),(531,211)],
         [(0,324),(63,291),(124,281),(177,280),(231,274),(310,258),(385,245),(448,219),(499,214),(531,211)],'#a3b4cf',['#91a5c4','#b4c2d5','#bbcad9'],-14,28,.70)
    band([(0,330),(74,309),(166,298),(261,309),(344,295),(434,269),(516,258),(632,258),(724,248),(834,230),(931,223),(1000,211)],
         [(0,447),(152,425),(318,416),(475,407),(630,397),(816,385),(1000,367)],'#e0e3df',['#c4d1dc','#eae8df','#b8c7d9'],-15,32,.62)
    # Exposed dry stalks at the far edge; bury the feet in the crests.
    for x,y,h in [(85,266,25),(77,267,16),(94,267,17),(246,260,14),(251,260,13),(327,250,16),(715,235,23),(729,233,15),(892,218,24),(903,216,20)]:
        stem=bez([x,y],[x-1,y-h*.22],[x+1,y-h*.72],[x-3,y-h],8)
        s.line(stem,'#899aa5',.9,.61)
        for i,side in [(3,1),(5,-1)]:
            a=stem[i];s.line([a,a+[side*3,-2.5],a+[side*5,-5.4]],'#9aabb1',.62,.5)
def frost(s,cam):
    # Ferns grow from glazing stops at the cold corners, leaving clear central glass.
    r=random.Random(1827); pr=cam.project
    for x in [-3.3,-2.19,-1.07,1.1,2.24]:
        for dx in [-1,1]:
            if (x< -3.29 and dx<0) or r.random()<.19:continue
            for j in range(r.randint(3,7)):
                bx=x+dx*r.uniform(.065,.23);by=8.35; bz=.515
                wide=dx*r.uniform(.09,.26); high=r.uniform(.12,.49)
                q=bez([bx,by,bz],[bx+.01,by,bz+high*.37],[bx+wide*.78,by,bz+high*.73],[bx+wide,by,bz+high],10)
                s.line(pr(q),'#d9e2dd',1.0,.5)
                for k,node in enumerate(q[2:8]):
                    f=k/7;arm=high*(1-f)*.22
                    for side in [-1,1]:
                        end=node+K([side*arm*.60,0,arm*.70]);s.line(pr([node,end]),'#d8e1e0',.66,.4)
def roof_strokes(s,cam):
    rr=random.Random(759);pr=cam.project
    for side in [-1,1]:
        for j in range(1,len(BAYS)-1):
            a,b=BAYS[j:j+2]
            for _ in range(24 if side==1 else 17):
                x0=side*rr.uniform(.22,3.18);y0=rr.uniform(a+.04,b-.04)
                if side<0 and j==OPEN_BAY and -2.62<x0<-.58:continue
                extent=rr.uniform(.1,.5)*side;edge=[]
                for k in range(5):
                    t=k/4;x=x0+extent*t;y=y0+math.sin(t*math.pi)*.026
                    edge.append((x,y,roof(x)+.008))
                c=rr.choice(['#d1dbe0','#eff0de','#abbed1','#c7c8d8','#f3ead8'])
                s.line(pr(edge),c,rr.uniform(.55,2.1),rr.uniform(.35,.7))
def boards(s,cam,front,back,left,right,z):
    rr=random.Random(4926);pr=cam.project
    # Three long boards acquire separations, lifted fibres and parallel grain across x.
    for y in np.linspace(front+.44,back-.17,4):
        s.line(pr([(left,y,z+.007),(right,y,z+.007)]),'#6f6356',1.4)
        s.line(pr([(left,y+.011,z+.008),(right,y+.011,z+.008)]),'#b09971',.8)
    for i in range(55):
        x=rr.uniform(left+.02,right-.2);y=rr.uniform(front+.025,back-.025);le=min(right-x,rr.uniform(.08,.53));amp=rr.uniform(.002,.012)
        v=[(x+le*t,y+math.sin(math.pi*2*t)*amp,z+.009) for t in np.linspace(0,1,9)]
        s.line(pr(v),rr.choice(['#9c846a','#ac9475','#756f65','#ad9171']),rr.uniform(.43,1.05),.61)
    for x in [left+.18,right-.18]:
        for y in np.linspace(front+.2,back-.13,5):
            p=pr([(x,y,z+.01)])[0];s.line([p,p+[1.4,.05]],'#665951',1.85,.9)
    # Housed brace and bolt heads describe how the bench takes its load.
    for x in [left+.12,right-.14]:
        a=pr([(x,front+.08,z-.105)])[0]
        s.line([a-[1,.7],a+[1,.7]],'#b59579',2,.8)
def soil(s,cam,x,y,z,radius):
    rr=random.Random(395+round(x*131));pr=cam.project
    for j in range(71):
        a=rr.random()*2*math.pi;dist=math.sqrt(rr.random())*radius*.82
        px=x+dist*math.cos(a);py=y+dist*math.sin(a)
        l=rr.uniform(.006,.023)
        s.line(pr([(px,py,z),(px+l,py+l*.4,z+.002)]),rr.choice(['#63503d','#8d7356','#352f31','#9a7961']),rr.uniform(.6,1.7),.77)
def formal_pot(s,cam,x,y,r,ht,kind,z,polish):
    pr=cam.project;eye=unit(K([cam.pos[0]-x,cam.pos[1]-y,0]));v=K([-eye[1],eye[0],0]);center=K([x,y,z])
    rr=random.Random(521+kind*199)
    def surface(a,h,mult=1):
        rad=r*(.71+.29*h/ht)*mult
        return center+(v*math.sin(a)+eye*math.cos(a))*rad+[0,0,h]
    def strip(a0,a1,h0,h1,c,pal,d=.55):
        ts=np.linspace(a0,a1,11)
        p=[surface(a,h0) for a in ts]+[surface(a,h1) for a in ts[::-1]]
        s.patch(pr(p),c,pal,76,12,d,.77)
    def rim(h,rad,ang0=-math.pi,ang1=math.pi):
        return [center+(v*math.sin(t)+eye*math.cos(t))*rad+[0,0,h] for t in np.linspace(ang0,ang1,64)]
    # Warm side meets a cool violet belly; paint the entire sentry of the curved clay.
    for i in range(34):
        a0=-math.pi/2+math.pi*i/34;a1=a0+math.pi/34+.002
        normal=v*math.sin((a0+a1)/2)+eye*math.cos((a0+a1)/2)
        illumination=max(0,normal@unit(-SUN))
        dark='#915c59' if kind else '#8e6862';light='#eaa163' if kind else '#c8997f'
        col=mix(dark,light,clamp01(illumination*1.22+.10*math.sin(a0*2)))
        strip(a0,a1,.015,ht,col,[mix(col,'#954645',.45),mix(col,'#ffc58a',.38)],.62)
    # Long irregular curved sweeps are tied to the wheel-thrown pot, not each facet.
    for j in range(105 if kind==1 else 52):
        a=rr.uniform(-1.48,1.49);h0=rr.uniform(.035,ht*.80);length=rr.uniform(.02,ht*.29)
        a1=a+rr.uniform(-.085,.085)
        q=[surface(a+(a1-a)*t+math.sin(t*math.pi)*.018,h0+length*t,1.002) for t in np.linspace(0,1,8)]
        normal=v*math.sin(a)+eye*math.cos(a);sun=max(0,normal@unit(-SUN))
        dark=rr.choice(['#ab6860','#80575c','#976664']);c=mix(dark,rr.choice(['#e6a172','#f6b57d','#d58b65']),sun)
        s.line(pr(q),c,rr.uniform(.5,1.75),rr.uniform(.44,.89))
    for hh in [.083,.117,ht*.61,ht*.66]:
        for j in range(3):
            a=rr.uniform(-1.45,.9);a1=min(1.56,a+rr.uniform(.18,.76))
            q=[surface(i,hh+.003*math.sin(i*7),1.003) for i in np.linspace(a,a1,16)]
            s.line(pr(q),'#ac7769',rr.uniform(.47,.8),.67)
    # Front rolled collar; ochre upper ledge, cooler interior wall and the bed of soil.
    edge=rim(ht-.072,r*1.045,-math.pi/2,math.pi/2)
    top=rim(ht+.033,r*1.065,-math.pi/2,math.pi/2)
    s.patch(pr(edge+top[::-1]),'#bf7756',['#ed9b65','#aa6956','#d39266'],4,10,.90,.81)
    s.line(pr(edge),'#88594e',1.15,.84)
    s.fill(pr(rim(ht+.033,r*1.065)),'#df9c71',.8)
    s.fill(pr(rim(ht+.034,r*.88)),'#664b49',.9)
    s.fill(pr(rim(ht+.037,r*.81)),'#483d36',.9)
    s.line(pr(rim(ht+.039,r*.982,-1.2,1.19)),'#f5be87',1.23,.8)
    soil(s,cam,x,y,z+ht+.041,r)
    if not kind:return
    root=pr([(x,y,z+ht+.054)])[0]
    # World-to-picture scale at the plant's depth controls all brush widths and axes.
    ratio=np.linalg.norm(pr([(x,y,z+ht+.45)])[0]-root)/.40
    factor=ratio*(1 if kind==1 else .52)
    def shift(pt):return root+K(pt)*factor
    def plantline(q,c,w):s.line([shift(p) for p in q],c,w,.84)
    def leaf(a,b,c,d,width,cols,hand):
        spine=bez(a,b,c,d,24); edge1=[];edge2=[];ribs=[]
        for i,node in enumerate(spine):
            t=i/(len(spine)-1);tan=spine[min(i+1,len(spine)-1)]-spine[max(0,i-1)];n=unit(K([-tan[1],tan[0]]))
            profile=math.sin(t*math.pi)**.69*(.65+.55*t)
            wave=1+.085*math.sin(5.7*math.pi*t+hand)
            edge1.append(node+n*width*profile*wave)
            edge2.append(node-n*width*profile*(.67+.16*math.sin(t*5)))
            if i in [5,9,13,17] and kind==1:
                ribs.append((node,edge1[-1],edge2[-1],tan))
        ang=math.degrees(math.atan2(d[1]-a[1],d[0]-a[0]))
        s.patch([shift(p) for p in edge1+edge2[::-1]],cols[0],[cols[1],cols[2],cols[3]],ang,8,.75,.84)
        s.patch([shift(p) for p in spine+edge2[::-1]],cols[2],[cols[0],cols[1]],ang+13,7,.58,.78)
        plantline(spine[2:-2],cols[3],1.25 if kind==1 else .78)
        for node,e1,e2,tan in ribs:
            dest=e1*.78+node*.22+tan*1.35
            plantline(bez(node,node+tan*1.1,dest-tan*.28,dest,6),mix(cols[0],cols[3],.56),.7)
    deep=['#417739','#62933c','#3e7150','#96ad44']
    green=['#79a834','#b3c74d','#488844','#c7ce53'];lime=['#adbe38','#cdce54','#6c9f36','#e0d359']
    plantline(bez([0,0],[-.014,-.10],[-.065,-.20],[-.037,-.35],16),'#526d35',2.6)
    plantline(bez([.008,0],[-.026,-.15],[-.021,-.24],[-.037,-.351],17),'#abb445',1.03)
    if kind==1:
        leaves=[([-.021,-.13],[-.13,-.31],[-.29,-.22],[-.40,-.266],.079,deep,-1),
                ([-.038,-.295],[-.09,-.41],[-.195,-.45],[-.205,-.51],.069,green,1),
                ([-.035,-.338],[.043,-.45],[.073,-.48],[.11,-.55],.073,lime,-1),
                ([-.022,-.185],[.101,-.30],[.245,-.28],[.305,-.34],.093,green,1),
                ([.008,-.065],[.108,-.12],[.164,-.10],[.20,-.106],.047,deep,1)]
    else:
        leaves=[([-.034,-.16],[-.13,-.33],[-.23,-.37],[-.31,-.38],.10,green,-1),([-.035,-.23],[.03,-.32],[.16,-.32],[.24,-.36],.10,lime,1)]
    for idx,(a,b,c,d,w,col,hand) in enumerate(leaves):
        a,b,c,d=map(K,[a,b,c,d])
        stalk=blend_local(a,b,.32)
        plantline([a,stalk],mix(col[0],'#6c7932',.55),1.85)
        leaf(stalk,b,c,d,w,col,hand)
    if kind==1:
        leaf(K([-.038,-.31]),K([-.059,-.36]),K([-.073,-.41]),K([-.054,-.444]),.025,lime,-1)
def blend_local(a,b,t):return a*(1-t)+b*t
def clamp01(t):return max(0,min(1,t))
