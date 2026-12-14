"""A split woody long shoot, short shoots, buds, and the petioles they bear."""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from geometry import centerline,contact_projection,petiole


def woody_exposure(scene,scale,transmission):
    h,w=transmission.shape
    mask=Image.new('L',(w,h))
    pen=ImageDraw.Draw(mask)
    rng=np.random.default_rng(561)
    def project(points):
        return contact_projection(points,scene['camera'],scene['light'])*scale
    def line(points,color,width=1):
        pen.line([tuple(p) for p in points],fill=int(color),width=max(1,round(width*scale)),joint='curve')
    def shape(points,color):
        pen.polygon([tuple(p) for p in points],fill=int(color))
    def ribbon(points,radii,opacity):
        tangent=np.gradient(points,axis=0)
        normal=np.stack([-tangent[:,1],tangent[:,0]],axis=1)
        normal/=np.maximum(.0001,np.linalg.norm(normal,axis=1,keepdims=True))
        off=normal*np.asarray(radii).reshape(-1,1)*scale
        shape(np.vstack([points+off,(points-off)[::-1]]),opacity)
        return normal
    # Petioles are sinuous, narrow near the blade, swollen in their sheath.
    for leaf in scene['leaves']:
        p=project(petiole(leaf,95));t=np.linspace(0,1,len(p))
        radius=(.63+.22*(1-t)+.32*np.exp(-(t/.12)**2)+.31*np.exp(-((1-t)/.08)**2))
        if leaf.get('torn'):radius*=.88
        n=ribbon(p,radius,231 if not leaf.get('torn') else 240)
        line(p+n*(radius*.42*scale)[:,None],209,.26)
    axis=centerline(scene['stem'],620)
    p=project(axis[:,:3]);t=np.linspace(0,1,len(p));radii=axis[:,3].copy()
    for node in (.134,.242,.389,.626,.766,.907,.98):
        radii+=1.3*np.exp(-((t-node)/.016)**2)-.34*np.exp(-((t-node-.020)/.009)**2)
    radii*=1+.045*np.sin(t*85)+.035*np.sin(t*177+.4)
    norm=ribbon(p,radii,251)
    tangent=np.column_stack([norm[:,1],-norm[:,0]])
    # Long, tapering shards of heartwood, a peeled tongue of bark and its
    # negative fissure describe the brittle fracture through the end grain.
    org=p[0];ex=tangent[0]*scale;ey=norm[0]*scale
    fracture=[(5,-3.95),(-4,-3.7),(-12,-3.1),(-6.9,-2.2),(-15,-1.8),(-20,-1.7),
              (-5.2,-.84),(-8.8,.12),(-2.5,.58),(-11.7,1.57),(-13.5,2.14),(-3.6,2.4),(-4.3,3.5),(5,4.0)]
    shape(np.array([org+x*ex+y*ey for x,y in fracture]),249)
    for top,ext in [(-2.15,-6.9),(.68,-5.8),(2.12,-9.2)]:
        line(np.array([org+ext*ex+top*ey,org+5*ex+(top-.45)*ey,org+12*ex+(top-.6)*ey]),
             rng.integers(140,192),rng.uniform(.13,.40))
    # Bark fibres and cork flecks stay inside the varying woody radius.
    for _ in range(260):
        seg=rng.integers(1,606);ln=int(rng.integers(2,17))
        ix=np.arange(seg,min(seg+ln,len(p)));u=rng.uniform(-.84,.84)
        offset=(radii[ix]*(u+.052*np.sin(np.linspace(0,np.pi,len(ix)))))*scale
        line(p[ix]+norm[ix]*offset[:,None],rng.integers(187,244),rng.uniform(.14,.45))
    def spur(index,length,side,width,bud=True):
        pos=p[index];e=tangent[index];n=norm[index]
        vec=(e*.38+n*side*.92)
        t=np.linspace(0,1,20)
        q=pos+(t*length*scale)[:,None]*vec+(2*np.sin(np.pi*t)*scale)[:,None]*e
        rr=width*(1-.31*t)+.68*np.exp(-((t-.78)/.17)**2)
        nf=ribbon(q,rr,249)
        for at in [.22,.44,.64,.83]:
            i=int(at*19); span=nf[i]*rr[i]*.86*scale
            line([q[i]-span,q[i]+.5*scale*vec,q[i]+span],rng.integers(155,196),.38)
        if bud:
            tip=q[-1]+vec*5.2*scale+e*1.5*scale
            shape([q[-3]+nf[-1]*1.72*scale,q[-1]+nf[-1]*2.2*scale,tip,q[-1]-nf[-1]*1.7*scale],245)
            line([q[-1]-nf[-1]*.6*scale,tip],183,.34)
    for idx,l,sd,wi in [(87,5.3,-1,1.7),(147,7.2,1,1.64),(239,5.1,-1,2.15),
                        (386,6.7,-1,2.3),(475,5.7,1,1.7),(567,3.3,-1,1.42),(614,4.8,-1,1.54)]:
        spur(idx,l,sd,wi)
    # Scaly short shoots where a group of petioles shares its point of origin.
    for anchor in [scene['leaves'][j]['anchor'] for j in (1,4,8)]:
        tip=project(np.array([anchor]))[0]
        idx=int(np.argmin(np.linalg.norm(p-tip,axis=1)))
        for d in [-4,-1.75,.6,2.7]:
            ctr=tip+tangent[idx]*d*scale
            n=norm[idx]*scale;ex=tangent[idx]*scale
            shape([ctr-1.3*ex+3*n,ctr-2.0*ex-2.7*n,ctr+.4*ex-3.6*n,ctr+2*ex-1.5*n,ctr+1.8*ex+2.4*n],238)
            line([ctr-1.1*ex-2.5*n,ctr+.2*ex,ctr+3*n],197,.48)
    transmission*=1-gaussian_filter(np.asarray(mask,dtype='float32')/255,.26*scale)
