"""Small laid-brush painter and continuous beaten-bark support."""
from PIL import Image, ImageDraw, ImageColor
import numpy as np
import math, random
from land import curve

def rgb(col):
    return np.array(ImageColor.getrgb(col),float)
def blend(a,b,k):
    if isinstance(a,str): a=rgb(a)
    if isinstance(b,str): b=rgb(b)
    return tuple(np.clip(np.round(a*(1-k)+b*k),0,255).astype(int))
def col(v):
    return v if isinstance(v,str) else tuple(int(x) for x in v)

def resample(p,step=1.8):
    p=np.asarray(p,float)
    lens=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    v=np.linspace(0,lens[-1],max(2,math.ceil(lens[-1]/step)+1))
    return np.c_[np.interp(v,lens,p[:,0]),np.interp(v,lens,p[:,1])],v

class Brush:
    def __init__(self,w,h,seed):
        self.im=Image.new('RGBA',(w,h),(0,0,0,0))
        self.draw=ImageDraw.Draw(self.im)
        self.z=w/1000.
        self.r=random.Random(seed)
    def points(self,p):
        return [tuple(x) for x in np.rint(p*self.z).astype(int)]
    def shape(self,p,color):
        self.draw.polygon(self.points(np.asarray(p)),col(color))
    def line(self,p,color,width=1.3,taper=.25,rough=.12):
        p,d=resample(p,1.7 if width>1 else 1.2)
        if d[-1]<.1:return
        t=d/max(.01,d[-1])
        grad=np.gradient(p,axis=0)
        normal=np.c_[-grad[:,1],grad[:,0]]
        normal/=np.maximum(.001,np.linalg.norm(normal,axis=1)[:,None])
        ph=self.r.uniform(0,6.28)
        wobble=rough*(np.sin(d*.69+ph)+.7*np.sin(d*.2+2*ph))
        centers=p+normal*wobble[:,None]
        radius=(width*.5*(.84+.12*np.sin(d*.35+ph)+.07*np.sin(d*.93+ph)) *
                (1-taper+taper*np.minimum(1,np.minimum(t,1-t)*7+.08)))
        self.shape(np.vstack((centers+normal*radius[:,None],(centers-normal*radius[:,None])[::-1])),color)
    def stroke(self,p,color,width=1.3,taper=.25):
        self.line(curve(p,steps=8),color,width,taper)
    def loop(self,p,color,edge=None,width=1):
        a=curve(p,True,steps=7);self.shape(a,color)
        if edge:self.line(a,edge,width,0)

def field(rng, size, grid):
    a=rng.normal(128,39,(grid[1],grid[0])).clip(5,251).astype(np.uint8)
    im=Image.fromarray(a).resize(size,Image.Resampling.BICUBIC)
    return (np.asarray(im,dtype=np.float32)-128)/39

def compose(ink,params):
    w,h=ink.size; z=w/1000
    rng=np.random.default_rng(params['seed']); rnd=random.Random(params['seed']+54)
    large=field(rng,(w,h),(13,8)); middle=field(rng,(w,h),(65,36))
    meshes=field(rng,(w,h),(186,85)); fur=field(rng,(w,h),(475,225))
    fib=Image.new('L',(w,h),128); d=ImageDraw.Draw(fib)
    # Combed strands have shared swell, but overlapping ropes change bearing.
    for _ in range(8500):
        x,y=rnd.uniform(-60,1030),rnd.uniform(-30,578)
        length=rnd.triangular(4,64,17)
        direction=rnd.choice([.06,.20,-.26,.82,1.35])+rnd.gauss(0,.17)+.18*math.sin(y*.018+x*.009)
        bend=rnd.gauss(0,.18); wav=rnd.uniform(.3,1.7); shift=rnd.random()*6.28
        count=4 if rnd.random()<.16 else 1
        intensity=rnd.choice([-1,1])*rnd.uniform(6,34)
        for j in range(count):
            q=[]
            for t in np.linspace(0,1,9):
                dx=t*length; dy=bend*length*t*(1-t)+wav*math.sin(shift+t*6.3)+j*.68*(1+.55*math.sin(t*7))
                q.append(((x+dx*math.cos(direction)-dy*math.sin(direction))*z,(y+dx*math.sin(direction)+dy*math.cos(direction))*z))
            d.line(q,fill=round(128+intensity/(1+.18*j)),width=max(1,round(z*rnd.uniform(.16,.62))))
    strands=np.asarray(fib,dtype=np.float32)-128
    tooth=rng.normal(0,1,(h,w)).astype(np.float32)
    tone=large*4.5+middle*3.4+meshes*2.25+fur*1.3+strands*.65+tooth*1.95
    paper=rgb(params['paper']).astype('float32')+tone[...,None]*np.array([1,.84,.62],np.float32)
    pix=np.asarray(ink); color=pix[:,:,:3].astype('float32')
    # Earlier thin paint allows bark to surface. Bright deposits hold more body.
    α=pix[:,:,3].astype('float32')/255
    coat=(.905+.026*large+.028*middle+.027*meshes+.023*fur+.010*tooth)
    loss=np.maximum(0,fur*.66+meshes*.38+tooth*.48+np.maximum(strands,0)*.046-1.22)
    coat=np.clip(coat-params['abrasion']*loss*.30,.32,.995)*α
    dry=(meshes*2.3+fur*1.4+tooth*.8+strands*.095)[...,None]
    out=paper*(1-coat[...,None])+(color+dry)*coat[...,None]
    return Image.fromarray(out.clip(0,255).astype('uint8'),'RGB')
