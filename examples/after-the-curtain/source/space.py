"""Projection and static construction, in centimetres. Stage floor z=0, audience y<0."""
import math
import numpy as np
from dataclasses import dataclass

def vec(*xyz):
    return np.array(xyz, dtype=float)

def unit(a):
    return a / np.linalg.norm(a)

def two_bone(root, target, pole, upper, lower):
    r, t, h = map(lambda p: np.asarray(p, float), (root, target, pole))
    u = unit(t-r)
    span = np.linalg.norm(t-r)
    assert abs(upper-lower) < span <= upper+lower, "Unreachable limb"
    run = (upper*upper - lower*lower + span*span) / (2*span)
    v = unit(h-r - u*np.dot(h-r,u))
    return np.array([r, r+u*run+v*math.sqrt(max(0,upper*upper-run*run)),t])

legs = [
    two_bone((-14,6,69), (16,10,7), (45,8,37), 43,40),
    two_bone((-17,-6,68),(-35,-9,7), (19,-9,37),43,40)
]
grip = vec(49,-12,4.2)
arms = [
    two_bone((27,5,67), legs[0][1]+vec(-1,-1,5), (-15,8,61), 31.5,27.5),
    two_bone((29,-8,65),grip+vec(-2,0,6),(20,-10,35),31.5,29)
]
# Torso, pelvis, limbs and head give an approximate load line within the shoe contacts.
mass_x = np.average([8,-15,47,1,24], weights=[36,17,8,29,10])
assert -41 < mass_x < 34

@dataclass
class Camera:
    position: tuple
    aim: tuple
    focal: float
    frame_size: tuple = (1080, 750)
    principal_point: tuple = (540, 375)
    def __post_init__(self):
        self.eye=np.asarray(self.position,dtype=float)
        self.f=unit(np.array(self.aim)-self.eye)
        self.r=unit(np.cross(self.f,vec(0,0,1)))
        self.u=unit(np.cross(self.r,self.f))
    def __call__(self,pts):
        a=np.asarray(pts)-self.eye
        d=a@self.f
        cx, cy = self.principal_point
        return np.stack([cx+self.focal*(a@self.r)/d,cy-self.focal*(a@self.u)/d],axis=-1)

def drop(pts,light):
    p=np.asarray(pts,dtype=float)
    l=np.asarray(light,dtype=float)
    return p+(p-l)*(-p[...,2:3]/(p[...,2:3]-l[2]))

def front(x):
    return -33+.00013*(np.asarray(x)-40)**2

def hem(x):
    return 3.1+.95*np.sin(x*.14)+.5*np.sin(.36*x+.8)

def cloth(t,h,bank,gap):
    """Hanging free from spaced carriers. A weighted hem eases the inward pull near the floor."""
    t=np.asarray(t)
    h=np.asarray(h)
    bend=5.5*np.exp(-h/48)*np.sin(t*.047+bank)+2.5*np.sin(h/85+t*.051)
    x=bank*(gap/2+t+bend+(1.5+3*np.sin(h/122))*np.exp(-t/35))-38
    pitch=t*.165+1.5*np.sin(t*.047)+.34*np.sin(t*.13)+.42*np.sin(h*.014+t*.038)
    y=81+9*np.cos(pitch)+2.9*np.cos(2*pitch+.5)+3.2*np.sin(t*.071)+.011*h
    return np.stack(np.broadcast_arrays(x,y,h+hem(t)),axis=-1)
