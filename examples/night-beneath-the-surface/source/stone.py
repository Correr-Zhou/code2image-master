"""A hewn arch, its broken arrises, drainage scars, and attached miniature flora."""
import numpy as np
import cv2
from geometry import arr,ellipse,path,bezier
from plate import noise

def draw_stone(p,scene,camera,rng):
    x=np.linspace(-440,scene.stone_end,2200)
    lip=camera(scene.stone(x,0))
    front=camera(scene.stone(np.minimum(x,scene.stone_end-26),1))
    # Front face and the narrow receding cheek meet along the exposed right arris.
    end=front[-1];back=lip[-1]
    cheek=np.array([back,back+[2,24],back+[-3,40],back+[-2,69],back+[-5,77],back+[-4,186],
                    back+[-4,410],back+[-8,690],end+[-7,690],end+[-2,301],end+[0,160],end+[-1,52],end])
    reg=p.region(cheek)
    if reg:
        a,m,X,Y=reg; f=noise(X,Y,9,19)
        Platefill(p,reg,.42+.20*f+.06*np.cos(X*.35+f*5))
    front_outline=np.vstack((front,end+[-1,137],end+[-2,255],end+[-4,650],front[0]+[0,660]))
    reg=p.region(front_outline)
    _,mask,X,Y=reg
    rim=np.interp(X,front[:,0],front[:,1]);below=Y-rim
    large=noise(X*.88,Y,7,130)
    middle=noise(X*1.04,Y,5,42);grain=noise(X*.90,Y,11,8)
    flow=np.sin(Y*.099+X*.008+large*4.6+middle*1.3)
    d=.045+.145*large+.090*middle+.040*(grain-.5)+.025*np.maximum(flow,0)**3
    d+=.14*np.exp(-np.maximum(below,0)/42)
    d+=.15*np.exp(-abs(X-end[0])/22)*(.5+middle)
    # Downward stains beneath old seams dissolve into the broader stone plane.
    for cx,l,w in [(98,116,19),(245,100,24),(378,170,14),(496,82,15),(576,184,8)]:
        d+=.095*np.exp(-((X-cx-5*np.sin(Y/52))/w)**2)*np.exp(-np.maximum(below,0)/l)
    # Two sides of an abraded shallow rebate. Its edges fail in worn places.
    arch=below-25-5*np.sin(X*.023)-6*(middle-.5)
    side=end[0]-21-X-1.6*np.sin(Y*.032)
    track=np.minimum(arch,side)
    intact=np.clip((noise(X,Y,24,52)-.19)*1.45,0,1)
    d+=intact*(.175*np.exp(-(track/3.5)**2)-.12*np.exp(-((track-4.6)/2.7)**2))
    Platefill(p,reg,d)
    # Weathering marks follow sediment runs, broken before they can resemble inscriptions.
    for k in range(290):
        sx=rng.uniform(-20,end[0]-11)
        sy=np.interp(sx,front[:,0],front[:,1])+rng.uniform(10,255)
        length=rng.lognormal(1.65,.93)
        length=min(length,end[0]-sx-4)
        if length<1:continue
        ts=np.linspace(0,1,max(5,int(length/2)))
        line=np.c_[sx+ts*length,sy+length*ts*rng.uniform(-.19,.12)+np.sin(ts*5)*rng.uniform(.1,1.1)]
        if k%6==0:p.stroke(line+[0,1],.075,.8)
        p.stroke(line,rng.uniform(.13,.38),rng.uniform(.6,1.25))
    # Transverse fracture with subordinate hairline branches and a subdued light lip.
    for x0,depth,way in [(336,87,[(0,0),(12,-10),(24,-9),(37,-23),(46,-23),(58,-35),(67,-34)]),
                         (336,87,[(49,-25),(52,-14),(58,-11),(60,-4)]),
                         (10,43,[(0,0),(16,-1),(33,-14),(48,-13),(55,-19)])]:
        pts=camera(scene.stone([x0],1))[0]+[0,depth]+arr(way)
        p.stroke(pts+[0,1.2],.065,1.8);p.stroke(pts,.30,.85)
    # The chamfer is the light-receiving plane, with a chipped lower lip.
    reg=p.region(np.vstack([lip,front[::-1]]))
    _,mask,X,Y=reg
    a=np.interp(X,lip[:,0],lip[:,1]);b=np.interp(X,front[:,0],front[:,1])
    h=np.clip((Y-a)/np.maximum(b-a,1),0,1)
    f=noise(X,Y,33,20);g=noise(X,Y,31,6)
    # Effective plane normal from the crest slope and width under raking NW light.
    slope=np.interp(X,lip[:,0],np.gradient(lip[:,1],lip[:,0]))
    lit=np.clip((.8+slope*.31)/np.sqrt(1+slope*slope),.25,1)
    dens=.16+.24*(1-lit)+.29*f+.085*g-.095*np.sin(h*np.pi)
    dens+=.14*np.exp(-((h-.90)/.095)**2)-.10*np.exp(-((h-.98)/.04)**2)
    Platefill(p,reg,dens)
    for i in range(250):
        xx=rng.uniform(-115,scene.stone_end-2);depth=rng.uniform(.03,.95)
        center=camera(scene.stone([xx],depth))[0]
        a=rng.uniform(1.2,7.1);b=rng.uniform(.5,2.6)
        pts=center+arr([[-a,-b*.2],[-a*.35,-b],[a*.8,-b*.67],[a,.1],[a*.35,b],[-a*.56,b*.58]])
        p.shape(pts+[.1,.7],.11);p.shape(pts,rng.uniform(.29,.58))
    # Chipped scraps break the moulded crease only along short runs.
    for _ in range(70):
        xx=rng.uniform(-140,scene.stone_end-24);length=rng.uniform(1.4,10)
        xs=np.linspace(xx,xx+length,10);q=camera(scene.stone(xs,1))
        p.stroke(q+[0,.4],rng.uniform(.33,.59),rng.uniform(.6,1.7))
    return front

def Platefill(p,reg,field):
    p.fill(reg,np.broadcast_to(field,reg[0].shape))

def patch(p,c,rx,ry,count,rng,role=1.0):
    """Foliose thalli. Folded forked ends grow outward from an irregular, shared holdfast."""
    c=arr(c); k=rng.uniform(0,6,4)
    # Branch ends develop in uneven sectors leaving open bays between lobes.
    angles=np.linspace(0,2*np.pi,145)
    edge=.78+.18*np.cos(3*angles+k[0])+.11*np.sin(7*angles+k[1])+.053*np.cos(13*angles+k[2])
    bed=c+np.c_[rx*edge*np.cos(angles),ry*edge*np.sin(angles)]
    p.shape(bed+[.7,1.8*role],.44)
    p.shape(bed,.33)
    shoots=[]
    for j in range(count):
        a=rng.random()*np.pi*2;r=np.sqrt(rng.random())
        edge=1+.18*np.cos(3*a+k[0])+.11*np.sin(7*a+k[1])
        q=c+arr([rx*r*edge*np.cos(a),ry*r*edge*np.sin(a)])
        ang=np.arctan2(.69*np.sin(a),np.cos(a))+rng.uniform(-.77,.77)
        L=rng.uniform(6.3,16.0)*role*(.75+.4*r);w=L*rng.uniform(.26,.54)
        shoots.append((q,ang,L,w,rng.uniform(-.45,.55)))
    shoots.sort(key=lambda v:v[0][1])
    for j,(q,ang,L,w,curl) in enumerate(shoots):
        along=arr([np.cos(ang),np.sin(ang)*.87]);across=arr([-np.sin(ang),np.cos(ang)*.77])
        # Differently notched termini and a wavy underside suggest overlapping thallus lobes.
        local=path([-.46,0],[
            ([-.32,-.73],[-.13,-.31],[.03,-.58]),([.25,-.7],[.29,-1.04],[.46,-.87]),
            ([.66,-.70],[.91,-1.12],[1,-.79]),([1.11,-.51],[.93,-.25],[.78,-.14]),
            ([.71,.03],[.92,-.06],[.96,.18]),([1.12,.51],[.79,1.05],[.57,.77]),
            ([.42,.51],[.39,.84],[.25,.65]),([.10,.45],[.035,.70],[-.1,.45]),
            ([-.26,.3],[-.48,.33],[-.46,0])],n=7)
        u,v=local.T
        shape=q+u[:,None]*L*along+(v+curl*np.sin(u*3))[:,None]*w*across
        p.shape(shape+[.69,1.78*role],rng.uniform(.49,.77))
        p.shape(shape,rng.uniform(.048,.23))
        if j%3!=0:
            p.stroke(shape[15:36],rng.uniform(.013,.065),1.03*role)
            crease=q+np.linspace(-.15,.65,11)[:,None]*L*along+np.sin(np.linspace(0,2.8,11))[:,None]*across*w*.19
            p.stroke(crease,rng.uniform(.28,.47),.80*role)
        if j%5==0:
            p.shape(ellipse(q+along*L*.36,along*1.7*role,across*1.28*role),rng.uniform(.36,.61))
    # Apothecia share a roof of overlapping lobes; small raised rims shelter an off-centre disc.
    for j in range(int(count*.30)):
        u,v=rng.normal(0,.34,2)
        if u*u+v*v>.85:continue
        q=c+arr([u*rx,v*ry])
        a=rng.uniform(1.05,4.0)*role;b=a*rng.uniform(.44,.77)
        angle=rng.uniform(-.6,.5)
        e1=arr([np.cos(angle),np.sin(angle)])*a;e2=arr([-np.sin(angle),np.cos(angle)])*b
        p.shape(ellipse(q+[.5,.9],e1*1.22,e2*1.43),.51)
        p.shape(ellipse(q,e1*1.23,e2*1.34),.08)
        p.shape(ellipse(q+[.06,-.12],e1*.88,e2*.83),rng.uniform(.48,.72))

def crust(p,c,rx,ry,rng):
    """Areal crusts split into small mineral-like tiles around a shared colony margin."""
    c=arr(c);t=np.linspace(0,2*np.pi,200);ph=rng.random(5)*6.28
    r=1+.19*np.sin(3*t+ph[0])+.12*np.cos(7*t+ph[1])+.08*np.sin(13*t+ph[2])+.035*np.cos(23*t+ph[3])
    rim=c+np.c_[rx*r*np.cos(t),ry*r*np.sin(t)+.19*rx*r*np.cos(t)]
    reg=p.region(rim)
    if reg is None:return
    a,m,X,Y=reg
    warp=noise(X,Y,17,4.8);xx=X+warp*2.7;yy=Y+noise(X,Y,42,3.5)*2.7
    d1=np.full_like(X,1e8);d2=d1.copy();value=np.zeros_like(X)
    n=max(18,int(rx*ry/10))
    for i in range(n):
        delta=rng.uniform(-1.24,1.24,2)*[rx,ry]
        q=c+delta+[0,.19*delta[0]]
        dd=(xx-q[0])**2+1.5*(yy-q[1])**2
        nearer=dd<d1;d2=np.minimum(d2,np.where(nearer,d1,dd))
        value=np.where(nearer,rng.uniform(.034,.19),value);d1=np.minimum(d1,dd)
    gap=np.sqrt(d2)-np.sqrt(d1)
    edge=cv2.distanceTransform(m,cv2.DIST_L2,3)/p.scale
    f=value+.20*np.exp(-(gap/.56)**2)+.04*warp
    f+=.18*np.exp(-edge/1.7)-.13*np.exp(-((edge-1.7)/.8)**2)
    p.fill(reg,np.clip(f,0,1))
    for j in range(int(rx*.65)):
        q=c+rng.normal(0,.40,2)*[rx,ry]
        z=rng.uniform(.45,1.35)
        p.shape(ellipse(q,[z,0],[.12*z,z*.76]),rng.uniform(.39,.70))

def habitats(p,s,c,rng):
    # A chain on the damp arris; broader islands continue at wider intervals down the face.
    groups=[(-28,.35,21,4,42,9,74,1.05),(53,.57,6,0,22,6,33,.74),
        (145,.55,0,2,45,10,61,1.24),(200,.57,3,17,17,8,22,.79),
        (317,.38,-3,1,22,7,38,.78),(407,.48,8,1,16,6,34,.69),
        (492,.31,0,-1,24,5,43,.78),(552,.47,-4,2,20,5,35,.76),
        (622,.55,-3,1,13,5,22,.68),
        (90,1,0,59,48,19,72,1.24),(151,1,-2,72,13,8,23,.73),
        (287,1,3,113,28,15,51,.83),(333,1,0,137,13,8,16,.70),
        (529,1,-4,65,40,16,63,1.13),(558,1,4,94,16,9,26,.77)]
    for x,dep,y,rx,ry in [(88,1,39,59,13),(187,1,55,34,12),(237,1,27,29,8),
        (294,1,89,45,16),(323,1,123,21,13),(467,1,55,33,8),(526,1,50,33,12),
        (380,1,0,23,6)]:
        crust(p,c(s.stone([x],dep))[0]+[0,y],rx,ry,rng)
    for x,dep,dx,dy,rx,ry,n,size in groups:
        cen=c(s.stone([x],dep))[0]+[dx,dy]
        patch(p,cen,rx,ry,n,rng,size)
    # Compressed lanceolate moss leaves gather around the capsule bases.
    for x,n in [(s.tip[0]-7,145),(s.tip[0]+12,53),(295,35),(515,72),(109,50)]:
        base=c(s.stone([x],0))[0]
        for j in range(n):
            pos=base+[rng.normal(0,8.4),rng.normal(2.4,1.8)]
            h=rng.uniform(2,7.6);tilt=rng.uniform(-4.4,4.4);w=rng.uniform(.45,1.3)
            pts=pos+arr([[-w*.45,.3],[-w+tilt*.3,-h*.47],[tilt,-h],[w+tilt*.42,-h*.33],[.6,0]])
            p.shape(pts,rng.uniform(.24,.63))
            if j%5==0:p.stroke([pos,pos+[tilt*.81,-h*.83]],.09,.48)

def capsules(p,s,c,rng):
    for j,q in enumerate(s.stems()):
        line=c(q)
        # Stem ends at the rear of the head. In the brushed plant its lip just grazes the wing.
        if j==3:
            head=c(s.tip)+[5.7,9.6];axis=arr([.984,-.178]);length=5.05;width=2.28
            base=head-axis*length*.78
            start=line[0];line=bezier(start,start+[-5,-13],base+[-8,3],base,48)
        else:
            head=line[-1];axis=line[-1]-line[-5];axis/=np.linalg.norm(axis)
            a=rng.uniform(-.55,.49);axis=arr([axis[0]*np.cos(a)-axis[1]*np.sin(a),axis[0]*np.sin(a)+axis[1]*np.cos(a)])
            length=rng.uniform(2.35,4.05);width=rng.uniform(1.12,1.72)
        perp=arr([-axis[1],axis[0]])
        p.stroke(line,.79,.97 if j==3 else .77)
        t=np.linspace(0,2*np.pi,71)
        pts=head+length*np.cos(t)[:,None]*axis+width*(.91+.2*np.cos(t))[:,None]*np.sin(t)[:,None]*perp
        p.shape(pts,.91)
        p.shape(ellipse(head-perp*width*.19,axis*length*.78,perp*width*.54),.15 if j==3 else .23)
        p.stroke([head+axis*length*.63-perp*width*.70,head+axis*length*.64+perp*width*.72],.68,.56)
