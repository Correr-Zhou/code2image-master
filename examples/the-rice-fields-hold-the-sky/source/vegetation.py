"""Brush marks for earthen embankments, rice starts and the distant groves."""
import cv2
import numpy as np
from spatial import smooth
from pigment import rgb

def col(c):
    return tuple(int(x) for x in np.clip(c,0,255))
def poly(im,points,color):
    cv2.fillPoly(im,[np.asarray(np.rint(np.asarray(points)*16),dtype='i')],col(color),cv2.LINE_AA,shift=4)
def line(im,points,color,width):
    cv2.polylines(im,[np.asarray(np.rint(np.asarray(points)*16),dtype='i')],False,col(color),max(1,int(round(width))),cv2.LINE_AA,shift=4)
def blade(im,x,y,h,sway,width,color):
    poly(im,[(x-width*.4,y),(x+sway*.26-width*.49,y-h*.52),(x+sway,y-h),(x+sway*.4+width*.45,y-h*.55),(x+width*.6,y-.2)],color)

def bank_marks(im,cam,g,p):
    rng=np.random.default_rng(p['seed']+44);k=g[4];z=g[6];s=cam.w/2560
    # Broad low rocks and exposed pieces of wet clay cling to parts of the face.
    yy,xx=np.where((k==2)&(z<65))
    if yy.size:
        samples=rng.choice(len(xx),min(len(xx),int(8200*s**.25)),replace=False)
        for j in samples:
            y=yy[j];x=xx[j];zz=z[y,x]
            patch=np.sin(g[5][y,x]*1.55+zz*.62)+.63*np.sin(.42*g[5][y,x]-zz*.81)
            if patch<-.1:continue
            size=cam.f/(16+zz)*rng.uniform(.025,.102)
            width=size*rng.uniform(.57,2.1);height=size*rng.uniform(.30,.72)
            local=im[y,x].astype('f')
            ink=local+rng.uniform(-19,21)*rgb([1.13,.97,.73])
            poly(im,[(x-width,y),(x-width*.69,y-height*.81),(x+width*.32,y-height),(x+width*.87,y-height*.36),(x+width,y),(x+width*.21,y+height*.36)],ink)
            if size>2.3 and rng.random()<.40:
                line(im,[(x-width*.69,y-height*.71),(x+width*.31,y-height)],ink+[12,11,8],.6*s)
    # Turf grows in connected patches, clustered in world space.
    yy,xx=np.where((k==3)&(z<85))
    if yy.size:
        samples=rng.choice(len(xx),min(len(xx),int(12500*s**.2)),replace=False)
        anchors=sorted(samples,key=lambda j:-z[yy[j],xx[j]])
        for j in anchors:
            y=yy[j];x=xx[j];zz=z[y,x];wx=g[5][y,x]
            bed=.6*np.sin(wx*1.5+zz*.28)+.49*np.sin(wx*.91-zz*.71)+.27*np.cos(zz*1.43)
            if bed<-.32:continue
            pix=cam.f/(zz+16)
            h=pix*rng.uniform(.026,.115)*(1+.31*bed);width=max(.5*s,.15*h)
            base=im[y,x].astype('f')
            tint=base+rng.uniform(-28,21)*rgb([.95,.97,.76])
            for b in range(rng.integers(2,6)):
                u=rng.uniform(-.72,.79);blade(im,x+u*h*.31,y,h*rng.uniform(.42,1.1),h*u,width,tint+rng.uniform(-5,7))

def rice_rows(im,cam,g,fields,p):
    rng=np.random.default_rng(p['seed']+51)
    # Short stretches planted from the outside edge in; each family shares a
    # footing on a single visible flooded shelf. The takeoff pool is open.
    clusters=[(-8.2,-.7,7,16,.41,.53,.18), (3.5,-4.3,4,17,.49,.56,.32),
              (-13.4,11.1,5,19,.48,.56,-.22),(-14.3,22.3,5,11,.42,.56,-.43),
              (21.1,34.4,4,17,.46,.57,-.52)]
    for sx,sz,rows,count,along,across,theta in clusters:
        level=np.floor(fields.point(sx,sz)/fields.step)*fields.step
        pts=[]
        for row in range(rows):
            length=count-rng.integers(0,4)
            for j in range(length):
                u=j*along+rng.normal(0,.045);v=row*across+rng.normal(0,.065)+.04*np.sin(.8*u)
                x=sx+u*np.cos(theta)-v*np.sin(theta);z=sz+u*np.sin(theta)+v*np.cos(theta)
                f=fields.point(x,z)
                if not .07<f-level<fields.step-.035:continue
                a=cam.project([x,level,z]);xx,yy=np.round(a).astype(int)
                if not (1<xx<cam.w-2 and 1<yy<cam.h-2 and g[4][yy,xx]==1 and abs(g[3][yy,xx]-level)<.03):continue
                pts.append((z,a))
        for z,a in sorted(pts,reverse=True,key=lambda pt:pt[0]):
            x,y=a;factor=cam.f/(16+z);h=factor*rng.uniform(.095,.21)
            water=im[int(y),int(x)].astype('f');plant=rgb([92,115,76])*.86+water*.14
            for b in range(rng.integers(3,7)):
                tilt=rng.uniform(-.65,.8);hh=h*rng.uniform(.48,1.1)
                blade(im,x+tilt*h*.10,y+.2, -hh*.56,tilt*hh*.72,max(.47,.09*h),water*.74+plant*.26)
                blade(im,x+tilt*h*.10,y,hh,tilt*hh,max(.44,.084*h),plant+rng.uniform(-14,30)*rgb([1,1.1,.55]))

def grove_plan(fields,rng):
    # Tree feet find the nearby dry outside lip of their own paddy.
    groups=[(-18.8,31,9,4.25,3.6),(-26,52,15,8.6,3.0),
            (23,55,7,5.1,2.9),(39,72,15,8.5,3.35),
            (-42,88,20,12,3.1),(-19,96,15,7.2,2.4),
            (5,115,11,6.2,1.8),(37,122,15,11.5,2.2),(-69,134,22,16,3.5)]
    trees=[]
    for gx,gz,n,breadth,ht in groups:
        for j in range(n):
            x=gx+rng.normal(0,breadth*.48);z=gz+rng.normal(0,breadth*.38)
            # Follow a level-set normal to a bund lip.
            for _ in range(13):
                h=fields.point(x,z);r=h%fields.step
                err=.021-r if r<fields.step*.5 else fields.step+.021-r
                if abs(err)<.012:break
                dx=(fields.point(x+.18,z)-fields.point(x-.18,z))/.36
                dz=(fields.point(x,z+.18)-fields.point(x,z-.18))/.36
                n2=dx*dx+dz*dz+.0002
                x+=np.clip(err*dx/n2,-.65,.65);z+=np.clip(err*dz/n2,-.65,.65)
            y=np.floor(fields.point(x,z)/fields.step)*fields.step+.047
            trees.append((z,x,y,ht*rng.uniform(.38,1.14),rng.uniform(.46,.96),rng.integers(1,1000000)))
    return sorted(trees,reverse=True)

def tree_shape(rng,H,fw):
    # Graded leaves ride unequal boughs. Outer sprays are broken in dry paint.
    paths=[];foliage=[]
    lean=H*rng.uniform(-.14,.15)
    paths.append(([(0,0),(-.020*H,-.28*H),(lean*.38,-.68*H),(lean*.78,-.86*H)],.025*H))
    for i in range(rng.integers(5,10)):
        y=-H*rng.uniform(.43,.92);u=(abs(y)/H-.43)/.55
        x=lean*(-y/H)+H*fw*rng.uniform(-.49,.49)*np.sqrt(max(.13,1-u**2))
        rr=H*rng.uniform(.085,.19)*(1-.35*u)
        paths.append(([(lean*.1,-H*rng.uniform(.18,.44)),(x*.55,y+H*.14),(x,y)],H*rng.uniform(.009,.019)))
        foliage.append((x,y,rr*(1+.28*fw),rr*rng.uniform(.73,1.2)))
    foliage.append((lean,-.88*H,.115*H*fw,.13*H))
    return paths,foliage

def groves(im,cam,g,fields,p):
    rng=np.random.default_rng(p['seed']+329)
    for z,wx,wy,h,fw,seed in grove_plan(fields,rng):
        b=cam.project([wx,wy,z]);top=cam.project([wx,wy+h,z]);H=b[1]-top[1]
        if b[0]<-H or b[0]>cam.w+H:continue
        paths,crowns=tree_shape(np.random.default_rng(seed),H,fw)
        # Work in a small local bounding box, and depth-clip both upright and
        # mirror brush marks against the nearer, opaque terraced faces.
        x0=max(0,int(b[0]-H));x1=min(cam.w,int(b[0]+H+3))
        y0=max(0,int(b[1]-1.3*H-4));y1=min(cam.h,int(b[1]+1.1*H+4))
        if x1<=x0 or y1<=y0:continue
        section=im[y0:y1,x0:x1];maskz=g[6][y0:y1,x0:x1];kind=g[4][y0:y1,x0:x1]
        zplane=g[3][y0:y1,x0:x1];haze=.12+.62*smooth((z-24)/113)
        base=rgb([63,90,85])*(1-haze)+rgb([222,212,188])*haze
        gold=rgb([152,151,104])*(1-haze)+rgb([233,220,185])*haze
        for mirror in [True,False]:
            rr=np.random.default_rng(seed+52)
            original=section.copy();offset=b-np.array([x0,y0])
            turn=np.array([1,-.89 if mirror else 1])
            stroke=lambda q:np.array(q)*turn+offset
            for pts,width in paths:
                line(section,stroke(pts),base+[1,-1,-3],max(.55,width))
            for x,y,rx,ry in crowns:
                for j in range(12):
                    a=rr.uniform(0,2*np.pi);rad=rr.uniform(0,.89)
                    cx=x+rx*np.cos(a)*rad;cy=y+ry*np.sin(a)*rad
                    size=rr.uniform(.26,.66)
                    rrx=rx*size;rry=ry*size
                    alpha=np.clip(.15+(.5*np.cos(a)-.7*np.sin(a))*rad*.58+rr.uniform(-.15,.18),0,.91)
                    c=base*(1-alpha)+gold*alpha+rr.uniform(-5,5)
                    angles=np.linspace(0,2*np.pi,16,endpoint=False)
                    edge=rr.uniform(.74,1.18,16)
                    poly(section,stroke(np.c_[cx+rrx*edge*np.cos(angles),cy+rry*edge*np.sin(angles)]),c)
                    if j%2==1:
                        for leaf in range(6):
                            lx=cx+rr.uniform(-1.15,1.15)*rrx;ly=cy+rr.uniform(-.91,.93)*rry
                            l=rx*rr.uniform(.046,.16)
                            poly(section,stroke([(lx-l,ly),(lx,ly-l*.8),(lx+l,ly-l*.55),(lx+l*.4,ly+l*.45)]),c)
            if mirror:
                keep=(kind==1)&(abs(zplane-(wy-.047))<.08)
                v=.29*(1-haze*.49)
                section[keep]=np.uint8(original[keep]*(1-v)+section[keep]*v)
            else:keep=(kind==0)|(maskz>=z-.65)
            section[~keep]=original[~keep]
