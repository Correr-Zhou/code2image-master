"""World geometry in drawing units. The bench lies in the XZ plane, Y increases downward."""
from math import sin,cos,radians,sqrt,hypot
CAMERAS=[(-12,6,1,583,317),(0,5,1.02,594,311),(14,11,1.02,603,320),(-20,15,1.04,585,309),(6,17,1.05,600,316),(18,3,1,600,311)]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,k):return tuple(x*k for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(a):return mul(a,1/sqrt(dot(a,a)))
def ik(root,end,pole,lengths):
    delta=sub(end,root); dist=sqrt(dot(delta,delta)); v=unit(delta)
    d=sub(pole,root); n=unit(sub(d,mul(v,dot(v,d))))
    a,b=lengths; along=(a*a-b*b+dist*dist)/(2*dist)
    if dist>a+b or dist<abs(a-b):raise ValueError('Unreachable arm target')
    return add(root,add(mul(v,along),mul(n,sqrt(max(0,a*a-along*along)))))
class Camera:
    def __init__(self,params):
        a,e,self.zoom,self.cx,self.cy=params
        self.a,self.e=radians(a),radians(e)
    def p(self,q):
        x,y,z=q; x-=self.cx;y-=self.cy
        side=x*cos(self.a)-z*sin(self.a);dep=x*sin(self.a)+z*cos(self.a)
        return (600+self.zoom*side,337.5+self.zoom*(y*cos(self.e)+dep*sin(self.e)))
    def matrix(self,z,dx=0,dy=0,s=1):
        a,b=self.p((dx,dy,z));c,d=self.p((dx+s,dy,z));e,f=self.p((dx,dy+s,z))
        return f'matrix({c-a:.6f} {d-b:.6f} {e-a:.6f} {f-b:.6f} {a:.4f} {b:.4f})'
def cast(p,plane=480):
    # Parallel rays from the upper left/front toward the back of the bench.
    x,y,z=p;dy=plane-y
    return (x+.69*dy,plane,z-.41*dy)
def arms(hood=(556,413,64)):
    x,y,z=hood
    chains=[((322,292,-90),(x+31,y+27,z-19),(385,545,-44)),((203,296,31),(x-84,y-27,z+10),(192,531,87))]
    return [(r,ik(r,w,p,(182,170)),w) for r,w,p in chains]
