"""Ginkgo plate-space geometry. Coordinates are measured on a 1000-unit sheet."""
import numpy as np
from scipy.interpolate import PchipInterpolator

def centerline(knots, count=200):
    knots = np.asarray(knots, dtype=float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(knots[:,:2], axis=0),axis=1))]
    return PchipInterpolator(d,knots,axis=0)(np.linspace(0,d[-1],count))

def blade(leaf, u, r, fine=False):
    """Map a lamina's growth rays to its deformed surface above the sheet."""
    u,r=np.broadcast_arrays(np.asarray(u,dtype=float), np.asarray(r,dtype=float))
    ls=leaf
    seed=ls['seed']
    length=ls['length']
    nip=ls['cleft']
    part=ls.get('part',0.07*np.sin(seed))
    lobes=(1-.13*u*u + .034*np.sin(5.1*u+seed) + .036*u*np.sin(seed*.8))
    lobes -= nip*np.exp(-np.abs((u-part)/(.054+nip*.19))**1.25)
    lobes += .024*np.cos(u*15.3+seed)+.015*np.sin(24*u+seed*.4)
    lobes += .019*np.cos(34*u+.9*np.sin(11*u+seed)+seed)
    if fine:
        # Unequal distal lobes, weather-nicked rim and softened outer shoulders.
        lobes += .039*np.sin(3.5*u+seed*.49) * (1-.4*u*u)
        lobes -= .07*np.maximum(0,(abs(u)-.89)/.11)**1.45
        if seed in (32,84,202,85):
            slit_at={32:-.46,84:.67,202:-.54,85:-.48}[seed]
            lobes -= (.048+.036*np.cos(seed))*np.exp(-abs((u-slit_at)/.017))
        lobes+= .007*np.sin(83*u+seed+1.4*np.sin(15*u))+.003*np.sin(200*u+seed)
    if ls.get('torn'):
        # The ragged cross-grain loss descends from the outside rim into one wing.
        lobes-=np.interp(u,[.12,.18,.218,.25,.29,.36,.39,.44,.46,.53,.60,.63,.7,.78,1],
                            [0,0,.11,.06,.36,.34,.45,.34,.40,.34,.37,.28,.31,.27,.26])
    angle=np.deg2rad(ls['span']*.5)*(u + .05*np.sin(np.pi*u+seed)*np.sin(np.pi*r)
                    + .10*(1-r)*np.sin(np.pi*.5*u))*(.82+.18*r)
    radius=length*r*lobes
    side=radius*np.sin(angle)
    axial=radius*np.cos(angle)
    axial+=length*(.052*np.sin(seed+u*3)*r*r + .035*np.abs(u)**3*np.sin(np.pi*r))
    side+=length*ls.get('sweep',.09*np.sin(seed))*r**1.7
    height=ls.get('height',.3)+ls.get('arch',1)*np.sin(np.pi*r)**2*(1-.55*u*u)
    curl=ls.get('curl',0)
    if curl and ls.get('fold',False):
        # A rolled oblique wing. The blade bends through a circular arc and
        # then continues on the returning tangent, conserving along-fold length.
        cs,sn=.903,.43
        along=cs*side+sn*axial
        cross=-sn*side+cs*axial
        hinge=length*.26-.075*cross
        dist=np.maximum(along-hinge,0)
        rad=length*(.097+.035*r)/curl
        turn=ls.get('turn',2.75)
        phase=np.minimum(dist/rad,turn)
        tail=np.maximum(dist-rad*turn,0)
        along=along-dist+rad*np.sin(phase)+tail*np.cos(turn)
        side=cs*along-sn*cross
        axial=sn*along+cs*cross
        height+=rad*(1-np.cos(phase))+tail*np.sin(turn)
    elif curl:
        # Progressively bend the right wing about a radial oblique crease.
        hinge=length*r*(.04+.04*r)
        d=np.maximum(side-hinge,0)
        rad=length*(.29+.055*r)/curl
        a=d/rad
        side=side-d+rad*np.sin(a)
        height=height+rad*(1-np.cos(a)) + 4*r*r
        axial-=.13*d*np.sin(a)
    theta=np.deg2rad(ls['angle'])
    xy=ls['base']
    x=xy[0]+axial*np.cos(theta)-side*np.sin(theta)
    y=xy[1]+axial*np.sin(theta)+side*np.cos(theta)
    return np.stack([x,y,height],axis=-1)

def contact_projection(points, camera, lamp=(.17,.29)):
    """Project the UV blocker to the paper, then the print plane to the camera."""
    pts=np.asarray(points)
    x=pts[...,0]+lamp[0]*pts[...,2]-500
    y=pts[...,1]+lamp[1]*pts[...,2]-259
    a=np.deg2rad(camera['roll'])
    xx=x*np.cos(a)-y*np.sin(a)
    yy=x*np.sin(a)+y*np.cos(a)
    return np.stack([500+camera['pan'][0]+camera['scale']*xx,
                     259+camera['pan'][1]+camera['scale']*yy*np.cos(np.deg2rad(camera['tilt']))],axis=-1)

def petiole(leaf, count=60):
    a=np.asarray(leaf['anchor'],float)
    b=np.array([*leaf['base'],leaf.get('height',.3)])
    delta=b-a
    bend=leaf.get('bow',0)
    side=np.array([-delta[1],delta[0],0])/max(1,np.linalg.norm(delta[:2]))
    t=np.linspace(0,1,count)[:,None]
    return a+delta*t + (side*bend+[0,0,leaf.get('stemrise',1.8)])*np.sin(t*np.pi)

