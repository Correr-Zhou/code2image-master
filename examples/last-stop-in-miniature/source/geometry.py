"""Mesh construction primitives. Every surface stays editable as native geometry."""
import math
import numpy as np
from array import array
from functools import lru_cache

triangles=array('f')
materials=[]
lights=[]
@lru_cache(None)
def material(hexcolor,gloss=0.02,shine=32,emission=0,texture=0):
    c=hexcolor.lstrip('#')
    rgb=[(int(c[i:i+2],16)/255)**2.2 for i in (0,2,4)]
    materials.append((*rgb,gloss,shine,emission,texture))
    return len(materials)-1

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):
    norm=math.sqrt(sum(i*i for i in a)) or 1
    return tuple(i/norm for i in a)
def tri(a,b,c,mat,normals=None):
    if normals is None:
        n=unit(cross(sub(b,a),sub(c,a)))
        normals=(n,n,n)
    triangles.extend((*a,*b,*c,*normals[0],*normals[1],*normals[2],mat))
def face(points,mat):
    for i in range(1,len(points)-1):tri(points[0],points[i],points[i+1],mat)
def box(x,y,z,w,d,h,mat):
    v=[(x+i*w/2,y+j*d/2,z+k*h) for k in (0,1) for j in (-1,1) for i in (-1,1)]
    for idx in [(0,2,3,1),(0,1,5,4),(3,2,6,7),(2,0,4,6),(1,3,7,5),(4,5,7,6)]:
        face([v[i] for i in idx],mat)
def bridge(a,b,mat):
    for i in range(len(a)):j=(i+1)%len(a);face([a[i],a[j],b[j],b[i]],mat)
def rod(a,b,r,mat,r2=None,n=12):
    if r2 is None:r2=r
    v=unit(sub(b,a));t=unit(cross(v,(0,0,1) if abs(v[2])<.85 else (0,1,0)));u=cross(v,t)
    normals=[];p=[];q=[]
    for i in range(n):
        angle=i*2*math.pi/n
        normal=tuple(k*math.cos(angle)+j*math.sin(angle) for k,j in zip(t,u))
        normals.append(normal);p.append(tuple(k+r*j for k,j in zip(a,normal)));q.append(tuple(k+r2*j for k,j in zip(b,normal)))
    face(p,mat);face(q,mat)
    for i in range(n):
        j=(i+1)%n
        tri(p[i],p[j],q[j],mat,(normals[i],normals[j],normals[j]))
        tri(p[i],q[j],q[i],mat,(normals[i],normals[j],normals[i]))
def tube(points,r,mat,n=8):
    for a,b in zip(points,points[1:]):rod(a,b,r,mat,n=n)
def rounded_ring(x,y,z,L,W,r,n=7):
    p=[]
    for i,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for j in range(n+1):
            a=(i+j/n)*math.pi/2
            p.append((x+sx*(L/2-r)+r*math.cos(a),y+sy*(W/2-r)+r*math.sin(a),z))
    return p
def shell(x,y,sections,mat,n=7,caps=True):
    rings=[rounded_ring(x,y,*row,n=n) for row in sections]
    for a,b in zip(rings,rings[1:]):bridge(a,b,mat)
    if caps:
        face(rings[0][::-1],mat);face(rings[-1],mat)
def ball(x,y,z,rx,ry,rz,mat,n=12,m=8):
    verts=[];norms=[]
    for k in range(m+1):
        lat=math.pi*(k/m-.5);ring=[];norm=[]
        for i in range(n):
            a=i*2*math.pi/n;nx,ny,nz=math.cos(a)*math.cos(lat),math.sin(a)*math.cos(lat),math.sin(lat)
            ring.append((x+rx*nx,y+ry*ny,z+rz*nz));norm.append(unit((nx/rx,ny/ry,nz/rz)))
        verts.append(ring);norms.append(norm)
    for k in range(m):
        for i in range(n):
            j=(i+1)%n
            for idx in [[(k,i),(k,j),(k+1,j)],[(k,i),(k+1,j),(k+1,i)]]:
                tri(*(verts[a][b] for a,b in idx),mat,[norms[a][b] for a,b in idx])
def beam(a,b,w,d,mat):
    v=unit(sub(b,a));t=unit(cross(v,(0,0,1) if abs(v[2])<.95 else (0,1,0)));u=cross(v,t)
    def ring(p):return [tuple(p[j]+i*w*t[j]/2+k*d*u[j]/2 for j in range(3)) for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    ra,rb=ring(a),ring(b);bridge(ra,rb,mat);face(ra,mat);face(rb,mat)
