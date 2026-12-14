"""Software rasterization of shared native triangles, including an orthographic sunlight pass."""
import argparse,json,os,tempfile
from pathlib import Path
from math import tan,pi,sqrt,exp
os.environ.setdefault('NUMBA_CACHE_DIR', str(Path(tempfile.gettempdir())/'waystation-jit'))
import numpy as np
from PIL import Image
from numba import njit
from atmosphere import air,noise,clamp
from clouds import volume,mass
from kit import scene,PALETTE

def unit(x):return x/np.linalg.norm(x)
def basis(eye,aim):
    look=unit(np.asarray(aim)-eye);right=unit(np.cross(look,[0.,1.,0.]));up=np.cross(right,look)
    return right,up,look
@njit(cache=True)
def raster(vertices,W,H,perspective):
    depth=np.full((H,W),1e10,np.float32)
    ids=np.full((H,W),-1,np.int32)
    for i in range(len(vertices)):
        ax,ay,az=vertices[i,0];bx,by,bz=vertices[i,1];cx,cy,cz=vertices[i,2]
        if min(az,bz,cz)<.09:continue
        den=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
        if abs(den)<.000001:continue
        for y in range(max(0,int(np.floor(min(ay,by,cy)))),min(H,int(np.ceil(max(ay,by,cy)))+1)):
            for x in range(max(0,int(np.floor(min(ax,bx,cx)))),min(W,int(np.ceil(max(ax,bx,cx)))+1)):
                p=((by-cy)*(x+.5-cx)+(cx-bx)*(y+.5-cy))/den
                q=((cy-ay)*(x+.5-cx)+(ax-cx)*(y+.5-cy))/den
                if p<0 or q<0 or p+q>1:continue
                z=1/(p/az+q/bz+(1-p-q)/cz) if perspective else p*az+q*bz+(1-p-q)*cz
                if z<depth[y,x]:depth[y,x]=z;ids[y,x]=i
    return depth,ids
def project(tris,eye,b,W,H,scale,persp):
    pts=(tris-eye)@np.array(b).T
    k=scale/(np.maximum(.001,pts[:,:,2]) if persp else 1.)
    pts[:,:,0]=W/2+pts[:,:,0]*k;pts[:,:,1]=H/2-pts[:,:,1]*k
    return pts
@njit(cache=True)
def finish(pix,depth,ids,mat,colors,norms,eye,b,scale,sun,light_eye,lb,lscale,shadow,formal,cloud_offset):
    H,W=ids.shape;sh=shadow.shape[0]
    for y in range(H):
        for x in range(W):
            i=ids[y,x]
            if i<0:continue
            d=depth[y,x];vx=(x+.5-W/2)/scale;vy=(H/2-y-.5)/scale
            pos=eye+(vx*b[0]+vy*b[1]+b[2])*d
            n=norms[i]
            if n[0]*(eye[0]-pos[0])+n[1]*(eye[1]-pos[1])+n[2]*(eye[2]-pos[2])<0:n=-n
            incidence=max(0.,np.dot(n,sun))
            lx,ly,lz=lb@(pos-light_eye)
            sx=int(sh/2+lx*lscale);sy=int(sh/2-ly*lscale)
            direct=0.
            if 2<=sx<sh-2 and 2<=sy<sh-2 and incidence>.01:
                for xx,yy in [(-1,-1),(1,-1),(0,0),(-1,1),(1,1)]:
                    if lz-.025-.035*(1-incidence)<=shadow[sy+yy,sx+xx]:direct+=.2
            m=mat[i];base=colors[m]
            normalup=n[1]
            ambient=.64+.15*normalup
            shade=incidence*direct
            weather=1.
            if formal:
                weather=.957+.072*noise(pos[0]*2.0+pos[1]*.7,pos[2]*2+pos[1])+.027*(noise(pos[0]*103+pos[1]*93,pos[2]*93+pos[1]*73)-.5)
            cr=base[0]*(ambient+shade*.81)*weather+13
            cg=base[1]*(ambient+.05+shade*.49)*weather+15
            cb=base[2]*(ambient+.12+shade*.24)*weather+17
            if formal:
                # Per-pixel reflected skylight, patina and local light use the visible surface point.
                view=(eye-pos)/np.sqrt(np.dot(eye-pos,eye-pos))
                refl=2*np.dot(n,view)*n-view
                amb=1.; dirs=((1.,0.),(.55,.84),(-.55,.84),(-1.,0.),(-.55,-.84),(.55,-.84))
                for aa,bb in dirs:
                    horizon=0.
                    for rad in (.18,.52,1.2):
                        ox=int(x+aa*rad*scale/d);oy=int(y+bb*rad*scale/d)
                        if 0<=ox<W and 0<=oy<H and ids[oy,ox]>=0:
                            dj=depth[oy,ox]
                            delta=(dj-d)*((vx*b[0]+vy*b[1])+b[2])+dj*((ox-x)*b[0]-(oy-y)*b[1])/scale
                            dist=np.sqrt(np.dot(delta,delta))
                            if .035<dist<2.:
                                ao=max(0.,np.dot(n,delta)/dist-.05)*(1-dist/2)
                                horizon=max(horizon,ao)
                    amb-=.133*horizon
                skySpec=clamp(.42+refl[1]*1.25)
                Fres=(1-max(0.,np.dot(n,view)))**3
                if m in (0,1,2,5,6,7,8,9,10,11,12,14,17):
                    spec=(.027+.10*Fres)*skySpec
                    warmSky=exp(-max(0.,1-np.dot(refl,sun))*8)
                    cr+=spec*(130+85*warmSky);cg+=spec*(165+28*warmSky);cb+=spec*180
                xw,yw,zw=pos
                if m in (4,8,10):
                    spots=noise(xw*3.2+yw*.25,zw*3.5+yw*1.2)
                    run=noise(xw*21+zw*23,yw*.88+zw*2)
                    cr+=(spots-.5)*7+(run-.5)*6;cg+=(spots-.5)*8;cb+=(spots-.5)*6
                if m==4:
                    # Variable steel stock, tread-scale texture and soft scuffing at the stair mouth.
                    band=noise(np.floor(xw/2.8)+17,np.floor(zw/.90))
                    cr+=10*(band-.5);cg+=10*(band-.5);cb+=9*(band-.5)
                if m==15:
                    # The cabin's individually framed panes reflect the sky or cool cloud flank.
                    t=clamp((refl[1]+.20)*2);line=exp(-((refl[1]-.01)*9)**2)
                    cr=39+34*t+52*line;cg=70+35*t+37*line;cb=82+40*t+20*line
                cr=(cr-9)*amb;cg=(cg-9)*amb;cb=(cb-8)*amb
                # Amber fixtures pool on the deck and touch only nearby, facing receivers.
                for ax,ay,az,power in ((-12.6,1.14,-2.29,1.),(-7.2,1.14,2.29,1.),(-2.02,2.70,-2.29,1.),
                        (2.30,2.89,-2.29,1.),(7.45,2.89,-2.29,1.),(5.7,3.95,.20,2.2),(7.03,4.88,-1.28,2.3)):
                    la=ax-xw;lbv=ay-yw;lc=az-zw;r2=la*la+lbv*lbv+lc*lc
                    if r2<11:
                        inc=max(0.,(n[0]*la+n[1]*lbv+n[2]*lc)/sqrt(max(.01,r2)))
                        lit=power*inc*(1-r2/11)**2/(.45+r2)
                        cr+=72*lit;cg+=41*lit;cb+=13*lit
            if m==13:cr,cg,cb=255.,225.,153.
            haze=min(.9,max(0.,(-pos[1]-3.3)/8)**1.45)
            if formal and pos[1]<-2.0:
                ray=pos-eye;total=sqrt(np.dot(ray,ray));ray/=total
                t=max(0.,(eye[1]-.55-cloud_offset)/max(.001,-ray[1]));opt=0.
                while t<total and opt<8.:
                    ds=min(.66,total-t)
                    q=eye+ray*(t+ds*.5)
                    opt+=mass(q[0],q[1],q[2],cloud_offset)*ds*.92
                    t+=ds
                through=exp(-opt)
                cr=cr*through+pix[y,x,0]*(1-through);cg=cg*through+pix[y,x,1]*(1-through);cb=cb*through+pix[y,x,2]*(1-through)
                haze=0.
            pix[y,x,0]=min(255,cr*(1-haze)+153*haze)
            pix[y,x,1]=min(255,cg*(1-haze)+157*haze)
            pix[y,x,2]=min(255,cb*(1-haze)+171*haze)
    return pix
def render(cam,W,out,rev=False,formal=False,ss=1.,sun=None):
    H=W*9//16; ww=int(W*ss);hh=int(H*ss)
    m=scene(rev,formal);tris=np.array(m.tris);mats=np.array(m.mats)
    colors=np.array([[int(c[i:i+2],16) for i in [0,2,4]] for c in PALETTE.values()])
    norms=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0]);norms/=np.maximum(1e-9,np.linalg.norm(norms,axis=1)[:,None])
    eye=np.array(cam['eye'],float);b=basis(eye,cam['aim']);th=tan(cam['fov']*pi/360)
    sun=unit(np.array(([.39,.032,-1.] if rev else [-.025,.070,-1.]) if sun is None else sun))
    light_eye=sun*108;lb=basis(light_eye,[0,0,0])
    ssize=2048 if formal else 1024;lscale=ssize/41
    shadow,_=raster(project(tris,light_eye,lb,ssize,ssize,lscale,False),ssize,ssize,False)
    depth,ids=raster(project(tris,eye,b,ww,hh,hh/2/th,True),ww,hh,True)
    # Cloud representation is independent of the triangles and comes from the same camera.
    cfg=json.loads(Path(__file__).with_name('parameters.json').read_text())
    aw=min(W,cfg['cloudRasterWidth'] if formal else 640);ah=aw*9//16
    sky=Image.fromarray(volume(aw,ah,eye,*b,th,sun,cfg['cloudHeightOffset']) if formal else air(aw,ah,eye,*b,th,sun)).resize((ww,hh),Image.Resampling.BICUBIC)
    pic=finish(np.array(sky),depth,ids,mats,colors,norms,eye,np.array(b),hh/2/th,sun,light_eye,np.array(lb),lscale,shadow,formal,cfg['cloudHeightOffset'])
    im=Image.fromarray(pic)
    if (ww,hh)!=(W,H):im=im.resize((W,H),Image.Resampling.LANCZOS)
    im.save(out)
    anchors=np.array([[[-13.4,0,0],[-5.2,0,0],[-1.6,1.75,0]],[[9.1,3.1,0],[3.9,5.5,0],[7.4,8.,0]]])
    pp=project(anchors,eye,b,W,H,H/2/th,True).reshape(6,3)
    return dict(occupied_frame_percent=round(100*np.mean(ids>=0),1),arrival_stair_gate_centres_pct=[[round(x/W*100,1),round(y/H*100,1)] for x,y,z in pp[[0,1,2,3]]],landing_run_frame_width_pct=round(100*abs(pp[3,0]-pp[2,0])/W,1))
if __name__ == '__main__':
    cfg=json.loads(Path(__file__).with_name('parameters.json').read_text())
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', default='final.png')
    parser.add_argument('--width',type=int,default=cfg['width'])
    parser.add_argument('--construction',action='store_true')
    args=parser.parse_args()
    PALETTE.update(red=cfg['colors']['roof'],gold=cfg['colors']['warmMetal'],deck=cfg['colors']['deck'],skin=cfg['colors']['paint'])
    scale=1.25 if args.construction else cfg['antialiasScale']
    render(cfg['camera'],args.width,args.output,True,not args.construction,scale,cfg['sunDirection'])
