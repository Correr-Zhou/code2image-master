"""Tussocks with rolled leaves, dry litter, and sparse straw-coloured seed heads."""
import math, random
from PIL import ImageDraw
import numpy as np
from pigment import colour,blend,delta,chalk
from land import rgb

def arc(x,y,dx,dy,bow,t):
    # Curvature changes toward the loose end; bowed and upright leaves share a root.
    return (x+dx*(.40*t+.60*t*t)+bow*math.sin(math.pi*t),
            y+dy*t-(abs(dx)*.29)*math.sin(math.pi*t))
def blade(d,r,x,y,dx,dy,H,width,body,light,accent):
    bow=r.uniform(-.09,.085)*H
    seg=7
    near=[];far=[]
    for i in range(seg+1):
        t=i/seg
        xx,yy=arc(x,y,dx,dy,bow,t)
        radius=width*((1-t)**.64)*(.57+.58*math.sin(t*math.pi))
        near.append((xx-radius,yy))
        far.append((xx+radius,yy))
    d.polygon(near+far[::-1],fill=colour(body))
    if accent and H>7:
        t0=r.uniform(.13,.61)
        t1=r.uniform(.74,1.)
        a=[arc(x,y,dx,dy,bow,t0+(t1-t0)*i/5) for i in range(6)]
        d.line(a,fill=colour(light),width=max(1,int(width*.54)))
def plume(d,r,x,y,H,c,wind):
    # A single curving culm, sparse paired spikelets on a compact tapering rachis.
    dx=r.uniform(-.28,.48)*H+wind*.32*H; hh=r.uniform(.87,1.52)*H
    sag=r.uniform(-.05,.04)*H
    pts=[arc(x,y,dx,-hh,sag,i/11) for i in range(12)]
    d.line(pts,fill=c,width=max(1,round(H*r.uniform(.006,.013))))
    head=r.uniform(.068,.154)
    for i in range(9):
        t=1.-head+i/9*head
        xx,yy=arc(x,y,dx,-hh,sag,t)
        nx,ny=arc(x,y,dx,-hh,sag,t+.02)
        side=-1 if i%2 else 1
        rad=(.48+.52*math.sin(i/9*math.pi))*H*.019
        d.polygon([(xx,yy+H*.012),(xx+side*rad,yy-H*.011),(nx+side*rad*.58,ny-H*.021),(nx,ny)],fill=delta(c,r.uniform(-12,13)))
def ground_strokes(im,groups,proj):
    d=ImageDraw.Draw(im,'RGBA')
    for px,py,H,seed,z in groups:
        r=random.Random(seed+21)
        # A shallow wind pocket, scraps of blades blowing low across the root.
        base=im.getpixel((max(0,min(im.width-1,int(px))),max(0,min(im.height-1,int(py)))))
        scale=H*.9
        for k in range(14):
            x=px+r.gauss(.11,.43)*scale;y=py+r.gauss(.0,.064)*scale
            co=blend(base,(73,67,82),r.uniform(.2,.64))
            chalk(d,r,x,y,r.uniform(.17,.8)*scale,max(.7,r.uniform(.009,.053)*scale),r.uniform(-.10,.11),co,r.uniform(45,103))
        if z<10:
            for k in range(r.randrange(4,13)):
                dx=r.uniform(-.96,1.10)*scale
                xx=px+dx
                yy=py+r.gauss(.0,.091)*scale
                co=blend(base,(211,177,146),r.uniform(.31,.65))
                d.line([(xx,yy),(xx+dx*.28,yy-r.uniform(0,.04)*scale),(xx+dx*.43,yy+.015*scale)],fill=(*co,r.randint(75,147)),width=max(1,int(H*.008)))
    r=random.Random(3141); base=(83,63,83)
    # Wide sky light gives soft contact; three darker points locate the supporting pads.
    for xx,yy,side,weight in [(79,101,-.06,1),(153,102,-.065,1),(108,99,.13,.66),(165,99,.13,.64)]:
        x,y=proj(np.array([(xx,yy)]),side)[0]
        s=im.width/1280
        for j in range(14):
            chalk(d,r,x+r.gauss(.8,1.8)*s,y+r.gauss(.15,.72)*s,r.uniform(3,10)*s,r.uniform(.53,1.5)*s,.025,base,32*weight)
def draw_tussock(im,group,param,sand_image):
    px,py,H,seed,z=group
    if H<1:return
    r=random.Random(seed)
    d=ImageDraw.Draw(im)
    deep=rgb(param['palette']['grass_shadow'])
    straw=rgb(param['palette']['grass_light'])
    distant=min(.82,max(0,(z-4)/16))
    root=blend(deep,(135,131,144),distant)
    sage=blend((104,109,107),(166,150,147),distant*.89)
    sun=blend(straw,(179,157,154),distant)
    # Underlying sand is sampled without the stems painted further back.
    sand=sand_image.getpixel((max(0,min(im.width-1,int(px))),max(0,min(im.height-1,int(py)))))
    wind=r.uniform(.18,.58)
    span=r.uniform(.34,.64)
    r.random()  # Preserve the original sequence of leaf gestures.
    # Many related leaves, an occasional strong bend or broken-off tip.
    counts=r.randint(29,62) if H>18 else r.randint(15,30)
    for i in range(counts):
        q=r.uniform(-1,1)
        y0=py+r.uniform(-.045,.041)*H
        x0=px+(q*span*.65+r.uniform(-.09,.09))*H
        dx=H*(wind+q*r.uniform(.45,1.12))
        height=H*r.uniform(.36,.94)*(1-.37*abs(q))
        if r.random()<.12:
            dx*=1.36; height*=.5
        if i<counts*.47:
            b=blend(root,sage,r.uniform(.26,.81))
        else:
            b=blend(root,sage,r.uniform(0,.5))
        if r.random()<.17:
            b=blend(b,sun,r.uniform(.18,.47))
        b=delta(b,r.uniform(-8,6))
        light=blend(b,sun,r.uniform(.31,.84))
        blade(d,r,x0,y0,dx,-height,H,max(.5,H*r.uniform(.009,.032)),b,light,r.random()<.51)
    if H>9:
        n=r.choices([0,1,2,3,5],[2,4,4,2,1])[0]
        for k in range(n):
            c=blend(sage,sun,r.uniform(.31,.90))
            plume(d,r,px+r.uniform(-.23,.29)*H,py,H,c,wind)
    # Loose dead ribbons cross living leaves near sand level.
    if H>17:
        for i in range(r.randint(2,8)):
            q=r.uniform(-1,1);x0=px+q*.37*H; y0=py+r.uniform(-.07,.02)*H
            x1=x0+(.3+q*.5)*H; y1=y0-r.uniform(.10,.34)*H
            d.line([(x0,y0),((x0+x1)*.5,y1),(x1,y1+r.uniform(.02,.15)*H)],fill=blend(root,sun,r.uniform(.21,.60)),width=max(1,int(H*.009)))

    if z<11:
        # The foreground edge is a little scoured hollow. Let the sand climb back
        # among the bases in discontinuous strokes, leaving shadow between them.
        rr=random.Random(seed+9827)
        deposit=ImageDraw.Draw(im,'RGBA')
        for i in range(37):
            q=rr.uniform(-1,1)
            x=px+q*H*(span*.83)
            y=py+H*(.034-.044*(q+.18)**2)+rr.gauss(0,.026)*H
            ang=rr.uniform(-.18,.09)
            lent=rr.uniform(.022,.20)*H
            tone=delta(blend(sand,root,rr.uniform(.025,.26)),rr.uniform(-5,8))
            chalk(deposit,rr,x,y,lent,max(1,rr.uniform(.014,.050)*H),ang,tone,rr.uniform(94,205))
        for i in range(rr.randint(2,7)):
            q=rr.uniform(-.8,1.)
            x=px+q*span*.78*H
            y=py+rr.uniform(.00,.055)*H
            lean=(wind+q*.78)*H*rr.uniform(.21,.65)
            drop=rr.uniform(.017,.085)*H
            tone=blend(sand,sun,rr.uniform(.15,.53))
            deposit.line([(x,y),(x+lean*.63,y-drop),(x+lean,y-drop*.65)],
                         fill=(*tone,rr.randint(91,173)),width=max(1,int(.006*H)))
