"""Native drawing of a winter greenhouse. All shapes use metres or a 1000-unit artboard."""
import argparse,json,math,random
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scene import *
from wax import Sheet,mix
K=lambda a: np.array(a,dtype=float)
def clamp(x): return max(0,min(1,x))
def blend(a,b,t):return np.asarray(a)*(1-t)+np.asarray(b)*t
def ring(x,y,z,r,n=32):
    t=np.linspace(0,2*math.pi,n,endpoint=False)
    return np.stack([x+r*np.cos(t),y+r*np.sin(t),np.full_like(t,z)],axis=1)
def clip_polygon(poly,axis,value,sign):
    out=[]
    for i,q in enumerate(poly):
        a=poly[i-1]; ai=(a[axis]-value)*sign>=0;qi=(q[axis]-value)*sign>=0
        if ai!=qi:out.append(blend(a,q,(value-a[axis])/(q[axis]-a[axis])))
        if qi:out.append(q)
    return out
def on_bench(poly,bounds):
    for idx,val,sign in [(0,bounds[0],1),(0,bounds[1],-1),(1,bounds[2],1),(1,bounds[3],-1)]:
        if len(poly):poly=clip_polygon(poly,idx,val,sign)
    return poly
def draw(width=800,key='threshold',revision=False,formal=False,polish=False,seed=19713,repair=False,construction=False,trestle=False,floor_wash=False):
    cam=Camera(key);pr=cam.project; s=Sheet(width,formal,seed);r=s.r
    def pp(world,base,pal,ang=0,u=24,d=.42,f=.65):s.patch(pr(world),base,pal,ang,u,d,f)
    def line3(world,col,w=1,pressure=.83):s.line(pr(world),col,w,pressure)
    def beam(a,b,wide,color='#354855',lit='#84959a'):
        a,b=K(a),K(b);pa,pb=pr([a,b]);vec=pb-pa; l=np.linalg.norm(vec)
        if l<.1:return
        norm=K([-vec[1],vec[0]])/l
        z0,z1=(np.maximum(.08,(np.array([a,b])-cam.pos)@cam.look))
        wa=min(70,wide*cam.f/z0)/2;wb=min(70,wide*cam.f/z1)/2
        poly=[pa+norm*wa,pb+norm*wb,pb-norm*wb,pa-norm*wa]
        s.patch(poly,color,[mix(color,lit,.64),mix(color,'#1a2939',.64)],math.degrees(math.atan2(vec[1],vec[0])),27,.75,.85)
        s.line([pa+norm*wa*.66,pb+norm*wb*.66],lit,max(.7,min(3,(wa+wb)*.16)),.65)
    # Soft distance; all snowy contours pass behind the glazed end and side frames.
    s.patch([(0,0),(1000,0),(1000,563),(0,563)],'#a7bdc4',['#bad1cf','#9caebe','#c3caca'], -17,41,.44,.43)
    if formal:
        for i in range(90):
            x=r.uniform(-12,1010); y=r.uniform(170,255); length=r.uniform(2,24)
            s.line([(x,y),(x+length*.1,y-length*.44),(x+length*.05,y-length)],r.choice(['#a7b5b5','#9daeb5','#bbc5c5']),r.uniform(.5,1.8),.3)
    snow=[(-25,242),(60,233),(132,239),(180,235),(228,219),(282,213),(337,210),(387,214),(457,206),(520,198),(582,201),(635,210),(692,207),(773,194),(834,190),(912,196),(1030,177),(1030,395),(-25,393)]
    s.patch(snow,'#c2cede',['#b3c1d1','#d9dedb','#9eafcb'],-5,34,.65,.50)
    s.patch([(-12,295),(64,277),(135,270),(206,275),(286,269),(352,253),(391,246),(472,239),(506,243),(438,253),(395,266),(298,282),(236,296),(123,316),(-12,327)],'#9dafc7',['#8b9eb9','#afc1cf','#c7d1d7'],-12,27,.6,.6)
    s.patch([(-15,329),(68,303),(160,292),(218,294),(298,304),(360,295),(448,267),(554,253),(618,252),(735,268),(822,260),(924,232),(1012,219),(1010,436),(-15,455)],'#d9dcd9',['#c2ced8','#f1e9d9','#a9b9ce'],-12,35,.62,.48)
    if formal:
        from painting import snow_country
        snow_country(s)
    bench_right=1.81 if polish else 2.91
    bench_front=1.65 if trestle else 1.42
    # Floor and long planks. Each receiver uses the same opening and light.
    floor=[(-HALF,-1.4,0),(HALF,-1.4,0),(HALF,8.35,0),(-HALF,8.35,0)]
    pp(floor,'#535b61',['#4b464e','#737273','#505d6b','#887965'],-24,33,.85,.77)
    patch=on_bench(list(light_receiver(.006,revision)),[-HALF,HALF,-1.4,8.35])
    base_floor=s.im.copy() if (formal or construction) else None
    if len(patch)>2:pp(patch,'#cbac78',['#eed39a','#a5866a','#e2bd87'],-24,27,.78,.61)
    if formal or construction:
        # Restore the floor beneath the transverse bench's actual cast shadow.
        tabletop=K([(-1.22,bench_front,.78),(bench_right,bench_front,.78),(bench_right,3.43,.78),(-1.22,3.43,.78)])
        shadow=tabletop+((.008-tabletop[:,2])/SUN[2])[:,None]*SUN
        mask=Image.new('L',s.im.size);ImageDraw.Draw(mask).polygon(s.scaled(pr(shadow)),fill=255)
        s.im.paste(base_floor,(0,0),mask)
    if floor_wash:
        # Light returning between boards follows the aperture onto the same floor.
        # Widen the lower-edge penumbra in wax so the post interrupts its continuation.
        far_edge=bench_front+.80;near_edge=bench_front+.40
        mouth=K([(-.13,near_edge,.78),(bench_right,near_edge,.78),(bench_right,far_edge,.78),(-.13,far_edge,.78)])
        throw=mouth+((.01-mouth[:,2])/SUN[2])[:,None]*SUN
        footprint=on_bench(list(throw),[-HALF,HALF,-1.4,BAYS[-1]])
        q=pr(footprint)
        s.patch(q,'#c8ac7f',['#e3c38d','#ccb38b','#b39d7b','#ead39f'],-23,27,.90,.65)
    if polish:
        # Project the two right leg silhouettes into the uncovered sunlit floor.
        for y in [bench_front+.12,3.31]:
            upper=K([bench_right-.12,y,.77])
            foot=K([2.09,.855,.009]) if trestle and y<2 else K([upper[0],upper[1],.009])
            shade_tip=upper+((.009-upper[2])/SUN[2])*SUN
            shadow=[q+[dx,dy,0] for q in [foot,shade_tip] for dx,dy in [(-.058,-.068),(.058,-.068),(.058,.068),(-.058,.068)]]
            if floor_wash and y<2:
                # Shorten the dark core as its distant end dissolves into reflected snow light.
                near=foot;direction=shade_tip-foot
                side=K([.036,.061,0])
                tail=near+direction*.62
                s.patch(pr([near-side,near+side,tail+side*.64,tail+direction*.15,tail-side*.64]),
                        '#756450',['#85745d','#9d8869','#5c544b'],-11,13,.65,.74)
            else:
                s.patch(convex(pr(shadow)),'#72665a' if trestle else '#77746b',['#796e62','#8c8174'],-21,17,.59,.75)
    for x in np.arange(-3.1,3.3,.59):
        line3([(x,-1.4,.01),(x,8.35,.01)],'#535252',1.15)
    # Raised plinth with a shadow-softened snowy sill on the back and two sides.
    for x in [-HALF,HALF]:
        pp([(x,-1.4,0),(x,8.35,0),(x,8.35,.46),(x,-1.4,.46)],'#5d6b77',['#4a5967','#86919a'], -14,28,.55,.8)
    pp([(-HALF,8.35,0),(HALF,8.35,0),(HALF,8.35,.46),(-HALF,8.35,.46)],'#7f8c94',['#5b6b78','#9dabb1'],-2,20,.5,.6)
    # Glass panels are individually frost-streaked; the roof gap gets bare, clear air.
    for side in [-1,1]:
        for idx in reversed(range(len(BAYS)-1)):
            a,b=BAYS[idx:idx+2]
            p=[(side*HALF,a,EAVE),(0,a,RIDGE),(0,b,RIDGE),(side*HALF,b,EAVE)]
            if side==-1 and idx==OPEN_BAY and not revision:
                pp(p,'#eeddb0',['#f7eac3','#d2c9ad'], -22,40,.35,.39);continue
            refl=.04+.96*(1-abs(np.dot(unit(np.array([side*.56,0,1.])),unit(cam.pos-K(p).mean(axis=0)))))**5
            color=mix('#bac7d1','#d2d9d4',min(.82,.12+refl))
            pp(p,color,['#93a5bd','#dce3dd','#b0bece'], -28 if side==-1 else 28,38,.71,.51)
            # Snow slipped downslope into a wide wind-rounded lip.
            u0=.14+.11*math.sin(idx+side*2)
            edge=[]
            for j in range(30):
                t=j/29; xx=side*HALF*(u0+.029*math.sin(t*13+idx)+.018*math.sin(t*32+idx*.7))
                edge.append((xx,a+(b-a)*t,roof(xx)))
            pp(edge+[(side*HALF,b,EAVE),(side*HALF,a,EAVE)],'#d7d9d2',['#aebfd3','#e7e6d9','#b9c9d5'], -30 if side==-1 else 30,30,.69,.55)
    if revision:
        # Two long glazing bars bound the narrower, fully visible missing pane.
        for x in [-2.5,-.65]:
            beam((x,BAYS[0],roof(x)),(x,BAYS[-1],roof(x)),.047,'#697d87','#acb7b8')
        pp(aperture(True),'#f1dfae',['#f3e5c1','#dad0b3'],-19,35,.32,.39)
    if formal:
        from painting import roof_strokes,frost
        roof_strokes(s,cam);frost(s,cam)
    # End gable, then side walls. Panes receive very sparse glancing marks.
    end=BAYS[-1]
    for x in [-2.18,-1.07,.01,1.11,2.24]:
        beam((x,end,.44),(x,end,roof(x)),.055,'#687c88','#a3afb3')
    beam((-HALF,end,EAVE),(HALF,end,EAVE),.09,'#586d79','#a4b1b4')
    for y in reversed(BAYS):
        for x in [-HALF,HALF]:
            beam((x,y,.05),(x,y,EAVE),.14,'#3c515d','#8a9c9c')
        for x in [-HALF,HALF]:
            beam((x,y,EAVE),(0,y,RIDGE),.146,'#374955','#8b9598')
    for x in [-HALF,HALF]:
        for z,w in [(.45,.12),((1.04 if revision else 1.52),.065),(EAVE,.15)]:
            beam((x,-1.4,z),(x,end,z),w)
    beam((0,-1.4,RIDGE),(0,end,RIDGE),.19)
    # Roof opening retains a few uneven clinging snow fingers just inside its lip.
    a,b=BAYS[OPEN_BAY:OPEN_BAY+2]
    for yy in [a,b]:
        q=[]
        for j in range(32):
            t=j/31; x=(-2.50+1.85*t if revision else -HALF*(1-t));delta=.043+.05*(.5+.5*math.sin(t*17))**4+.036*(.5+.5*math.sin(t*48))**5
            q.append((x,yy+delta*(1 if yy==a else -1),roof(x)-.025))
        pp(q+([(x0,yy,roof(x0)) for x0 in [-.65,-2.5]] if revision else [(0,yy,RIDGE),(-HALF,yy,EAVE)]),'#e4e0cb',['#adbcca','#f3e8d4'],-24,13,.5,.56)
    # Empty rebate: dark inset stop and narrow glass fragments terminate in the bay.
    for yy,side in [(a,1),(b,-1)]:
        x0,x1=(-2.5,-.65) if revision else (-HALF,0);q0=K([x0,yy+side*.036,roof(x0)-.045]);q1=K([x1,yy+side*.036,roof(x1)-.045])
        line3([q0,q1],'#514d4e',2.1)
        for u,length,deep in [(.11,.18,.14),(.76,.085,.05)]:
            j0=blend(q0,q1,u);j1=blend(q0,q1,u+length)
            tip=blend(j0,j1,.62)+[0,side*deep,.012]
            pp([j0,tip,j1],'#abc2c6',['#cdd5ce','#92b2bd'],-20,8,.5)
            line3([j0,tip,j1],'#e4e8db',.8)
    if revision:
        from light import draw_air
        draw_air(s,cam)
        if repair:
            from opening import reveal
            reveal(s,cam,formal,polish)
    bounds=[.40,2.86,.15,5.5] if not revision else [-1.22,bench_right,bench_front,3.43]
    left,right,front,back=bounds; z=.78
    # Bench sits inside the open threshold; support posts are behind the near apron.
    for x,y in [(left+.09,back-.1),(right-.12,back-.12),(right-.12,front+.12),(left+.10,front+.15)]:
        if trestle and x>right-.2 and y<2:
            foot=K([2.09,.855,.012]); top=K([x,y,z-.03])
            beam(foot,top,.14,'#514a49','#9e8a70')
            # The two faces turn at the outer edge of the inclined timber.
            f=pr([foot])[0]
            s.line([f+[-5,.6],f+[4.5,-.5]],'#4f423c',2.5,.95)
        else:
            beam((x,y,.015),(x,y,z),.13,'#403b41','#827261')
    pp([(left,front,z-.15),(left,back,z-.15),(left,back,z),(left,front,z)],'#56484c',['#74665f','#353944'],-19,24,.75,.83)
    pp([(left,front,z-.15),(right,front,z-.15),(right,front,z),(left,front,z)],'#725856',['#aa8169','#483f46'],8,27,.7,.8)
    pp([(left,front,z),(right,front,z),(right,back,z),(left,back,z)],'#686b65',['#9d8b73','#515b5f','#9f9580'], -22,31,.8,.69)
    lit=on_bench(list(light_receiver(z,revision)),bounds)
    if len(lit)>2:pp(lit,'#d6b376',['#efd297','#ecc888','#a89070'],-25,22,.9,.69)
    for x in np.arange(left+.5,right,.49):
        line3([(x,front,z+.006),(x,back,z+.006)],'#766d60',1.05)
    if formal:
        from painting import boards
        boards(s,cam,front,back,left,right,z)
    # Pot bodies, projected shadows and first leaves.
    pots=[(1.14,2.03,.34,.52,1),(1.68,3.18,.25,.36,2),(1.74,4.0,.28,.32,0)] if not revision else [(.91,1.95,.395,.55,1),(-.12,2.56,.245,.36,2),(-.80,2.74,.28,.27,0)]
    for x,y,rad,ht,kind in pots:
        shadow=ring(x,y,z+ht,rad*.91)
        shadow=shadow+((z+.009-shadow[:,2])/SUN[2])[:,None]*SUN
        base=ring(x,y,z+.01,rad*.68)
        pts=pr(np.concatenate([shadow,base]))
        hull=convex(pts)
        s.patch(hull,'#716b63',['#8b7965','#5e6063'],-18,13,.52,.64)
    def pot(x,y,rad,ht,kind):
        bottom=ring(x,y,z+.014,rad*.7,40);top=ring(x,y,z+ht,rad,40)
        for i in range(40):
            j=(i+1)%40; normal=unit((top[[i,j]].mean(axis=0)-[x,y,z+ht]))
            if normal@(cam.pos-top[i])<0:continue
            lumi=max(0,normal@unit(-SUN))
            col=mix('#80595a','#e4a266',lumi) if kind else mix('#7b6461','#bd947b',lumi)
            pp([bottom[i],bottom[j],top[j],top[i]],col,[mix(col,'#643f48',.45),mix(col,'#f4bf85',.49)],74,11,.5,.74)
        up=z+ht; above=ring(x,y,up+.04,rad*1.05)
        below=ring(x,y,up-.09,rad*1.04);hull=convex(np.concatenate([pr(above),pr(below)]))
        s.patch(hull,'#bd795a',['#de9c69','#916255'], 6,12,.7,.78)
        s.fill(pr(above),'#e6ac7c'); middle=ring(x,y,up+.04,rad*.87);s.patch(pr(middle),'#544340',['#725641','#2d3633'],-8,7,.7,.84)
        if not kind:return
        stem0=K([x-.025,y,up+.043])
        patterns=[(-.48,.03,.42,.13),(.37,.07,.59,.135),(-.17,-.02,.68,.12),(.46,-.13,.24,.14),(-.27,-.14,.23,.12)]
        if kind==2:patterns=[(-.30,0,.34,.10),(.31,-.04,.29,.1)]
        if (formal or construction) and kind==1: patterns[2]=(-.28,-.015,.67,.16)
        for k,(dx,dy,dz,w) in enumerate(patterns):
            size=(.785 if repair else .88) if kind==1 else .68
            tip=stem0+K([dx*size,dy*size,dz*size]);axis=tip-stem0
            root=stem0+axis*.25; root[2]+=.03
            mid=blend(root,tip,.50);mid[2]+=.041
            ldir=unit(K([-dz*.88,0,dx*.7]))*w*size
            leaf=[root,blend(root,mid,.55)+ldir*.63,mid+ldir*.77,blend(mid,tip,.64)+ldir*.35,tip,blend(mid,tip,.57)-ldir*.57,mid-ldir*.7,blend(root,mid,.46)-ldir*.37]
            line3([stem0,root,mid], '#768637',2.0 if kind==1 else 1.3)
            col=['#6f9635','#afc33a','#77982d','#99b13b','#5a8938'][k]
            pp(leaf,col,['#c7cc53','#488044','#b2bf3d'], -44 if dx>0 else 38,8,.8,.82)
            s.fill(pr([root,mid,tip,blend(mid,tip,.57)-ldir*.57,mid-ldir*.7,blend(root,mid,.46)-ldir*.37]),mix(col,'#326244',.47))
            line3([root,mid,tip], '#d0c953',.8)
    for v in reversed(pots):
        if formal:
            from painting import formal_pot
            formal_pot(s,cam,*v,z,polish)
        else:pot(*v)
    measures={'openingFramePct':round(abs(area(pr(aperture(revision))))*100/562500,2),'principalPotDiameterPctWidth':round((pr(ring(pots[0][0],pots[0][1],z+pots[0][3],pots[0][2]))[:,0].ptp())/10,2),'plantCenterXYpct':(pr([[pots[0][0],pots[0][1],z+pots[0][3]+.22]])[0]/[10,5.625]).round(1).tolist()}
    return s.finish(),measures
def area(q):return .5*(q[:,0]@np.roll(q[:,1],1)-q[:,1]@np.roll(q[:,0],1))
def convex(points):
    p=sorted(set(map(tuple,points)))
    def turn(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    out=[]
    for seq in (p,p[::-1]):
        a=[]
        for q in seq:
            while len(a)>=2 and turn(a[-2],a[-1],q)<=0:a.pop()
            a.append(q)
        out+=a[:-1]
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',default='render.png');p.add_argument('--width',type=int,default=2560);p.add_argument('--view',default='threshold');p.add_argument('--revised',action='store_true');p.add_argument('--formal',action='store_true');p.add_argument('--polish',action='store_true');p.add_argument('--repair',action='store_true')
    args=p.parse_args();image,_=draw(args.width,args.view,args.revised,args.formal,args.polish,repair=args.repair);image.save(args.out)
