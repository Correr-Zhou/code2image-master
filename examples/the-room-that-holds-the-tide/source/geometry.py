"""Projection and half-space intersections. All distances are metres."""
import math
import numpy as np

def project(cam,points,w,h):
    x,y,z=np.asarray(points).T
    sn,cs=math.sin(cam['yaw']),math.cos(cam['yaw'])
    dx,dz=x-cam['x'],z-cam['z']
    depth=dx*sn-dz*cs
    return np.stack([w*(cam['cx']+cam['f']*(dx*cs+dz*sn)/depth),
                     h*cam['cy']-w*cam['f']*(y-cam['y'])/depth],-1)

def plate_distance(x,y,m):
    r=np.where(y>m['bottom']+m['height']/2,m['radius'],.055)
    qx=np.abs(x-m['cx'])-m['width']/2+r
    qy=np.abs(y-m['bottom']-m['height']/2)-m['height']/2+r
    return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r

def rays(p,w,h,first,last):
    Y,X=np.mgrid[first:last,0:w].astype(np.float32)
    c=p['camera'];half=p['room']['half_width'];height=p['room']['height']
    sn,cs=math.sin(c['yaw']),math.cos(c['yaw'])
    hor=(X+.5-w*c['cx'])/(w*c['f']);ry=(h*c['cy']-Y-.5)/(w*c['f'])
    rx=hor*cs+sn;rz=hor*sn-cs
    far=-c['z']/rz
    tx=np.where(rx>0,half-c['x'],-half-c['x'])/np.where(abs(rx)>1e-9,rx,1e-9)
    ty=np.where(ry>0,height-c['y'],-c['y'])/np.where(abs(ry)>1e-9,ry,1e-9)
    distance=np.minimum(far,np.minimum(tx,ty))
    side=(distance==tx);end=(distance==far);floor=(distance==ty)&(ry<0)
    x=c['x']+distance*rx;y=c['y']+distance*ry;z=c['z']+distance*rz
    return locals()

def door_intersection(q):
    p=q['p'];c=p['camera'];r=p['room'];sa,ca=math.sin(r['door_angle']),math.cos(r['door_angle'])
    ox=-r['half_width']+.023;oz=r['hinge_z']
    denom=ca*q['rx']+sa*q['rz']
    t=-(ca*(c['x']-ox)+sa*(c['z']-oz))/np.where(abs(denom)>1e-8,denom,1e-8)
    u=sa*(c['x']+t*q['rx']-ox)-ca*(c['z']+t*q['rz']-oz)
    v=c['y']+t*q['ry']
    mask=(t>0)&(t<=q['distance']+.001)&(u>=0)&(u<=.88)&(v>=0)&(v<=2.34)
    return u,v,mask

def door_point(p,u,v,n=0):
    r=p['room'];sa,ca=math.sin(r['door_angle']),math.cos(r['door_angle'])
    return (-r['half_width']+.023+u*sa+n*ca,v,r['hinge_z']-u*ca+n*sa)
