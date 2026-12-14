"""Fabrication details derived from the station grid and the actual size of its bays."""
from math import sin,cos,pi
import numpy as np

def fittings(m,yz,front,rear):
    box,beam,rod=m.box,m.beam,m.rod
    def bolt(x,y,z,r=.042):
        rod((x,y,z-.02),(x,y,z+.03),r,'edge',6)
    # Cap the turned shell, compressing seams toward the far eave.
    for x in np.arange(front,rear+.001,.39):
        heavy=abs((x-front)/.39%4)<.01
        for i in range(len(yz)-1):
            z1,y1=yz[i];z2,y2=yz[i+1]
            beam((x,y1+.212,z1),(x,y2+.212,z2),.040 if heavy else .025,.050 if heavy else .034,'copper' if heavy else 'red')
    for xx in [front-.036,rear+.025]:
        for i in range(len(yz)-1):
            z1,y1=yz[i];z2,y2=yz[i+1]
            beam((xx,y1+.059,z1),(xx,y2+.059,z2),.155,.29,'copper')
            beam((xx-.009,y1+.206,z1),(xx-.009,y2+.206,z2),.132,.041,'cream')
    for z,y in [yz[0],yz[-1]]:
        box((rear+front)/2,y+.02,z,rear-front+.18,.22,.19,'rust')
        rod((front-.1,y-.09,z),(rear+.1,y-.09,z),.075,'steel',9)
    # Windward green wall: raised panel frames, narrow ventilator and service conduit.
    for x in np.arange(3.85,10.01,.60):
        box(x,3.08,-2.178,.047,2.47,.05,'brace')
    for x in [4.04,4.67]:
        box(x,3.05,-2.13,.47,1.45,.15,'slate')
        for j in range(8):box(x,2.56+.13*j,-2.03,.35,.033,.07,'brace')
    for y in [2.06,2.21]:
        rod((3.60,y,-2.04),(6.4,y,-2.04),.034,'copper',8)
    # Narrow shoulder grip plates beside flush fields of deck steel.
    levels=[(-13.60,-5.20,0.,3),(-1.60,10.40,1.75,4)]
    for l,r,y,n in levels:
        for i in range(n):
            a=l+(r-l)*i/n;b=l+(r-l)*(i+1)/n
            for side in [-1,1]:
                z=(3.97 if y>1 and side==1 else side*2.24)
                box((a+b)/2,y+.012,z,b-a-.17,.022,.072,'gold')
                # Side splice plates, flanges and real fastener heads at module boundaries.
                box(a+.19,y-.44,side*2.48,.42,.36,.049,'steel')
                for xx in [a+.055,a+.32]:
                    for yy in [y-.29,y-.55]:bolt(xx,yy,side*2.505)
                for j in range(4):
                    xx=a+.35+j*(b-a-.62)/3
                    box(xx,y+.013,side*1.94,.18,.024,.073,'slate')
                # Inset maintenance drain, narrow slits and clear metal margin.
                if i%2==0:
                    box((a+b)/2,y+.016,side*1.62,.97,.023,.29,'slate')
                    for j in range(10):box((a+b)/2-.42+j*.094,y+.032,side*1.62,.032,.017,.225,'brace')
            for z in [-.88,.93]:
                box((a+b)/2,y+.006,z,b-a-.035,.012,.018,'slate')
            for z in [-1.17,.61]:
                for xx in [a+.14,b-.14]:
                    rod((xx,y+.002,z),(xx,y+.032,z),.042,'brace',7)
    # Plate the tips where each post is bolted to the edge girder, then give the light heads a shroud.
    for x,y,z in [(-12.6,0,-2.29),(-7.2,0,2.29),(-2.02,1.56,-2.29),(2.30,1.75,-2.29),(7.45,1.75,-2.29)]:
        box(x,y+.12,z,.27,.18,.25,'slate');box(x,y+.92,z,.28,.09,.28,'copper')
        box(x,y+1.115,z,.25,.15,.27,'lamp')
        box(x,y+1.259,z,.33,.12,.31,'iron')
        for dz in [-.07,.07]:box(x,y+1.115,z+dz,.267,.16,.017,'steel')
    # Fore and aft docking buffers take the car's side load, while the middle stays open for boarding.
    for x in [-12.70,-8.61]:
        box(x,.23,-2.45,.31,.51,.31,'slate')
        rod((x,.28,-2.48),(x,.28,-2.66),.21,'rubber',12)
    for x in [-12.2,-11.8,-11.4,-11,-10.6,-10.2,-9.8,-9.4,-9.0]:
        box(x,.02,-2.14,.20,.030,.15,'amber')
    # The creased side web of each trestle gets broad collars and paired bolt plates at real joints.
    for xx,yy in [(-10.3,0),(1.4,1.75),(8.4,1.75)]:
        for side in [-1,1]:
            zz=side*1.75
            box(xx,yy-.75,zz,.85,.19,.77,'brace')
            for deep in [1.5,3.42,6.90]:
                z=zz*(1-.31*deep/(12+yy))
                box(xx+.04,yy-deep,z,.62,.21,.64,'brace')
            for sign in [-1,1]:
                p=[(xx+sign*.08,yy-.65,zz+.19),(xx+sign*1.0,yy-.65,zz+.19),(xx+sign*.18,yy-1.72,zz+.19)]
                m.prism(p,[(x,y,z+.05) for x,y,z in p],'steel')
                for aa,dd in [(.28,-.90),(.55,-.77),(.18,-1.3)]:bolt(xx+sign*aa,yy+dd,zz+.255)
    # Exposed traction sheaves with flanges, service access and outboard axle bearings.
    mast=9.84
    for z in [-3.70,-1.54]:
        rod((mast,7.94,z-.175),(mast,7.94,z+.175),.53,'iron',26)
        rod((mast,7.94,z-.19),(mast,7.94,z+.19),.444,'rust',26)
        rod((mast,7.94,z-.205),(mast,7.94,z+.205),.338,'slate',22)
        for j in range(6):
            a=j*pi/3
            beam((mast,7.94,z+.22),(mast+.37*cos(a),7.94+.37*sin(a),z+.22),.059,.049,'gold')
        rod((mast,7.94,z-.25),(mast,7.94,z+.25),.17,'brace',15)
    box(9.84,7.73,-2.56,.64,.43,3.53,'steel')
    box(10.35,6.90,-1.60,1.07,.67,.79,'slate')
    for x in [10.02,10.20,10.38,10.56,10.74]:box(x,7.02,-1.19,.051,.39,.065,'brace')
    for z in [-1.73,-1.24]:rod((10.37,5.7,z),(10.37,7.6,z),.045,'cream',8)
    for j in range(8):rod((10.38,5.80+j*.231,-1.73),(10.38,5.80+j*.231,-1.24),.027,'brace',8)
    # Each return and centre support receives a functional bracket, housing and legible drip edge.
    for xx in [front+.15,7,rear-.22]:
        for z in [-2.08,2.08]:
            if xx<4 and z>0:continue
            box(xx,1.90,z,.35,.32,.33,'brace')
    # Ceiling luminaires are recessed under the roof and set back from the front eave.
    for xx in [4.30,7.60]:
        box(xx,5.47,0,.24,.27,1.39,'iron')
        box(xx,5.326,0,.17,.045,1.22,'lamp')

