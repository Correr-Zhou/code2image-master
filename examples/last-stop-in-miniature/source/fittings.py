"""Hand-fitted components, landscape and overhead of the terminus."""
from math import pi, sin, cos, sqrt
from model import *
rng=random.Random(P['seed'])
def trim(z,length,width,r,height,mat):
    shell(X,Y,[(z,length,width,r),(z+height,length,width,r)],mat,caps=False)
def carriage_joinery():
    # A thin sweep wraps the waist, with a second gilded bead at the foot.
    trim(1.89,7.5,2.184,.51,.043,deep)
    trim(1.832,7.495,2.178,.505,.020,brass)
    trim(1.169,7.466,2.173,.50,.025,brass)
    trim(1.127,7.449,2.16,.50,.011,brass)
    trim(3.044,7.52,2.174,.49,.027,brass)
    trim(3.097,7.717,2.349,.55,.036,black)
    # Thin sills, varnished window openings, lowerable sash and clerestory vents.
    for s in [-1,1]:
        yy=Y+s*1.065
        for dx in [-1.938,-.963,0,.963,1.938]:
            xx=X+dx
            box(xx,yy+s*.005,2.027,.884,.066,.037,oak)
            box(xx,Y+s*1.041,2.71,.886,.064,.044,oak)
            box(xx,Y+s*1.046,2.747,.884,.024,.014,brass)
            for j in [-1,1]:beam((xx+j*.436,yy+s*.005,2.018),(xx+j*.436,Y+s*1.03,2.85),.028,.050,oak)
            box(xx,yy+s*.028,2.01,.93,.092,.032,cream)
            # Embossed fluted panels, with restrained brass lining on the broadside.
            for edge in [-1,1]:box(xx+edge*.42,Y+s*1.085,1.25,.017,.015,.505,deep)
            box(xx,Y+s*1.085,1.25,.82,.015,.018,deep)
            box(xx,Y+s*1.085,1.739,.82,.015,.015,deep)
        for d in [-2.82,2.82]:
            xx=X+d
            for part in [-1,1]:
                x=xx+part*.184
                box(x,yy+s*.067,1.21,.283,.016,.66,M('#705237',.028,44,0,1))
                box(x,yy+s*.080,1.258,.219,.014,.565,wood)
                box(x,yy+s*.078,1.93,.31,.017,.041,brass)
                for i in [-1,1]:box(x+i*.151,yy+s*.074,2.063,.024,.03,.79,oak)
            box(xx,yy+s*.075,1.03,.021,.02,1.822,deep)
            for off in [-.455,.455]:
                tube([(xx+off,yy,1.9),(xx+off,yy+s*.097,1.865),(xx+off,yy+s*.097,1.32),(xx+off,yy,1.287)],.017,brass)
            for iz in range(3):
                box(xx,yy+s*(.099+.055*iz),.926-.116*iz,.84,.216,.049,black)
                box(xx,yy+s*(.189+.055*iz),.957-.116*iz,.84,.024,.022,bright)
        for d in [-2.67,-2.08,-1.49,-.90,-.31,.28,.87,1.46,2.05,2.64]:
            xx=X+d
            box(xx,Y+s*.629,3.337,.47,.03,.119,M('#505650',.14,66,0,5))
            box(xx,Y+s*.650,3.384,.46,.016,.013,oak)
        for dx in [-2.33,-1.46,-.49,.49,1.46,2.33]:
            box(X+dx,Y+s*1.088,1.09,.027,.015,.81,deep)
            for z in (1.19,1.77):rod((X+dx,Y+s*1.083,z),(X+dx,Y+s*1.102,z),.015,brass,n=7)
    # The cab corners have bent glass between four steam-bent timber pillars.
    for side in [-1,1]:
        for sy in [-1,1]:
            for theta in [.48,1.10]:
                ax=side*(3.715-.48+.48*cos(theta));ay=sy*(1.065-.48+.48*sin(theta))
                beam((X+ax,Y+ay,1.97),(X+ax-side*.045,Y+ay-sy*.029,2.95),.049,.058,cream)
        end=X+side*3.715
        for sy in [-1,1]:
            # Red glass marker, brass lens rim, two vertical grab handles.
            yy=Y+sy*.63
            rod((end-side*.016,yy,1.40),(end+side*.045,yy,1.40),.059,brass,n=16)
            ball(end+side*.052,yy,1.40,.021,.044,.044,M('#8c3025',.24,70,.08))
            tube([(end-side*.023,yy,1.70),(end+side*.048,yy,1.72),(end+side*.048,yy,1.85),(end-side*.023,yy,1.87)],.011,brass)
        ball(end+side*.122,Y,1.547,.047,.126,.126,creamlight,n=24)
        # A black bow bumper curves with the lower skirt and projects past the coupler.
        nose=[(end+side*(.07-.40*(abs(u)/.97)**3),Y+u,.98) for u in np.linspace(-.94,.94,13)]
        for a,b in zip(nose,nose[1:]):beam(a,b,.108,.125,iron)
        box(end+side*.07,Y,.77,.337,.17,.118,iron)
        rod((end+side*.18,Y,.83),(end+side*.33,Y,.83),.070,black)
        # Driving desk and brake wheel visible behind the windscreens.
        box(end-side*.47,Y,1.56,.38,.92,.49,wood)
        box(end-side*.47,Y,2.047,.47,.99,.044,iron)
        rod((end-side*.47,Y,2.05),(end-side*.47,Y,2.25),.024,brass)
        wheel=[(end-side*.47+.138*cos(i*pi/12),Y+.138*sin(i*pi/12),2.25) for i in range(25)]
        tube(wheel,.014,black,n=6)
        tube([(end+side*.023,Y-.55,2.13),(end+side*.026,Y-.17,2.53)],.012,black)
        tube([(end+side*.029,Y-.29,2.37),(end+side*.029,Y-.055,2.64)],.015,black)
    shell(X,Y,[(1.013,7.09,1.98,.42),(1.073,7.06,1.97,.42)],wood)
    leather=M('#894c32',.081,44,0,1)
    for i,dx in enumerate([-2.13,-1.30,-.47,.36,1.19,2.02]):
        for s in [-1,1]:
            xx=X+dx;yy=Y+s*.64
            box(xx,yy,1.074,.117,.33,.40,iron)
            shell(xx,yy,[(1.46,.448,.701,.07),(1.54,.47,.72,.079),(1.568,.448,.705,.076)],leather,n=3)
            # Backboards span the seat rather than running along the travel axis.
            bottom=[(xx+.16,yy-.352,1.50),(xx+.24,yy-.352,1.50),
                    (xx+.24,yy+.352,1.50),(xx+.16,yy+.352,1.50)]
            top=[(x+.075,y,2.087) for x,y,z in bottom]
            bridge(bottom,top,leather);face(top,leather)
            rod((xx+.275,yy-.352,2.09),(xx+.275,yy+.352,2.09),.032,oak,n=12)
            grip_y=yy-s*.243
            tube([(xx+.26,grip_y-.077,2.09),(xx+.26,grip_y-.077,2.162),
                  (xx+.26,grip_y+.077,2.162),(xx+.26,grip_y+.077,2.09)],.014,brass,n=7)
    # Interior ceiling lamps create unequal bays and silhouettes of empty fittings.
    for dx in [-2.30,.16,2.39]:
        tx=X+dx
        ball(tx,Y,2.901,.126,.126,.095,bulb)
        watts=1.62 if dx<0 else .52 if dx<1 else 1.23
        lights.append(((tx,Y,2.80),(3.77*watts,1.88*watts,.55*watts),.086))
    for s in [-1,1]:
        rod((X-2.40,Y+s*.68,2.78),(X+2.42,Y+s*.68,2.78),.020,brass)
        for i in range(6):
            xx=X-2.04+.80*i
            tube([(xx-.050,Y+s*.68,2.78),(xx-.050,Y+s*.68,2.626),(xx+.056,Y+s*.68,2.626),(xx+.056,Y+s*.68,2.78)],.012,wood,n=6)
    lights.append(((X+3.96,Y,1.54),(1.98,1.02,.36),.067))
def running_gear():
    # Springs, bolted axle boxes, brake hangers and underfloor electrical trays.
    for s in [-1,1]:
        yy=Y+s*.904
        beam((X-2.48,yy,.78),(X+2.48,yy,.78),.09,.112,iron)
        for dx in [-1.97,1.97]:
            xx=X+dx
            rod((xx,Y+s*.805,.685),(xx,Y+s*.915,.685),.14,iron,n=16)
            box(xx,yy,.607,.207,.092,.168,iron)
            rod((xx,yy,.685),(xx,yy+s*.083,.685),.078,steel,n=8)
            for i in range(3):
                points=[(xx+u,yy+s*.029,.792+.15*(u/.47)**2+.035*i) for u in np.linspace(-.47+i*.055,.47-i*.055,8)]
                for a,b in zip(points,points[1:]):beam(a,b,.08,.028,black)
            for u in [-.42,.42]:rod((xx+u,yy,.78),(xx+u,yy,.99),.028,rust)
        box(X+.29,Y+s*.66,.49,1.42,.42,.277,black)
        for i in range(9):box(X-.34+i*.15,Y+s*.885,.535,.017,.013,.164,iron)
    rod((X-1.01,Y+.1,.65),(X+.90,Y+.1,.65),.178,iron,n=16)
def catenary():
    # A simple tensioned contact line ends at the right mast. Both brackets have
    # porcelain insulators. The pantograph shoe meets the sagged lower wire.
    first,last=-8.69,8.78
    h=4.90
    def line_z(x):return h-.135*(1-((x-(first+last)/2)/((last-first)/2))**2)
    for i,x in enumerate([first,last]):
        yy=3.24;ground=.54
        rod((x,yy,ground),(x,yy,ground+.22),.168,concrete,n=10)
        rod((x,yy,ground+.19),(x,yy,5.37),.082,sheltergreen,.053,n=12)
        for z in [.83,2.66,4.82,5.22]:rod((x,yy,z),(x,yy,z+.06),.087,iron,n=12)
        rod((x,yy,5.19),(x,Y-.135,h+.14),.039,sheltergreen,.026)
        rod((x,yy,4.01),(x,Y+.47,h+.19),.030,sheltergreen)
        rod((x,Y,h+.16),(x,Y,h),.031,brass)
        for k in range(3):rod((x,Y,h+.049+k*.036),(x,Y,h+.063+k*.036),.067,cream)
        ball(x,yy,5.40,.068,.068,.075,brass)
    xx=X-.29
    pp=sorted(set(list(np.linspace(first,last,35))+[xx]))
    tube([(x,Y,line_z(x)) for x in pp],.0148,M('#665f55',.09,40,0,5),n=6)
    # Twin articulated diamonds, leaf-spring bases and a bowed collector shoe.
    low=3.677;hi=line_z(xx)-.043;mid=(low+hi)/2
    for sy in [-1,1]:
        yy=Y+sy*.26
        for dx in [-.54,.54]:
            rod((xx+dx,yy,3.544),(xx+dx,yy,low),.082,iron,n=10)
            for z in [3.586,3.635]:rod((xx+dx,yy,z),(xx+dx,yy,z+.019),.107,M('#8e7562',.07,49),n=10)
        rod((xx-.60,yy,low),(xx+.60,yy,low),.052,black)
        for d in [-1,1]:
            beam((xx-d*.44,yy,low+.03),(xx+d*.813,yy,mid),.061,.068,rust)
            beam((xx+d*.813,yy,mid),(xx,yy,hi-.041),.044,.052,black)
            rod((xx+d*.813,yy-.051,mid),(xx+d*.813,yy+.051,mid),.067,iron)
    rod((xx,Y-.37,hi-.052),(xx,Y+.37,hi-.052),.035,black)
    for dx in [-.046,.046]:
        tube([(xx+dx,Y-.80,hi-.101),(xx+dx,Y-.62,hi+.015),(xx+dx,Y-.47,hi+.025),(xx+dx,Y+.47,hi+.025),(xx+dx,Y+.62,hi+.015),(xx+dx,Y+.80,hi-.101)],.022,steel)
    # Roof crown vents: spun mushroom tops on a collar with a visible air gap.
    for dx in [-2.42,1.89,2.56]:
        xx=X+dx
        rod((xx,Y,3.56),(xx,Y,3.69),.119,iron,n=16)
        rod((xx,Y,3.68),(xx,Y,3.722),.202,roof,.212,n=24)
        ball(xx,Y,3.719,.215,.215,.068,roof,n=18)
    for dx in [-2.13,-1.63,1.34,2.18]:
        for sy in [-1,1]:tube([(X+dx,Y+sy*.58,3.51),(X+dx,Y+sy*.65,3.476),(X+dx,Y+sy*.65,3.36)],.014,iron,n=6)
def station_joinery():
    cx=HUT;cy=2.10
    # Ridged sheet iron in five lapped panels on each pitch, folding over timber fascias.
    roofing=[M(c,.055,49,0,5) for c in ['#955b48','#995f49','#9b624b','#8e5847','#a06650']]
    left=cx-2.616
    for s in [-1,1]:
        for i in range(172):
            x=left+5.233*i/172;x1=left+5.233*(i+1)/172
            dz=.019+.020*cos(2*pi*i/4);dz1=.019+.020*cos(2*pi*(i+1)/4)
            face([(x,cy,3.378+dz),(x1,cy,3.378+dz1),(x1,cy+s*1.077,2.924+dz1),(x,cy+s*1.077,2.924+dz)],roofing[min(4,i//35)])
        for i in range(1,5):
            x=left+i*1.04
            tube([(x,cy,3.411),(x,cy+s*1.087,2.953)],.016,rust,n=6)
        rod((cx-2.67,cy+s*1.06,2.90),(cx+2.67,cy+s*1.06,2.90),.045,rust,n=10)
        for i in [-1,1]:
            xx=cx+i*2.29
            beam((xx,cy+s*.76,2.30),(xx-i*.47,cy+s*.76,2.82),.076,.102,sheltergreen)
            beam((xx,cy+s*.76,2.52),(xx,cy,3.20),.083,.105,sheltergreen)
            for z in [.652,2.47,2.79]:
                rod((xx,cy+s*.81,z),(xx,cy+s*.828,z),.027,brass,n=7)
    rod((cx-2.65,cy,3.418),(cx+2.65,cy,3.418),.061,rust,n=16)
    # The rear is boarded up to shoulder height; each gap stays open to the dusk.
    for dx in [-2.25,0,2.25]:
        box(cx+dx,cy+.81,.71,.073,.082,2.1,sheltergreen)
    for dx in [-1.42,1.42]:
        xx=cx+dx
        beam((xx,cy+.27,.85),(xx,cy+.44,1.56),.070,.057,iron)
        beam((xx,cy+.33,.64),(xx,cy-.08,1.0),.067,.057,iron)
    tube([(cx-2.27,cy+1.04,2.91),(cx-2.27,cy+.87,2.68),(cx-2.27,cy+.87,.79),(cx-2.31,cy+.94,.69)],.035,iron)
    # Track face to rear paving. Blocks share the coping height, but their small
    # bevels and staggered transverse joints break up long specular lines.
    stones=[M(c,.02,24,0,2) for c in ['#a3a194','#a0a094','#a09b91','#aaa699','#999b92','#a09e93']]
    for row in range(4):
        y=.628+row*.63
        x=-9.518;first=True
        while x<9.46:
            width=(.55 if row%2 and first else 1.19)+rng.uniform(-.07,.07)
            width=min(width,9.472-x);first=False
            box(x+width/2,y+.309,.537,width-.011,.616,.012,rng.choice(stones));x+=width
    # Old iron drainage grilles at the beginning and end of the trackside kerb.
    for dx in [-7.0,8.35]:
        box(dx,.72,.549,.49,.29,.008,black)
        for i in range(7):box(dx-.206+i*.068,.72,.557,.026,.264,.015,iron)
    # Waiting-area litter basket, rolled rims and open top.
    xx=cx-2.75;yy=2.31
    for z in [.625,1.216]:rod((xx,yy,z),(xx,yy,z+.043),.194,iron,n=20)
    for i in range(14):
        a=2*pi*i/14
        beam((xx+.167*cos(a),yy+.167*sin(a),.65),(xx+.187*cos(a),yy+.187*sin(a),1.23),.044,.032,sheltergreen)
    rod((xx,yy,.55),(xx,yy,.625),.142,iron,n=16)
    # Narrow fenced back edge, a return at the end of the paved path.
    for v in [(-7.72,-6.62),(-.98,8.84)]:
        start,end=v;n=max(1,round((end-start)/1.56))
        for x in np.linspace(start,end,n+1):
            rod((x,3.27,.54),(x,3.27,1.308),.028,iron,n=8)
            ball(x,3.27,1.316,.036,.036,.036,iron,n=8,m=4)
        for z in [.86,1.24]:rod((start,3.27,z),(end,3.27,z),.024,sheltergreen,n=8)
def board_details():
    # Cross-banded veneer and fine dark adhesive lines only at actual layer boundaries.
    for i,(z,c) in enumerate([(-.143,'#755c42'),(-.122,'#9b7952'),(-.095,'#806547')]):
        shell(0,0,[(z,20.006,7.706,.10),(z+.008,20.006,7.706,.10)],M(c,.018,24,0,1),caps=False)
    for x in [-8.74,8.74]:
        cy=-3.841;z=-.422
        rod((x,cy+.005,z),(x,cy-.014,z),.068,brass,n=22)
        beam((x-.031,cy-.018,z-.019),(x+.031,cy-.018,z+.019),.011,.009,wood)
    # An irregular crumb of turf/ground at the cut top edge.
    for row in [-1,1]:
        last=None
        for i in range(201):
            x=-9.97+i*19.94/200;z=rng.uniform(-.048,.048);yy=row*3.833
            p=[(x,yy,z),(x,yy,.133)]
            if last:face([*last,p[1],p[0]],M('#706649',0,20,0,4))
            last=p
def rail_furniture():
    for i in range(35):
        x=-9.74+i*.55
        for side in [-1,1]:
            yy=Y+side*GAUGE/2
            box(x,yy,.247,.18,.245,.018,iron)
            for k in [-1,1]:
                box(x+.013*k,yy+k*.088,.265,.085,.055,.029,rust)
                rod((x+.013*k,yy+k*.093,.286),(x+.013*k,yy+k*.093,.303),.025,steel,n=6)
    for x in [-7.53,-1.48,6.79]:
        for s in [-1,1]:
            yy=Y+s*GAUGE/2
            box(x,yy,.279,.42,.093,.058,iron)
            for j in [-.15,-.056,.056,.15]:rod((x+j,yy-.049,.302),(x+j,yy-.07,.302),.025,rust,n=6)
    for sign in [-1,1]:
        yy=Y+sign*.723
        box(8.802,yy,1.001,.12,.37,.229,black)
        rod((8.65,yy,1.111),(8.764,yy,1.111),.122,iron,n=18)
        box(8.963,Y+sign*.886,.989,.244,.22,.234,M('#dbb893',.037,38,0,3))
        for x in [8.49,9.23]:box(x,yy,.281,.26,.14,.075,iron)
    for yy in [-.48,.48]:
        rod((8.832,Y+yy,1.09),(8.847,Y+yy,1.09),.033,brass,n=8)
def aggregate():
    # Ballast formation slopes to the soil. Chip elevations follow that same profile.
    section=[(-1.49,.138),(-1.14,.212),(-.81,.222),(.82,.222),(1.13,.208),(1.42,.139)]
    for (a,u),(b,v) in zip(section,section[1:]):
        face([(-9.982,Y+a,u),(9.41,Y+a,u),(9.41,Y+b,v),(-9.982,Y+b,v)],M('#786f61',.018,25,0,4))
    chips=[M(c,.02,25,0,2) for c in ['#6c655c','#828076','#928878','#706b65','#8a8171','#a49989','#7b7368','#645e57']]
    for i in range(23500):
        x=rng.uniform(-9.964,9.42);d=rng.uniform(-1.47,1.40);y=Y+d
        if abs(d)<1.04 and abs((x+9.74+.275)%.55-.275)<.107:continue
        if min(abs(d-GAUGE/2),abs(d+GAUGE/2))<.07:continue
        z=float(np.interp(d,*zip(*section)))+.001
        r=rng.uniform(.019,.063);q=rng.uniform(.64,1.18);height=rng.uniform(.35,.85)*r
        sides=4 if i%3 else 5;phi=rng.random()*pi
        pts=[(x+r*cos(phi+j*2*pi/sides)*rng.uniform(.78,1.13),y+r*q*sin(phi+j*2*pi/sides),z) for j in range(sides)]
        peak=(x+r*.24,y-r*.14,z+height);mat=rng.choice(chips)
        for j,p in enumerate(pts):tri(p,pts[(j+1)%sides],peak,mat)
def grasses():
    m=[M(c,.006,18,0,4) for c in ['#657047','#82814b','#9d9661','#6d7444','#a09862','#70683f','#b3a275','#8b8054']]
    head=M('#bcaa78',.015,18,0,4)
    def tuft(x,y,z,h,blades,straw):
        phase=rng.random()*pi
        for j in range(blades):
            a=rng.uniform(0,2*pi);spread=rng.uniform(.03,.63)*h
            x0=x+spread*cos(a);y0=y+spread*sin(a)
            height=h*rng.uniform(.38,1.18);lean=h*rng.uniform(.20,.86);w=h*rng.uniform(.033,.084)
            dx=w*cos(a+1.57);dy=w*sin(a+1.57)
            mid=(x0+lean*cos(a)*.29+.022,y0+lean*sin(a)*.29,z+height*.63)
            tip=(x0+lean*cos(a)+.04,y0+lean*sin(a),z+height)
            col=m[rng.randrange(3,8) if straw else rng.randrange(0,6)]
            p=(x0-dx*.58,y0-dy*.58,z);q=(x0+dx*.58,y0+dy*.58,z)
            a0=(mid[0]-dx*.48,mid[1]-dy*.48,mid[2]);a1=(mid[0]+dx*.48,mid[1]+dy*.48,mid[2])
            tri(p,q,a1,col);tri(p,a1,a0,col);tri(a0,a1,tip,col)
            if straw and j%9==0:
                top=(tip[0]+.025,tip[1]+.009,tip[2]+.058)
                tri((tip[0]-.007,tip[1]-.005,tip[2]),(tip[0]+.010,tip[1]+.006,tip[2]),top,head)
    # Continuous flock is coarse where the verge meets ballast. Isolated taller
    # dry tussocks cluster by fixtures and toward the corners.
    for i in range(4090):
        x=rng.uniform(-9.96,9.96);y=rng.uniform(-3.822,-2.105);edge=y>-2.32
        if edge and rng.random()<.63:continue
        height=rng.uniform(.056,.183);tuft(x,y,.127,height,9 if edge else 13,False)
    for sx,sy,scale in [(-8.97,-2.42,.76),(-6.50,-2.91,.53),(-3.35,-2.4,.48),(-.67,-3.2,.49),(2.24,-2.84,.51),(6.65,-2.9,.40),(8.95,-2.55,.8),(9.45,.00,.69)]:
        for i in range(48):
            x=sx+rng.gauss(0,.31);y=sy+rng.gauss(0,.19)
            if abs(x)>9.89 or abs(y)>3.77:continue
            tuft(x,y,.14,rng.uniform(.18,.48)*scale,15,True)
    for i in range(450):
        x=rng.uniform(-9.96,9.95);y=rng.uniform(3.35,3.80)
        tuft(x,y,.127,rng.uniform(.18,.43),12,False)
    for i in range(165):
        x=rng.uniform(-9.9,9.36);yy=Y+rng.choice([-1,1])*rng.uniform(.9,1.36)
        tuft(x,yy,.205,rng.uniform(.06,.183),7,True)
def trees():
    bark=M('#6a604d',.02,23,0,1);bark_hi=M('#928169',.023,26,0,1)
    leaves=[M(c,.018,20,0,4) for c in ['#8e8944','#aaa357','#8a7d39','#bb9a46','#a68f48','#c2a259','#6f723d','#b4a061']]
    def spray(tip,size):
        # Individual folded paper flakes distributed in joined, airy sprays.
        for j in range(int(110*size+.5)):
            a=rng.uniform(0,2*pi);h=rng.uniform(-1,1);r=rng.random()**.33
            spread=size*.56
            x=tip[0]+r*spread*sqrt(1-h*h)*cos(a);y=tip[1]+r*spread*sqrt(1-h*h)*sin(a);z=tip[2]+r*spread*h*.77
            phi=rng.uniform(0,2*pi);rad=rng.uniform(.033,.084);dx=cos(phi)*rad;dy=sin(phi)*rad
            a0=(x-dx,y-dy,z);a1=(x+dy*.5,y-dx*.5,z+.016);a2=(x+dx,y+dy,z+rng.uniform(-.047,.052));a3=(x-dy*.48,y+dx*.48,z-.008)
            col=rng.choice(leaves);tri(a0,a1,a2,col);tri(a0,a2,a3,col)
    def branch(p,vec,r,depth):
        q=tuple(a+b for a,b in zip(p,vec));rod(p,q,r,bark if depth>1 else bark_hi,r*.64,n=7)
        if depth==0:spray(q,rng.uniform(.49,.86));return
        phase=rng.random()*6.283
        for j in range(3):
            a=j*2*pi/3+phase+rng.uniform(-.3,.3);length=math.sqrt(sum(v*v for v in vec))*rng.uniform(.55,.73)
            tilt=rng.uniform(.39,1.01)
            d=unit((cos(a)*sin(tilt)+vec[0]*.45,sin(a)*sin(tilt)+vec[1]*.45,cos(tilt)))
            branch(q,tuple(k*length for k in d),r*.57,depth-1)
    # A small tree in a recessed square tree bed at the approach end.
    x,y=-8.50,2.40
    box(x,y,.55,1.49,1.54,.044,M('#665f49',.01,16,0,4))
    for sy in [-1,1]:box(x,y+sy*.773,.549,1.63,.112,.105,concrete)
    for sx in [-1,1]:box(x+sx*.764,y,.549,.104,1.48,.105,concrete)
    p=(x,y,.59);a=(x+.09,y-.025,1.49);rod(p,a,.137,bark,.105)
    for u in [( .18,.06,1.14),(-.43,.11,.87),(.18,-.39,.82)]:branch(a,u,.080,3)
    # Two lower thickets keep the end of the line open past the lamp.
    for sx,sy,h in [(-5.6,3.58,.43),(-1.60,3.57,.46),(7.84,3.58,.49),(9.5,2.2,.54)]:
        for j in range(4):
            x=sx+rng.uniform(-.22,.22);y=sy+rng.uniform(-.18,.18)
            branch((x,y,.14),(rng.uniform(-.15,.15),rng.uniform(-.15,.15),h),.027,2)
def develop():
    carriage_joinery();running_gear();station_joinery();board_details()
    catenary();rail_furniture();aggregate();grasses();trees()
