"""A hand-shaped breaking section and its painted surface.
The upper edge is a compressing wave shoulder. A thin released lip falls
on a ballistic arc; streams on the face curve up into the same crest.
"""
import math
import random
import numpy as np
from PIL import Image, ImageDraw
from pigment import rgb,plus,mix,sat,smooth,noise,fbm,cells,spline,curve

# Higher, loose cap and lower edge of the folded lip; units of the silver plate.
RIDGE=[(-.08,.805),(.14,.758),(.30,.675),(.471,.474),(.591,.333),(.675,.266),(.779,.249),
       (.859,.234),(.910,.261),(.944,.320),(.973,.371),(.982,.432),(.967,.501)]
POCKET=[(.967,.501),(.966,.461),(.934,.414),(.893,.411),(.811,.392),(.776,.482),(.800,.544),
        (.836,.625),(.910,.661),(.993,.609),(1.04,.596),(1.05,.581),(1.07,.57)]
def sea_paint(p,width=1400):
    m=p['mirror'];cam=p['camera'];pal=p['pigment'];rng=random.Random(p['seed']+76)
    w=width;h=round(w*(m['height']-.224)/(m['width']-.224))
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx+.5)/w;v=(yy+.5)/h
    seed=p['seed'];horizon=(m['bottom']+m['height']-.112-cam['y'])/(m['height']-.224)
    n=fbm(u*7,v*9,seed)
    small=fbm(u*68,v*86,seed+100)
    # Morning air: a lavender-blue dome opens into peach oyster light close to the sea.
    sky=mix(rgb('84aab7'),rgb('f4dfb6'),smooth(-.08,horizon+.025,v))
    bank=fbm(u*5+v*3,v*23,seed+44)+.10*np.sin(v*42+u*2)
    sky=mix(sky,rgb('e3d6bf'),smooth(.50,.77,bank)*(.29+.4*(1-smooth(.19,.55,v))))
    sky=plus(sky,(n-.5)*12+(small-.5)*4)
    # Offshore swells compress in depth toward the common horizon.
    sea_depth=sat((v-horizon)/(1-horizon)); ph=np.log(1+sea_depth*55)*38
    wrinkles=fbm(u*(29-22*sea_depth),v*81,seed+177)
    ysea=v-horizon+(n-.5)*.0017
    far=mix(rgb('9caea8'),rgb('345e71'),smooth(0,.39,ysea))
    far=plus(far,(wrinkles-.49)*45+(np.sin(ph+u*6+(n-.5)*5)*.5+.5)**5*(3+21*sea_depth))
    sky=mix(sky,far,smooth(-.0015,.001,ysea))
    # Long, low offshore banks, interrupted by air and intervening water.
    for k in range(4):
        band=horizon+.006+.009*k+.0035*np.sin(u*(7+k)+k*3)+.002*noise(u*18,0,66+k)
        sky=mix(sky,rgb('557b86'),np.exp(-((v-band)/(.0017+k*.0007))**2)*(.25+.18*n))
    # The broken silhouette and its turning current use the same section.
    ridge=spline(RIDGE);section=np.vstack([ridge,spline(POCKET)])
    def broken(profile,jitter):
        pp=profile.copy();qx=pp[:,0];qy=pp[:,1]
        pp[:,1]+=jitter*((noise(qx*49,qy*18,73)-.5)+.58*(noise(qx*165,qy*60,77)-.5))
        return pp
    section=broken(section,.012)
    mask=Image.new('L',(w,h));dm=ImageDraw.Draw(mask)
    dm.polygon([tuple(t) for t in section*[w,h]]+[(w,h),(0,h)],fill=255)
    wet=np.asarray(mask)/255.
    # Oblique sight line down the rolling tube: smaller sections occlude one
    # another toward a vanishing point on the same ocean horizon.
    back_col=np.array(sky); cv=np.array([1.076,horizon-.022])
    for k in range(36,0,-1):
        scale=1-.017*k
        profile=(section-cv)*scale+cv
        msk=Image.new('1',(w,h));ImageDraw.Draw(msk).polygon([tuple(t) for t in profile*[w,h]]+[(w,h),(0,h)],fill=1)
        throat=mix(rgb('214b5c'),rgb('81b8a7'),(k/36)**1.27)
        shad=(.5-np.cos(k*.53+v*11+n*2)*.5)*7+15*(n-.5)+13*(small-.5)
        blade=plus(throat,shad+10*(1-smooth(.37,.58,v)))
        back_col=np.where(np.asarray(msk)[...,None],blade,back_col)
    # The far side of the breaker is one continuing sheet. An oblique
    # striation swings round its hollow into the floor of the barrel.
    in_tube=(np.max(abs(back_col-sky),axis=-1)>.01)&(wet<.5)
    dx=(u-1.047)/.290;dy=(v-.526)/.178
    radius=np.sqrt(dx*dx+dy*dy);theta=np.arctan2(dy,-dx)
    whorl=fbm(radius*35+theta*1.07+1.7*n,theta*2.7+v,348)
    underside=smooth(.53,.39,v)*smooth(.77,.93,u)
    throat=mix(rgb('174c60'),rgb('328b8c'),.38+.5*n)
    throat=mix(throat,rgb('152f42'),underside*.82)
    throat=mix(throat,rgb('97c5b2'),smooth(.85,.13,radius)*.78)
    throat=mix(throat,rgb('76b2a9'),smooth(.56,.75,whorl)*(.21+.55*smooth(.47,.652,v)))
    throat=plus(throat,(whorl-.5)*(24+17*smooth(.51,.64,v)))
    sky=np.where(in_tube[...,None],throat,back_col)
    face_ridge=ridge[:np.argmax(ridge[:,0])+1]
    hy=np.interp(u,face_ridge[:,0],face_ridge[:,1]);height=v-hy
    # Current coordinates wind water upward and to the right, over the lee cavity.
    turn=sat(height/.66)
    current=u+.49*turn**1.32+.060*np.sin(turn*3.15+u*4)*turn
    nc=fbm(current*30+np.sin(v*8)*.18,v*4,seed+20)
    fine=fbm(current*151+1.2*nc,v*10,seed+180)
    pool=np.exp(-((u-.80)/.32)**2-((v-.56)/.19)**2)
    body=mix(rgb(pal['sea_shadow']),rgb(pal['sea_turn']),.23+.58*n+.16*np.sin(current*17))
    body=mix(body,rgb('1d536b'),smooth(.16,.50,height)*.62)
    glowing=np.exp(-np.maximum(height,0)/(.09+.03*n))*(.54+.46*nc)
    body=mix(body,rgb(pal['sea_transmission']),glowing*.92)
    body=mix(body,rgb('123c50'),pool*(.35+.28*nc))
    filament=smooth(.56,.77,nc)*(.5+.5*fine)
    body=mix(body,rgb('66b2a7'),filament*(.30+.58*np.exp(-np.maximum(height,0)/.25)))
    body=plus(body,(fine-.48)*18+(small-.5)*8)
    # A foamy foreground current wraps around the foot of the larger swell.
    stream=v+.065*np.sin(u*4.7+v*5.2)+.018*np.sin(14*u+4*v)+.014*(n-.5)*2
    braid=np.sin(stream*59+fbm(u*6,v*15,170)*3.7)
    rafts=smooth(.12,.77,braid)*smooth(.54,.92,v)*smooth(.30,.68,fbm(u*8,v*19,118))
    nets=cells(current*22+2.1*fbm(u*13,v*14,711),stream*71+2.9*n,413)
    body=mix(body,rgb('7eada7'),rafts*.57)
    body=mix(body,rgb('c4d2b7'),rafts*(1-smooth(.025,.174,nets))*.83)
    # Compressed pale lace on the back of the ridge, with larger windows of clear jade.
    warp=fbm(u*23,v*18,999)
    thread=cells(current*48+warp*2.9,v*55+1.6*n,618)
    lace=smooth(.077,-.005,height+(nc-.5)*.15)*(1-smooth(.045,.24,thread))
    body=mix(body,rgb('d3e4c9'),lace*(.17+.57*smooth(.42,.63,warp)))
    # Low water overlaps the steep face. Wavelets flatten and spread in this plane.
    near=smooth(.72,.985,v+.04*np.sin(5*u)+.028*n)
    chop=fbm(u*13+2*n,v*92+.7*nc,183)
    shoal=mix(rgb('204d62'),rgb('829f99'),smooth(.27,.82,chop)*.81)
    shoal=mix(shoal,rgb('bfd0b7'),rafts*(1-smooth(.035,.20,nets))*.93)
    body=mix(body,shoal,near)
    # Under the curl the front face turns continuously into the trough. In the
    # lower half the glancing ripples continue across the section boundary.
    join=smooth(.42,.56,v)*smooth(.70,.82,u)*smooth(.72,.62,v)
    body=mix(body,throat,join*.87)
    a=mix(sky,body,wet)
    im=Image.fromarray(np.uint8(np.clip(a,0,255)));d=ImageDraw.Draw(im,'RGBA')
    def path(pts,col,wd=1):
        d.line([tuple(t) for t in pts*[w,h]],fill=col,width=max(1,round(wd*w/1400)))
    # Fine unequal broken ribbons; no stroke runs through the open barrel.
    face=Image.new('RGBA',(w,h));pen=ImageDraw.Draw(face)
    for k in range(2500):
        x0=rng.uniform(-.1,1.12);top=np.interp(x0,face_ridge[:,0],face_ridge[:,1])
        t=rng.uniform(.008,.99);length=rng.uniform(.014,.13)*(1-.35*t)
        ts=np.linspace(t,min(1.2,t+length),9)
        x=x0-(.29+.14*x0)*ts**1.30+.022*ts*np.sin(x0*15+5*ts)
        y=top+(.98-top)*ts+.004*np.sin(ts*18+x0*10)*ts
        fade=(1-t*.75)*(1-.88*float(smooth(.78,.97,y[0])))
        col=rng.choice([(149,208,182),(52,122,132),(20,75,93),(200,225,196)])
        pen.line([tuple(vv) for vv in np.column_stack((x*w,y*h))],fill=(*col,round(rng.uniform(25,140)*fade)),width=max(1,int(rng.uniform(.65,2.3)*w/1400)))
    im.paste(Image.alpha_composite(im.convert('RGBA'),face).convert('RGB'),(0,0),mask)
    d=ImageDraw.Draw(im,'RGBA')
    # Wind tears streamers off the crest toward the left; anchored clusters carry the spray.
    for k in range(260):
        ox=rng.uniform(.41,1.045);oy=float(np.interp(ox,face_ridge[:,0],face_ridge[:,1]))
        envelope=.24+.76*math.exp(-((ox-.78)/.29)**2)
        length=rng.uniform(.009,.075)*envelope
        height=rng.uniform(.004,.037)*envelope
        t=np.linspace(0,1,16)
        xs=ox-length*t;ys=oy-height*np.sin(1.9*t)-.007*t
        if rng.random()<.32:path(np.column_stack((xs,ys)),(227,235,211,rng.randrange(32,89)),rng.choice([1,1.5,2]))
        for j in range(rng.randrange(2,13)):
            f=rng.random();xx0=ox-length*f; yy0=oy-height*math.sin(1.9*f)-.006*f+rng.gauss(0,.0024)
            rr=rng.uniform(.00045,.0022)*w*(1.1-.5*f)
            d.ellipse((xx0*w-rr*1.4,yy0*h-rr,xx0*w+rr,yy0*h+rr),fill=(233,240,215,rng.randrange(55,188)))
    # Loaded foam strokes with fractured underbellies. Foamy return folds inside the lip.
    for k in range(1950):
        ox=rng.uniform(-.015,1.035);oy=float(np.interp(ox,face_ridge[:,0],face_ridge[:,1]))
        strength=.38+.69*math.exp(-((ox-.91)/.24)**2)+.19*math.sin(ox*35)**2
        delta=abs(rng.gauss(.002,.009))*strength
        yy0=oy+delta-.004+(.005*math.sin(76*ox)+.0025*math.sin(181*ox))*strength
        ln=rng.uniform(.001,.013)*strength;dy=(np.interp(ox+ln,face_ridge[:,0],face_ridge[:,1])-oy)
        col=rng.choice([(238,239,210),(253,244,212),(181,212,192),(211,230,206),(236,228,200)])
        wd=rng.uniform(.7,5.6)*strength
        path(np.array([(ox-ln*.50,yy0-dy*.5),(ox,yy0-.002),(ox+ln*.55,yy0+dy*.55)]),(*col,rng.randrange(150,255)),wd)
    # Released lip: horizontal velocity and gravity give the visible impact against silver.
    for k in range(420):
        t=rng.random();spread=rng.gauss(0,.007)*t
        ox=.875+.143*t;oy=.269+.017*t+.144*t*t+spread
        rr=rng.uniform(.0007,.0038)*(1+t)*w
        d.ellipse((ox*w-rr*1.35,oy*h-rr,ox*w+rr*1.25,oy*h+rr),fill=rng.choice([(244,241,213,235),(207,226,204,220),(166,204,191,200)]))
    # Foam tumbling over the leading lip: linked, scalloped lobes with cool undersides.
    for k in range(560):
        t=rng.random();ox=.914+.058*np.sin(1.72*t);oy=.306+.174*t*t
        e=rng.gauss(0,.007);ox+=e*(.28+t);oy+=rng.gauss(0,.005)
        rr=rng.uniform(.0007,.0048)*w*(.6+.6*t)
        col=rng.choice([(229,236,213),(248,241,214),(165,202,190),(203,222,202)])
        d.ellipse((ox*w-rr,oy*h-rr,ox*w+rr,oy*h+rr*1.65),fill=(*col,rng.randrange(150,242)))
    return np.asarray(im.convert('RGB'))
