"""Branch systems of the dry shelf and the greener riparian margins."""
import math, random
import numpy as np
from land import curve
from paint import blend

def leaf(b,p,angle,length,width,base,edge,vein=False):
    u=np.array((math.cos(angle),math.sin(angle))); n=np.array((-u[1],u[0]))
    tip=p+u*length+n*width*.25
    points=[p,p+u*.37*length+n*.60*width,p+u*.67*length+n*.38*width,tip,
            p+u*.57*length-n*.48*width,p+u*.23*length-n*.45*width]
    b.loop(points,base,edge if width>2.9 else None,max(.4,min(.9,width*.13)))
    if vein: b.stroke([p+.2*width*u,p+.49*length*u,tip-.14*length*u],edge,.47)

def tuft(b,x,y,s,kind,rng,pal):
    o=np.array((x,y));ink=pal['ink']
    if kind=='agave':
        for j in sorted(range(9),key=lambda j:abs(j-4)):
            u=j/8; ang=-math.pi+.18+u*(math.pi-.37)+rng.uniform(-.08,.08)
            L=s*(.73+.40*math.sin(u*3.14))*rng.uniform(.72,1.1)
            leaf(b,o+np.array([(u-.5)*s*.2,0]),ang,L,max(1.4,.18*L),rng.choice(['#79855c','#67774f','#84916a']),ink,s>12)
    elif kind=='reeds':
        for j in range(6):
            dx=rng.uniform(-.54,.60)*s; height=s*rng.uniform(.50,1.10)
            start=o+[rng.uniform(-.16,.16)*s,0];tip=o+[dx,-height]
            b.stroke([start,start+[dx*.20,-height*.42],tip+[0,.08*height],tip],rng.choice(['#6e754b','#9b8652',ink]),rng.uniform(.6,1.1))
            if j%2==0:
                leaf(b,tip+[0,2],-1.1+rng.uniform(-.4,.2),height*.29,max(1.1,height*.058),'#aa7650',ink)
            else:
                leaf(b,start+[0,-height*.18],-2.5 if dx<0 else -.65,height*.68,height*.11,'#778651',ink)
    else:
        for j in range(3):
            dx=(j-1)*.28*s
            b.stroke([o+[dx*.18,0],o+[dx*.44,-.30*s],o+[dx,-s*rng.uniform(.48,.86)]],rng.choice([ink,'#876d42','#697149']),max(.6,.1*s))

def tree(b,x,y,s,seed,kind,pal,detail=True):
    rng=random.Random(seed+1977); ink=pal['ink'];p=np.array([x,y])
    sx=-1 if seed%2 else 1
    # Explicitly rooted branch paths, tuned for unequal crowns and a corkscrew crotch.
    if kind=='copal':
        limbs=[[(0,0),(-.045,-.22),(.015,-.38),(-.12,-.57),(-.21,-.69)],
               [(-.025,-.20),(.075,-.40),(.28,-.51),(.42,-.67)],
               [(-.072,-.49),(-.32,-.55),(-.46,-.73)],
               [(.052,-.37),(.13,-.57),(.11,-.75),(.23,-.93)],
               [(-.105,-.55),(-.11,-.78),(-.005,-.94)]]
    elif kind=='willow':
        limbs=[[(0,0),(.035,-.22),(.015,-.49),(.13,-.68),(.17,-.83)],
               [(.016,-.26),(-.125,-.47),(-.36,-.63),(-.43,-.80)],
               [(.065,-.56),(-.035,-.72),(-.12,-.96)],
               [(.03,-.47),(.27,-.57),(.47,-.69)],
               [(-.15,-.49),(-.25,-.71),(-.23,-.85)]]
    else:
        limbs=[[(0,0),(.04,-.27),(-.04,-.44),(-.23,-.65),(-.38,-.77)],
               [(.035,-.27),(.21,-.42),(.27,-.63),(.39,-.77)],
               [(.00,-.40),(.07,-.62),(-.02,-.89)],
               [(-.1,-.52),(-.28,-.56),(-.52,-.70)]]
    def point(q): return p+np.array((q[0]*s*sx,q[1]*s))
    tips=[]
    for i,l in enumerate(limbs):
        a=curve([point(v) for v in l],steps=9)
        if i==0:
            # widening at a root selects a bank-side planting place
            base=point([.01,-.12])
            for direction in [-1,1]:
                side=point([.14*direction,.008*rng.uniform(0,1)])
                b.stroke([side,point([.041*direction,-.025]),base],ink,max(1,.028*s),.84)
        grad=np.gradient(a,axis=0);normal=np.c_[-grad[:,1],grad[:,0]];normal/=np.maximum(.01,np.linalg.norm(normal,axis=1)[:,None])
        t=np.linspace(0,1,len(a));rad=(.005+(.041 if i==0 else .022)*(1-t)**1.5)*s
        b.shape(np.vstack((a+rad[:,None]*normal,(a-rad[:,None]*normal)[::-1])),ink)
        center=a+normal*rad[:,None]*.11
        b.shape(np.vstack((center+rad[:,None]*.58*normal,(center-rad[:,None]*.58*normal)[::-1])),'#aa8358' if kind=='copal' else '#947149')
        if s>45:b.line(a[4:-4]+normal[4:-4]*rad[4:-4,None]*.32,'#d6af76',max(.52,.007*s))
        tips.extend([(a[-1],i,1),(a[round(len(a)*.76)],i,.73)])
    for tip,i,f in tips:
        side= (-1 if (i%2) else 1)*sx
        for j in range(2 if f<.8 else 3):
            if kind=='copal': a=-math.pi*.54+rng.uniform(-.97,.93)
            else: a=-math.pi*.51+rng.uniform(-1.20,1.29)
            a+=(.21*side)
            ln=s*rng.uniform(.125,.27)*f; vec=np.array([math.cos(a),math.sin(a)]); n=np.array([-vec[1],vec[0]])
            end=tip+vec*ln; mid=tip+vec*.52*ln+n*ln*.10
            b.stroke([tip,mid,end],ink,max(.65,.014*s),.65)
            if not detail: b.loop([mid+[-.08*s,0],end+[0,-.06*s],end+[.10*s,0],mid+[0,.07*s]],pal['leaf']);continue
            if kind=='copal' and rng.random()<.32:
                for k in [0,1]:
                    t=.64+.24*k;off=tip+vec*ln*t+n*.054*s*(-1 if k else 1)
                    b.stroke([tip+vec*ln*(t-.16),off],ink,max(.5,.009*s))
                    b.loop([off+[-.016*s,0],off+[0,-.021*s],off+[.016*s,0],off+[0,.018*s]],'#b66944',ink,max(.35,s*.005))
                continue
            for k in range(3 if kind=='willow' else 4):
                t=.23+.23*k;stem=tip+vec*ln*t+n*math.sin(t*3.14)*ln*.09
                for sign in [-1,1]:
                    if kind=='willow':
                        # Stems bend under narrow leaves.
                        la=(.70 if sign==1 else 2.29)+rng.uniform(-.30,.28)
                        length=s*rng.uniform(.09,.20)*f
                        width=max(1.4,length*.23)
                    else:
                        la=a+sign*rng.uniform(.50,1.25);length=s*rng.uniform(.075,.128)*f
                        width=max(1.35,length*(.48 if kind=='fig' else .37))
                    c=rng.choice([pal['leaf'],'#657a4e','#768354','#8a8f57','#505f40'])
                    leaf(b,stem,la,length,width,c,ink,width>3 and k%2==0)

def cactus(b,x,y,s,seed,pal):
    rng=random.Random(seed); i=pal['ink']; o=np.array((x,y));g='#738053'
    for sign,dx,h in [(0,0,1),(-1,-.25,.72),(1,.21,.55),(-1,-.39,.47)]:
        a=curve([o+[0,-s*.05],o+[s*dx*.3,-s*.22],o+[s*dx,-s*.34],o+[s*dx,-s*h]])
        b.line(a,i,max(1.3,s*.10),.08);b.line(a,g,max(.9,s*.068),.12)
        if s>20:b.line(a+[-s*.012,0],'#b2a96c',max(.4,s*.014),.3)

def prickly_pear(b,x,y,s,seed,pal):
    rng=random.Random(seed)
    def cladode(basal,angle,L,half):
        u=np.array([math.cos(angle),math.sin(angle)]);n=np.array([-u[1],u[0]])
        p=basal
        points=[p,p+u*(.28*L)+n*.63*half,p+u*.65*L+n*half,p+u*.91*L+n*.78*half,p+u*L+n*.12*half,
                p+u*.87*L-n*.74*half,p+u*.59*L-n*half,p+u*.22*L-n*.47*half]
        b.loop(points,rng.choice(['#7e8658','#819167','#8c9162']),pal['ink'],max(.63,L*.055))
        for t,side in [(.35,.15),(.52,-.31),(.62,.32),(.82,-.13)]:
            q=p+u*(t*L)+n*(side*half)
            b.stroke([q-[.31,0],q+[.18,-.58],q+[.41,-.2]],'#686641',max(.43,L*.047),.25)
        return p+u*(.91*L)
    o=np.array([x,y])
    a=cladode(o,-1.47,s*.52,s*.12)
    l=cladode(a,-2.25,s*.42,s*.12)
    r=cladode(a,-.98,s*.51,s*.125)
    cladode(l,-1.58,s*.34,s*.095)
    cladode(r,-1.69,s*.40,s*.11)
    cladode(r,-.55,s*.32,s*.094)
