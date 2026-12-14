"""Native elevation drawing of a red fox. Separate far limbs, brush, near-side
anatomy and ruff are sampled into the common camera at their own depth."""
import math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from forms import C, planes
from pigment import blend,delta,colour,chalk
from land import rgb,mix

K=3
LEFT,TOP=-12.,-11.
W,H=231*K,124*K
def point(x,y):return ((x-LEFT)*K,(y-TOP)*K)
def points(poly):return [point(x,y) for x,y in poly]
def lobe(X,Y,cx,cy,rx,ry):
    return np.exp(-(((X-cx)/rx)**2+((Y-cy)/ry)**2))
def palette_field(name,X,Y,base,pal):
    """Follow the turn of the back, shoulder, belly and pelt under each colour."""
    if name in ('body','nearhind','fore'):
        a=np.zeros((*X.shape,3),np.float32)+rgb(pal['fox_coat'])
        a=mix(a,rgb('#db935c'),.75*lobe(X,Y,130,35,56,11))
        a=mix(a,rgb('#7e625e'),.76*lobe(X,Y,108,40,29,7)+.45*lobe(X,Y,128,47,32,9))
        a=mix(a,rgb('#de9061'),.71*lobe(X,Y,112,50,35,8))
        a=mix(a,rgb('#d4ae8d'),.60*lobe(X,Y,128,60,27,8))
        a=mix(a,rgb('#a76751'),.8*lobe(X,Y,99,60,16,13))
        a=mix(a,rgb('#684e54'),.76*lobe(X,Y,92,70,14,8))
        a=mix(a,rgb('#54434a'),np.clip((Y-71)/16,0,1)*.95)
        a=mix(a,rgb('#cea27f'),.48*lobe(X,Y,155,64,6,15))
        a=mix(a,rgb('#38343d'),.72*np.clip((Y-81)/18,0,1))
        return a
    if name=='head':
        a=mix(rgb('#cc754c'),rgb('#e9a46f'),np.clip((.5-(Y-19)/45),0,1))
        a=mix(a,rgb('#765452'),.7*lobe(X,Y,168,9,8,11))
        a=mix(a,rgb('#aa6550'),lobe(X,Y,185,24,9,4)*.65)
        a=mix(a,rgb('#e4bb8c'),lobe(X,Y,198,30,12,5)*.8)
        return a
    if name=='tail':
        median=72-(X-16)*.30
        a=mix(rgb('#79636a'),rgb('#b6755d'),np.clip((median-Y)/14+.52,0,1))
        a=mix(a,rgb('#c78b6a'),.68*lobe(X,Y,66,58,34,12))
        a=mix(a,rgb('#70565c'),.45*lobe(X,Y,43,74,26,6))
        return a
    if name=='bib':
        a=mix(rgb('#d1b398'),rgb('#efe0bd'),np.clip((X-163)/28+.27,0,1))
        return mix(a,rgb('#aea09c'),.67*lobe(X,Y,167,46,9,6))
    if name=='tip':
        a=mix(rgb('#b7a7a2'),rgb('#e0d1b5'),.15+.74*lobe(X,Y,16,69,20,7))
        return a
    return mix(rgb(base),rgb('#342f3a'),np.clip((Y-72)/28,0,1)*.84+0*X)

def fur_vector(name,x,y):
    if name in ('tail','tip'):return -1.,.34*math.cos((x-65)/62)
    if name=='head':return .25+(x-176)/24,.87 if x<187 else .29
    if name=='bib': return -.67,.85
    if name=='earfar':return -.08,-1.
    if y>70:return -.07,1
    return (-.65+.37*math.sin((x-90)/18),.48+.33*math.cos((x-103)/26))

def local_plane(name,poly,base,pal,seed):
    r=random.Random(seed)
    X,Y=np.meshgrid(LEFT+(np.arange(W)+.5)/K,TOP+(np.arange(H)+.5)/K)
    c=palette_field(name,X,Y,base,pal)
    c=c+1.9*np.sin(X*.44+Y*.38)[...,None]+1.3*np.cos(Y*.76-X*.32)[...,None]
    tex=Image.fromarray(c.clip(0,255).astype('uint8'));td=ImageDraw.Draw(tex,'RGBA')
    mask=Image.new('L',(W,H));md=ImageDraw.Draw(mask)
    md.polygon(points(poly),fill=255)
    lo=poly.min(0);hi=poly.max(0)
    if name=='nearhind':
        # Fox pads point into the stance. The taper through the pastern is bare of long fur.
        toes=C(75.4,93.7, 76.9,95.8,79.1,96.6,81,96.9, 84,97.3,87.6,98.3,88.4,100.3,
               88.6,101.6,87.3,102.2,85.5,102.3, 82.8,102.5,78.4,102.7,76.3,101.6,
               74.7,100,74.6,96,75.4,93.7)
        md.polygon(points(toes),fill=255)
    # Fur changes length and follows the direction of growth, with small outward
    # locks on long-haired areas and much shorter deposits around the eyes and feet.
    n=round((hi[0]-lo[0])*(hi[1]-lo[1])*.86)
    for i in range(n):
        x=r.uniform(lo[0],hi[0]);y=r.uniform(lo[1],hi[1]);sx,sy=point(x,y)
        if mask.getpixel((int(sx),int(sy)))==0:continue
        dx,dy=fur_vector(name,x,y)
        length=r.uniform(.9,5.4) if name in ('tail','body','tip','bib') else r.uniform(.43,2.8)
        if y>80:length*=.49
        angle=math.atan2(dy,dx)+r.uniform(-.32,.32)
        col=c[int(sy),int(sx)]
        hue=r.choice([(236,179,125),(102,78,87),(209,151,117),(248,213,163)])
        co=delta(blend(col,hue,r.uniform(.16,.48)),r.uniform(-17,16))
        chalk(td,r,sx,sy,length*K,r.uniform(.3,1.07)*K,angle,co,r.randrange(78,196))
    # Short tapered breaks in the brush and ruff contour. Occasional dark base remains.
    if name in ('body','tail','head','tip','bib','nearhind'):
        for i in range(len(poly)*2):
            j=r.randrange(len(poly));k=(j+1)%len(poly);t=r.random()
            x,y=poly[j]*(1-t)+poly[k]*t
            if name=='head' and (y<25 or x>191):continue
            if name=='nearhind' and y>70:continue
            dx,dy=fur_vector(name,x,y)
            lt=r.uniform(.65,3.5)*(1.21 if name=='tail' else .78)
            vx,vy=dx*lt,dy*lt
            zz=.40*r.uniform(.55,1.8)
            loc=points([(x-.32*vx+zz*dy,y-.32*vy-zz*dx),(x+vx,y+vy),(x-.32*vx-zz*dy,y-.32*vy+zz*dx)])
            md.polygon(loc,fill=255)
            sx,sy=point(x,y)
            td.polygon(loc,fill=(*delta(c[int(sy),int(sx)],r.uniform(-14,17)),r.randrange(158,236)))
    def pigment(coords,col):
        td.polygon(points(np.array(coords)),fill=(*colour(rgb(col)),255))
    def line(coords,col,thick):
        td.line(points(np.array(coords)),fill=(*colour(rgb(col)),255),width=max(1,round(thick*K)))
    if name=='head':
        pigment([(166.3,-.4),(169.2,1.7),(177.2,11.9),(170,15.5),(167.2,11.3)],'#674c4b')
        pigment([(168.3,2.5),(174.4,11.5),(170.3,12.4)],'#b67e70')
        line([(166.8,.3),(167.4,6.4),(168,10.1)],'#dbb38f',.84)
        # Eye in a dark tear, lit brow, black nose, and a short closed mouth.
        pigment([(186.4,21.2),(189.3,19.8),(192.1,20.3),(191.1,21.9),(188.7,22.3)],'#493a3c')
        line([(187,19.2),(189.6,18.7),(192,19.3)],'#e9b484',.83)
        pigment([(190.1,20.5),(190.85,20.3),(190.65,21.1),(190.05,21.1)],'#e4c0a1')
        line([(193.2,22.1),(196.7,24.3),(201,25.7)],'#c59376',.8)
        pigment([(205.3,25.35),(209.6,25.2),(210.2,26.7),(208.4,29),(206.8,29)],'#3f343d')
        line([(195.8,30.7),(201.1,30.5),(206.6,29.2)],'#70534f',.66)
        line([(198,29.0),(201.7,28.9)],'#eac9a9',.9)
    if name=='nearhind':
        line([(78,97.4),(80.4,98.5),(84.7,99.0)],'#785d59',1.6)
        line([(81.9,100.7),(85.1,100.4),(87,101)],'#6d5757',.74)
        line([(79.6,102.1),(85.9,102.1),(87.5,101.6)],'#9c8080',.78)
    if name=='earfar':
        line([(184.9,3),(185.7,6.2),(187.4,10.1)],'#b58876',.94)
    if name=='bib':
        for coords,col,wid in [
          ([(165,35),(170,38),(174,38)],'#e6d1b4',1.2),
          ([(166,42),(167,44),(166,46)],'#c0ad9b',1.7),
          ([(181,32),(184,32.2),(187,31.6)],'#f1d6ab',1.)]:
            line(coords,col,wid)
    if name=='bib':
        for j in range(19):
            t=j/19
            xx=161+17*t+1.8*math.sin(t*5); yy=49-10*t+r.uniform(-1,1)
            lock=points([(xx+2,yy-2.8),(xx+3,yy-1.3),(xx-1.1,yy+r.uniform(1.4,3.4))])
            md.polygon(lock,fill=255)
            td.polygon(lock,fill=(*blend((190,151,128),(230,204,170),r.random()),228))
    return tex,mask.filter(ImageFilter.GaussianBlur(.49))

def place(im,tex,mask,proj,side):
    # Invert the camera and the two-part paw adjustment within a small bounding box.
    xi=np.arange(LEFT,LEFT+W/K+.5,.5)
    def yr(y):
        return proj(np.column_stack((xi,np.full_like(xi,y))),side)
    top=yr(TOP);bottom=yr(TOP+H/K)
    xmin=max(0,int(top[0,0])-2);xmax=min(im.width,math.ceil(top[-1,0])+2)
    ymin=max(0,int(top[:,1].min())-2);ymax=min(im.height,math.ceil(bottom[:,1].max())+2)
    if xmax<=xmin or ymax<=ymin:return
    xx=np.arange(xmin,xmax)+.5;yy=np.arange(ymin,ymax)+.5
    src_x=np.interp(xx,top[:,0],xi);Xpix=(src_x-LEFT)*K
    strips=[TOP,52.,97.,TOP+H/K]
    levels=np.stack([np.interp(xx,top[:,0],yr(y)[:,1]) for y in strips])
    Ypix=np.zeros((len(yy),len(xx)))
    for i,src in enumerate(src_x):
        Ypix[:,i]=(np.interp(yy,levels[:,i],strips)-TOP)*K
    xs=np.clip(Xpix.astype(int),0,W-1);ys=np.clip(Ypix.astype(int),0,H-1)
    patch=Image.fromarray(np.asarray(tex)[ys,xs[None,:]])
    matte=Image.fromarray(np.asarray(mask)[ys,xs[None,:]])
    im.paste(patch,(xmin,ymin),matte)
def draw(im,project,param):
    for j,(name,poly,col,side) in enumerate(planes):
        tex,mask=local_plane(name,poly,col,param['palette'],param['seed']+325*j)
        place(im,tex,mask,project,side)
