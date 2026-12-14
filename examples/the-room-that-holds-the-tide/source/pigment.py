"""Deterministic paint fields. Coordinates are local to each painted surface."""
import numpy as np
def rgb(h):
    return np.array(tuple(bytes.fromhex(h)),dtype=np.float32)
def sat(t):
    return np.clip(t,0,1)
def smooth(a,b,x):
    t=sat((x-a)/(b-a))
    return t*t*(3-2*t)
def mix(a,b,t):
    t=sat(np.asarray(t,dtype=np.float32))[...,None]
    return a*(1-t)+b*t
def plus(a,t,color=(1,.94,.82)):
    return a+np.asarray(t,dtype=np.float32)[...,None]*np.asarray(color,dtype=np.float32)
def hash2(x,y,seed=0):
    i=np.asarray(x).astype(np.uint32)*np.uint32(1597334677)+np.asarray(y).astype(np.uint32)*np.uint32(3812015801)+np.uint32(seed%4294967296)
    i=(i^(i>>16))*np.uint32(2246822519)
    return ((i^(i>>13))&16777215).astype(np.float32)/16777215
def noise(x,y,seed=0):
    ix=np.floor(x);iy=np.floor(y);u=x-ix;v=y-iy
    u=u*u*(3-2*u);v=v*v*(3-2*v)
    a=hash2(ix,iy,seed);b=hash2(ix+1,iy,seed);c=hash2(ix,iy+1,seed);d=hash2(ix+1,iy+1,seed)
    return (a*(1-u)+b*u)*(1-v)+(c*(1-u)+d*u)*v
def fbm(x,y,seed=0):
    return .56*noise(x,y,seed)+.28*noise(2.13*x,2.13*y,seed+21)+.16*noise(4.51*x,4.51*y,seed+43)
def cells(x,y,seed):
    ix=np.floor(x);iy=np.floor(y);fx=x-ix;fy=y-iy
    a=np.ones_like(x)*8;b=a.copy()
    for di in [-1,0,1]:
        for dj in [-1,0,1]:
            px=di+.13+.74*hash2(ix+di,iy+dj,seed)
            py=dj+.13+.74*hash2(ix+di,iy+dj,seed+33)
            ds=(fx-px)**2+(fy-py)**2
            b=np.minimum(b,np.maximum(a,ds));a=np.minimum(a,ds)
    return np.sqrt(b)-np.sqrt(a)
def curve(p,n=64):
    p=np.asarray(p);t=np.linspace(0,1,n)[:,None]
    return p[0]*(1-t)**3+3*p[1]*t*(1-t)**2+3*p[2]*t*t*(1-t)+p[3]*t**3
def spline(p):
    return np.vstack([curve(p[j:j+4]) for j in range(0,len(p)-1,3)])
