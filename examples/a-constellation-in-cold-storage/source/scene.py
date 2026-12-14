"""Camera, supports and cut flower geometry for 冷藏室里的星群."""
import math
import random
import numpy as np
from math import pi, sin, cos
from chalk import unit,blend,quad,bezier

def V(*coords): return np.asarray(coords,dtype=float)
UP=V(0,0,1)
EYE=V(-2.05,-5.35,4.80)
CENTER=V(-.07,0,1.)
LAMP=V(-1.65,-1.14,1.20)
AIM=V(.83,-.63,1.25)
LIGHT_DIR=unit(AIM-LAMP)
BUCKET=(-1.18,.01,1.08,.49)
RACK=(.10,-.64,1.08)
RACK_END=(3.30,1.24)
# The crate travels with the torch; its top also terminates the haze rays.
CRATE_TOP=(-2.92,-1.665,-1.62,-.96,1.10)
BOTTOM=-.42

# Picture coordinates are isotropic chalk units. The film gate and the volume
# light use the same off-centre optical axis.
FRAME_W, FRAME_H = 1200, 675
PRINCIPAL_X, PRINCIPAL_Y = 590, 331
SPAN=5.46

class Camera:
    def __init__(self):
        self.forward=unit(CENTER-EYE);self.right=unit(np.cross(self.forward,UP))
        self.up=np.cross(self.right,self.forward);self.focal=FRAME_W*np.linalg.norm(EYE-CENTER)/SPAN
    def project(self,points):
        rel=np.asarray(points)-EYE
        scale=self.focal/(rel@self.forward)
        return np.stack([PRINCIPAL_X+scale*(rel@self.right),PRINCIPAL_Y-scale*(rel@self.up)],axis=-1)
    def view_rays(self, width, height):
        y, x = np.mgrid[:height, :width]
        u = ((x + .5) * FRAME_W / width - PRINCIPAL_X) / self.focal
        v = (PRINCIPAL_Y - (y + .5) * FRAME_H / height) / self.focal
        return self.forward + u[..., None] * self.right + v[..., None] * self.up
    def depth(self,p):
        return (np.asarray(p)-EYE)@self.forward

def frame(axis):
    lateral=unit(np.cross(axis,UP if abs(axis[2])<.85 else V(0,1,0)))
    return lateral,unit(np.cross(axis,lateral))

def beam(p,spread):
    v=np.asarray(p)-LAMP
    axial=v@LIGHT_DIR
    radius=np.linalg.norm(v-axial[...,None]*LIGHT_DIR,axis=-1)
    return np.exp(-.66*(radius/(.06+np.maximum(0,axial)*spread))**4)*np.clip(axial/.18,0,1)

def ring(center,axis,r,a=0,b=2*pi,n=72):
    center=np.asarray(center);u,v=frame(unit(axis))
    t=np.linspace(a,b,n)
    return center+r*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)

def horizontal_ring(cx,cy,z,r,a=0,b=2*pi,n=90):
    t=np.linspace(a,b,n);return np.column_stack((cx+r*np.cos(t),cy+r*np.sin(t),np.full_like(t,z)))

# The centerline crosses both supports, then springs into its unloaded shape.
# Left of the shelf the sag between supports is a small parabolic deflection.
TIPS=[(1.18,.92,1.57),(2.04,.52,1.36),(1.39,-.04,1.82),(2.22,-.50,1.27),(1.30,-.94,1.08),(.59,-1.20,.95)]
def stalk(i,t):
    x_tip,y_tip,z_tip=TIPS[i];x0=[-2.01,-1.83,-1.89,-2.04,-1.88,-1.97][i]
    x=x0+(x_tip-x0)*t;off=(2.5-i)*.041;r=RACK[0]
    y_b=.035+off
    b=BUCKET[0]+math.sqrt(BUCKET[3]**2-(y_b-BUCKET[1])**2)
    u=np.clip((x-b)/(r-b),0,1)
    z=BUCKET[2]+.012+.003*i
    if x<=r:
        y=y_b+.035*(x-b)+u*(off*2.45-.09)
        z-=.045*(4*u*(1-u))+.028*max(b-x,0)**1.6
        tail=max(0.,b-x);y+=.062*sin(1.7*i+.9*tail)*tail**1.5
        z+=.025*cos(1.5*i)*tail
    else:
        f=(x-r)/(x_tip-r);start=y_b+.035*(r-b)+off*2.45-.09
        y=start+(y_tip-start)*(.5*f+.5*f*f)+.022*sin(f*pi*2+i)*sin(f*pi)
        z+=(z_tip-z)*(.2*f+.8*f*f)+.068*sin(pi*f)
    return V(x,y,z)

def flowers():
    out=[]
    # Node intervals shorten along each raceme; the basal pair is usually open.
    start=[.38,.68,.27,.62,.30,.16]
    for i,(tx,ty,tz) in enumerate(TIPS):
        r=random.Random(205+i*31);x0=[-2.01,-1.83,-1.89,-2.04,-1.88,-1.97][i]
        opening=(start[i]-x0)/(tx-x0)
        for k,f in enumerate([.0,.145,.32,.48,.67,.79,.90,.985]):
            state='open' if k<=3+(i%2) else ('fold' if k==4+(i%2) else 'bud')
            t=opening+(1-opening)*(f+r.uniform(-.018,.018))
            anchor=stalk(i,t);theta=k*2.55+i*1.69+r.uniform(-.45,.45)
            axis=unit(V(.45+r.uniform(-.6,.40),sin(theta)*1.02-.24,cos(theta)*.80+.45))
            if (i,k) in [(5,1),(3,2),(2,0),(0,2),(4,2)]:
                axis=unit(V(-.27+r.uniform(-.18,.18),-.78,.68+r.uniform(-.23,.23)))
            if k>5:
                along=unit(stalk(i,min(.999,t+.009))-stalk(i,t-.01))
                axis=unit(along*.8+axis*.50)
            scale=r.uniform(.90,1.16)*[.86,.90,1.10,.96,1.08,.98][i]
            if k==7:scale*=.74
            out.append(Bloom(anchor,axis,scale,state,1901+80*i+k))
    return out

class Bloom:
    def __init__(self,anchor,axis,size,state,seed):
        self.anchor,self.axis,self.size,self.state=anchor,axis,size,state
        self.seed=seed;r=random.Random(seed);self.a,self.b=frame(axis)
        self.length=size*r.uniform(.158,.216)*(1.05 if state=='bud' else 1)
        self.bend=self.b*r.uniform(-.033,.041)*size+UP*.019
        self.neck=self.spine(1.)
        self.petals=[]
        if state=='bud':return
        rotation=r.uniform(-pi,pi)
        for j in range(6):
            th=rotation+j*pi/3+r.uniform(-.15,.15)
            radial=cos(th)*self.a+sin(th)*self.b;side=-sin(th)*self.a+cos(th)*self.b
            reach=size*r.uniform(.082,.137)*(.84 if j%2 else 1)
            width=reach*r.uniform(.28,.41);curl=r.uniform(.23,.69)*(1.04 if j%2 else .89)
            swerve=r.uniform(-.19,.19)*reach
            def surface(u,v,rad=radial,side=side,reach=reach,w=width,curl=curl,swerve=swerve):
                u=np.asarray(u);v=np.asarray(v)
                R=reach*(.20+.99*u)
                W=w*(.36*(1-u)+np.maximum(0,np.sin(pi*u**.99))**.76)
                axial=reach*(.04+curl*np.sin(pi*u*.73)+.24*u-.27*(u**3))
                axial-=w*(1-v*v)*.24*np.sin(u*pi)
                if state=='fold':
                    R*=.48;axial+=reach*u*.77;W*=.87
                
                return self.neck+R[...,None]*rad+(W*v+swerve*u*u)[...,None]*side+axial[...,None]*axis
            self.petals.append(surface)
    def spine(self,t):
        t=np.asarray(t)
        return self.anchor+(self.axis*self.length)*t[...,None]+self.bend*(t*t)[...,None]

def green_leaves():
    """Cubic midrib, full blade width, transverse twist and pigment family."""
    data=[
    ((-.92,.11,1.10),(-.63,.21,1.19),(-.38,.47,1.42),(.16,.72,1.33),.052,.38),
    ((-.68,.10,1.09),(-.32,.34,1.27),(.20,.62,1.34),(.45,.77,1.49),.062,.55),
    ((-1.08,.07,1.08),(-.77,-.17,1.14),(-.34,-.10,1.12),(.05,.11,1.05),.048,-.47),
    ((-.65,.01,1.11),(-.32,.30,1.29),(-.08,.56,1.46),(.42,.50,1.53),.057,.69),
    ((-.78,.02,1.08),(-.43,-.10,1.13),(-.23,-.48,1.18),(.39,-.49,1.02),.071,.63),
    ((-.40,-.06,1.08),(-.12,-.27,1.22),(.37,-.31,1.38),(.56,-.55,1.18),.052,.80),
    ((-.71,-.02,1.10),(-.34,-.04,1.26),(.08,-.32,1.38),(.40,-.20,1.27),.048,-.51),
    ((-.52,-.02,1.10),(-.40,-.24,1.09),(-.40,-.66,.98),(-.17,-.87,1.00),.062,.27),
    ((-.40,.03,1.07),(-.23,.30,1.14),(.22,.77,1.35),(.79,.63,1.31),.042,.41),
    ((.32,-.44,1.12),(.16,-.52,1.42),(-.25,-.71,1.23),(-.53,-.77,1.16),.086,.39),
    ]
    return [(list(map(lambda p:V(*p),row[:4])),row[4],row[5]) for row in data]

def leaf_sections(leaf,t):
    pts,w,twist=leaf;t=np.array(t)
    mid=bezier(*pts,t)
    v=bezier(*pts,np.minimum(1,t+.003))-bezier(*pts,np.maximum(0,t-.003))
    transverse=np.cross(UP,v);transverse/=np.linalg.norm(transverse,axis=-1,keepdims=True)+1e-10
    width=w*(.05*(1-t)+np.maximum(0,np.sin(pi*t**.91))**.88)
    direction=transverse+np.cos(t*pi)[:,None]*UP*twist
    edge=direction*width[:,None]
    ridge=UP*(width*(.23+.25*np.sin(t*pi)))[:,None]
    return mid+edge,mid+ridge,mid-edge
