"""Metre-scale modular camera model. All dimensions use Y up and X along the walk."""
import numpy as np
from math import sin, cos, pi
from machinery import carriage
from finish_kit import fittings

PALETTE = {
    'steel':'374f57','brace':'657579','iron':'273940','deep':'182d33','deck':'87928d',
    'slate':'40595c','edge':'a4a49a','rust':'a14e36','red':'bd5940','copper':'d07c50',
    'skin':'7e9791','cream':'c0b69b','gold':'c99b55','lamp':'ffe2a1','door':'435e60',
    'glass':'25444e','rubber':'293334','amber':'e7ad68'
}
class Model:
    def __init__(self):
        self.tris=[]; self.mats=[]
    def face(self,points,mat):
        for i in range(1,len(points)-1):
            self.tris.append([points[0],points[i],points[i+1]])
            self.mats.append(list(PALETTE).index(mat))
    def prism(self,lower,upper,mat):
        self.face(lower[::-1],mat); self.face(upper,mat)
        for i in range(len(lower)):
            j=(i+1)%len(lower)
            self.face([lower[i],lower[j],upper[j],upper[i]],mat)
    def box(self,x,y,z,w,h,d,mat):
        p=[(x+w*a/2,y-h/2,z+d*b/2) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        self.prism(p,[(a,b+h,c) for a,b,c in p],mat)
    def rod(self,a,b,r,mat,sides=6,r2=None):
        a,b=np.asarray(a,float),np.asarray(b,float); vec=b-a
        n=vec/np.linalg.norm(vec); ortho=np.eye(3)[np.argmin(abs(n))]
        u=np.cross(ortho,n);u/=np.linalg.norm(u);v=np.cross(n,u)
        ring=np.array([u*cos(t*2*pi/sides)+v*sin(t*2*pi/sides) for t in range(sides)])
        self.prism(list(a+r*ring),list(b+(r if r2 is None else r2)*ring),mat)
    def beam(self,a,b,w,h,mat):
        a,b=np.asarray(a,float),np.asarray(b,float); n=(b-a)/np.linalg.norm(b-a)
        axis=np.array([0.,0.,1.]) if abs(n[2])<.9 else np.array([1.,0.,0.])
        u=np.cross(n,axis);u/=np.linalg.norm(u);v=np.cross(n,u)
        section=np.array([u*h*i/2+v*w*j/2 for i,j in [(-1,-1),(-1,1),(1,1),(1,-1)]])
        self.prism(list(a+section),list(b+section),mat)
    def sag(self,a,b,drop,r,mat):
        a,b=np.array(a),np.array(b);prev=a
        for t in np.linspace(0,1,28)[1:]:
            p=(1-t)*a+t*b+np.array([0,-4*drop*t*(1-t),0])
            self.rod(prev,p,r,mat,6);prev=p

def scene(rev=True,formal=False):
    m=Model();box,beam,rod=m.box,m.beam,m.rod
    # Deck bays have common side channels, flush cap plates and underneath crossframes.
    def bay(x0,x1,y,z,w):
        cx=(x0+x1)/2
        box(cx,y-.22,z,x1-x0,.37,w,'slate')
        box(cx,y-.045,z,x1-x0-.035,.09,w-.08,'deck')
        for side in [-1,1]:
            zz=z+side*(w/2-.09)
            box(cx,y-.48,zz,x1-x0,.56,.16,'steel')
            box(cx,y-.72,zz,x1-x0,.08,.28,'edge')
            box(cx,y-.19,zz,x1-x0,.06,.29,'edge')
        box(x0+.1,y-.53,z,.19,.38,w,'brace')
    def rail(a,b,side,level_a,level_b,span=1.65):
        count=max(1,round(abs(b-a)/span))
        for i in range(count+1):
            t=i/count;x=a+(b-a)*t;y=level_a+(level_b-level_a)*t
            box(x,y+.5,side,.095,.99,.11,'steel')
            box(x,y+.07,side,.19,.11,.19,'brace')
        for dy,r,mat in [(1.02,.062,'gold'),(.49,.032,'brace')]:
            rod((a,level_a+dy,side),(b,level_b+dy,side),r,mat,8)
    def frame(x,y,w):
        for side in [-1,1]:
            z=side*w
            beam((x+.1,-12,z*.69),(x,y-.6,z),.52,.53,'steel')
            beam((x,y-3.25,z*.9),(x-2.55,y-.64,z),.24,.28,'brace')
            beam((x,y-3.25,z*.9),(x+2.25,y-.64,z),.24,.28,'brace')
        for depth in [3.4,6.9,10.4]:
            yy=y-depth
            beam((x,yy,-w*.9),(x,yy,w*.9),.22,.23,'brace')
            beam((x,yy,-w*.88),(x,yy-3.4,w*.79),.16,.17,'brace')
            beam((x,yy,w*.88),(x,yy-3.4,-w*.79),.16,.17,'brace')
    def fixture(x,y,z):
        box(x,y+.58,z,.15,1.15,.17,'steel')
        box(x,y+1.13,z,.19,.26,.23,'iron')
        box(x,y+1.15,z,.202,.117,.24,'lamp')
        box(x,y+1.30,z,.27,.07,.29,'steel')
    w=5.0
    low=-13.6
    rise=1.75
    start=-5.2;end=-1.6
    for a in np.linspace(low,start,4)[:-1]:bay(a,a+(start-low)/3,0,0,w)
    for a in np.linspace(end,10.4,5)[:-1]:bay(a,a+3,rise,0,w)
    # A wider upper apron places the near guard outside the line of sight to the raised threshold.
    near_upper=4.04
    for xx in [-1.6,1.4,4.4,7.4]:
        bay(xx,xx+3,rise,3.36,1.72)
    for side in [-1,1]:
        z=side*(w/2-.18)
        if rev and side==-1:
            rail(low+.08,-12.72,z,0,0);rail(-8.52,start-.05,z,0,0)
        else:rail(low+.08,start-.05,z,0,0)
        rail(start,end,z,0,rise)
        if side>0:
            for zz in [z,near_upper]:
                box(end,rise+.49,zz,.095,.98,.11,'steel')
            for dy,r,metal in [(1.02,.062,'gold'),(.49,.032,'brace')]:
                rod((end,rise+dy,z),(end,rise+dy,near_upper),r,metal,8)
            rail(end,10.2,near_upper,rise,rise)
        else:rail(end,10.2,z,rise,rise)
        beam((start-.1,-.31,z),(end+.1,rise-.31,z),.21,.43,'steel')
    for i in range(10):
        x=start+(end-start)*(i+.5)/10; y=rise*(i+1)/10
        box(x,y-.12,0,(end-start)/10+.015,.24,w-.24,'deck')
        box(x-(end-start)/20+.015,y-.026,0,.075,.06,w-.22,'amber')
    frame(-10.3,0,1.75);frame(1.4,rise,1.75);frame(8.4,rise,1.75)
    for s in [-1,1]:
        beam((-10.3,-3.55,s*1.7),(1.4,rise-.65,s*1.7),.34,.45,'steel')
    for x,y,z in [(-12.6,0,-2.29),(-7.2,0,2.29),(-2.02,1.56,-2.29),(2.30,rise,-2.29),(7.45,rise,-2.29)]:
        fixture(x,y,z)
    # Three portal sections share a folded barrel profile with thickened lower returns.
    yz=[(-2.77,4.55),(-2.42,5.13),(-1.42,5.76),(-.42,5.94),(1.12,5.88),(2.,5.53),(2.69,4.97)]
    front=2.95 if rev else 3.9
    rear=10.85
    for i in range(len(yz)-1):
        z1,y1=yz[i];z2,y2=yz[i+1]
        m.prism([(front,y1,z1),(rear,y1,z1),(rear,y2,z2),(front,y2,z2)],[(front,y1+.18,z1),(rear,y1+.18,z1),(rear,y2+.18,z2),(front,y2+.18,z2)],'red' if i%2 else 'rust')
    for xx in [front+.15,7.0,rear-.22]:
        for s in [-1,1]:
            if rev and s==1 and xx<4:
                # Open the front bay. Its eave cantilevers from a knee at the next supported frame.
                beam((5.92,rise,2.13),(5.6,4.95,2.46),.21,.22,'steel')
                beam((5.76,3.86,2.27),(4.40,4.95,2.46),.17,.19,'brace')
                continue
            beam((xx,rise,s*2.12),(xx,4.97,s*2.46),.20,.20,'steel')
        for i in range(len(yz)-1):
            z1,y1=yz[i];z2,y2=yz[i+1];beam((xx,y1-.07,z1),(xx,y2-.07,z2),.18,.24,'cream')
    if rev:
        # The vestibule turns toward the arriving traveller. Two jambs keep an actual opening.
        center=np.array([7.24,.84,-.79]);across=np.array([.53,0.,.848]);back=np.array([.848,0.,-.53])
        def pt(u,v,z):return center+u*across+v*back+np.array([0,z,0])
        def wall(u,v,z,w,d,h,mat):
            bases=[pt(u+du*w/2,v+dv*d/2,z-h/2) for du,dv in [(-1,-1),(-1,1),(1,1),(1,-1)]]
            m.prism(bases,[p+[0,h,0] for p in bases],mat)
        wall(-1.65,.53,3.17,.92,1.24,2.86,'skin')
        wall(1.50,.53,3.17,.65,1.24,2.86,'skin')
        wall(0,.52,4.58,3.65,1.28,.39,'cream')
        wall(0,1.12,3.10,2.48,.16,2.68,'deep')
        wall(0,-1.05,1.74,2.65,2.45,.17,'deck')
        for j in range(5):
            v=-3.85+.36*j
            wall(0,v,.96+j*.16,2.65,.37,.17,'deck')
            wall(0,v-.186,1.031+j*.16,2.68,.044,.044,'amber')
        wall(0,.51,1.81,2.44,1.25,.12,'amber')
        for u in [-1.18,1.18]:
            wall(u,-.10,3.15,.14,.18,2.8,'rust');wall(u,-.21,3.10,.07,.035,2.55,'lamp')
        wall(0,-.13,4.44,2.48,.19,.12,'lamp')
        box(7.0,3.03,-2.28,6.4,2.55,.14,'skin')
    else:
        box(9.55,3.18,0,.45,2.86,4.55,'skin')
        box(9.28,3.03,-.20,.10,2.52,1.98,'deep')
        for z in [-1.23,.83]:box(9.15,3.03,z,.19,2.62,.16,'gold')
        box(9.14,4.33,-.20,.2,.13,2.22,'lamp')
        # Back cheek encloses the gate, leaving the near side open to the route.
        box(7.5,3.05,-2.28,5.04,2.6,.14,'skin')
    mast=9.84 if rev else 7.30
    centres=[-3.70,-1.54] if rev else [-.9,.9]
    for z in centres:
        beam((mast-1.20,rise+.10,z+.70),(mast,8.03,z),.22,.32,'red')
        beam((mast+1.0,rise+.10,z+.70),(mast,8.03,z),.20,.30,'steel')
    beam((mast,7.95,min(centres)-.28),(mast,7.95,max(centres)+.28),.32,.36,'steel')
    for z in centres:
        rod((mast,7.94,z-.13),(mast,7.94,z+.13),.53,'rubber',18)
        rod((mast,7.94,z-.15),(mast,7.94,z+.15),.36,'gold',18)
        m.sag((-93,10.3,z),(mast,8.45,z),5.4,.042,'iron')
    if formal:
        fittings(m,yz,front,rear)
        # Recess details remain behind the open portal. No posts or bars cross its mouth.
        for u in [-1.09,1.08]:
            wall(u,.41,3.12,.105,.95,2.54,'slate')
        for j in range(4):
            wall(0,.41,4.20+.073*j,2.10,.16,.055,'brace')
        for j in range(6):
            wall(0,.46-j*.45,1.836,2.29,.021,.025,'brace')
        # A shadowed access passage turns behind the frame; glancing light catches the inner wall.
        wall(.81,.98,3.05,.38,.12,1.99,'door')
        wall(.70,.875,3.62,.063,.037,.56,'gold')
    carriage(m,detail=formal)
    return m


