"""Procedural shaded paper stock, shadowed seams and selected deckled edges."""
import math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from geometry import Draw, rgb, V

def paper_stock(seed,size=768):
    rng=np.random.default_rng(seed); fields=[]
    def uneven(w,h):
        small=np.uint8(np.clip(128+rng.normal(0,32,(h,w)),0,255))
        return (np.asarray(Image.fromarray(small).resize((size,size),Image.Resampling.BICUBIC)).astype(np.float32)-128)/32
    for k in range(6):
        # Short pulp, mottled vat colour and drag from rolling pigment onto the sheet.
        grain=rng.normal(0,2.7,(size,size))+uneven(198,240)*2.9+uneven(20,24)*2.2+uneven(5,5)*2.1
        grain+=uneven(80,290)*1.7 if k%2 else uneven(17,350)*1.7
        if k in (1,3,4):grain+=np.maximum(0,uneven(155,140)-.65)**2*4.8
        im=Image.fromarray(np.uint8(np.clip(118+grain,0,255)))
        d=ImageDraw.Draw(im)
        for t in range(size*4):
            x,y=rng.integers(size,size=2);wide=rng.random();l=int(1+rng.exponential(2.9))
            v=int(np.clip(118+rng.normal(4,11),86,151))
            d.line((int(x),int(y),int(x)+l,int(y)+(int(rng.normal(.7,1.4)) if wide<.83 else l)),fill=v,width=1)
        fields.append(np.array(im).astype(np.int16)-118)
    return fields

class Paper(Draw):
    def __init__(self,cam,w,parameters,complete=True):
        super().__init__(cam,w)
        self.rng=random.Random(parameters['seed'])
        self.paper_strength=parameters['paper_grain']
        self.complete=complete; self.stock=paper_stock(parameters['seed']) if complete else []
        self.params=parameters;self.item=0
    def screen(self,pts,c,*,edge='cut',lift=0,stock=0,grain=1,**kwargs):
        color=rgb(c); self.item+=1; rng=self.rng
        if not self.complete:
            return super().screen(pts,c)
        pts=np.asarray(pts)*self.s
        arr=pts.copy()
        x0,y0=np.floor(arr.min(axis=0)-12).astype(int);x1,y1=np.ceil(arr.max(axis=0)+13).astype(int)
        x0=max(0,x0);y0=max(0,y0);x1=min(self.im.width,x1);y1=min(self.im.height,y1)
        if x1<=x0 or y1<=y0:return
        off=V([x0,y0]);points=[]; tear=edge=='tear'
        if edge in ('tear','snip','worn'):
            step={'tear':2.5,'snip':9.5,'worn':4.5}[edge]*self.s
            amp={'tear':1.1,'snip':.30,'worn':.55}[edge]*self.s
            for a,b in zip(arr,np.roll(arr,-1,axis=0)):
                delta=b-a;l=np.linalg.norm(delta)
                n=min(3500, max(1,math.ceil(l/step))); xx,yy=a-off;dx,dy=delta/max(.001,l)
                for k in range(n):
                    r=amp*rng.uniform(-1,1) if k or l<step else 0
                    t=k/n;points.append((xx+t*delta[0]-r*dy,yy+t*delta[1]+r*dx))
        else:points=[tuple(i) for i in arr-off]
        wh=(x1-x0,y1-y0);mask=Image.new('L',wh)
        ImageDraw.Draw(mask).polygon(points,fill=255)
        piece=self.im.crop((x0,y0,x1,y1))
        if lift:
            shadow=Image.new('L',wh);s=self.s*lift
            ImageDraw.Draw(shadow).polygon([(x+s*.65,y+s) for x,y in points],fill=round(47+min(lift,2)*11))
            piece.paste((29,37,43),(0,0),shadow.filter(ImageFilter.GaussianBlur(max(.5,s*.65))))
        if tear:
            # Exposed pale paper core occasionally extends beyond the inked face.
            paper=tuple(round(.57*v+.43*q) for v,q in zip(color,(229,222,192)))
            ImageDraw.Draw(piece).polygon([(x+self.s*.44,y+self.s*.67) for x,y in points],fill=paper)
        stockmap=self.stock[stock%len(self.stock)];n=stockmap.shape[0]
        iy=(np.arange(wh[1])+rng.randrange(n))%n; ix=(np.arange(wh[0])+rng.randrange(n))%n
        shade=stockmap[np.ix_(iy,ix)].astype(np.float32)*self.paper_strength*grain
        paint=np.empty((wh[1],wh[0],3),np.uint8)
        for ch,v in enumerate(color):
            paint[:,:,ch]=np.clip(v+shade*(.80+v/540),0,255)
        piece.paste(Image.fromarray(paint),(0,0),mask);self.im.paste(piece,(x0,y0))
