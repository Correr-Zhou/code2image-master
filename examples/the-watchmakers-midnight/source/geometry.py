"""Original shared construction, in units of one watch-case radius."""
import math
import numpy as np
from numpy import sin, cos, pi, exp
from dataclasses import dataclass

UP = np.array([0.,0.,1.])
IDENTITY = np.eye(3)
def unit(v):
    v=np.asarray(v)
    return v/np.maximum(1e-10,np.linalg.norm(v,axis=-1,keepdims=True))

def axis_frame(normal):
    z=unit(normal)
    x=unit(np.cross([0.,1.,0.] if abs(z[1])<.96 else [0.,0.,1.], z))
    return np.array([x,np.cross(z,x),z])

class Drawing:
    def __init__(self):
        self.vertices=[]
        self.faces=[]
        self.n=0

    def grid(self, points, normals, uv, material, frame=IDENTITY, origin=(0,0,0)):
        shape=points.shape[:2]
        p=points.reshape(-1,3) @ frame+origin
        n=normals.reshape(-1,3) @ frame
        m=np.full((len(n),1),material)
        self.vertices.append(np.column_stack((p,n,uv.reshape(-1,2),m)))
        g=np.arange(len(p)).reshape(shape)+self.n
        self.faces.extend([np.stack([g[:-1,:-1],g[1:,:-1],g[1:,1:]],-1).reshape(-1,3),
                           np.stack([g[:-1,:-1],g[1:,1:],g[:-1,1:]],-1).reshape(-1,3)])
        self.n+=len(p)

    def lathe(self, origin, profile, mat, frame=IDENTITY, segments=192, tooth=None):
        """Turn a profile around its local z axis. Corner normals are split."""
        theta=np.linspace(0,2*pi,segments+1)
        rr=1 if tooth is None else tooth(theta)
        for (r0,z0),(r1,z1) in zip(profile,profile[1:]):
            r=np.array([r0,r1])[:,None]*np.ones_like(theta)
            if tooth is not None:
                max_r=max(q[0] for q in profile)
                r=r*np.where(r>.90*max_r,rr,1.)
            z=np.array([z0,z1])[:,None]*np.ones_like(theta)
            x,y=r*cos(theta),r*sin(theta)
            points=np.stack((x,y,z),axis=-1)
            dr=r1-r0
            dz=z1-z0
            n=unit(np.stack((dz*cos(theta),dz*sin(theta),-dr*np.ones_like(theta)),axis=-1))
            self.grid(points,np.broadcast_to(n,points.shape),np.stack((x,y),-1),mat,frame,origin)

    def tube(self, path, radius, mat, sides=8, guide=(0,0,1)):
        p=np.asarray(path)
        t=unit(np.gradient(p,axis=0))
        b=unit(np.cross(t,guide))
        a=unit(np.cross(b,t))
        theta=np.linspace(0,2*pi,sides+1)
        n=a[:,None,:]*cos(theta)[None,:,None]+b[:,None,:]*sin(theta)[None,:,None]
        q=p[:,None,:]+radius*n
        self.grid(q,n,q[:,:,:2],mat)

@dataclass
class View:
    az:float
    el:float
    span:float
    cx:float
    cy:float

def axes(az,el):
    az,el=np.deg2rad([az,el])
    v=unit([sin(az)*cos(el),-cos(az)*cos(el),sin(el)])
    right=unit(np.cross(UP,v))
    return np.array([right,np.cross(v,right),v])

def cloth_height(x,y):
    r=np.hypot(x,y)
    ease=np.clip((r-1.0)/.60,0,1)**1.5
    d=y+.22*x+1.52+.18*sin(1.57*x)
    folds=(.24*exp(-(d/.25)**2)+.10*exp(-((d+.31)/.14)**2)+
           .11*exp(-((y-.36*x-1.44-.28*cos(x*1.5))/.29)**2)+
           .04*(1+sin(3.5*y-.64*x+1.5*sin(x*.71)))/2)
    # Smaller wrinkles converge on the part compressed by the case.
    gathers=.014*exp(-((r-1.72)/.75)**2)*sin(9.0*y+3*x+2*sin(2.5*x))
    return .021+ease*(folds+gathers)

def ground(d,detail):
    x=np.linspace(-13,13,2); y=np.linspace(-13,13,2)
    X,Y=np.meshgrid(x,y)
    p=np.stack((X,Y,X*0-.018),-1)
    d.grid(p,np.broadcast_to(UP,p.shape),p[:,:,:2],1)
    u,v=np.meshgrid(np.linspace(0,1,275 if detail else 76),np.linspace(-11,11,460 if detail else 90))
    left=-2.80-.28*v+.15*sin(1.8*v)+.18*cos(.60*v)
    X=left+(13-left)*u
    Y=v
    Z=cloth_height(X,Y)
    Z*=.31+.69*np.clip((X-left)/.65,0,1)
    p=np.stack((X,Y,Z),-1)
    n=unit(np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)))
    d.grid(p,n,np.stack((X-left,Y),-1),2)
    return d

def wheel(d,x,y,z,r,teeth,mat,h=.023,angle=0.,spokes=5):
    def tooth(t):
        phase=((t+angle)/(2*pi)*teeth)%1
        return 1-(.13 if teeth<25 else .064)*np.clip((abs(phase-.5)-.14)*4,0,1)
    rim=[(r*.76,0),(r,0),(r,h*.63),(r*.99,h),(r*.77,h),(r*.76,0)]
    if mat==26:
        rim=[(r*.757,0),(r*.994,0),(r,h*.29),(r,h*.63),(r*.988,h*.96),
             (r*.976,h),(r*.784,h),(r*.769,h*.86),(r*.757,h*.60),(r*.757,0)]
    d.lathe((x,y,z),rim,mat,
            segments=teeth*10,tooth=tooth)
    for t in np.arange(spokes)*2*pi/spokes+angle:
        rads=np.array([.08,.32,.55,.84])*r
        angles=t+.12*np.array([0,.35,.8,1])
        path=np.stack([x+rads*cos(angles),y+rads*sin(angles),rads*0+z+h*.43],-1)
        # A flattened, tapered arm with bevelled shoulders.
        tangent=unit(np.gradient(path,axis=0))
        side=unit(np.cross(np.tile(UP,(len(path),1)),tangent))
        breadth=r*np.array([.086,.080,.050,.068])
        t0=np.linspace(0,2*pi,13)
        n=unit(side[:,None,:]*cos(t0)[None,:,None]+UP*sin(t0)[None,:,None]*1.6)
        q=path[:,None,:]+side[:,None,:]*breadth[:,None,None]*cos(t0)[None,:,None]+UP*sin(t0)[None,:,None]*h*.44
        d.grid(q,n,q[:,:,:2],mat)
    d.lathe((x,y,z),[(r*.11,0),(r*.24,0),(r*.24,h),(r*.115,h),(r*.11,0)],mat,segments=72)

def watch(d,p,detail=False):
    origin=(0,0,.021)
    case=[(.70,0),(.88,.005),(.958,.046),(.991,.103),(1.,.146),(.997,.19),(.968,.235),
          (.944,.251),(.913,.254),(.889,.235),(.885,.166)]
    d.lathe(origin,case,3)
    d.lathe((0,0,.14),[(.89,0),(.9,.018),(.89,.044),(.0001,.044)],7)
    # The hinge axis follows x. The free end of the lid is tipped past vertical.
    a=np.deg2rad(p.get('lid_degrees',108))
    L=np.array([[1,0,0],[0,-cos(a),sin(a)],[0,-sin(a),-cos(a)]])
    hinge=np.array([0,.937,.272])
    center=hinge+.971*L[1]
    # From the curled outside edge down to the saucer's central basin.
    lid=[(.01,-.034),(.79,-.036),(.92,-.021),(.975,0),(.989,.022),(.989,.046),
         (.971,.062),(.952,.056),(.93,.029),(.89,.015),(.76,-.006),(.49,-.020),(.001,-.025)]
    d.lathe(center,lid,4,L)
    barrel=axis_frame([1.,0.,0.])
    for k in [-.31,-.098,.114]:
        d.lathe(hinge+[k,0,0],[(.002,0),(.052,0),(.065,.013),(.065,.182),(.050,.197),(.002,.197)],5,barrel,64)
    # A pendant and bow in the plane of the cloth, on the right shoulder.
    f=axis_frame([1.,-.03,.02])
    o=np.array([.90,-.026,.149])
    d.lathe(o,[(.066,0),(.097,.03),(.106,.05),(.103,.066),(.073,.089),
               (.068,.173),(.086,.184),(.088,.203),(.061,.216)],5,f,96)
    onion=[(.057,.205),(.074,.215),(.106,.230),(.129,.256),(.137,.277),
           (.136,.299),(.125,.318),(.105,.339),(.073,.353),(.044,.360),(.001,.361)]
    knurl=lambda t:1-.055*(.5+.5*cos(38*t))**3
    d.lathe(o,onion,22,f,380,tooth=knurl)
    t=np.linspace(.30,2*pi-.30,140)
    path=np.stack((1.37-.225*cos(t),-.031+.216*sin(t),.11+.049*cos(t)),axis=-1)
    d.tube(path,.028,3)
    return d,center,L,hinge
