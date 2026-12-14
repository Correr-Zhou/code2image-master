"""Geometry in plate units. The camera projects millimetre-like x, y, depth coordinates."""
import numpy as np

def arr(p):
    return np.asarray(p, dtype=float)

def bezier(a, b, c, d, n=25):
    t = np.linspace(0, 1, n)[:, None]
    return (1-t)**3*a + 3*t*(1-t)**2*b + 3*(1-t)*t*t*c + t**3*d

def path(start, segments, n=24):
    pts = [arr(start)[None, :]]
    for b,c,d in segments:
        pts.append(bezier(pts[-1][-1],arr(b),arr(c),arr(d),n)[1:])
    return np.concatenate(pts)

def ellipse(c, a, b, t=None):
    t = np.linspace(0, 2*np.pi, 121) if t is None else t
    return arr(c) + np.cos(t)[:,None]*arr(a) + np.sin(t)[:,None]*arr(b)

class Camera:
    def __init__(self, az, el, scale, subject, at):
        az,el=np.radians([az,el])
        self.r=arr([np.cos(az),0,np.sin(az)])
        self.d=arr([-np.sin(az)*np.sin(el),np.cos(el),np.cos(az)*np.sin(el)])
        self.scale=scale
        self.subject=arr(subject)
        self.center=arr(at)
    def __call__(self,p):
        q=arr(p)-self.subject
        return self.center + self.scale*np.stack([q@self.r,q@self.d],axis=-1)

FORE=path([0,-.02],[
    ([.24,-.15],[.69,-.30],[.96,-.22]),([.987,-.216],[1.006,-.209],[1,-.19]),
    ([.975,-.08],[.93,.03],[.917,.17]),([.91,.21],[.895,.23],[.882,.235]),
    ([.861,.26],[.865,.335],[.842,.37]),([.816,.369],[.802,.416],[.787,.47]),
    ([.76,.462],[.739,.515],[.723,.55]),([.695,.548],[.676,.59],[.661,.612]),
    ([.626,.606],[.607,.634],[.574,.643]),([.41,.705],[.205,.502],[.033,.253]),
    ([-.008,.19],[-.025,.04],[0,-.02])])
HIND=path([0,.13],[
    ([.24,.13],[.49,.225],[.615,.37]),([.689,.49],[.692,.624],[.664,.717]),
    ([.646,.715],[.656,.79],[.627,.831]),([.599,.822],[.604,.894],[.565,.924]),
    ([.53,.91],[.526,.971],[.481,.98]),([.442,.962],[.434,1.01],[.384,1.015]),
    ([.343,.987],[.328,1.027],[.271,1.015]),([.211,.985],[.211,.977],[.17,.989]),
    ([.101,.937],[.102,.859],[.049,.869]),([.015,.824],[-.012,.68],[-.035,.595]),
    ([-.083,.39],[-.05,.25],[0,.13])])
class Scene:
    """Shared projection of wings, thorax and tablet surfaces in local coordinates."""
    def wing(self,uv,side):
        u,v=arr(uv).T
        p=self.origin+u[:,None]*self.span[side]+v[:,None]*self.chord
        p+= (16*np.sin(np.pi*u)*np.sin(v*2+1))[:,None]*self.camber_axis
        return p
    def insect(self,x,y):
        return self.origin+np.asarray(x)[...,None]*self.body+np.asarray(y)[...,None]*self.cross
    @property
    def tip(self):
        return self.wing([[1,-.19]],1)[0]
    def stone(self,x,depth):
        # Upper granite ribbon, slightly sloped toward its nearer arris.
        x=np.atleast_1d(x);d=np.broadcast_to(depth,x.shape)
        return np.stack([x+34*d,self.crest(x)+32*d,135-85*d],axis=-1)
