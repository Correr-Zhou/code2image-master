"""Parametric stone courses, water reflection and one continuous winding."""
import math
import random
import numpy as np
import cv2
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree

PI=math.pi
WORLD={'span':2.92,'rise':2.93,'ring':.49,'half_length':7.55,'depth':.92}
CAMERAS={
    'shoal':(4,5,68,597,377),'reed':(-13,6,67,660,390),
    'ford':(18,9,70,606,373),'pool':(-3,2,65,624,365),
    'cut':(9,13,74,652,392),'reach':(-21,3,69,618,371)}
def mix(a,b,t):
    return a+(b-a)*t

def top(x):
    a=abs(x)
    return .28+3.73*math.exp(-.042*a*a)+.12*math.cos(x*.88)+.075*math.sin(x*.71)

def make_scene(stage):
    R,H,B,L,D=WORLD.values()
    rng=random.Random(3113); surfaces=[]
    fin=stage in ('formal','detail','repair','finish')
    rev=stage in ('revised','shore','formal','detail','repair','finish')
    def quad(points,kind,light,seed):
        surfaces.append((np.array(points,float),kind,light,seed))
    def face(x,z,y=0): return [x,y,z]
    def ring(t,r): return [-(R+r)*math.cos(t),0,(H+r)*math.sin(t)]
    # Back lip and curved barrel. Orient patches by each voussoir's bearing.
    n=25 if fin else 19
    angles=np.linspace(0,PI,n+1)
    for i,(t,u) in enumerate(zip(angles,angles[1:])):
        a,b=ring(t,0),ring(u,0)
        quad([a,b,[b[0],D,b[2]],[a[0],D,a[2]]],'barrel',.08+.10*max(0,-math.cos(t)),600+i)
    # Far and near parapet lips agree with the walking surface.
    count=36 if fin else 28
    X=np.linspace(-L,L,count+1)
    for i,(x,u) in enumerate(zip(X,X[1:])):
        h,k=top(x),top(u)
        quad([face(x,h+.07),face(u,k+.07),face(u,k+.07,D),face(x,h+.07,D)],'deck',.77,900+i)
    # Brick courses; slice each bed against the outer radius of the stone ring.
    def floor(x):
        f=abs(x)/(R+B)
        return (H+B)*math.sqrt(max(0,1-f*f))
    def tileband(xl,xr,lo,hi,row,idx):
        xx=np.linspace(xl,xr,7)
        zlo=np.array([max(lo,floor(x)) for x in xx])
        zhi=np.array([min(hi,top(x)-.11) for x in xx])
        valid=zhi>zlo+.012
        if not np.any(valid):return
        ids=np.flatnonzero(valid)
        xs=list(xx[ids]); lower=list(zlo[ids]); upper=list(zhi[ids])
        def endpoint(a,b):
            for _ in range(15):
                m=(a+b)/2
                if min(hi,top(m)-.11)>max(lo,floor(m))+.012:b=m
                else:a=m
            return b
        if ids[0]>0:
            x=endpoint(xx[ids[0]-1],xs[0]);xs.insert(0,x);lower.insert(0,max(lo,floor(x)));upper.insert(0,min(hi,top(x)-.11))
        if ids[-1]<6:
            x=endpoint(xx[ids[-1]+1],xs[-1]);xs.append(x);lower.append(max(lo,floor(x)));upper.append(min(hi,top(x)-.11))
        if xs[-1]-xs[0]<.07:return
        # Sparse spandrel bossing catches upper-left moon; lower rows subside.
        lum=.23+.25*rng.random()+.09*lo/4+(.17 if rev and idx%7 in (1,2) else 0)
        quad([face(xs[0],lower[0]),face(xs[-1],lower[-1]),face(xs[-1],upper[-1]),face(xs[0],upper[0])],'face',lum,row*200+idx)
    h=0;row=0
    while h<4.4:
        t=h+rng.uniform(.28,.43)
        for side in (-1,1):
            x=0.0
            for idx in range(70):
                u=min(L,x+rng.uniform(.45,1.05))
                tileband(*(sorted((x*side,u*side))),h+.014,t-.019,row,idx+(80 if side<0 else 0))
                if u==L:break
                x=u+.014
        row+=1;h=t
    for i,(t,u) in enumerate(zip(angles,angles[1:])):
        shrink=.006; a=t+shrink;b=u-shrink
        # Radiating voussoir beds and a proud tapering crown key.
        boost=.14 if i==n//2 else 0
        inset=.055 if i==n//2 else 0
        rough=rng.uniform(-.034,.035)
        points=[ring(a,-inset),ring(b,-inset),ring(b,B+rough+boost),ring(a,B+rough+boost)]
        bearing=np.array([-math.cos((a+b)/2),math.sin((a+b)/2)])
        dot=max(0,float(bearing@np.array([-.62,.785])))
        quad(points,'arch',.50+.32*dot+.14*rng.random(),400+i)
    for i,(x,u) in enumerate(zip(X,X[1:])):
        h,k=top(x),top(u)
        quad([face(x,h-.105),face(u-.017,k-.105),face(u-.017,k+.065),face(x,h+.065)],'cap',.79+.14*rng.random(),800+i)
    return surfaces

def projection(points,camera,mode,stage):
    p=np.asarray(points,float);x,y,z=p.T
    if mode=='direct':
        # Alternate drafted elevation: the causeway extends before a higher, right-hand radius.
        sx=856+np.where(x<0,x*88,x*61)+y*13
        sy=367-z*75-y*5+np.minimum(x,0)**2*.20
        return np.stack([sx,sy],axis=-1)
    yaw,pitch,scale,cx,cy=camera
    if stage in ('revised','shore','formal','detail','repair','finish'):
        scale*=.92;cx-=23;cy-=4
    yaw,pitch=np.deg2rad([yaw,pitch]);u=x*np.cos(yaw)+y*np.sin(yaw)
    away=-x*np.sin(yaw)+y*np.cos(yaw)
    return np.stack([cx+scale*u,cy-scale*(z*np.cos(pitch)+away*np.sin(pitch))],axis=-1)

def unit(x): return np.asarray(x,dtype=float)
class Loom:
    def __init__(self):self.trails=[]
    def add(self,points,tag):
        p=np.round(unit(points),3)
        p=np.array([x for i,x in enumerate(p) if i==0 or np.linalg.norm(x-p[i-1])>.12])
        if len(p)>1:self.trails.append((p,tag))
    def crosspatch(self,p,kind,light,seed,stage):
        rng=random.Random(7317+seed);a,b,c,d=p
        def at(s,t):return mix(mix(a,b,s),mix(d,c,s),t)
        sx=np.linalg.norm(b-a);sy=np.linalg.norm(d-a)
        if sx+sy<3:return
        fine=stage in ('detail','repair','finish')
        if fine and kind in ('face','arch','cap','deck'):
            # Each dressed stone gets a small irregular set of perimeter holes.
            # The courses take long oblique stitches, while radial blocks gather
            # a tighter, brighter fan toward their exposed inner arris.
            center=p.mean(axis=0)
            crosslight=math.exp(-((center[0]-490)/265)**2)
            if kind=='face':
                strength=np.clip((light-.17)*(.56+.87*crosslight)+.07*rng.random(),.12,.88)
                rows=max(4,int(sy*(.22+1.33*strength)))
                left=[at(rng.uniform(.017,.072),.04+.91*j/(rows-1)) for j in range(rows)]
                right=[at(rng.uniform(.93,.984),.04+.90*j/(rows-1)) for j in range(rows)]
                # A broken top corner and a stepped bedding joint.
                path=[at(.13,.95),at(.015,.79),at(.02,.13),at(.12,.06)]
                shift=rng.randint(max(1,rows//7),max(2,rows//2))
                for j in range(rows):
                    k=min(rows-1,max(0,j+shift-int(shift*.65*j/(rows-1))))
                    path.extend([left[j],right[k]])
                if strength>.37:
                    n=max(3,int(sx*(.10+.38*strength)))
                    slope=rng.uniform(.38,.76)
                    for j in range(n):
                        t=j/(n-1)
                        path.extend([at(.05+.90*t,.09+.055*math.sin(4*t)),at(.08+.83*t**slope,.88+rng.uniform(-.04,.035))])
                if strength>.56:
                    path.extend([at(.96,.88),at(.85,.97),at(.09,.955)])
            elif kind=='arch':
                strength=.22+.69*light*light*(.54+.46*crosslight)
                n=max(7,int(sx*(.48+.67*strength)))
                # Actual spans coalesce at the lip, and fan diagonally across the block.
                tp=np.linspace(.04,.96,n)
                path=[]
                for t in tp:
                    path.extend([at(t,.035+.015*math.cos(t*5)),at(.04+.90*t**(.56+.24*rng.random()),.94)])
                m=int(n*(.69+.38*strength))
                for t in np.linspace(.04,.93,m):
                    path.extend([at(.97-t,.91),at(.95-.89*t**1.62,.03)])
                if light>.79:
                    for t in np.linspace(.06,.93,max(4,m//2)):
                        path.extend([at(.025,t),at(.947,.13+.80*t)])
                path.extend([at(.96,.1),at(.85,.012),at(.08,.025),at(.025,.12)])
            else:
                # Parallel, shallow winding describes the worn stone coping.
                rows=max(3,int(sy*(.36 if kind=='deck' else .82)))
                path=[]
                for j in range(rows):
                    t=j/max(1,rows-1)
                    path.extend([at(.02,.04+.89*t),at(.97,.10+.79*t)])
                if kind=='cap':
                    path.extend([at(.91,.975),at(.07,.98),at(.02,.88)])
            self.add(path,kind)
            return
        is_arch=kind=='arch';is_rev=stage in ('revised','shore','formal','detail','repair','finish')
        n=max(2,round((sx+sy)*light*(.21 if fine else .125)))
        if kind=='barrel':n=max(2,n//2)
        # A sheet of crisscrossing straight thread, ordered across opposed rows of pins.
        # Splitting the two fans leaves a dark bed joint and small facets of stone.
        a1=rng.uniform(.12,.62);a2=rng.uniform(.43,.94)
        path=[]
        for i in range(n):
            t=i/max(1,n-1)
            if is_arch:
                v=.78*t+.10
                path.extend([at(v,.03+.08*rng.random()),at(.04+.90*(t**(.6+light*.38)),.91-.07*rng.random())])
            elif kind in ('cap','deck'):
                path.extend([at(.02+.95*t,.07),at(.04+.90*max(0,min(1,t+rng.uniform(.10,.43))),.89)])
            else:
                path.extend([at(.02+.95*t,.04+rng.random()*.17),at(.04+.90*(t**a2),.78+.17*rng.random())])
        if is_arch or (kind=='face' and fine and rng.random()<.64):
            m=max(3,round(n*(.64 if is_arch else .54)))
            for i in range(m):
                t=i/(m-1)
                path.extend([at(.94-.88*t,.93),at(.03+.92*(1-t)**(1.6+a1),.15+.20*t)])
        if kind=='cap' or is_arch:
            path+= [c,d] if kind=='cap' else [b,a]
        elif kind=='face':
            path+= [d,mix(d,c,rng.uniform(.46,.92))]
        self.add(path,kind)
    def connect(self):
        # Tie loops together at their nearest visited pins. A Euclidean MST of local
        # links makes one continuous walk; returns travel only on the same real spans.
        arr=[a for a,k in self.trails]
        unique=[np.unique(a,axis=0) for a in arr]
        allpts=np.concatenate(unique); owners=np.repeat(np.arange(len(arr)),[len(u) for u in unique])
        kd=cKDTree(allpts); pairs={}
        for i,p in enumerate(unique):
            for k in (12,40,130):
                ds,js=kd.query(p,k=min(k,len(allpts)))
                for r in range(len(p)):
                    tops=set()
                    for dd,jj in zip(ds[r],js[r]):
                        j=int(owners[jj])
                        if i==j or j in tops: continue
                        tops.add(j)
                        key=tuple(sorted((i,j)))
                        aa,bb=(p[r],allpts[jj]) if i==key[0] else (allpts[jj],p[r])
                        if dd<pairs.get(key,(1e9,))[0]: pairs[key]=(max(.0001,dd),aa,bb)
                        if len(tops)>=3:break
                if any(i in key for key in pairs):break
        # Ensure connectivity even when a small clump is isolated well away from the bridge.
        ctr=np.array([u.mean(0) for u in unique]); ctree=cKDTree(ctr)
        for i,center in enumerate(ctr):
            for j in ctree.query(center,k=min(7,len(ctr)))[1]:
                j=int(j);key=tuple(sorted((i,j)))
                if i==j or key in pairs:continue
                d,xi=cKDTree(unique[j]).query(unique[i]);q=np.argmin(d)
                aa,bb=unique[i][q],unique[j][xi[q]]
                if key[0]!=i:aa,bb=bb,aa
                pairs[key]=(max(.0001,d[q]),aa,bb)
        ij=np.array(list(pairs)); weights=[v[0] for v in pairs.values()]
        graph=coo_matrix((weights,(ij[:,0],ij[:,1])),shape=(len(arr),len(arr))).tocsr()
        tree=minimum_spanning_tree(graph).tocoo()
        if len(tree.data)!=len(arr)-1:raise RuntimeError('winding islands')
        adj=[[] for a in arr]
        for i,j in zip(tree.row,tree.col):
            _,a,b=pairs[tuple(sorted((i,j)))]
            if i>j:a,b=b,a
            adj[i].append((j,a,b));adj[j].append((i,b,a))
        lookup={};pins=[];seq=[]
        def visit(p):
            t=tuple(p)
            if t not in lookup:lookup[t]=len(pins);pins.append(t)
            idx=lookup[t]
            if not seq or idx!=seq[-1]:seq.append(idx)
        def walk(i,parent,start):
            a=arr[i];ind=np.argmin(np.sum((a-start)**2,axis=1))
            legs={}
            for j,local,child in adj[i]:
                if j==parent: continue
                legs.setdefault(tuple(local),[]).append((j,child))
            route=np.roll(a,-ind,axis=0)
            for p in route:
                visit(p)
                for j,child in legs.pop(tuple(p),[]):
                    walk(j,i,child);visit(p)
            visit(route[0])
        walk(0,-1,arr[0][0])
        return np.array(pins).tolist(),seq

def build(camera,mode='spatial',stage='study'):
    loom=Loom()
    rng=random.Random(76271)
    surfaces=make_scene(stage)
    proj=lambda points:projection(points,camera,mode,stage)
    reflected=np.zeros((720,1280),np.uint8)
    face_mask=np.zeros_like(reflected)
    projs=[]
    revised=stage in ('revised','shore','formal','detail','repair','finish')
    center=proj([[0,0,0]])[0]
    rw=abs(proj([[WORLD['span'],0,0]])[0,0]-center[0])
    rh=abs(proj([[0,0,WORLD['rise']]])[0,1]-center[1])
    for polygon,kind,lum,seed in surfaces:
        p=proj(polygon);projs.append(p)
        if kind in ('face','arch','cap'):cv2.fillConvexPoly(face_mask,np.rint(p).astype(np.int32),255)
        mirrored=polygon.copy();mirrored[:,2]*=-1
        q=proj(mirrored)
        if revised:
            dx=(q[:,0]-center[0])/rw;dy=(q[:,1]-center[1])/rh
            rad=np.sqrt(dx*dx+dy*dy)
            compact=1-.54*np.maximum(0,rad-1)/np.maximum(rad,.01)*np.minimum(1,np.maximum(0,dy)*1.20)
            q=center+(q-center)*compact[:,None]
        cv2.fillConvexPoly(reflected,np.rint(q).astype(np.int32),int(255*lum))
    for (poly,k,lum,seed),p in zip(surfaces,projs):
        if k in ('barrel','deck'):
            # Clip each drawn span with the near masonry where it occludes the
            # farther edge. Clipped ends become real fixed pins for the winding.
            scratch=Loom();scratch.crosspatch(p,k,lum,seed,stage)
            for path,_ in scratch.trails:
                cur=[]
                for a,b in zip(path,path[1:]):
                    ns=max(2,int(np.linalg.norm(b-a)/1.6)+1)
                    line=np.linspace(a,b,ns);uv=np.rint(line).astype(int)
                    visible=face_mask[np.clip(uv[:,1],0,719),np.clip(uv[:,0],0,1279)]==0
                    starts=np.where(visible & ~np.r_[False,visible[:-1]])[0]
                    ends=np.where(visible & ~np.r_[visible[1:],False])[0]
                    for m,n in zip(starts,ends):
                        if n==m:continue
                        if cur and np.linalg.norm(line[m]-cur[-1])>.2:
                            loom.add(cur,k);cur=[]
                        cur.extend([line[m],line[n]])
                if cur:loom.add(cur,k)
        else:loom.crosspatch(p,k,lum,seed,stage)
    rev=stage in ('revised','shore','formal','detail','repair','finish')
    fine=stage in ('detail','repair','finish')
    # Horizontal slices of the projected virtual masonry. Each line's phase and
    # drift samples one shallow wave. Uneven spaces between breaks leave water bare.
    y=int(np.where(reflected>0)[0].min())+1
    arrx=np.arange(1280)
    while y<705:
        distance=(y-355)/260
        d=(1.6+max(0,distance)*6.8)*(1.20 if rev else 1)
        warp=(np.sin(y*.165+arrx*.008)+.65*np.sin(y*.283-arrx*.027))*d
        lookup=np.clip(np.rint(arrx+warp).astype(int),0,1279)
        val=reflected[y,lookup].astype(float)/255
        # Per-stone luminance and broad wave packets determine the woven ripple.
        gate=(.23+.17*np.sin(arrx*.058+y*.184)+.095*np.cos(arrx*.089-y*.047)+.095*np.sin(y*.384))
        active=(val>.07) & (val>gate)
        starts=np.where(active & ~np.r_[False,active[:-1]])[0]
        ends=np.where(active & ~np.r_[active[1:],False])[0]
        for l,r in zip(starts,ends):
            if r-l<6:continue
            xx=l+rng.uniform(-2,2)
            while xx<r-3:
                span=min(r-xx,rng.uniform(14,58)*(1+max(0,distance)*.4))
                x1=xx;x2=xx+span
                a=val[min(1279,int((x1+x2)/2))]
                dy=rng.uniform(-.36,.36)
                thread=[(x1,y),(x2,y+dy),(x1+span*rng.uniform(.16,.54),y+rng.uniform(.6,1.35))]
                if a>.48 and (fine or rng.random()<.37):
                    thread.extend([(x2+rng.uniform(-2,2),y+1.1),(x1+span*.48,y+1.35)])
                loom.add(thread,'water')
                xx=x2+rng.uniform(1.5,9)
        y+=max(2,round(rng.uniform(2.3,4.4) + max(0,distance)*rng.uniform(1,3)))
    # Two sparse terraces run away from the abutments. Their projected water
    # contacts and rises are shared with the camera. The opening stays free.
    fixed=stage in ('shore','formal','detail','repair','finish')
    def bankline(points,side):
        if not fixed:
            loom.add(points,'bank')
            return
        # Cut the farther shore against the continuous near shoulder edge.
        bound=proj([[side*WORLD['half_length'],0,0]])[0,0]+side*.9
        chain=[]
        for a,b in zip(points,points[1:]):
            a,b=np.asarray(a),np.asarray(b)
            ad=side*(a[0]-bound);bd=side*(b[0]-bound)
            if ad<0 and bd<0:
                if chain:loom.add(chain,'bank');chain=[]
                continue
            if ad<0 or bd<0:
                hit=mix(a,b,(bound-a[0])/(b[0]-a[0]))
                if ad<0:a=hit
                else:b=hit
            if chain and np.linalg.norm(chain[-1]-a)>.2:
                loom.add(chain,'bank');chain=[]
            chain.extend([a,b])
        if chain:loom.add(chain,'bank')
    if fixed:
        for side in (-1,1):
            x=side*WORLD['half_length']
            limb=proj([[x,0,top(x)+.06],[x,0,0],[x-side*.09,0,.025]])
            loom.add(limb,'shoulder')
    for side in (-1,1):
        xs=np.linspace(7.05,10.1,16);zs=[]
        for j,x in enumerate(xs):
            z=.08+.09*math.sin(x*4)+.08*rng.random()+(.14 if side<0 else .28)*math.exp(-((x-8.8)/.9)**2)
            zs.append(z)
        points=np.stack((side*xs, np.linspace(.4,1.1,len(xs)),zs),axis=1)
        q=proj(points)
        ends=np.where((q[:,0]>33)&(q[:,0]<1247))[0]
        if len(ends)>1:
            q=q[ends];line=[]
            for i in range(len(q)-1):
                a,b=q[i:i+2]
                line.extend((a,b+[0,-rng.uniform(1.2,4.3)],mix(a,b,.28)+[0,1.8]))
            bankline(line,side)
    if rev:
        # A shallow back-water terrace joins each end of the bridge at its bank.
        # One long edge descends out of sight behind the abutment; small exposed
        # rock ledges nest between the high lip and a shared quiet water contact.
        for side in (-1,1):
            reach=10.2 if side<0 else 9.6
            xs=np.linspace(7.1,reach,18)
            depth=1.6+(.46 if side>0 else .20)*np.sin((xs-7.1)*1.5)
            heights=(.11+.10*np.sin(xs*4.2)+.18*np.exp(-((xs-(8.4 if side>0 else 8.8))/.45)**2)
                     +.09*np.sin(xs*13.7))
            if fixed:
                depth=.92+.12*np.sin((xs-7.1)*1.5)
                heights=heights*.59
            ridge=proj(np.stack((side*xs,depth,heights),axis=1))
            toe=proj(np.stack((side*xs,depth*0+.68,heights*.11),axis=1))
            for j in range(len(xs)-1):
                a,b=ridge[j:j+2];c,d=toe[j:j+2]
                if min(a[0],b[0])<24 or max(a[0],b[0])>1256:continue
                if fixed:
                    bankline([a,b],side)
                    if j%3==1:bankline([b,mix(c,d,.36),d],side)
                else:bankline([a,b,mix(c,d,.5),c,a],side)
                if j%3!=0:bankline([c,d,mix(c,d,.24)+[0,1.2]],side)
    # Actual study and render share all spans; the graph is not a display overlay.
    pins,seq=loom.connect()
    return dict(board=[1280,720],pins=pins,sequence=seq)

def measures(camera):
    r,h=WORLD['span'],WORLD['rise']
    p=projection(np.array([[-r,0,0],[r,0,0],[0,0,h],[0,0,-h],[0,WORLD['depth'],h],[0,0,0]]),camera,'spatial','study')
    return {'opening_center_x_px':round(p[-1,0],1),'opening_center_y_px':round(p[-1,1],1),'opening_width_px':round(np.linalg.norm(p[1]-p[0]),1),'opening_height_with_reflection_px':round(abs(p[3,1]-p[2,1]),1),'crown_near_to_far_lip_px':round(np.linalg.norm(p[4]-p[2]),1)}
