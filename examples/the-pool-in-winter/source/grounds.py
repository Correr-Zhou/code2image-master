"""Paint the park, the worn surfaces of the lido, its fittings and cast shadows."""
import math
from random import Random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from geometry import V,unit,quad,wall,step,nose,DEPTH,RISE,LEFT,RIGHT,Y,Z,ropepath,railpath
from paint import Surface,blend,tint,wave
EX=V(1,0,0);EY=V(0,1,0);EZ=V(0,0,1)
def tooth(im,seed):
    """Sparse tooth of the ground and short paper-height variations in the dried film."""
    W,H=im.size;r=np.random.default_rng(seed)
    def noise(w,h):
        q=np.uint8(np.clip(r.normal(127.5,33,(h,w)),0,255))
        return (np.asarray(Image.fromarray(q).resize((W,H),Image.Resampling.BICUBIC),dtype='float32')-127.5)/33
    n=(noise(W,H)*1.85+noise(W//3,H//3)*1.45+noise(W//27,H//23)*.8+
       noise(W//71,H//3)*.8+noise(W//3,H//32)*.7)
    return Image.fromarray(np.uint8(np.clip(np.asarray(im,dtype='float32')+n[...,None],0,255)))
def brush_screen(c,p,q,width,color,r):
    a=np.asarray(p);b=np.asarray(q);dv=b-a; norm=unit(np.array([dv[1],-dv[0]]))
    if np.linalg.norm(dv)<.01:return
    sides=[]
    for sign in (-1,1):
        side=[]
        for t in [0,.19,.61,.93,1]:
            side.append(a+r.uniform(-.014,.014)*dv+t*dv+sign*norm*width*r.uniform(.32,.57))
        sides.append(side)
    c.poly(sides[0]+sides[1][::-1],color)
def park(c,seed):
    r=Random(seed)
    # Broken, horizontal bands of pearl and smoke in the winter sky.
    for i in range(280):
        x=r.uniform(-80,990);y=r.uniform(-50,102)
        brush_screen(c,(x,y),(x+r.uniform(8,140),y+r.uniform(-2,2)),r.uniform(.5,9),r.choice(['#e4deca','#dcdac9','#d1d3c6','#e9e2cf','#e6dfcb']),r)
    for j in range(3):
        y=40-j*5
        top=[]
        for x in np.arange(-45,46,.20):
            h=3.9+.47*wave(x*.77+j)+.048*r.random()+j*.10
            top.append((x,y,h))
        c.face(top+[(46,y,1),(-45,y,1)],['#bac0b6','#abb4ac','#a0aba4'][j])
    # Bare plane trees, different ages and angles, interconnected crowns.
    for layer,(y,count,pal) in enumerate([(31,38,['#a9aea4','#a6aca2']), (22,27,['#959f98','#8b9792']), (16,15,['#858e86','#757f79'])]):
        for i in range(count):
            x=-25+50*(i+r.uniform(-.36,.38))/count;h=r.uniform(2.5,5.8)
            y1=y+r.uniform(-.6,.9);a=V(x,y1,2);col=r.choice(pal)
            def branch(p,angle,length,thick,generation):
                end=p+V(math.sin(angle)*length,r.uniform(-.12,.14)*length,math.cos(angle)*length)
                mid=p+(end-p)*r.uniform(.40,.65)+V(r.uniform(-.12,.12)*length,0,0)
                width=max(.27,np.linalg.norm(c.p(p)-c.p(p+EX*thick)))
                brush_screen(c,c.p(p),c.p(mid),width,col,r)
                brush_screen(c,c.p(mid),c.p(end),width*.72,col,r)
                if generation==0:return
                sign=r.choice([-1,1])
                branch(end,angle+sign*r.uniform(.20,.61),length*r.uniform(.59,.76),thick*.60,generation-1)
                branch(mid+(end-mid)*r.uniform(.0,.75),angle-sign*r.uniform(.37,.9),length*r.uniform(.50,.83),thick*.52,generation-1)
                if generation>2 and r.random()<.65:
                    branch(mid,angle+sign*r.uniform(.63,1.04),length*.64,thick*.44,generation-1)
            branch(a,r.uniform(-.15,.17),h*.45,r.uniform(.08,.19),4)
    # A low band of over-wintered hedges at the far edge; clusters overlap the trunks.
    top=[]
    for x in np.arange(-28,29,.12):
        top.append((x,15.8,2.41+.095*wave(x*.80)+r.uniform(-.04,.09)))
    c.face(top+[(29,15.8,1.62),(-28,15.8,1.62)],'#9aa08e')
    # The rough verge occupies the strip between the last paver and the shrub roots.
    c.face(quad(-26,26,14.55,16,1.98),'#b1b19b')
    for i in range(1150):
        x=r.uniform(-24,24);y=r.uniform(15.3,16.0);h=2.24+.14*wave(x*.8)+r.uniform(0,.42)
        a=c.p(V(x,y,2.02));b=c.p(V(x+r.uniform(-.2,.31),y,h))
        brush_screen(c,a,b,r.uniform(.55,3.25),r.choice(['#8a9384','#929982','#9ca18b','#a4a392','#969b87','#828f84']),r)
def panels(s,spacing=.75):
    r=s.rng
    for x in np.arange(s.u,s.u1,spacing):
        for y in np.arange(s.v,s.v1,spacing):
            if r.random()<.21:
                s.line([(x,y),(x+spacing*r.uniform(.25,.92),y)],r.choice(['#b5b6a9','#babcae','#d1d1bc']),.007)
def floor_texture(P):
    pal=P['paint'];seed=P['seed']
    s=Surface((P['pool']['west']-.03,-7.2,11.8,Y+.04),pal['floor'],seed+8,151)
    r=s.rng
    # Soft chromatic islands under the relatively opaque scraped finish.
    s.field(['#bdc5b5','#ced0bc','#a9bcaf','#c6c8b0','#d3cab7','#b7c4b8','#d5d0b8','#9fb5aa'],seed,.07,1.14)
    for k in range(30):
        x=r.uniform(-8.2,9);y=r.uniform(-6.5,6.4);color=r.choice(['#a6bbad','#b0bab2','#d3c4b1','#c9bba8','#abc0b2','#c9cebb'])
        for _ in range(r.randint(8,25)):
            xx=r.gauss(x,.54);yy=r.gauss(y,.21)
            s.dab(xx,yy,r.uniform(.16,.91),r.uniform(.024,.145),r.uniform(-.16,.15),tint(color,r.uniform(-3,4)),1)
    # A thin opaque scumble catches the worn high areas of the cement and
    # ties the brighter patches to larger, quieter islands of old paint.
    sw,sh=s.im.size
    gen=np.random.default_rng(seed+45)
    fog=Image.fromarray(np.uint8(gen.uniform(3,170,(8,12)))).resize((sw,sh),Image.Resampling.BICUBIC)
    s.im.paste(Image.new('RGB',s.im.size,'#c6c8b7'),(0,0),fog)
    # Broad construction joints and mineral blush against the wall.
    for x in [-7.2,-4.0,-.85,2.3,5.5,8.61]:
        for i in range(10):
            y=r.uniform(-7,5.8)
            s.line([(x,y),(x+.008,y+r.uniform(.15,.9))],'#a9b2a7',.009)
    for y in [-4.65,-1.2,2.32,5.68]:
        for i in range(37):
            x=r.uniform(-8,12);s.line([(x,y),(x+r.uniform(.14,1.1),y+.009)],r.choice(['#a9b5a8','#b3bcad','#a6b2a4']),r.uniform(.005,.014))
    # The lane ends are old runs of blue-black ceramic laid in a narrow bed of grout.
    for lane,x in enumerate(P['pool']['lane_centres']):
        width=.186;y=-7.15
        while y<Y-1.1:
            l=min(.276+r.uniform(-.004,.004),Y-1.09-y)
            base=r.choice(['#647c80','#6a8281','#5c767d','#728685','#59757c','#6d8284'])
            s.rect((x-width*.5,y),(x+width*.5,y+l),base)
            s.line([(x-width*.5+.009,y+.015),(x-width*.5+.009,y+l-.01)],tint(base,9),.007)
            for _ in range(r.randint(1,6)):
                xy=x+r.uniform(-.063,.061);yy=y+r.uniform(.009,max(.01,l-.02))
                s.dab(xy,yy,r.uniform(.022,.09),r.uniform(.01,.035),r.uniform(-.2,.5),tint(base,r.uniform(5,20)),.5)
            y+=l+.008
        for i in range(5):
            xx=x-.46+i*.184; s.rect((xx,Y-1.18),(xx+.177,Y-1.02),r.choice(['#627b80','#688083','#627d7e']))
        # Selected rubbed-away edges, the same ground shows through chips.
        for i in range(170):
            yy=r.uniform(-7,Y-1.09);side=r.choice([-1,1]);xx=x+side*r.uniform(.076,.099)
            s.dab(xx,yy,r.uniform(.01,.066),r.uniform(.007,.021),1.48,r.choice(['#9daea1','#abb9aa','#c0c6b3']),.22)
    for i in range(1200):
        x=r.uniform(-8,12);y=r.gauss(5.62,.24)
        s.dab(x,y,r.uniform(.012,.22),r.uniform(.004,.044),r.uniform(-.13,.16),r.choice(['#9bafa4','#b8c1aa','#9eada1','#c9c8b1']),.4)
    return s
def glyph(s,ch,x,y,w,h,col):
    # Single-stroke ceramic depth numerals. Coordinates measured from the lower left.
    seg={'2':[(.05,.79),(.19,.98),(.66,1),(.89,.84),(.91,.70),(.79,.55),(.10,.09),(.10,.02),(.97,.02)],'0':[(.26,.99),(.68,.99),(.89,.81),(.9,.20),(.70,.02),(.26,.02),(.07,.2),(.07,.79),(.26,.99)],'M':[(.06,.02),(.06,.99),(.5,.41),(.94,.99),(.94,.02)],'1':[(.13,.77),(.55,.99),(.55,.03)],'.':[(.48,.03),(.50,.09)]}
    s.line([(x+a*w,y+b*h) for a,b in seg[ch]],col,h*.13)
def wall_texture(P,side=False):
    pal=P['paint']; seed=P['seed']+(55 if side else 29)
    s=Surface(((-7.3 if side else P['pool']['west'])-.03,-.02,(Y+.02 if side else 12),2.05),pal['plaster'],seed,243)
    r=s.rng
    colors=['#71a4a6','#82aaa9','#8cb1ac','#83a8a8','#769da3','#96b1a9','#76a2a5','#8aa9a9']
    if side:colors=[blend(t,'#536e82',.30) for t in colors]
    s.field(colors,seed,.01,.66)
    # Fall of old plaster: vertical passages widen under the interrupted edge of the water stain.
    for i in range(135):
        x=r.uniform(s.u,s.u1);h=r.uniform(.18,1.23);z=r.uniform(.02,.43)
        col=blend(r.choice(colors),r.choice(['#99aaa1','#6c9397','#9db5a8']),.48)
        for j in range(r.randint(2,8)):
            s.dab(r.gauss(x,.075),z+h*r.uniform(.23,.76),h*r.uniform(.21,.87),r.uniform(.016,.11),math.pi/2+r.uniform(-.10,.10),col,.5)
    for i in range(6):
        z=1.57-i*.022
        lower=[];upper=[]
        for x in np.arange(s.u,s.u1+.03,.033):
            a=.013*wave(5.3*x)+.007*wave(16*x)
            upper.append((x,z+a+r.uniform(-.008,.006)))
            lower.append((x,z-.022-r.uniform(.002,.04)-a*.4))
        s.poly(upper+lower[::-1],['#afbbab','#97ab9e','#94a597','#a2ad9c','#97a79a','#88a099'][i])
    for k in range(200):
        a=r.uniform(s.u,s.u1); span=r.uniform(.06,.8)
        z=r.gauss(1.49,.047);col=r.choice(['#82998d','#acb3a0','#b5bfad','#a4ad95','#9aab99','#b6bead'])
        for j in range(r.randrange(2,17)):
            x=r.gauss(a,span*.20);y=r.gauss(z,.03)
            s.dab(x,y,r.uniform(.018,.19),r.uniform(.004,.029),r.uniform(-.15,.15),tint(col,r.uniform(-4,2)),.3)
        if r.random()<.42:
            h=r.uniform(.05,.46);s.dab(a,z-h*.5,.009+h,r.uniform(.006,.03),1.57,col,.4)
    for _ in range(230):
        x=r.uniform(s.u,s.u1);z=r.uniform(.04,1.39)
        s.dab(x,z,r.uniform(.022,.20),r.uniform(.005,.025),r.uniform(-.6,.35),r.choice(['#a9bbae','#97b1aa','#719799','#b2bdb0']),.55)
    # Glazed tile course, worn rim and two integral depth plaques.
    s.rect((s.u,1.661),(s.u1,1.975),'#afbbb0')
    x=s.u
    cream=['#ddd9be','#d4d5bc','#dedcc5','#d1d1b8','#e2ddc6']
    blue=['#526f7d','#576e7d','#567781','#647c83','#486d7b']
    tiles=[]
    while x<s.u1:
        k=len(tiles); base=r.choice(blue if k%2==0 else cream);tiles.append(x)
        s.rect((x+.008,1.683),(x+.269,1.942),base)
        s.line([(x+.014,1.7),(x+.014,1.929),(x+.26,1.929)],tint(base,12),.005)
        for _ in range(12):
            s.dab(r.uniform(x+.023,x+.247),r.uniform(1.7,1.924),r.uniform(.013,.048),r.uniform(.003,.016),0,tint(base,r.uniform(-7,9)),.2)
        x+=.279
    if not side:
        for x in [-3.62,3.65,9.13]:
            s.rect((x-.082,1.66),(x+1.11,1.962),'#a5aba3')
            s.rect((x-.064,1.679),(x+1.09,1.949),'#dfddc6')
            for ch,dx,w in [('2',.012,.134),('.',.194,.057),('0',.292,.136),('M',.665,.204)]:
                glyph(s,ch,x+dx,1.714,w,.196,'#526b75')
            for j in range(23):
                s.dab(r.uniform(x,x+1.02),r.uniform(1.682,1.946),r.uniform(.007,.026),.005,-.02,'#cccdb7',.2)
    s.rect((s.u,1.96),(s.u1,2.045),'#c0bcaa')
    for _ in range(600):
        x=r.uniform(s.u,s.u1);s.dab(x,r.uniform(1.973,2.037),r.uniform(.045,.98),r.uniform(.003,.035),0,r.choice(['#d6ccba','#b9b6aa','#e0d5bf','#bbbaac']),.6)
    return s
def deck_texture(P):
    s=Surface((-12,-7.25,12,14.6),P['paint']['deck'],P['seed']+23,102)
    s.field(['#cfbeaa','#c5b3a2','#bcae9e','#cfbfaa','#bcb3a5','#d7c8b3','#b9ac9f','#d2bbab'],0,.06,1.6)
    r=s.rng
    for y in np.arange(-9.4,15,1.59):
        for x in np.arange(-12.1,13,1.62):
            off=.81 if int(round((y+9.4)/1.59))%2 else 0; a=x+off
            s.line([(a,y),(a+1.63,y)],r.choice(['#b7ad9f','#b4a89b','#beb1a1']),.013)
            s.line([(a,y),(a,y+1.59)],r.choice(['#b7ad9f','#b7ada0','#b7ad9f']),.010)
            if r.random()<.59:s.line([(a+.013,y+.018),(a+r.uniform(.4,1.42),y+.018)],'#d6c7b1',.010)
    return s
def cast_surface(s,o,u,v,d,forms,strength=.48):
    # Project each blocking volume along the light rays. Clip at the receiving plane.
    # The same world blockers cast onto each tread/riser and the basin bottom.
    normal=np.cross(u,v);dg=d@normal
    if abs(dg)<1.e-6:return
    mask=Image.new('L',s.im.size);draw=ImageDraw.Draw(mask)
    for ps in forms:
        ps=np.asarray(ps);q=(o-ps)@normal/dg
        valid=q>=-.012
        if not np.any(valid):continue
        pts=ps[valid]+q[valid,None]*d-o
        xy=[s.px((p@u,p@v)) for p in pts]
        if len(xy)<3:continue
        # Andrew's convex hull in the support paint coordinates.
        pts2=sorted(set(xy))
        if len(pts2)<3:continue
        def half(arr):
            out=[]
            for pt in arr:
                while len(out)>=2:
                    a,b=out[-2:]
                    if (b[0]-a[0])*(pt[1]-a[1])-(b[1]-a[1])*(pt[0]-a[0])>0:break
                    out.pop()
                out.append(pt)
            return out
        hull=half(pts2)[:-1]+half(pts2[::-1])[:-1]
        if len(hull)>2:draw.polygon(hull,fill=round(strength*255))
    # A cool, translucent shadow preserves the colour breaks in the paint below.
    muted=s.im.convert('RGB',(.73,.03,.01,8,.01,.73,.03,17,.02,.03,.77,23))
    s.im.paste(muted,(0,0),mask.filter(ImageFilter.GaussianBlur(s.k*.009)))
def ball(p,radii):
    return [p+np.array(radii)*V(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)) for a in np.arange(0,6.28,math.pi/4) for b in [-math.pi/2,-.61,.1,.71,math.pi/2]]
def stick(a,b,ra,rb):return ball(a,[ra,ra,ra])+ball(b,[rb,rb,rb])
def blockers(ws):
    group=[]
    for w in ws:
        for L in w.limbs:
            for u,v,ra,rb in [('sh','el',.11,.091),('el','hand',.091,.056),('hip','knee',.13,.095),('knee','foot',.101,.070)]:
                group.append(stick(L[u],L[v],ra,rb))
            group.append(stick(L['foot']-w.f*.065,L['foot']+w.f*.13,.082,.065))
        group.append(ball(w.head(),(.125,.113,.157)))
        group.append(ball((w.limbs[0]['sh']+w.limbs[1]['sh'])*.5,(.185,.19,.12))+ball((w.limbs[0]['hip']+w.limbs[1]['hip'])*.5,(.184,.156,.11)))
    raw=ropepath(ws)[::3]
    for a,b in zip(raw,raw[1:]):
        group.append([a+EX*.043,a-EX*.043,a+EY*.043,a-EY*.043,b+EX*.043,b-EX*.043,b+EY*.043,b-EY*.043])
    return group
def ladder_struts(x):
    return [V(x,y,z) for y,z in [(6.38,2.04),(6.38,2.41),(6.36,2.53),(6.29,2.62),(6.17,2.67),(6.00,2.68),(5.87,2.65),(5.77,2.58),(5.70,2.46),(5.64,2.21),(5.60,1.90),(5.60,.56),(5.65,.44),(5.74,.41)]]
def tubes(c,ps,diam,metal=True):
    r=Random(int(149*ps[0][0])%1000+123)
    for j,(a,b) in enumerate(zip(ps,ps[1:])):
        wa=np.linalg.norm(c.p(a)-c.p(a+EX*diam))
        wp=max(.8,wa)
        a1=c.p(a);b1=c.p(b)
        c.line([a1,b1],'#5d7477',wp)
        if metal:
            offset=np.array([wp*.17,-wp*.16])
            c.line([a1+offset,b1+offset],r.choice(['#d1d3c0','#c3c8bd','#d9d9c7']),wp*.38)
            if r.random()<.67:c.line([a1+offset,(b1+offset)*.62+(a1+offset)*.38],'#e1deca',wp*.20)
def ladder(c,x):
    for a in [x,x+.58]:
        c.face(quad(a-.065,a+.065,6.316,6.442,2.045),'#86948f')
        tubes(c,ladder_struts(a),.034)
    for i in range(5):
        z=.55+i*.29
        a=V(x,5.6,z);b=V(x+.58,5.6,z)
        c.face([a,b,b-EZ*.036,a-EZ*.036],'#627a7d')
        c.face([a,b,b-EY*.080,a-EY*.080],'#c8ccbb')
        c.path([a-EY*.073,b-EY*.073],'#a5afa7',.54)
def bench(c,x,y):
    # Worn timber rails and two iron frames, all located on their footplates.
    r=Random(6);w=2.28
    for xx in [x+.30,x+w-.30]:
        for yy in [y,y+.49]:
            c.face(quad(xx-.07,xx+.07,yy-.028,yy+.075,2.011),'#7b827a')
            c.path([(xx,yy,2.02),(xx,yy+.06,2.46)],'#6c7774',2.25)
        c.path([(xx,y+.04,2.45),(xx,y+.45,2.456),(xx,y+.58,2.93)],'#606e6c',2)
    for j in range(3):
        yy=y+.03+j*.155
        c.face(quad(x,x+w,yy,yy+.12,2.47),'#b6a78a')
        c.face(wall(x,x+w,yy,2.431,2.47),'#827e6d')
    for j in range(3):
        z=2.57+j*.14;yy=y+.51+j*.025;color=['#a49b82','#a99c83','#a5987e'][j]
        c.face(wall(x,x+w,yy,z,z+.11),color)
        c.path([(x,yy,z+.105),(x+w,yy,z+.105)],'#c4b69a',.84)
        for k in range(12):
            t=r.uniform(x,x+w-.1);zz=z+r.uniform(.02,.08)
            c.path([(t,yy,zz),(t+r.uniform(.03,.25),yy,zz)],tint(color,r.uniform(-9,8)),.53)
def fence(c):
    # Galvanised diamond mesh progressively lost against the winter shrubs.
    r=Random(776);y=13.91;bottom=2.08;h=1.39
    for slope in [-1.8,1.8]:
        for x in np.arange(-23,21,.203):
            if r.random()<.075:continue
            t=r.choice([0,0,0,r.uniform(.05,.27)])
            z=r.choice([h,h,h,r.uniform(.94,1.38)])
            c.path([(x+t/slope,y,bottom+t),(x+z/slope,y,bottom+z)],r.choice(['#a6aba0','#adb1a4','#b5b7a9','#989f94']),.34)
    for x in np.arange(-23,22,2.68):
        c.path([(x,y,2.00),(x,y,3.54)],'#7b8880',1.48)
        c.path([(x+.011,y,2.09),(x+.011,y,3.52)],'#bcc1ad',.49)
    c.path([(-22,y,3.48),(21,y,3.48)],'#8e998e',1.06)
    c.path([(-22,y,3.495),(21,y,3.495)],'#c4c6b4',.48)
def leaves(s,x,y,count,spread):
    r=s.rng
    for _ in range(count):
        dx=r.gauss(0,spread);dy=r.gauss(0,spread*.24);cx=x+dx;cy=y+dy
        ln=r.uniform(.022,.081);wh=ln*r.uniform(.30,.53);ang=r.uniform(-2.0,2.2)
        vx,vy=math.cos(ang)*ln,math.sin(ang)*ln
        a=(cx-vx*.5,cy-vy*.5);b=(cx+vx*.5,cy+vy*.5)
        col=r.choice(['#9b8b68','#a49471','#a29577','#989376','#bcac88','#b5a17b'])
        s.poly([a,(cx-vy/ln*wh,cy+vx/ln*wh),b,(cx+vy/ln*wh*.55,cy-vx/ln*wh*.55)],col)
        s.line([a,b],tint(col,15),.005)
def drain(s,x,y):
    # A recessed brass-toned perforated drain set flush in the pool bottom.
    w=.42;h=.37
    s.rect((x-.012,y-.012),(x+w+.012,y+h+.012),'#a3ac9b')
    s.rect((x,y),(x+w,y+h),'#8a988d')
    s.rect((x+.013,y+.014),(x+w-.016,y+h-.018),'#b0b3a0')
    for i in range(8):
        xx=x+.034+i*.048
        s.rect((xx,y+.035),(xx+.020,y+h-.035),'#77867d')
        s.line([(xx+.023,y+.035),(xx+.023,y+h-.037)],'#cbcab3',.008)
def setting(c,P,ws):
    seed=P['seed'];pal=P['paint'];west=P['pool']['west'];d=np.asarray(P['shadow_direction'])
    creatures=blockers(ws)
    stairs=[]
    for i in range(1,9):
        y=nose(i);z=step(i)
        stairs.append([V(LEFT,yy,zz) for yy in [y,y+DEPTH] for zz in [0,z]]+[V(RIGHT,yy,z) for yy in [y,y+DEPTH]])
    ladx=-5.63
    ladderforms=[]
    for a in [ladx,ladx+.58]:
        ps=ladder_struts(a)
        ladderforms.extend(stick(u,v,.018,.018) for u,v in zip(ps,ps[1:]))
    for i in range(5):
        z=.55+i*.29;ladderforms.append(stick(V(ladx,5.6,z),V(ladx+.58,5.6,z),.028,.028))
    park(c,seed+80)
    deck=deck_texture(P);o=V(0,0,Z)
    for x in np.arange(-20,20,2.68):
        cast_surface(deck,o,EX,EY,d,[stick(V(x,13.91,2),V(x,13.91,3.54),.016,.021)],.35)
    # The deck and the bench share the same two ground contacts.
    bx=-2.15;by=11.15
    occ=[]
    for j in range(3):
        yy=by+.03+j*.155
        occ.append(np.array(quad(bx,bx+2.28,yy,yy+.12,2.47)))
        occ.append(np.array(wall(bx,bx+2.28,by+.51+j*.025,2.57+j*.14,2.68+j*.14)))
    for x in [bx+.3,bx+1.98]:
        for yy in [by,by+.49]:
            occ.append(stick(V(x,yy,2),V(x,yy+.06,2.46),.026,.026))
    cast_surface(deck,o,EX,EY,d,occ+ladderforms,.65)
    for x in [-8,-6.8,-.2,3.1]:
        leaves(deck,x,13.8,37,.47)
    deck.place(c,o,EX,EY,[(west-3,Y),(12,Y),(12,14.6),(west-3,14.6)])
    fence(c);bench(c,bx,by)
    # Fascia of the coping and horizontal gutter.
    def coping(x1,x2):
        c.face(quad(x1,x2,Y, Y+.31,2.04),'#ded5bf')
        r=Random(17)
        for x in np.arange(x1,x2,.63):
            c.face(quad(x+.009,min(x2,x+.618),Y,Y+.302,2.041),r.choice(['#ded8c3','#dcd4bd','#d2cbb8','#e1d7bf']))
            c.path([(x,Y,2.041),(x,Y+.305,2.041)],'#a8aba0',.57)
        c.face(quad(x1,x2,Y+.33,Y+.439,2.001),'#9b9f91')
        for x in np.arange(x1,x2,.053):
            c.path([(x,Y+.342,Z+.003),(x+.009,Y+.428,Z+.003)],'#cbcab5',.76)
    coping(west,11.8)
    fl=floor_texture(P)
    for x in [-6.0,-4.3,-.7,.6,2.1]:leaves(fl,x,5.59,17,.36)
    leaves(fl,1.98,.95,21,.24);leaves(fl,-6.3,-2.83,5,.24);leaves(fl,-3.9,-.8,4,.48)
    drain(fl,-4.16,-1.22)
    cast_surface(fl,V(0,0,0),EX,EY,d,stairs+creatures+ladderforms,.74)
    fl.place(c,V(0,0,0),EX,EY)
    back=wall_texture(P);cast_surface(back,V(0,Y,0),EX,EZ,d,ladderforms,.75)
    back.place(c,V(0,Y,0),EX,EZ)
    side=wall_texture(P,True);side.place(c,V(west,0,0),EY,EZ)
    deck.place(c,o,EX,EY,[(west-3,-7.15),(west,-7.15),(west,Y),(west-3,Y)])
    c.face(quad(west-.27,west,-7.14,Y,2.04),'#d8d0b8')
    for y in np.arange(-7.1,Y,.63):c.path([(west-.27,y,2.04),(west,y,2.04)],'#a9ac9e',.7)
    ladder(c,ladx)
    # Individual support paint is re-used along each step with its own worn leading edge.
    railblocks=[]
    for x in [6.46,7.08]:
        ps=railpath(x);railblocks.extend(stick(a,b,.022,.022) for a,b in zip(ps,ps[1:]))
    for i in range(8,0,-1):
        y=nose(i);h=step(i)
        sidep=Surface((y,-.01,y+DEPTH,h+.009),'#819a9a',seed+221+i,158)
        sidep.field(['#8aa5a2','#789498','#94aaa5','#88a2a5'],0,.04,.55)
        sidep.place(c,V(LEFT,0,0),EY,EZ)
        front=Surface((LEFT,step(i-1),RIGHT,h),'#97aeaa',seed+270+i,165)
        front.field(['#849f9e','#a1b5ac','#9dafaa','#a0b2aa','#93aaa8'],0,.005,.55)
        for _ in range(75):
            x=front.rng.uniform(LEFT,RIGHT);z=front.rng.uniform(h-.067,h-.011)
            front.dab(x,z,front.rng.uniform(.04,.38),front.rng.uniform(.008,.041),.01,front.rng.choice(['#91a59e','#b0b9a7','#a7b4a6']),.55)
        cast_surface(front,V(0,y,0),EX,EZ,d,creatures+railblocks,.76)
        front.place(c,V(0,y,0),EX,EZ)
        tread=Surface((LEFT,y,RIGHT,y+DEPTH),pal['treads'],seed+190+i,137)
        tread.field(['#c6c6b0','#c5c7b0','#bbc2b0','#d1cbb3','#c6c5af','#b4bfb0'],0,.02,.78)
        tread.rect((LEFT,y),(RIGHT,y+.039),'#dcd7bf')
        for x in np.arange(LEFT+.34,RIGHT,.69):tread.line([(x,y),(x,y+DEPTH)],'#afb5a5',.012)
        for _ in range(145):
            x=tread.rng.uniform(LEFT,RIGHT);yy=y+tread.rng.uniform(0,.041)
            tread.dab(x,yy,tread.rng.uniform(.02,.11),tread.rng.uniform(.003,.023),0,tread.rng.choice(['#c9c8af','#adb7a6','#e6ddc2']),.33)
        if i in [2,5,7]:leaves(tread,LEFT+.12,y+.48,5,.13)
        cast_surface(tread,V(0,0,h),EX,EY,d,creatures+railblocks,.76);tread.place(c,V(0,0,h),EX,EY)
