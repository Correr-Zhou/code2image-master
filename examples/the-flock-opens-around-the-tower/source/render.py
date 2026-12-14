"""An evening murmuration. Projection, opaque painting and seeded local flight."""
import argparse, json, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates
from flight import simulate
from evening import paint_clouds, paint_town

CAMERAS={
 'north':(-17,4,93,-4,20,100), 'roof':(22,11,88,1,20,99),
 'far':(-30,7,108,5,21,112), 'across':(8,-3,91,-6,19,99),
 'high':(-11,17,91,0,19,102), 'along':(32,2,96,4,20,107)}
def color(v): return tuple(np.clip(v,0,255).astype('uint8')) if isinstance(v,np.ndarray) else tuple(v)
def mix(a,b,f): return color(np.array(a)*(1-f)+np.array(b)*f)
def unit(x): return x/np.linalg.norm(x)
class View:
    def __init__(self,w,h,cam):
        az,elev,dist,cx,cy,span=cam
        az,elev=np.radians([az,elev]); self.target=np.array([cx,cy,0]); self.axis=np.array([np.sin(az)*np.cos(elev),np.sin(elev),np.cos(az)*np.cos(elev)])
        self.eye=self.target+self.axis*dist; self.dist=dist
        self.right=unit(np.cross([0,1,0],self.axis)); self.up=np.cross(self.axis,self.right)
        self.scale=w/span;self.w=w;self.h=h
    def project(self,p):
        p=np.asarray(p); q=p-self.target; d=q@self.axis; f=self.scale*self.dist/(self.dist-d)
        return np.stack([self.w*.5+(q@self.right)*f,self.h*.5-(q@self.up)*f],axis=-1),d
def network(rng,nx,ny,x,y):
    grid=rng.normal(0,1,(ny+6,nx+6))
    return map_coordinates(grid,np.array(np.broadcast_arrays(2+y*ny,2+x*nx)),order=3,mode='nearest').astype('f4')
def sky(w,h,direct,finish):
    # Each cloud shelf comes from correlated fields distorted by a prevailing westerly.
    rng=np.random.default_rng(33385 if not direct else 10975)
    W=min(w,1280); H=round(W*h/w)
    y,x=np.mgrid[0:H,0:W].astype('f4'); y/=H;x/=W
    if direct: stops=[(0,(61,54,84)),(.34,(166,107,111)),(.6,(232,151,116)),(.82,(252,182,120)),(1,(202,131,128))]
    else: stops=[(0,(58,69,108)),(.23,(110,112,150)),(.44,(186,148,163)),(.63,(244,176,148)),(.81,(255,204,154)),(1,(195,151,150))]
    rgb=np.stack([np.interp(y,[a for a,b in stops],[b[j] for a,b in stops]) for j in range(3)],axis=-1)
    f=network(rng,4,5,x,y)*.032
    for i,(cy,thick,tilt) in enumerate([(.08,.075,-.06),(.31,.061,-.102),(.57,.04,-.074),(.69,.023,-.041),(.82,.014,-.019)]):
        mass=(cy+.053*np.sin(x*6.5+i*1.8)+tilt*(x-.5)+f*(.95-i*.14)-y)/thick
        cloud=.50*network(rng,5+i,14+i,x,y)+.33*network(rng,13,51,x,y)+.13*network(rng,30,105,x,y)+.05*network(rng,90,215,x,y)
        value=np.clip((1-np.abs(mass)+.6*cloud)*1.8,0,1)*np.clip(.57+network(rng,3,3,x,y)*.66,0,1)
        tint=np.array([(95,93,129),(139,120,149),(182,143,155),(200,150,151),(214,169,158)][i])
        rgb=rgb*(1-value[:,:,None]*.66)+tint*value[:,:,None]*.66
        rim=np.exp(-((mass+.62+.26*cloud)/.32)**2)*value*.42
        rgb=rgb*(1-rim[:,:,None])+np.array([248,181,153])*rim[:,:,None]
    rgb+=(network(rng,6,10,x,y)*2.4)[:,:,None]
    if finish: paint_clouds(rgb,x,y,network)
    return Image.fromarray(np.uint8(np.clip(rgb,0,255))).resize((w,h),Image.Resampling.BICUBIC)
def skyline(im,finish,direct):
    w,h=im.size; d=ImageDraw.Draw(im); rng=np.random.default_rng(47336)
    for k,(base,shade) in enumerate([(.86,(180,146,151)),(.90,(148,127,144)),(.95,(112,106,136)),(1.025,(75,79,108))]):
        pts=[];x=-.03*w
        while x<1.04*w:
            z=rng.uniform(.009,.034)*w
            foot=h*(base+ .013*np.sin(x/w*15.5+k*2.1)+ .02*np.cos(x/w*7+k*3.6))
            roof=foot-h*rng.uniform(.008,.035)
            pts.extend([(x,foot),(x,roof),(x+z*.27,roof-h*rng.uniform(.002,.019)),(x+z*.8,roof-h*.003),(x+z,roof+h*.008),(x+z,foot)])
            if finish and rng.random()<.38: d.rectangle((x+z*.68,roof-h*.015,x+z*.79,roof+h*.004),fill=shade)
            x+=z
        d.polygon([(-w*.1,h*1.1)]+pts+[(w*1.1,h*1.1)],fill=shade)
def tower(im,V,c,formal):
    d=ImageDraw.Draw(im); params=c["obstacle"];ox=params["cx"];oz=params["cz"]
    sx=params["half_width"]/2.3; sy=(params["tip"]-params["clock_y"])/7.2
    def Q(x,y,z):return [ox+x*sx, params["clock_y"]+(y-22.5)*sy,oz+z*sx]
    def project(pts):return [tuple(v) for v in V.project([Q(*p) for p in pts])[0]]
    def poly(pts,col):d.polygon(project(pts),fill=col)
    def line(pts,col,lw=.06):d.line(project(pts),fill=col,width=max(1,round(lw*V.scale)),joint='curve')
    basis=[((0,0,1),(1,0,0)),((1,0,0),(0,0,-1)),((0,0,-1),(-1,0,0)),((-1,0,0),(0,0,1))]
    walls=[(np.array(n),np.array(t)) for n,t in basis if np.dot(V.eye-np.array([ox,22,oz]),n)>2.8]
    lamp=unit(np.array([-.86,.35,.48]))
    def surface(n,t,u,y,r):return tuple(n*r+t*u+[0,y,0])
    def bands(y0,r0,y1,r1,base):
        for n,t in walls:
            shade=max(0,n@lamp)
            col=mix(base,(182,132,118),shade*.37)
            poly([surface(n,t,u,y,r) for u,y,r in [(-r0,y0,r0),(r0,y0,r0),(r1,y1,r1),(-r1,y1,r1)]],col)
    bands(-17,2.82,18.3,2.42,(48,51,75))
    for n,t in walls:
        def P(u,y,r=2.49):return surface(n,t,u,y,r)
        def face(points,col,r=2.49):poly([P(u,y,r) for u,y in points],col)
        if formal:
            rng=np.random.default_rng(c["seed"]+431+int(n[0]*31+n[2]*7))
            lit=max(0,n@lamp); masonry=mix((57,57,77),(144,103,103),lit*.55)
            # Broken bed joints and gapped corner stones follow their plane and taper.
            for course in range(54):
                y=18.23-course*.48
                for j in range(3):
                    u=-2.48+(j+(course%2)*.45)*1.48+rng.uniform(-.19,.12)
                    length=rng.uniform(.25,1.25)
                    if u>2.38:continue
                    rt=2.43+(18.3-y)*.0113
                    u2=min(2.39,u+length)
                    m=mix(masonry,(173,132,112),rng.uniform(-.08,.13))
                    line([P(u,y,rt),P(u2,y,rt)],m,.033)
                    if j%2==0:line([P(u2,y,rt),P(u2,y-.20,rt+.0023)],m,.034)
            for u in (-2.24,2.24):
                face([(u-.12,-4),(u+.11,-4),(u+.10,18.2),(u-.10,18.2)],mix(masonry,(147,111,105),.27))
            for h0 in (8.8,14.0):
                face([(-2.49,h0-.15),(2.49,h0-.15),(2.49,h0+.11),(-2.49,h0+.11)],mix(masonry,(57,52,74),.5))
                line([P(-2.49,h0+.12),P(2.49,h0+.12)],mix(masonry,(181,137,118),.27),.055)
        for u in (-1.85,0,1.85):
            face([(u-.16,-4),(u+.21,-4),(u+.14,18.2),(u-.14,18.2)],(77,73,94))
        for y in (5,11,16):
            for u in (-.74,.74):
                face([(u-.37,y-1.85),(u+.37,y-1.85),(u+.37,y+.22),(u,y+.6),(u-.37,y+.22)],(34,39,63))
                if formal:
                    for k in range(6):
                        th0=np.pi*k/6;th1=th0+np.pi/6*.88
                        face([(u+.36*np.cos(th0),y+.19+.41*np.sin(th0)),(u+.46*np.cos(th0),y+.19+.51*np.sin(th0)),(u+.46*np.cos(th1),y+.19+.51*np.sin(th1)),(u+.36*np.cos(th1),y+.19+.41*np.sin(th1))],mix((77,70,87),(173,132,114),.28+.08*(k%3)))
                    for slat in range(5):
                        h0=y+.04-slat*.29
                        line([P(u-.29,h0),P(u+.30,h0-.03)],(83,77,92),.065)
                    line([P(u-.33,y-1.8),P(u-.33,y+.2),P(u,y+.48)],(113,93,102),.055)
                    face([(u-.045,y-1.76),(u+.055,y-1.76),(u+.045,y+.29),(u-.045,y+.29)],(74,70,85))
    for a in [(18.3,2.42,18.48,2.65,(112,89,99)),(18.48,2.65,18.93,2.79,(57,57,77)),(18.93,2.79,19.17,2.78,(121,93,100)),(19.17,2.55,24.95,2.52,(66,64,84)),(24.95,2.52,25.21,2.78,(127,96,101)),(25.21,2.78,25.54,2.87,(54,54,75)),(25.54,2.87,25.75,2.88,(104,82,94))]:bands(*a)
    for n,t in walls:
        def P(u,y,r=2.56):return surface(n,t,u,y,r)
        def disk(rad,col):
            th=np.linspace(0,2*np.pi,81);poly([P(rad*np.cos(a),22.35+rad*np.sin(a)) for a in th],col)
        disk(2.04,(43,44,66));disk(1.88,(136,112,114));disk(1.72,(74,67,82));disk(1.59,(245,201,153) if n[2]>0 else (197,158,132))
        if formal:
            # Glazing set in a brass bezel. Remaining light turns along the glass.
            for rad,col,begin,end in [(1.81,(193,149,121),.20,2.51),(1.66,(221,179,143),2.55,5.72),(1.28,(218,168,127),.0,6.28)]:
                line([P(rad*np.cos(a),22.35+rad*np.sin(a)) for a in np.linspace(begin,end,48)],col,.045)
            for k in range(60):
                if k%5==0:continue
                a=k*np.pi/30
                line([P(np.sin(a)*1.48,22.35+np.cos(a)*1.48),P(np.sin(a)*1.54,22.35+np.cos(a)*1.54)],(140,107,102),.033)
            for sign in (-1,1):
                for v in (-1,1):
                    u=2.09*sign;y=22.38+v*2.08
                    poly([P(u-.13,y),P(u,y+.15),P(u+.13,y),P(u,y-.15)],(136,106,99))
        for j in range(12):
            th=j*np.pi/6;rr=1.32 if j%3==0 else 1.42
            line([P(np.sin(th)*rr,22.35+np.cos(th)*rr),P(np.sin(th)*1.51,22.35+np.cos(th)*1.51)],(78,68,82),.065 if j%3 else .10)
        for angle,length,width in [(-53,1.2,.12),(69,.84,.18)]:
            a=np.radians(angle);line([P(-.14*np.sin(a),22.35-.14*np.cos(a)),P(length*np.sin(a),22.35+length*np.cos(a))],(60,54,71),width)
        disk(.145,(81,65,77))
        if formal:
            for u in (-2.16,2.16):
                line([P(u,19.46),P(u,24.7)],(132,104,105),.10)
                for y in (19.73,24.43):
                    poly([P(u-.16,y),P(u,y+.17),P(u+.16,y),P(u,y-.17)],(181,139,121))
    # Four sloping mansard planes meet on an eight-sided lantern pedestal.
    for a in [(25.75,2.88,26.02,2.64,(50,51,73)),(26.02,2.64,27.53,.82,(60,63,83)),(27.53,.82,27.7,.77,(135,103,103)),(27.70,.74,28.42,.55,(57,57,75)),(28.42,.84,28.58,.87,(96,80,91)),(28.58,.87,29.29,.18,(54,53,73)),(29.29,.17,29.7,.02,(64,57,75))]:bands(*a)
    for n,t in walls:
        if formal:
            for u in np.linspace(-2.56,2.56,13):
                poly([surface(n,t,uu,yy,rr) for uu,yy,rr in [(u-.09,25.16,2.78),(u+.10,25.16,2.78),(u+.08,25.35,2.83),(u-.1,25.35,2.83)]],(136,104,104))
            for j in range(5):
                yy=26.23+j*.255; rr=2.64-(yy-26.02)*1.82/1.51
                line([surface(n,t,-.97*rr,yy,rr),surface(n,t,.97*rr,yy,rr)],(80,77,94),.040)
            for u in (-1.77,-.95,-.11,.78,1.67):
                line([surface(n,t,u,26.05,2.60),surface(n,t,u*.32,27.47,.86)],(107,94,106),.045)
            for u in (-.30,.27):
                poly([surface(n,t,x,y,r) for x,y,r in [(u-.11,27.78,.73),(u+.12,27.78,.73),(u+.08,28.31,.58),(u,28.40,.55),(u-.09,28.31,.58)]],(173,138,125))
def birds(im,coords,direction,depth,history,c,formal,front,scale,metadata):
    d=ImageDraw.Draw(im); w,h=im.size
    idx,phase,size,bank,tone=metadata
    subset=idx[(depth[idx]>=0)==front]
    for i in subset:
        x,y=coords[i]
        if not (-w*.02<x<w*1.02 and -h*.02<y<h*1.02):continue
        angle=math.atan2(direction[i,1],direction[i,0])+bank[i]*.16
        ca,sa=np.cos(angle),np.sin(angle)
        z=depth[i]; sz=scale*size[i]*np.clip(1+z*.018,.65,1.60)
        flap=phase[i]; wing=np.sin(flap); body=.40
        ink=mix((56,49,71),(107,88,109),np.clip(.33-z*.019+tone[i]*.22,0,.95))
        def pt(u,v):return (x+sz*(u*ca-v*sa),y+sz*(u*sa+v*ca))
        if formal and i%42==0 and len(history)>5:
            # Broken, low-contrast samples from this individual's actual path.
            trace=history[-7:-2:2,i]
            if len(trace)>1:
                for a,b in zip(trace[:-1],trace[1:]):
                    at=(int(np.clip(a[0],0,w-1)),int(np.clip(a[1],0,h-1)))
                    bg=im.getpixel(at)
                    d.line([tuple(a),tuple((a+b)*.5)],fill=mix(bg,ink,.21),width=max(1,int(scale*.032)))
        near=-.7-1.48*wing;far=.53-.99*wing
        outline=[(1.08,-.02),(.71,-.22),(.35,-.20),(-.19,near*.66),(-1.05,near),(-.64,near*.47),(-.36,-.12),(-.93,-.04),(-1.23,.20),(-.66,.17),(-.21,.20),(-.55,far*.77),(-.81,far),(-.10,far*.69),(.41,.18),(.68,.09)]
        if formal:
            # Slender breast, pointed bill and a swept leading edge. Flight phase
            # changes which wing shows its long primaries and which folds at the wrist.
            stretch=1+.16*np.cos(flap+.6)
            near*=stretch;far/=stretch
            outline=[(1.15,-.025),(.90,-.085),(.72,-.20),(.53,-.22),(.30,-.16),
                     (.04,near*.37),(-.30,near*.74),(-.99,near),(-.74,near*.73),
                     (-.51,near*.54),(-.62,near*.52),(-.34,near*.29),(-.45,near*.28),
                     (-.29,-.08),(-.77,-.02),(-1.14,.04),(-1.31,.21),(-.72,.17),
                     (-.18,.20),(-.38,far*.43),(-.69,far*.84),(-.81,far),
                     (-.25,far*.79),(.10,far*.46),(.38,.22),(.65,.13),(.78,.065)]
        d.polygon([pt(*p) for p in outline],fill=ink)
        if formal and sz>3:
            d.polygon([pt(-.12,.04),pt(-.55,far*.77),pt(-.79,far*.94),pt(-.10,far*.64),pt(.26,.13)],fill=mix(ink,(168,121,115),.27))
def metadata_for(n,c):
    rng=np.random.default_rng(c['seed']+863); ph=rng.uniform(-3.14,3.14,n)
    sz=rng.lognormal(-1.31,.39,n); sz=np.clip(sz,.13,.98)
    return ph,sz,rng.normal(0,.72,n),rng.random(n)
def direct_tower(im,formal):
    # The direct picture is drafted in canvas coordinates, including its asymmetrical
    # roof, exposed side face and the separate face-plane dial.
    w,h=im.size;d=ImageDraw.Draw(im)
    def P(x,y):return (w*x,h*y)
    def poly(points,col):d.polygon([P(*v) for v in points],fill=col)
    def rect(a,b,col):d.rectangle([P(*a),P(*b)],fill=col)
    def ell(x,y,rx,ry,col):d.ellipse([P(x-rx,y-ry),P(x+rx,y+ry)],fill=col)
    poly([(.255,1),(.265,.554),(.324,.554),(.331,1)],(58,53,72))
    poly([(.324,.554),(.352,.53),(.359,1),(.331,1)],(88,71,84))
    for x in [.271,.306]:
        for y in [.69,.83,.96]:
            poly([(x,y),(x,y-.05),(x+.006,y-.066),(x+.012,y-.049),(x+.012,y)],(39,39,58))
    poly([(.258,.56),(.258,.432),(.324,.429),(.349,.409),(.349,.54),(.326,.56)],(73,63,78))
    poly([(.324,.429),(.349,.409),(.349,.54),(.326,.56)],(110,83,88))
    for y in [.432,.553]:
        poly([(.254,y),(.326,y),(.353,y-.019),(.351,y-.03),(.323,y-.011),(.255,y-.010)],(113,82,91))
    ell(.291,.489,.022,.038,(168,123,114));ell(.291,.489,.019,.033,(253,200,139))
    d.line([P(.282,.477),P(.291,.489),P(.304,.481)],fill=(61,54,71),width=max(1,int(w/490)))
    poly([(.253,.421),(.27,.398),(.277,.368),(.286,.358),(.288,.35),(.293,.359),(.302,.371),(.312,.396),(.326,.42)],(58,52,73))
    poly([(.288,.35),(.313,.354),(.326,.372),(.334,.392),(.352,.401),(.326,.42),(.312,.396),(.302,.371)],(99,73,87))
    d.line([P(.288,.35),P(.288,.319)],fill=(65,53,72),width=max(1,int(w/650)))
def paint(c,V,state,direct,formal):
    w,h=V.w,V.h; im=sky(w,h,direct,formal)
    if formal: paint_town(im)
    else: skyline(im,formal,direct)
    pos,vel,hist,group,_=state
    if direct:
        def proj(p):
            x=p[...,0];y=p[...,1];z=p[...,2]
            return np.stack([w*(.295+x/104),h*(.518-(y-24.)/51.)],axis=-1)
        xy=proj(pos);delta=proj(pos+vel*.12)-xy;history=proj(hist);dep=pos[:,2]
    else:
        xy,dep=V.project(pos); delta=V.project(pos+vel*.12)[0]-xy;history=V.project(hist)[0]
        # Individual compares along its view ray with the local clock-front envelope.
        towercentre=np.array([c['obstacle']['cx'],c['obstacle']['clock_y'],c['obstacle']['cz']])
        dep=dep-(towercentre-V.target)@V.axis-2.6
    meta=(np.argsort(dep),*metadata_for(len(pos),c))
    birds(im,xy,delta,dep,history,c,formal,False,V.scale,meta)
    if direct:direct_tower(im,formal)
    else:tower(im,V,c,formal)
    birds(im,xy,delta,dep,history,c,formal,True,V.scale,meta)
    if formal:
        pix=np.array(im); rng=np.random.default_rng(c['seed']+7781)
        for y in range(0,h,128):
            band=pix[y:y+128];noise=rng.normal(0,1.75,band.shape[:2]).astype('int16')
            band[:]=np.uint8(np.clip(band.astype('int16')+noise[:,:,None],0,255))
        im=Image.fromarray(pix)
    return im
def render(c,out,width=None,formal=True,direct=False,cache=None):
    width=width or c['width'];height=round(width*9/16)
    if cache and Path(cache).exists():
        o=np.load(cache);state=tuple(o[k] for k in ['pos','vel','hist','groups','clearance'])
    else:
        state=simulate(c,direct)
        if cache:np.savez(cache,**dict(zip(['pos','vel','hist','groups','clearance'],state)))
    oversample=1.5 if width>=1500 else 2
    cam=CAMERAS[c['camera']]
    if c.get('structure')=='reunion':cam=tuple(cam[:3])+(cam[3]+4,cam[4]+.9,cam[5]*.98)
    v=View(round(width*oversample),round(height*oversample),cam)
    image=paint(c,v,state,direct,formal).resize((width,height),Image.Resampling.LANCZOS)
    image.save(out)
    pv=View(width,height,cam);xy,_=pv.project(state[0]);obs=c["obstacle"]
    mid=pv.project([obs['cx'],obs['clock_y'],obs['cz']])[0];tip=pv.project([obs['cx'],obs['tip'],obs['cz']])[0]
    visible=(xy[:,0]>=0)&(xy[:,0]<=width)&(xy[:,1]>=0)&(xy[:,1]<=height)
    dx=np.linalg.norm(xy-mid,axis=1)
    return dict(tower_x_frame=round(mid[0]/width,4),clock_y_frame=round(mid[1]/height,4),tip_y_frame=round(tip[1]/height,4),clock_nearest_projected_bird_frame_width=round(dx.min()/width,5),visible_birds=int(visible.sum()),birds_in_upper_quarter=int((visible&(xy[:,1]<height*.25)).sum()),minimum_below_tip_axis_clearance_m=round(float(state[-1]),3))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='final.png');p.add_argument('--settings',default=str(Path(__file__).with_name('settings.json')));p.add_argument('--width',type=int);p.add_argument('--camera');p.add_argument('--structure');p.add_argument('--time',type=float);p.add_argument('--study',action='store_true');p.add_argument('--direct',action='store_true');p.add_argument('--cache')
    a=p.parse_args();c=json.loads(Path(a.settings).read_text())
    for key,val in [('camera',a.camera),('structure',a.structure),('time_seconds',a.time)]:
        if val is not None:c[key]=val
    print(json.dumps(render(c,a.output,a.width,not a.study,a.direct,a.cache)))
