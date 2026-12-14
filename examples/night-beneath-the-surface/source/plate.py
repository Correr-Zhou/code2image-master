"""Native ink-density plate and a seeded, irregular physical dot screen."""
import cv2
import numpy as np
from geometry import arr

class Plate:
    def __init__(self,scale,canvas):
        self.scale=scale
        self.width,self.height=canvas
        self.ink=np.zeros((round(self.height*scale),round(self.width*scale)),np.uint8)

    def indexes(self,points):
        return np.int32(np.round(arr(points)*self.scale*16))
    def shape(self,pts,tone):
        cv2.fillPoly(self.ink,[self.indexes(pts)],int(np.clip(tone*255,0,255)),cv2.LINE_AA,4)
    def stroke(self,pts,tone,width):
        cv2.polylines(self.ink,[self.indexes(pts)],False,int(np.clip(tone*255,0,255)),max(1,round(width*self.scale)),cv2.LINE_AA,4)
    def region(self,pts):
        p=arr(pts); lo=np.maximum(np.floor(p.min(axis=0)*self.scale-2).astype(int),0)
        hi=np.minimum(np.ceil(p.max(axis=0)*self.scale+3).astype(int),self.ink.shape[::-1])
        x,y=lo;X,Y=hi
        if x>=X or y>=Y:return None
        piece=self.ink[y:Y,x:X]
        mask=np.zeros_like(piece)
        cv2.fillPoly(mask,[np.int32(np.round((p*self.scale-lo)*16))],255,cv2.LINE_AA,4)
        yy,xx=np.mgrid[y:Y,x:X].astype(np.float32)/self.scale
        return piece,mask,xx,yy
    @staticmethod
    def fill(region,field):
        piece,mask,_,_=region
        src=np.uint8(np.clip(field,0,1)*255)
        cv2.copyTo(src,mask,piece)

def noise(x,y,seed,cell):
    """Smooth deterministic value noise; resolution stays fixed in drawing coordinates."""
    ix=np.floor(x/cell).astype(np.int32); iy=np.floor(y/cell).astype(np.int32)
    a=x/cell-ix;b=y/cell-iy;a=a*a*(3-2*a);b=b*b*(3-2*b)
    def corner(i,j):
        h=np.sin(i*127.1+j*311.7+seed*15.297)*43758.5453
        return (h-np.floor(h)).astype('float32')
    return ((1-a)*((1-b)*corner(ix,iy)+b*corner(ix,iy+1))+a*((1-b)*corner(ix+1,iy)+b*corner(ix+1,iy+1))).astype('float32')

def impressions(mask,x,y,radius,saturation):
    """Deposit circular pen contacts by subpixel area coverage, retaining round edges."""
    cx=np.floor(x).astype(np.int32);cy=np.floor(y).astype(np.int32)
    reach=int(np.ceil(radius.max()+.62))
    for oy in range(-reach,reach+1):
        iy=cy+oy
        for ox in range(-reach,reach+1):
            ix=cx+ox
            distance=np.sqrt((ix-x)**2+(iy-y)**2)
            area=np.clip(radius+.49-distance,0,1)*saturation
            use=(area>0)&(ix>=0)&(iy>=0)&(ix<mask.shape[1])&(iy<mask.shape[0])
            np.maximum.at(mask,(iy[use],ix[use]),area[use].astype(np.uint8))

def print_dots(plate,params):
    s=plate.scale;spacing=params['dot_spacing'];nib=params['nib_radius']
    rng=np.random.default_rng(params['seed']+147)
    marks=np.zeros_like(plate.ink)
    # Displaced pen centres. A second impression field is used only in deep ink.
    # Work in horizontal bands so a larger print need not retain all the pen contacts.
    for layer in (0,1):
        step=spacing*(1+.07*layer)
        nx=int(np.ceil(plate.width/step))+3
        rows=round(plate.height/step)+2
        for row0 in range(-1,rows,96):
            col,row=np.meshgrid(np.arange(-1,nx),np.arange(row0,min(row0+96,rows)))
            t=rng.uniform(-.42,.42,row.shape);v=rng.uniform(-.44,.44,col.shape)
            x=(col+.47*(row%2)+v+.24*np.sin(row*.41)+layer*.63)*step
            y=(row+t+.219*np.sin(col*.44+row*.03)+layer*.53)*step
            iy=np.clip(np.rint(y*s).astype(np.int32),0,marks.shape[0]-1)
            ix=np.clip(np.rint(x*s).astype(np.int32),0,marks.shape[1]-1)
            d=plate.ink[iy,ix].astype(np.float32)/255
            prob=np.minimum(1,d*(1.38+.66*d)) if not layer else np.maximum(0,(d-.54)*1.85)
            kept=rng.random(d.shape)<prob
            if not np.any(kept):continue
            z=d[kept]
            radii=nib*(.85+.33*z+.27*z*z)*rng.uniform(.86,1.16,len(z))*s
            saturation=rng.uniform(221,255,len(z))
            impressions(marks,x[kept]*s,y[kept]*s,radii,saturation)
    tone=marks.astype(np.float32)/255
    paper=np.asarray(params['paper'],np.float32);ink=np.asarray(params['ink'],np.float32)
    return np.uint8(np.clip(paper+(ink-paper)*tone[:,:,None],0,255))
