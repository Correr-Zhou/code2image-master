"""Incised line drawings in the native coordinates of lid and bridge faces."""
import numpy as np
from numpy import sin,cos,pi
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.interpolate import make_interp_spline
from functools import lru_cache

class Graver:
    def __init__(self,side=1240):
        self.side=side
        self.map=Image.new('L',(side,side))
        self.pen=ImageDraw.Draw(self.map)
    def line(self,xy,width=.003,depth=1):
        pp=(np.asarray(xy)*[1,-1]+1)*(self.side-1)/2
        self.pen.line([tuple(q) for q in pp],fill=round(depth*255),width=max(1,round(width*self.side/2)),joint='curve')
    def curve(self,xy,w=.003,strength=1):
        p=np.asarray(xy)
        t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
        self.line(make_interp_spline(t,p,k=min(3,len(t)-1))(np.linspace(0,t[-1],max(18,len(t)*8))),w,strength)
    def relief(self):
        hit=gaussian_filter(np.asarray(self.map,dtype='f')/255,.60)
        edge=np.roll(hit,(2,-1),axis=(0,1))
        return edge*.95-hit

# The case number is cut with separate open strokes; these are the actual glyphs.
LETTERS={
'N':[[(0,0),(.14,.92),(.68,.03),(.80,1)], [(-.12,.03),(.17,.05)],[(.66,.98),(.96,1)]],
'o':[[(.31,.65),(.07,.57),(-.01,.28),(.12,.09),(.34,.10),(.48,.36),(.43,.58),(.31,.65)]],
'1':[[(-.02,.73),(.27,.97),(.16,.02)],[(-.09,0),(.44,0)]],
'7':[[(0,.75),(.08,.95),(.69,.95),(.32,.43),(.18,-.02)],[(.12,.49),(.52,.49)]],
'4':[[(.50,.99),(-.06,.32),(.63,.32)],[(.50,.99),(.43,.01)],[(.22,.01),(.61,.01)]],
'8':[[(.31,.51),(.06,.72),(.14,.94),(.43,1),(.61,.81),(.48,.62),(.21,.46),(-.02,.27),(.05,.05),(.37,-.01),(.56,.14),(.53,.33),(.31,.51)]]}
def serial(g):
    x=-.233
    for letter in 'No 1748':
        if letter==' ':
            x+=.028;continue
        height=.09 if letter!='o' else .067
        for line in LETTERS[letter]:
            p=np.array(line)*height+[x,-.137+(.041 if letter=='o' else 0)]
            if len(p)>3 and letter in 'o8':g.curve(p,.0057,.91)
            else:g.line(p,.0057,.91)
        if letter=='o':g.line([[x-.001,-.095],[x+.035,-.095]],.003,.75)
        x+=.071 if letter in 'N4' else .057

def scroll(g,points,width=.005,leaves=True):
    pts=np.array(points)
    t=np.linspace(0,1,len(pts))
    path=make_interp_spline(t,pts,k=3)(np.linspace(0,1,80))
    g.line(path,width)
    if leaves:
        for i,hand in [(11,1),(24,-1),(40,1),(54,-1)]:
            v=path[i+1]-path[i-1];v/=np.linalg.norm(v)
            n=np.array([-v[1],v[0]])*hand
            b=path[i];a=b+v*.033+n*.018
            g.curve([b,b+v*.014+n*.004,a,b+v*.013+n*.012,b],width*.76,.82)
@lru_cache(maxsize=None)
def matrix(name):
    g=Graver()
    t=np.linspace(0,2*pi,1200)
    if name=='lid':
        for r in [.594,.609,.820,.826,.847,.866,.898]:
            g.line(np.stack([r*cos(t),r*sin(t)],-1),.003,.82)
        for k in range(8):
            rr=.714+.094*cos(32*t+k*2*pi/8)
            g.line(np.stack([rr*cos(t),rr*sin(t)],-1),.0025,.70)
        for flip in [1,-1]:
            # Small symmetric assay shield and palm fronds.
            pts=np.array([[0,.116],[.095,.157],[.111,.235],[.105,.282],[.068,.270],[0,.285]])*[flip,1]
            g.curve(pts,.007,.9)
            scroll(g,np.array([[0,.096],[.071,.103],[.122,.129],[.149,.17],[.158,.218]])*[flip,1],.004,False)
            for i in range(5):
                a=np.array([.057+.022*i,.102+.014*i])
                g.curve((a+[[0,0],[.015,.025],[.012,.046],[.004,.030],[0,0]])*[flip,1],.004,.8)
        star=[]
        for a in np.linspace(0,2*pi,17):
            r=.051 if len(star)%2==0 else .018
            star.append((r*sin(a),.211+r*cos(a)))
        g.line(star,.006)
        serial(g)
        for flip in [1,-1]:
            g.curve(np.array([[.244,-.106],[.276,-.099],[.296,-.082],[.281,-.081]])*[flip,1],.003,.7)
    else:
        # Foliate cuts follow the long crescent plate and its two setting seats.
        scroll(g,[(.36,-.65),(.54,-.50),(.64,-.28),(.715,.00),(.683,.19),(.593,.32)])
        scroll(g,[(.60,-.37),(.674,-.362),(.703,-.30),(.698,-.242),(.677,-.225),(.662,-.247)],.004)
        scroll(g,[(.675,-.122),(.617,-.076),(.614,.017),(.638,.059),(.66,.04),(.648,.011)],.005)
        scroll(g,[(.712,.04),(.741,.099),(.713,.202),(.66,.251),(.641,.217),(.658,.200)],.005)
        scroll(g,[(.645,.266),(.569,.312),(.532,.392),(.477,.423),(.45,.392),(.475,.367)],.005)
        scroll(g,[(-.655,-.38),(-.583,-.386),(-.514,-.39),(-.435,-.359),(-.338,-.321)],.0035)
        scroll(g,[(-.637,.388),(-.584,.397),(-.489,.313),(-.439,.269),(-.359,.215)],.0035)
    return g.relief()

def sample(name,x,y):
    a=matrix(name);n=len(a)-1
    xi=np.clip(np.int32((1+x)*n*.5),0,n);yi=np.clip(np.int32((1-y)*n*.5),0,n)
    return a[yi,xi]
