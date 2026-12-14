"""A dry chalk on laid paper. All positions use the reference drawing's pixel grid."""
import math
import numpy as np
from PIL import Image, ImageDraw

def unit(v):
    v=np.asarray(v,dtype=float)
    return v/(np.linalg.norm(v)+1.e-9)

def blend(a,b,t):
    return np.asarray(a)*(1-t)+np.asarray(b)*t

def bezier(a,b,c,d,t):
    t=np.asarray(t)[...,None]
    return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d

def quad(a,b,c,t):
    t=np.asarray(t)[...,None]
    return (1-t)**2*a+2*(1-t)*t*b+t*t*c

class Chalk:
    def __init__(self,width,height,seed,paper,reference=1000):
        self.w,self.h=width,height
        self.clip=None
        self.scale=width/reference
        self.rng=np.random.default_rng(seed)
        def cloud(cell):
            a=self.rng.normal(128,36,(max(2,round(height/cell)),max(2,round(width/cell)))).clip(0,255).astype('uint8')
            return (np.asarray(Image.fromarray(a).resize((width,height),Image.Resampling.BICUBIC),dtype='float32')-128)/36
        fiber=self.rng.normal(0,1,(height,width)).astype('float32')
        tooth=.52+.245*fiber+.17*cloud(2.6*self.scale)+.09*cloud(7.8*self.scale)
        self.tooth=tooth.astype('float32')
        self.mottle=cloud(37*self.scale)*.44+cloud(118*self.scale)*.56
        self.grain=fiber*2.5+(tooth-.5)*4.2+self.mottle*2.7
        self.rgb=np.zeros((height,width,3),'float32')+np.asarray(paper,dtype='float32')+self.grain[:,:,None]
    def _paint(self,xy,color,power,width=None,rough=.45):
        xy=np.array(xy,dtype=float).reshape(-1,2)*self.scale
        if len(xy)<2:return
        margin=(2 if width is None else max(2,width*self.scale+2))
        low=np.maximum(0,np.floor(xy.min(0)-margin)).astype(int);high=np.minimum([self.w,self.h],np.ceil(xy.max(0)+margin+1)).astype(int)
        if (high<=low).any():return
        x,y=low;X,Y=high
        mask=Image.new('L',(X-x,Y-y));draw=ImageDraw.Draw(mask)
        pts=list(map(tuple,xy-low))
        if width is None:draw.polygon(pts,fill=255)
        else:draw.line(pts,fill=255,width=max(1,round(width*self.scale)),joint='curve')
        grain=self.tooth[y:Y,x:X]
        # Broad high-pressure planes fill more of the tooth. Dry side strokes skip
        # the deeper pits, leaving coarser streaks for the next chalk pass.
        coverage=np.clip(1.00-rough*.51+rough*(grain-.48)*(1.09+1.42*rough),0,1)
        alpha=np.asarray(mask,dtype='float32')*(power/255)*coverage
        if self.clip is not None:alpha*=self.clip[y:Y,x:X]
        patch=self.rgb[y:Y,x:X]
        patch+=(np.asarray(color,dtype='float32')+self.grain[y:Y,x:X,None]*.6-patch)*alpha[:,:,None]
    def area(self,points,color,opacity=.9,rough=.48):self._paint(points,color,opacity,rough=rough)
    def line(self,points,color,width=1,opacity=.8,rough=.6):
        self._paint(points,color,opacity,width,rough)
    def stroke(self,points,color,width=1,opacity=.8,rough=.68):
        """A varying pressure ribbon, rather than a line with a round uniform tip."""
        points=np.asarray(points,dtype=float)
        if len(points)<2:return
        if len(points)==2:
            points=np.linspace(points[0],points[1],max(4,min(30,round(np.linalg.norm(points[1]-points[0])/3))))
        dif=np.gradient(points,axis=0);normal=np.stack((-dif[:,1],dif[:,0]),axis=1)
        normal/=np.linalg.norm(normal,axis=1)[:,None]+1e-9
        t=np.linspace(0,1,len(points));r=self.rng
        taper=np.sin(np.pi*t)**r.uniform(.16,.65)*r.uniform(.82,1.05,len(t))
        left=normal*(width*(.15+.42*taper)*r.uniform(.8,1.14,len(t)))[:,None]
        right=normal*(width*(.07+.48*taper)*r.uniform(.8,1.11,len(t)))[:,None]
        self.area(np.vstack([points+left,(points-right)[::-1]]),color,opacity,rough)
    def image(self):
        return Image.fromarray(np.clip(self.rgb,0,255).astype('uint8'))

    def bounds_mask(self,polygon):
        """Masks marks that belong to a single visible receiving surface."""
        mask=Image.new('L',(self.w,self.h))
        ImageDraw.Draw(mask).polygon(list(map(tuple,np.asarray(polygon)*self.scale)),fill=1)
        return np.asarray(mask)
