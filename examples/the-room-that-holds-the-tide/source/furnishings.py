"""Small, solid objects placed in the common projection. Metres throughout."""
import math
import numpy as np
from PIL import Image,ImageDraw
from geometry import project,door_point
from pigment import rgb,sat
TAU=math.tau

class Painter:
    def __init__(self,im,p):
        self.faces=[];self.im=im;self.p=p;self.cam=p['camera']
        self.eye=np.array([self.cam[k] for k in ('x','y','z')])
    def add(self,vertices,color,normal=None,finish='wood',fixed=False):
        pts=np.asarray(vertices,float)
        mid=np.mean(pts,axis=0)
        col=rgb(color) if isinstance(color,str) else np.asarray(color,float)
        if not fixed:
            if normal is None:normal=np.cross(pts[1]-pts[0],pts[-1]-pts[0])
            n=np.asarray(normal);n=n/(np.linalg.norm(n)+1e-12)
            eye=self.eye-mid;eye/=np.linalg.norm(eye)
            if n@eye<0:n=-n
            src=np.array([.50,1.85,.08])-mid;src/=np.linalg.norm(src)
            norm=max(0,n@src);sky=max(0,n@np.array([-.31,.78,.54]))
            col=col*(.65+.26*norm+.26*sky)+np.array([1,6,5])*norm
            if finish=='brass':
                ref=2*(n@eye)*n-eye
                hot=max(0,ref@src)**7
                col+=np.array([82,83,56])*hot+np.array([35,27,12])*max(0,ref[1])**3
            elif finish=='glass':
                col+=22*max(0,n@np.array([-.61,.68,.4]))**4
        depth=(mid[0]-self.eye[0])*math.sin(self.cam['yaw'])-(mid[2]-self.eye[2])*math.cos(self.cam['yaw'])
        self.faces.append((depth,pts,np.clip(col,0,255).astype(int)))
    def finish(self):
        w,h=self.im.size
        if not self.faces:return
        # Resolve local overlaps with reciprocal-depth interpolation. E.g. a folded
        # towel is in front of the long seat top but behind its overhanging front lip.
        data=np.array(self.im);depth=np.full((h,w),-np.inf,dtype=np.float32)
        allpts=np.vstack([row[1] for row in self.faces])
        screen=project(self.cam,allpts,w,h)
        inv=1/((allpts[:,0]-self.eye[0])*math.sin(self.cam['yaw'])-(allpts[:,2]-self.eye[2])*math.cos(self.cam['yaw']))
        offset=0
        for _,verts,c in self.faces:
            n=len(verts);poly=screen[offset:offset+n];zz=inv[offset:offset+n];offset+=n
            for j in range(1,n-1):
                ids=[0,j,j+1];tri=poly[ids];ztri=zz[ids];x,y=tri.T
                xmin=max(0,int(np.floor(min(x))));xmax=min(w,int(np.ceil(max(x)))+1)
                ymin=max(0,int(np.floor(min(y))));ymax=min(h,int(np.ceil(max(y)))+1)
                if xmin>=xmax or ymin>=ymax:continue
                det=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
                if abs(det)<1e-7:continue
                Y,X=np.ogrid[ymin:ymax,xmin:xmax];dx=X+.5-x[2];dy=Y+.5-y[2]
                l=((y[1]-y[2])*dx+(x[2]-x[1])*dy)/det
                m=((y[2]-y[0])*dx+(x[0]-x[2])*dy)/det
                ds=l*ztri[0]+m*ztri[1]+(1-l-m)*ztri[2]
                zbuf=depth[ymin:ymax,xmin:xmax]
                mask=(l>=-1e-6)&(m>=-1e-6)&(l+m<=1.000001)&(ds>=zbuf)
                zbuf[mask]=ds[mask];data[ymin:ymax,xmin:xmax][mask]=c
        self.im.paste(Image.fromarray(data));self.faces.clear()
    def box(self,xa,xb,ya,yb,za,zb,col):
        c=rgb(col)
        for pts,n in [
            ([(xa,ya,za),(xa,ya,zb),(xa,yb,zb),(xa,yb,za)],(-1,0,0)),
            ([(xb,ya,za),(xb,ya,zb),(xb,yb,zb),(xb,yb,za)],(1,0,0)),
            ([(xa,ya,zb),(xb,ya,zb),(xb,yb,zb),(xa,yb,zb)],(0,0,1)),
            ([(xa,yb,za),(xb,yb,za),(xb,yb,zb),(xa,yb,zb)],(0,1,0))]:
            self.add(pts,c,n)
    def ring(self,transform,profile,col,sides=42,finish='wood',flute=0):
        th=np.linspace(0,TAU,sides+1)
        rings=[]
        for z,rad in profile:
            rings.append([transform(rad*(1+flute*math.cos(12*t))*math.cos(t),rad*(1+flute*math.cos(12*t))*math.sin(t),z) for t in th])
        for n in range(len(rings)-1):
            for j in range(sides):
                self.add([rings[n][j],rings[n][j+1],rings[n+1][j+1],rings[n+1][j]],col,finish=finish)
    def tube(self,points,r,col,finish='wood',sides=10):
        p=np.asarray(points);rings=[]
        for k,v in enumerate(p):
            t=p[min(k+1,len(p)-1)]-p[max(0,k-1)];t/=np.linalg.norm(t)+1e-12
            a=np.cross(t,[0,0,1] if abs(t[2])<.8 else [0,1,0]);a/=np.linalg.norm(a)+1e-12;b=np.cross(t,a)
            rings.append([v+r*(math.cos(j*TAU/sides)*a+math.sin(j*TAU/sides)*b) for j in range(sides)])
        for A,B in zip(rings,rings[1:]):
            for j in range(sides):self.add([A[j],A[j-1],B[j-1],B[j]],col,finish=finish)

def bench(paint):
    g=paint
    # Quarter-sawn top, a shaped apron, mortised cross-rails and turned feet.
    for x in [1.39,1.65]:
        for z in [1.62,2.74]:
            prof=[(.004,.020),(.016,.026),(.025,.027),(.036,.019),(.076,.016),(.102,.023),(.125,.016),(.19,.013),(.224,.021),(.235,.028),(.253,.026),(.272,.023),(.299,.031),(.32,.027),(.417,.029)]
            g.ring(lambda a,b,y:(x+a,y,z+b),prof,'785a43',22)
        g.tube([(x,.156,1.62),(x,.156,2.74)],.011,'6e5544')
    for z in [1.62,2.74]:g.tube([(1.39,.148,z),(1.65,.148,z)],.014,'765b46')
    g.box(1.37,1.67,.334,.432,1.56,2.79,'8b694b')
    g.box(1.342,1.70,.407,.428,1.54,2.81,'9e7856')
    g.box(1.332,1.707,.430,.465,1.525,2.83,'ab8863')
    g.box(1.338,1.702,.465,.473,1.533,2.824,'ae8f6e')
    # Long grain follows the seat. Broad figures are distributed along its length.
    ran=np.random.default_rng(661)
    for j in range(840):
        x=ran.uniform(1.34,1.699);z=ran.uniform(1.534,2.80);finish=min(2.823,z+ran.uniform(.021,.68))
        dx=ran.uniform(.0004,.0018);dy=ran.uniform(-.001,.001)
        g.add([(x,.474,z),(x+dx,.474,z+.008),(x+dy,.474,finish)],(ran.uniform(144,174),ran.uniform(116,139),ran.uniform(85,106)),fixed=True)
    for j in range(38):
        z0=1.54+j*.0336;z1=z0+.0336
        c=rgb('b19470')+2.5*math.cos(j*1.3)
        g.add([(1.332,.446,z0),(1.332,.454,z1),(1.332,.455,z1),(1.332,.447,z0)],c,fixed=True)
    for j in range(22):
        f=j/22
        c=rgb('a88a68')*(.78+.18*f)
        z0=2.176+f*.066;z1=z0+.066/22
        g.add([(1.365,.4745,z0),(1.686,.4745,z0),(1.686,.4745,z1),(1.365,.4745,z1)],c,fixed=True)
    # Rounded returns of two folded bath towels: sections sag very slightly between folds.
    def bottom_towel(xa,xb,za,zb,y,th,col,phase):
        # A folded length of cloth wraps back on itself at the visible short end.
        # Use a flattened capsule section whose radius shrinks under the next fold.
        base=rgb(col)
        def coords(t,theta):
            x=xa+(xb-xa)*t
            pinch=.72+.28*math.sin(math.pi*min(1,max(0,t)))**.50
            pinch*=1-.12*math.exp(-((t-.71)/.11)**2)
            rumple=.0037*math.sin(10*t+phase)+.0017*math.sin(t*23+phase)
            lift=th*.49*pinch
            return (x,y+th*.48+lift*math.sin(theta)+rumple,
                    zb-.026+(.024+.008*math.cos(t*4+phase))*math.cos(theta)+.004*math.sin(t*11+phase))
        ns,nt=45,19
        for j in range(ns):
            t0,t1=j/ns,(j+1)/ns;tm=(t0+t1)*.5
            for i in range(nt):
                a0,a1=-math.pi*.50+math.pi*i/nt,-math.pi*.50+math.pi*(i+1)/nt
                phi=(a0+a1)/2
                lap=math.exp(-((phi+.13+.19*math.sin(tm*5+phase))/.217)**2)
                woven=1.7*math.cos(tm*191+phase)
                ink=.11 if .142<tm<.165 or .181<tm<.189 else 0
                color=(base+7*math.sin(phi)-lap*23+woven)*(1-ink)
                g.add([coords(t0,a0),coords(t1,a0),coords(t1,a1),coords(t0,a1)],color)
            P,Q=coords(t0,math.pi/2),coords(t1,math.pi/2)
            g.add([(P[0],P[1]-.003,za),(Q[0],Q[1]-.003,za),Q,P],base)
        for t in [0,1]:
            cc=[coords(t,tht) for tht in np.linspace(-math.pi/2,math.pi/2,22)]
            x=xa if t==0 else xb
            g.add([(x,y+.002,za),cc[0],*cc[1:],(x,y+th*.85,za)],base-5)
        # Crease where the tucked layer turns behind the small rounded nose.
        for i in range(4):
            t0=.08+.217*i;t1=t0+.09
            pts=[coords(t,-.16+.10*math.sin(t*9+phase)) for t in np.linspace(t0,t1,5)]
            g.tube([(px,py,pz+.0008) for px,py,pz in pts],.00085,'939b8e',sides=5)
    bottom_towel(1.361,1.688,1.61,2.195,.477,.041,'bdbda7',.2)
    bottom_towel(1.354,1.677,1.634,2.166,.518,.041,'c7c5ac',2.4)
    # Upper linen goes over the supporting front fold and drops down the near edge.
    def cloth(u,v):
        if u<.74:
            x=1.66-.31*u/.74;y=.579+.004*np.cos(7*u+4*v)+.004*np.sin(15*v+u)
        else:
            t=(u-.74)/.26;x=1.35-.028*np.sin(t*2.42)-.012*t
            y=.579-.154*t**1.4+.011*t*np.sin(v*11+1.9)
        return (x,y,1.655+.490*v+.014*u+.007*np.sin(u*5.4)*(v-.5))
    for i in range(30):
        for j in range(72):
            u0,u1=i/30,(i+1)/30;v0,v1=j/72,(j+1)/72
            v=(v0+v1)/2;u=(u0+u1)/2
            stripe=any(abs(v-vv)<ww for vv,ww in [(.085,.012),(.14,.024),(.203,.008),(.81,.007),(.862,.018),(.906,.007)])
            c=rgb('74948f' if stripe else 'd2cbb4')
            c+=2.8*math.sin(v*54+u*5)+3.1*math.cos(u*23+v*16)
            if i>=28:c-=5
            g.add([cloth(u0,v0),cloth(u1,v0),cloth(u1,v1),cloth(u0,v1)],c)
    for j in range(70):
        x,y,z=cloth(1,j/69);g.tube([(x,y,z),(x-.0015,y-.0055-.002*math.sin(5*j),z+.002)],.0008,'c4c4af',sides=4)

def fittings(g):
    p=g.p
    # Ogee-edged oval escutcheon, spindle, domed ribbed knob, lock and key.
    def hardware(T,large):
        def cyl(u,v,k):return lambda xx,yy,zz:T(u+xx,v+yy,k+zz)
        u=.787 if large else .746;v=1.01
        outline=[(-.034,-.135),(-.018,-.143),(0,-.157),(.019,-.143),(.034,-.135),(.032,-.052),(.046,-.035),(.045,.037),(.034,.053),(.031,.097),(.015,.102),(0,.115),(-.015,.102),(-.031,.097),(-.034,.053),(-.045,.037),(-.046,-.035),(-.032,-.052)]
        for scale,n,c in [(1.06,.002,'293b3c'),(1,.008,'a08863'),(.935,.010,'716348'),(.88,.011,'928064')]:
            g.add([T(u+xx*scale,v+yy*scale,n) for xx,yy in outline],c,fixed=True)
        g.ring(cyl(u,v,.013),[(0,.039),(.005,.043),(.011,.042),(.016,.031),(.030,.021),(.049,.019),(.053,.028)],'978160',30,'brass')
        prof=[(.049,.022),(.054,.030),(.060,.036),(.068,.039),(.078,.041),(.089,.039),(.099,.035),(.107,.025),(.111,.014),(.112,.001)]
        g.ring(cyl(u,v,0),prof,'aa8753',46,'brass',flute=.027)
        for dy in [.084,-.12]:
            g.ring(cyl(u,v+dy,.012),[(0,.006),(.002,.0055),(.003,.001)],'9d8865',18,'brass')
            g.tube([T(u-.003,v+dy-.002,.016),T(u+.003,v+dy+.002,.016)],.0009,'534b40',sides=4)
        g.ring(cyl(u,v-.079,.012),[(0,.013),(.003,.015),(.006,.009)],'a28a66',24,'brass')
        g.add([T(u-.006,v-.071,.021),T(u+.005,v-.071,.021),T(u+.004,v-.09,.021),T(u-.004,v-.09,.021)],'3e413b',fixed=True)
        if large:
            # Key inserted in the lock. The ring loops through its circular bow and the fob eyelet.
            g.tube([T(u,v-.08,.014),T(u-.004,v-.083,.051)],.004,'9c8e70','brass')
            def loop(cx,cy,cz,rx,ry,tilt,rad,c):
                ang=np.linspace(0,TAU,39)
                g.tube([T(cx+rx*math.cos(t),cy+ry*math.sin(t),cz+tilt*math.cos(t)) for t in ang],rad,c,'brass',8)
            loop(u-.005,v-.088,.055,.015,.012,.004,.0032,'a39374')
            loop(u-.005,v-.114,.058,.022,.024,-.010,.0026,'b0a07f')
            fu,fv=u-.003,v-.186
            shape=[(0,.058),(.014,.042),(.029,.004),(.029,-.013),(.012,-.054),(0,-.068),(-.012,-.055),(-.029,-.013),(-.030,.003),(-.013,.042)]
            for scale,z,c in [(1.06,.043,'483d35'),(1,.049,'a48960'),(.92,.051,'874d40'),(.79,.052,'945a48')]:
                g.add([T(fu+(a+b*.14)*scale,fv+(b-a*.14)*scale,z) for a,b in shape],c,fixed=True)
            loop(fu+.006,fv+.040,.054,.004,.004,0,.001,'c3ae7f')
    hardware(lambda u,v,n:door_point(p,u,v,n),True)
    hardware(lambda u,v,n:(p['room']['half_width']-.012-n,v,.86+u-.43),False)

def sconce(g):
    half=g.p['room']['half_width'];z0=1.93;y0=1.92
    # A small unlit fixture. Inward-facing bell glass gets its pale rim from the mirror.
    T=lambda a,b,n:(half-n,y0+b,z0+a)
    g.ring(T,[(.001,.079),(.009,.082),(.014,.074),(.020,.065),(.028,.051),(.034,.025)],'9c8261',42,'brass')
    t=np.linspace(0,1,24)
    g.tube([(half-.024-.190*math.sin(q*1.56),y0+.103*q*q-.038*math.sin(q*3.14),z0) for q in t],.011,'a98a61','brass')
    x=half-.212
    T2=lambda a,b,n:(x+a,y0+.089+n,z0+b)
    g.ring(T2,[(0,.019),(.012,.035),(.022,.037),(.030,.030),(.046,.035),(.055,.044)],'af9268',35,'brass')
    # An inverted tulip of ribbed milk glass, with a gently scalloped rim.
    levels=[(.051,.031),(.080,.041),(.107,.045),(.145,.060),(.178,.084),(.19,.087),(.193,.086)]
    planes=[]
    for ht,rad in levels:
        row=[]
        for th in np.linspace(0,TAU,73):
            fl=.045*math.cos(th*8);h1=ht+max(0,ht-.107)*.11*math.cos(th*8)
            row.append(T2(rad*(1+fl)*math.cos(th),rad*(1+fl)*math.sin(th),h1))
        planes.append(row)
    for rr,(A,B) in enumerate(zip(planes,planes[1:])):
        for j in range(72):
            c=rgb('c3c7b9')+(9*math.cos(j*TAU/72*8)+4*np.sin(rr))*np.array([1,.87,.7])
            g.add([A[j],A[j+1],B[j+1],B[j]],c,finish='glass')
    top=planes[-1]
    g.add(top[:-1],'b6b8a5',fixed=True)
    g.tube(top,.0025,'e0dac0',sides=5)
