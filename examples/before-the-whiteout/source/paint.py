"""Opaque gouache landscape. All coordinates for authored paint are in a 1000-unit frame."""
import argparse
import json
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from spruce import spruce
from scene import VIEWS, drawn_layout, world_layout

def mix(a,b,t):
    return np.asarray(a)*(1-t)+np.asarray(b)*t

def rgb(a): return tuple(int(np.clip(c,0,255)) for c in a)

def field(rng, w,h, cols,rows):
    grid=rng.integers(0,256,(max(2,rows),max(2,cols)),dtype=np.uint8)
    return np.asarray(Image.fromarray(grid).resize((w,h),Image.Resampling.BICUBIC),dtype=np.float32)/255-.5

def soft(t): return np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))

class Painting:
    def __init__(self,w,h,seed):
        self.w,self.h=w,h;self.s=w/1000
        self.im=Image.new('RGB',(w,h))
        self.d=ImageDraw.Draw(self.im);self.r=random.Random(seed)

    def poly(self,pts,col):
        self.d.polygon([(round(x*self.s),round(y*self.s)) for x,y in pts],fill=rgb(col))
    def line(self,pts,col,width=1):
        self.d.line([(round(x*self.s),round(y*self.s)) for x,y in pts],fill=rgb(col),width=max(1,round(width*self.s)))

    def stroke(self,x,y,length,thick,slope,col,broken=False):
        """A stroke is a tapered, asymmetrically loaded flat brush; the trailing lip frays."""
        r=self.r;n=9
        upper=[];lower=[]
        arch=r.uniform(-.65,.65)*thick;left=r.uniform(.18,.75);right=r.uniform(.05,.52)
        for j in range(n):
            t=j/(n-1)
            pressure=min(1,left+t*3.5,right+(1-t)*4.5)*(1+r.uniform(-.16,.16))
            cy=y+slope*t*length+math.sin(t*math.pi)*arch
            px=x+t*length
            upper.append((px+r.uniform(-.2,.2)*thick,cy-pressure*thick*r.uniform(.42,.62)))
            lower.append((px+r.uniform(-.28,.28)*thick,cy+pressure*thick*r.uniform(.4,.62)))
        self.poly(upper+lower[::-1],col)
        if broken:
            for k in range(r.randint(1,4)):
                t=r.uniform(.62,.93); a=x+length*t
                yy=y+slope*length*t+arch*math.sin(t*math.pi)+r.uniform(-.5,.5)*thick
                self.line([(a,yy),(a+length*r.uniform(.14,.27),yy+slope*length*.16)],col,r.uniform(.16,.48))
    def sample(self,x,y):
        return np.array(self.im.getpixel((int(np.clip(x*self.s,0,self.w-1)),int(np.clip(y*self.s,0,self.h-1)))),float)

def roughline(points,r,span=8,amplitude=1.8):
    pts=[]
    for (x,y),(u,v) in zip(points,points[1:]):
        n=max(1,round(abs(u-x)/span))
        for j in range(n):
            t=j/n;pts.append((x+(u-x)*t,y+(v-y)*t+r.uniform(-1,1)*amplitude))
    return pts+[points[-1]]

def paint(config,w=2560,stage='formal'):
    h=round(w*9/16);s=w/1000;H=h/s;rng=np.random.default_rng(config['seed'])
    direct=config['route']=='direct'; rev=config.get('structure',0)
    trees,shore,toe,ridge,far=drawn_layout(rev) if direct else world_layout(config.get('camera',VIEWS[0]),rev)
    P=Painting(w,h,config['seed']);r=P.r
    xx=np.arange(w,dtype=np.float32)[None,:]/s; yy=np.arange(h,dtype=np.float32)[:,None]/s
    x=xx/1000;Y=yy/H
    # A corrugated bank of snow crosses the distant ridge. Large matte passages keep
    # separate cool, mauve and earth mixtures; granular edges follow the wind.
    n=field(rng,w,h,13,9);n2=field(rng,w,h,49,47);n3=field(rng,w,h,118,125)
    cloud_edge=(179+43*np.sin(4.4*x-.8)+39*x + 34*n+11*n2+3*n3)
    if direct: cloud_edge=184+38*np.cos(4.7*x)+17*n+8*n2+3*n3
    if rev: cloud_edge=cloud_edge+37*np.exp(-((x-.07)/.29)**2)-31*np.exp(-((x-.64)/.32)**2)
    def painted_t(t):
        t=soft(t);return np.round(t*17)/17*.60+t*.40
    c=painted_t((yy-cloud_edge+63)/115)[:,:,None]
    sky=mix([88,102,115],[206,209,203],c)
    # Indigo/cinder folds above; pale carbonate toward the horizon.
    fold=painted_t((yy-(cloud_edge-78-32*np.sin(x*7)+26*n+10*n2)+29)/72)[:,:,None]
    sky=sky+fold*np.array([10,6,5])
    hue=(.50*np.sin(x*6-.7)+n*.7)[:,:,None]
    sky=sky+hue*np.array([9,0,-6])+(n*15+n2*4+n3*2)[:,:,None]
    if rev:
        # The driven veil descends to lake level at left; a narrow opening has its
        # own sky and receiving-water footprints. Several lengths of edge coexist.
        aperture=np.exp(-((x-.49)/.20)**4)
        right_cloud=soft((x-.63)/.34)
        lip=far-19-53*aperture-21*right_cloud+8*np.sin(x*19)+18*n+7*n2
        bay=painted_t((yy-lip+9)/38)
        bank_depth=painted_t((yy+21*n+8*n2-(76+34*np.sin(x*5.3)))/185)
        bank=mix([87,101,111],[167,174,171],bank_depth[:,:,None])
        warm=soft(1-np.abs(x-.22)*2.3)
        bank+=warm[:,:,None]*[10,4,-4]+(n*20+n2*6+n3*3)[:,:,None]
        aperture_value=(.38+.62*aperture)
        sky=mix(bank,([191,198,195]+aperture[:,:,None]*np.array([36,31,24])),
                (bay*aperture_value)[:,:,None])
    P.im=Image.fromarray(np.uint8(np.clip(sky,0,255)));P.d=ImageDraw.Draw(P.im)
    details=stage=='formal'; finish=details and not config.get('construction',False); brushes=config.get('brushes',True)
    # Wind-scoured dragged ridges of wet paint of many lengths. Each color is pulled
    # locally from the surrounding layer, with distinct loaded and dry edges.
    if brushes:
        for i in range(1430 if details else 175):
            px=r.uniform(-84,1010); py=r.uniform(-10,far+8)
            step=r.uniform(7,75)*(1.65 if i<65 else 1)
            slope=-.22+.18*math.sin(px/145+py/110)
            thick=r.uniform(1.2,6.2)*(1.9 if i<100 else 1)
            tone=r.choices([-1,1],[.45,.55])[0]*r.uniform(1,8)
            P.stroke(px,py,step,thick,slope,P.sample(px+step*.4,py+slope*step*.4)+[tone,tone*.92,tone*.75],i%4==0)

    if details and rev:
        # Scoops and spatula-like turns within a shared storm body. Each cluster
        # follows its own signed curve, selecting color according to the local bank.
        trains=[
            (-62,62,335,-.18,-22,20,(63,77,94)), (20,113,344,-.30,10,13,(103,107,118)),
            (202,61,341,-.19,17,18,(72,86,101)), (469,69,450,-.16,-21,20,(76,87,106)),
            (690,121,334,-.19,22,16,(111,119,132)), (370,145,337,-.22,15,14,(110,122,132)),
            (-57,158,365,-.22,20,18,(126,132,134)), (20,209,277,-.32,21,12,(151,150,145)),
            (200,229,229,-.30,11,11,(164,166,163)), (438,193,281,-.31,6,15,(141,148,150)),
            (740,189,293,-.19,12,19,(145,154,157)), (-32,261,309,-.17,8,10,(172,169,159)),
            (200,267,203,-.24,9,9,(177,178,168)), (339,240,220,-.19,6,8,(199,198,185)),
            (793,253,289,-.18,11,12,(163,174,171))]
        for a,b,length,slope,bend,height,hue in trains:
            for k in range(26 if finish else 6):
                t=r.uniform(-.12,1); px=a+t*length;py=b+t*length*slope+math.sin(t*math.pi)*bend+r.uniform(-1,1)*height
                run=r.uniform(.11,.48)*length*(1.4 if k<2 else 1)
                thick=height*r.uniform(.16,1.12)
                local_slope=slope+math.cos(t*math.pi)*bend*math.pi/length+r.uniform(-.05,.04)
                sampled=P.sample(px+run*.35,py+local_slope*run*.35)
                color=mix(sampled,hue,r.uniform(.17,.48 if k>3 else .62))+r.uniform(-4,3)
                P.stroke(px,py,run,thick,local_slope,color,k%2==0)
    # The remaining exposed face is assembled out of sediment seams and snow ribbons,
    # then buried beneath a depth-attenuated squall from the opposite end.
    ridge=roughline(ridge,r,5,1.2 if details else .8);ridge.sort()
    xs=np.array([pt[0] for pt in ridge]);ys=np.array([pt[1] for pt in ridge])
    ridge_y=np.interp(xx[0],xs,ys)[None,:]
    m=P.im.copy(); M=Painting(w,h,config['seed']+13);M.im=m;M.d=ImageDraw.Draw(m)
    M.poly(ridge+[(1400,far+8),(-500,far+8)],(136,150,157))
    # Individual planes meet at the knuckles of the ridge, leaving expanding neutral gaps.
    for i in range(44 if details else 19):
        rx=r.uniform(-80,1050); ry=float(np.interp(rx,xs,ys)); depth=max(4,far-ry)
        l=r.uniform(12,93); drift=(1 if direct else -1)*r.uniform(.28,.87)*depth
        M.poly([(rx,ry+1),(rx+l*.24,ry+depth*.13),(rx+drift+l,far),
                (rx+drift+l*.32,far),(rx+drift*.53,ry+depth*.54)],r.choice([(121,135,144),(152,163,166),(162,172,174),(116,130,139),(145,157,163)]))
    if brushes:
        for i in range(1120 if details else 100):
            rx=r.uniform(-60,1020); top=np.interp(rx,xs,ys); ry=r.uniform(top-3,max(top+4,far+4))
            length=r.uniform(3,30); slope=(-.61 if not direct else .65)+r.uniform(-.45,.45)
            tone=r.uniform(-8,10); M.stroke(rx,ry,length,r.uniform(.9,4.4),slope,M.sample(rx,ry)+tone)
    exposed=(.83*np.exp(-((x-(.86 if direct else .14))/.245)**2)+.11)
    if rev:
        # Expose two pieces of the shoulder through an interrupted snow curtain.
        window=(.63*np.exp(-((x-.134)/.089)**2-((yy-139)/53)**2)
                + .34*np.exp(-((x-.015)/.076)**2-((yy-191)/63)**2)
                + .30*np.exp(-((x-.296)/.057)**2-((yy-200)/31)**2))
        exposed=.014+window
    fog=exposed*(.7+1.16*n+.53*n2+.17*n3)
    fog=np.clip(fog,0,.86)*soft((far-yy+1)/34)*soft((yy-ridge_y+1)/3)
    P.im=Image.composite(M.im,P.im,Image.fromarray(np.uint8(fog*255)));P.d=ImageDraw.Draw(P.im)
    if details and config.get('formal_revision',0)>=1:
        # The lower shoulder emerges only through two breaks in the veil.
        # A few broken slivers of rock meet the snow along the same slope.
        shoulder=[(-30,234),(15,222),(38,214),(60,211),(78,203),(102,197),
                  (121,189),(141,188),(148,183),(162,185),(172,183),
                  (188,186),(199,185),(220,190),(242,193),(273,201)]
        ux,uy=zip(*shoulder)
        for k in range(100):
            px=r.uniform(8,237);ridge_h=float(np.interp(px,ux,uy))
            window=.72*math.exp(-((px-97)/48)**2)+.82*math.exp(-((px-164)/34)**2)
            if r.random()>window:continue
            length=r.uniform(4,25); py=ridge_h+r.uniform(0,13)
            slope=(float(np.interp(px+length,ux,uy))-ridge_h)/length
            local=P.sample(px,py)
            col=mix(local,[115,132,139],r.uniform(.12,.33)*window)
            if k%5==0:col=mix(local,[191,194,184],.35*window)
            P.stroke(px,py,length,r.uniform(.6,2.8),slope+r.uniform(-.14,.08),col,k%3==0)
    # Distant shore melts into a level lake. The water colors stay in horizontal
    # families until the unbroken small opening in the sky returns to the surface.
    water_y=far+2
    wl=painted_t((yy-water_y)/(H-water_y)+n*.065+n2*.036)
    water=mix([182,196,195],[72,94,103],wl[:,:,None])
    water+=((n*11+n2*3.5+n3*1.8)[:,:,None])
    litx=.52 if not direct else .57
    band_center=water_y+17+2.5*np.sin(x*10)
    light=np.exp(-((yy-band_center)/(5+10*np.exp(-((x-litx)/.38)**2)))**2)*np.exp(-((x-litx)/.49)**4)
    water+=light[:,:,None]*[14,26,27]
    if rev:
        # Replace the uninterrupted pale horizon with a receiving surface where
        # the sky opening returns. Repaint both surrounding flanks in gray.
        ambient=mix([154,169,171],[71,89,99],wl[:,:,None])
        ambient+=(n*10+n2*4+n3*2)[:,:,None]
        centre=.465; footprint=np.exp(-((x-centre)/.205)**4)
        ray_y=water_y+16+3*np.sin(x*14)
        ray=soft(1-np.abs((yy-ray_y)/(8+11*footprint+3*n2)))
        lower=np.exp(-((yy-water_y-18)/43)**2)
        water=ambient+(footprint*lower)[:,:,None]*[20,24,24]+(ray*footprint)[:,:,None]*[22,28,30]
        lip=water_y+23+12*np.sin(x*4+1)
        water+=footprint[:,:,None]*np.exp(-((yy-lip)/(5.5+7*np.exp(-((x-.42)/.37)**2)))**2)[:,:,None]*[9,13,14]
    wm=Image.fromarray(np.uint8(np.clip(water,0,255)))
    ycut=max(0,min(h,int(water_y*s)))
    P.im.paste(wm.crop((0,ycut,w,h)),(0,ycut));P.d=ImageDraw.Draw(P.im)
    if brushes:
        for i in range(1090 if details else 130):
            px=r.uniform(-100,1008);py=r.uniform(water_y,H+3)
            depth=(py-water_y)/(H-water_y); length=r.uniform(4,55)*(1+depth)
            thick=r.uniform(.3,3.3)*(.5+depth)
            tone=r.uniform(-6.5,8.5)
            P.stroke(px,py,length,thick,r.uniform(-.016,.017),P.sample(px+length*.3,py)+tone,i%9==0)
    if details and rev:
        # Very low, distant patches of scree touch the water on the outer shores;
        # the gap in between lets the far water run directly into the snow.
        for side in (0,1):
            for k in range(37 if finish else 8):
                px=r.uniform(-65,176) if side==0 else r.uniform(861,1025)
                py=water_y+r.uniform(-2.0,2.1); thick=r.uniform(.45,2)
                color=P.sample(px,py+2)+np.array([-8,-8,-5])*r.uniform(.35,.90)
                P.stroke(px,py,r.uniform(4,42),thick,r.uniform(-.012,.006),color)
        # Flat loaded sweeps, scumbled into the water around their outside edges.
        for k in range(125 if finish else 17):
            py=r.uniform(water_y+3,H); px=r.uniform(-72,993)
            depth=(py-water_y)/(H-water_y)
            step=r.uniform(11,85)*(1+depth);thick=r.uniform(.5,3.7)*(.65+depth)
            local=P.sample(px+step*.32,py)
            col=mix(local,r.choice([(76,93,106),(137,157,155),(90,111,113),(113,118,124)]),r.uniform(.08,.26))
            P.stroke(px,py,step,thick,r.uniform(-.015,.013),col,True)
        if finish:
            # Narrow bands of driven snow lie above the water only.
            for k in range(280):
                px=r.uniform(-38,1010);py=r.uniform(92,water_y-4)
                rhythm=(math.sin(px/87+py/59)+.7*math.cos(px/118-py/47))
                if rhythm<-.26:continue
                step=r.uniform(2,19)
                col=mix(P.sample(px,py),[211,215,206],r.uniform(.065,.21))
                P.stroke(px,py,step,r.uniform(.18,.71),r.uniform(-.46,-.22),col,True)
    # Native tree marks are reused in the reflected crown, projected from y < 0.
    # Boughs are painted from rear to tip, with occasional drooping outer branchlets.
    treepaint=[]
    for root,tip,ref,ax,i in trees:
        if details and config.get('formal_revision',0)>=1:
            treepaint.append((spruce(root,tip,i),ax,tip,ref))
            continue
        tr=random.Random(1003+i)
        height=root[1]-tip[1]
        marks=[]
        def point(t,side): return (tip[0]+(root[0]-tip[0])*t+math.sin(t*3.9+i)*height*.014+side*height,tip[1]+height*t)
        def limb(pts,col): marks.append((pts,col))
        limb([point(0,0),point(.93,-.011),point(1,-.015),point(1,.014),point(.30,.005)],(53,65,68))
        count=(20+i%4) if finish else 10
        for j in range(count):
            t=.09+j*.84/count
            for side in [-1,1]:
                k=tr.uniform(.68,1.21)
                width=(.014+.18*t**.75)*k*(.72 if i in [1,7] else 1)
                if details:
                    width*=1+.20*math.sin(t*(6.7+i*.31)+i*.94)
                    if .63<t<.78 and i in (2,6,8): width*=.67
                off=tr.uniform(-.028,.018);t+=.002
                tip_t=t+off+tr.uniform(.028,.089)
                pts=[point(t-.038,side*.003),point(t+.018,side*width*.49),
                     point(tip_t,side*width),point(tip_t+tr.uniform(.026,.06),side*width*1.02),
                     point(tip_t+.022,side*width*.76),point(t+.104,side*width*.70),
                     point(t+.068,side*width*.49),point(t+.108,side*width*.37),point(t+.069,0)]
                base=np.array((49,65,67)) if i%3!=0 else np.array((69,80,80))
                col=base+(11 if side==-1 else -3)+tr.uniform(-5,6)
                limb(pts,col)
                if finish and j%3:
                    reach=width*tr.uniform(.76,1.16); down=tr.uniform(.041,.115)
                    # Slender secondary boughs occasionally break the crown contour.
                    limb([point(t+.025,side*width*.43),point(t+.047,side*reach*.78),
                          point(tip_t-.009,side*reach),point(tip_t+down,side*reach*1.03),
                          point(tip_t+.011,side*reach*.92),point(t+.066,side*width*.44)],col-3)
                if details and j%3!=1 and side==-1:
                    limb([point(t-.018,.002),point(t+.031,side*width*.55),point(tip_t-.012,side*width*.79),
                          point(tip_t+.006,side*width*.73),point(t+.047,side*width*.43)],mix(col,[167,174,168],tr.uniform(.40,.78)))
        treepaint.append((marks,ax,tip,ref))
    for marks,ax,tip,ref in treepaint:
        ratio=(ref[1]-ax[1])/(ax[1]-tip[1]);fcol=P.sample(ax[0],ax[1]+14)
        for pts,col in marks:
            mirrors=[]
            for px,py in pts:
                ry=ax[1]+(ax[1]-py)*ratio
                mirrors.append((px+math.sin(ry*.77)*.35,ry))
            P.poly(mirrors,mix(col,fcol,.48 if not rev else .54))
    # Let the reflected shape wear through toward its lowest points, as discrete
    # flat horizontal brush passages; preserve a clean dark attachment at the bar.
    for marks,ax,tip,ref in treepaint:
        rh=ref[1]-ax[1]
        for j in range((17 if details else 10) if rev else (11 if details else 5)):
            t=r.uniform(.57,1) if rev and j%3 else r.uniform(.19,.99); py=ax[1]+rh*t;px=ax[0]-r.uniform(1,12)
            col=np.asarray(wm.getpixel((int(np.clip(px*s,0,w-1)),int(np.clip(py*s,0,h-1)))))
            P.stroke(px,py,r.uniform(2,13),r.uniform(.20,1.25),0,col)
    if details and rev:
        # The long central cores fade in quiet horizontal slivers.
        for marks,ax,tip,ref in treepaint:
            height=ref[1]-ax[1]
            for t in (.67,.814,.947):
                py=ax[1]+height*t
                col=np.asarray(wm.getpixel((int(np.clip(ax[0]*s,0,w-1)),int(np.clip(py*s,0,h-1)))))
                P.stroke(ax[0]-3.8,py,8.9,.70 if t<.9 else .99,0,col)
    if details and rev and config.get('formal_revision',0)>=1:
        # Leave the lowest fleck detached. The corresponding crown has a continuous
        # leader; the water here is allowed to cover more than a thread of dark.
        _,ax,tip,ref=max(treepaint,key=lambda t:t[3][1]-t[1][1])
        for t in (.905,.963):
            py=ax[1]+t*(ref[1]-ax[1])
            col=np.asarray(wm.getpixel((round(ax[0]*s),round(py*s))))
            P.stroke(ax[0]-5.5,py,12,1.65 if t<.94 else 1.1,0,col)
    for marks,*_ in treepaint:
        for pts,col in marks:P.poly(pts,col)
    shore=roughline(shore,r,2,.6);toe=roughline(toe,r,3,.30)
    P.poly(shore+toe[::-1],(69,77,76))
    sx,sy=zip(*shore);tx,ty=zip(*toe)
    for i in range(120 if details else 25):
        px=r.uniform(min(sx),max(sx)); ytop=np.interp(px,sx,sy); bot=np.interp(px,tx,ty)
        if bot<=ytop+.3:continue
        py=r.uniform(ytop,bot);length=r.uniform(1,8)
        P.stroke(px,py,length,min(bot-py+.3,r.uniform(.4,1.8)),-.045,r.choice([(123,126,117),(145,144,130),(96,101,96),(62,75,74),(173,174,159)]))
    # A narrow broken snow cap catches the opening; contact remains dark below.
    for i in range(len(shore)-1):
        if r.random()<.59:P.line(shore[i:i+2],(180,185,175),r.uniform(.3,1))
    if finish and rev:
        # A few snow caps pick up the sky on stone without outlining the bar.
        for j in range(26):
            px=r.uniform(min(sx)+4,max(sx)-4)
            py=np.interp(px,sx,sy)+r.uniform(.15,.9)
            length=r.uniform(.8,4.5);high=r.uniform(.22,.78)
            P.poly([(px,py),(px+length*.37,py-high),(px+length*.71,py-high*.86),(px+length,py+.14),(px+length*.37,py+.22)],
                   r.choice([(174,178,164),(152,161,152),(187,188,173)]))
    if finish and config.get('grain',True):
        arr=np.asarray(P.im,dtype=np.float32);grain=rng.normal(0,1.35,(h,w)).astype(np.float32)+field(rng,w,h,500,620)*2.5
        P.im=Image.fromarray(np.uint8(np.clip(arr+grain[:,:,None],0,255)))
    return P.im

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('output',nargs='?',default='render.png');ap.add_argument('--parameters',default=str(Path(__file__).with_name('parameters.json')))
    ap.add_argument('--width',type=int,default=2560);ap.add_argument('--stage',choices=['study','formal'],default='formal')
    args=ap.parse_args()
    paint(json.loads(Path(args.parameters).read_text()),args.width,args.stage).save(args.output,compress_level=6)
