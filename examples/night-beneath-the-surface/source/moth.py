"""Four drawn wings on a banked thorax. Wing markings are tied to the membrane."""
import numpy as np
from geometry import FORE,HIND,arr,bezier,path,ellipse
from plate import noise
import cv2

def gauss(x,sigma):
    return np.exp(-(x/sigma)**2)
def step(x,width):
    return .5+.5*np.tanh(x/width)

def wing_surface(p,s,c,side,hind,rng):
    uv=HIND if hind else FORE
    outline=c(s.wing(uv,side))
    if side==1 and not hind:
        # A shallow falcate apex on the leading edge; its tip meets the capsule broadside.
        offset=np.arange(len(outline))-46
        hook=np.where(offset<0,np.exp(-(offset/16)**2),np.exp(-(offset/3.3)**2))
        outline=outline+hook[:,None]*arr([4.5,7.0])
    backdrop=p.ink.copy()
    reg=p.region(outline);plane,mask,X,Y=reg
    
    P=c(s.origin);U=c(s.origin+s.span[side])-P;V=c(s.origin+s.chord)-P
    dz=c(s.origin+s.camber_axis)-P
    inverse=np.linalg.inv(np.array([U,V]).T)
    x=X-P[0];y=Y-P[1];u=x*inverse[0,0]+y*inverse[0,1];v=x*inverse[1,0]+y*inverse[1,1]
    for _ in range(3):
        warp=16*np.sin(np.pi*u)*np.sin(v*2+1)
        xx=x-dz[0]*warp;yy=y-dz[1]*warp
        u=xx*inverse[0,0]+yy*inverse[0,1];v=xx*inverse[1,0]+yy*inverse[1,1]
    big=noise(u*300,v*200,63,42);mid=noise(u*320,v*230,37+side,9);fine=noise(X,Y,14,3)
    # The broad transverse markings bend and kink as they cross each venation fan.
    phase=v+.06*np.sin(6*u+v)-.17*u
    crimp=np.cos(phase*40+1.2)
    band=u-.064*np.sin(v*6+.55)-.025*np.sin(v*18-1.4)-.016*crimp+.020*(mid-.5)
    if not hind:
        d=.35+.17*(1-u)+.13*(big-.5)+.16*(mid-.5)+.12*(fine-.5)
        # Near-black saddle, weathered pale postmedian fascia, and submarginal lunules.
        d+=.29*(step(band-.493,.018)-step(band-.649,.012))
        d+=.22*gauss(band-.640,.018)-.32*gauss(band-.683,.021)
        d-=.14*(step(band-.691,.016)-step(band-.782,.034))
        d+=.13*gauss(band-.754,.011)+.17*gauss(band-.836-.024*crimp,.034)
        d-=.14*gauss(band-.855-.019*crimp,.012)
        d+=.20*gauss(band-.273,.030)-.21*gauss(band-.297,.017)
        # Oxidized-looking subbasal islands and three unequal marginal ripples.
        dry=.5+.5*np.sin((u*64+v*13+5*big+mid*2)*2.1)
        d+=.13*dry**4*(.4+.6*gauss(u-.3,.37))
        costa=v+.22*np.sin(np.clip(u,0,1)*1.64)+.055*np.sin(u*3.4)
        d+=.25*gauss(costa,.037)*(.40+.6*np.cos(u*79+np.cos(u*18))**2)
        # One oblique translucent discal crescent with a tapered, irregular bezel.
        A=(u-.444-.117*(v-.124))/.061;B=(v-.124)/.127
        radius=np.sqrt(A*A+B*B)+.17*B+.06*np.sin(B*3.9)
        d+=.26*gauss(radius-1.14,.29)
        d=np.where(radius<.94,.12+.11*(fine+.19*B)+.32*step(A+.18-B*.23,.22),d)
        d=np.where((radius<.83)&(A<-.1+B*.36),.045+.11*fine,d)
    else:
        r=np.sqrt((u*.97)**2+((v-.13)*.51)**2)
        wav=r-.021*np.cos(v*26)-.017*np.sin(u*33+v*3)-.019*(mid-.5)
        d=.19+.11*big+.12*mid+.09*(fine-.5)
        d+=.18*gauss(wav-.33,.069)+.28*gauss(wav-.535,.039)
        d-=.18*gauss(wav-.585,.018)
        d+=.29*step(wav-.61,.03)+.13*np.cos(wav*125+5*big)*gauss(wav-.65,.13)
        A=(u-.338-.11*(v-.690))/.093;B=(v-.690)/.14
        eye=np.sqrt(A*A+B*B+.0001)+.038*np.sin(np.arctan2(B,A)*4+.5)
        d=np.where(eye<1.25,.77-.55*gauss(eye-.99,.095)-.09*big,d)
        d=np.where(eye<.78,.37+.39*step(B+.05,.28)+.12*mid,d)
        d=np.where((A+.22)**2/.27**2+(B+.27)**2/.365**2<1,.075+.10*fine,d)
    edge=cv2.distanceTransform(mask,cv2.DIST_L2,3)/p.scale
    d+=.25*np.exp(-edge/1.32)
    if side==1:d+=.05
    # Reserve clean membrane light between larger deposits of scales.
    d=(d-.31)*1.16+.29
    p.fill(reg,np.clip(d,.015,.97))

    def project(points):
        return c(s.wing(points,side))
    def vein(start,segments,width=1.0,light=False):
        line=project(path(start,segments,n=24))
        if light:p.stroke(line+[.65,-.54],.12,width*1.42)
        p.stroke(line,.58 if not hind else .49,width)
    # Discal cell and forked radial, medial and cubital branches.
    if not hind:
        vein([.012,.047],[([.119,-.02],[.301,-.076],[.481,-.035]),([.57,-.008],[.69,-.161],[.983,-.20])],1.28,True)
        vein([.03,.082],[([.14,.102],[.301,.176],[.431,.203]),([.471,.19],[.492,.111],[.495,.082]),([.486,.03],[.479,.005],[.481,-.035])],1.06,True)
        branches=[([.48,-.031],[.71,-.082],[.908,-.13],[.982,-.18]),
                  ([.526,-.038],[.67,.012],[.830,-.073],[.979,-.113]),
                  ([.49,.056],[.662,.053],[.828,.031],[.944,.044]),
                  ([.49,.108],[.633,.13],[.814,.12],[.921,.169]),
                  ([.469,.158],[.598,.22],[.759,.20],[.882,.246]),
                  ([.429,.201],[.575,.267],[.744,.277],[.853,.36]),
                  ([.185,.139],[.407,.233],[.649,.38],[.795,.458]),
                  ([.069,.169],[.292,.34],[.506,.430],[.723,.547]),
                  ([.035,.212],[.231,.404],[.41,.547],[.660,.609])]
    else:
        vein([.013,.237],[([.102,.344],[.19,.518],[.298,.601]),([.34,.607],[.366,.53],[.405,.496])],.92,True)
        branches=[([.303,.603],[.389,.703],[.493,.794],[.582,.922]),
                  ([.342,.56],[.459,.619],[.571,.702],[.64,.81]),
                  ([.203,.493],[.295,.67],[.404,.833],[.48,.979]),
                  ([.084,.35],[.146,.58],[.260,.833],[.363,1.018]),
                  ([.022,.32],[.043,.588],[.143,.839],[.18,.969])]
    for i,(a,b,g,h) in enumerate(branches):
        vein(a,[(b,g,h)],.60+.33*(i%3==0),True)
    # Short scale striae hug the veins and break rhythm in the large fields.
    for i in range(280 if not hind else 136):
        u0=rng.uniform(.03,.98);v0=rng.uniform(-.24,1.02 if hind else .66)
        L=rng.uniform(.009,.037)
        line=project(np.array([[u0,v0],[u0+L*.47,v0+.004],[u0+L,v0+.01+rng.uniform(-.016,.016)]]))
        p.stroke(line,rng.uniform(.15,.63),rng.uniform(.29,.57))
    finished=plane.copy()
    p.ink[:]=backdrop
    cv2.copyTo(finished,mask,plane)
    # Tiny independent fringe scales descend off the trailing (not costal) boundary.
    start=49 if not hind else 42
    outer=outline[start:-62]
    for k in range(0,len(outer)-1,2):
        a=outer[k];t=outer[k+1]-a
        if np.linalg.norm(t)<.06:continue
        n=np.array([-t[1],t[0]])/np.linalg.norm(t)
        if np.dot(n,a-outline.mean(axis=0))<0:n=-n
        for off in (0,.52):
            q=a+t*off;L=rng.uniform(.9,2.5)
            p.stroke([q-n*.2,q+n*L+t*.2],rng.uniform(.22,.55),rng.uniform(.36,.66))

def leg(p,b,start,a,bend,foot,tone,w):
    chain=b(np.array([start,a,bend,foot]))
    p.stroke(chain[:2],tone,w*1.5);p.stroke(chain[1:3],tone,w);p.stroke(chain[2:],tone,w*.73)
    end=chain[-1];dr=chain[-1]-chain[-2];dr/=np.linalg.norm(dr)
    p.stroke([end,end+3.4*dr+[1,-1.7],end+4.8*dr+[1.4,-2.7]],tone,.68)

def paint_body(p,s,c,rng):
    def b(coords):
        return c(s.insect(*arr(coords).T))
    # Abdomen narrows unevenly behind the bulky thorax. Soft hair interrupts its boundary.
    abdomen=path([-99,2],[
        ([-96,-3],[-84,-8],[-74,-9]),([-58,-13],[-37,-16],[-16,-14]),
        ([-4,-12],[5,0],[-7,8]),([-26,17],[-52,17],[-70,11]),
        ([-84,8],[-94,7],[-99,2])])
    thorax=path([-31,0],[
        ([-34,-12],[-25,-18],[-15,-20]),([-6,-24],[13,-21],[18,-14]),
        ([24,-9],[23,4],[18,11]),([11,18],[-1,21],[-13,19]),
        ([-26,18],[-35,8],[-31,0])])
    P=b([[0,0]])[0];basis=(b([[1,0],[0,1]])-P).T;inv=np.linalg.inv(basis)
    for coords,which in [(abdomen,'abdomen'),(thorax,'thorax')]:
        points=b(coords);reg=p.region(points);piece,mask,X,Y=reg
        xx=X-P[0];yy=Y-P[1];a=inv[0,0]*xx+inv[0,1]*yy;v=inv[1,0]*xx+inv[1,1]*yy
        radius=13 if which=='abdomen' else 20
        edge=cv2.distanceTransform(mask,cv2.DIST_L2,3)/p.scale
        if which=='abdomen':
            rib=(a+.014*(v+4)**2+2*np.sin(a*.061))/12.4
            density=.32+.38*step(v-1,4)+.14*gauss((rib+.5)%1-.5,.10)-.28*gauss((rib+.63)%1-.5,.13)
        else:
            density=.32+.39*step(v+1,4)+.13*gauss(v-.28*a-8,4)-.24*gauss(a-13+.018*v**2,4.7)
            density-=.20*gauss(v+7-2*np.sin(a*.08),5.1)
        density+=.12*noise(X,Y,13,3.3)+.10*np.exp(-edge/1.8)
        p.fill(reg,density)
        for j in range(350 if which=='thorax' else 214):
            ix=rng.integers(1,piece.shape[1]-1);iy=rng.integers(1,piece.shape[0]-1)
            if mask[iy,ix]<240:continue
            at=arr([a[iy,ix],v[iy,ix]])
            vec=arr([-rng.uniform(1.7,5.4),rng.normal(at[1]*.10,.7)])
            p.stroke(b([at,at+vec*.5+[.08,-.1],at+vec]),rng.uniform(.13,.75),rng.uniform(.36,.73))
        # The long silky setae are drawn separately from their roots on the body.
        for k in range(0,len(coords)-1):
            base=coords[k]
            if which=='abdomen' and k%2:continue
            delta=arr([-rng.uniform(1.2,4.8),np.sign(base[1])*rng.uniform(.9,3.3)])
            p.stroke(b([base-delta*.22,base+delta]),rng.uniform(.19,.68),.48)
    # Head, compound eye, pale crown, labial palps.
    head=ellipse([22,-.9],[13.3,0],[0,13.6]);p.shape(b(head),.64)
    p.shape(b(ellipse([25,-4.6],[8.5,-.8],[.3,6.4])),.35)
    p.shape(b(ellipse([25,5.9],[6.7,-1.7],[1.40,5.4])),.91)
    p.shape(b(ellipse([27,4.2],[1.8,-.5],[.3,1.18])),.08)
    for j in range(45):
        t=rng.uniform(-np.pi*.87,np.pi*.58);r=rng.uniform(.4,1)
        q=arr([21+11*np.cos(t)*r,-2+11*np.sin(t)*r])
        p.stroke(b([q,q+[-rng.uniform(1.4,3.3),rng.uniform(-.5,1.3)]]),rng.uniform(.18,.57),.52)
    p.stroke(b(path([28,7],[([34,11],[42,6],[41,2])])),.79,1.9)
    p.stroke(b(path([25,9],[([32,14],[39,12],[40,7])])),.57,1.0)

def antennae(p,s,c,rng):
    for j in (-1,1):
        if j==-1:
            loc=path([28,-9],[([49,-26],[69,-49],[107,-39])],100)
        else:
            loc=path([29,3],[([53,22],[80,30],[111,12])],100)
        pts=c(s.insect(*loc.T))
        p.stroke(pts,.87,1.27)
        for k in np.linspace(5,94,40):
            i=int(k);t=k/99;tang=pts[min(i+1,99)]-pts[i-1];tang/=np.linalg.norm(tang)
            normal=arr([-tang[1],tang[0]])
            for side in (-1,1):
                base=pts[i];length=(np.sin(t*np.pi)**.99)*(6.9 if j<0 else 7.7)*(1 if side==j else .72)
                end=base+normal*side*length-tang*(length*.71)
                mid=base+normal*side*length*.83-tang*length*.12
                p.stroke(bezier(base,base+(mid-base)*.75,mid,end,7),rng.uniform(.59,.87),.56)
        p.stroke(pts[93:],.64,.60)

def draw_moth(p,s,c,rng):
    def b(uv):return c(s.insect(*arr(uv).T))
    # The feet have retracted after release. Two fore-tarsi reach into the open sky.
    leg(p,b,[5,5],[18,18],[25,28],[41,23],.73,1.31)
    leg(p,b,[0,6],[-6,24],[-15,43],[-37,50],.70,1.29)
    leg(p,b,[-10,5],[-26,23],[-45,45],[-63,48],.65,1.39)
    for side in (-1,1):
        wing_surface(p,s,c,side,True,rng)
        wing_surface(p,s,c,side,False,rng)
    # Near legs cross briefly in front of the dusty wing root.
    leg(p,b,[8,7],[13,19],[5,34],[-8,44],.81,1.28)
    leg(p,b,[-2,9],[-15,25],[-24,47],[-43,58],.72,1.14)
    antennae(p,s,c,rng)
    paint_body(p,s,c,rng)
