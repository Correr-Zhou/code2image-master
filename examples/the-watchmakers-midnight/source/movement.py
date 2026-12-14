"""Hand-shaped bridges, wheels and settings of the exposed lever movement."""
from geometry import *
from scipy.interpolate import CubicSpline

def spline(points,n):
    p=np.asarray(points,dtype=float)
    lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    return CubicSpline(lengths,p,axis=0,bc_type='periodic')(np.linspace(0,lengths[-1],n,endpoint=False))

def closed_curve(points,n):
    return spline([*points,points[0]],n)

def triangulate(b):
    """Ear clipping for the concave outline of an individual bridge."""
    count=len(b)
    polygon=list(range(count))
    triangles=[]
    while len(polygon)>2:
        for i in range(len(polygon)):
            a,e,c=polygon[i-1],polygon[i],polygon[(i+1)%len(polygon)]
            b0,b1,b2=b[a],b[e],b[c]
            cross=lambda x,y:x[...,0]*y[...,1]-x[...,1]*y[...,0]
            if cross(b1-b0,b2-b1)<=1e-12:
                continue
            t=[q for q in polygon if q not in [a,e,c]]
            q=b[t]
            inside=(cross(b1-b0,q-b0)>-1e-12)&(cross(b2-b1,q-b1)>-1e-12)&(cross(b0-b2,q-b2)>-1e-12)
            if np.any(inside):
                continue
            triangles.append((a,e,c));polygon.pop(i)
            break
        else:
            raise ValueError('Invalid bridge outline')
    return np.asarray(triangles)

def plate(d,outline,z0,z1,mat,bevel=.010,res=100):
    b=closed_curve(outline,res)
    if np.sum(b[:,0]*np.roll(b[:,1],-1)-b[:,1]*np.roll(b[:,0],-1))<0:
        b=b[::-1].copy()
    tan=unit(np.roll(b,-1,axis=0)-np.roll(b,1,axis=0))
    outward=np.stack([tan[:,1],-tan[:,0]],-1)
    inner=b-outward*bevel
    tris=triangulate(inner)
    pos=np.column_stack([inner,np.full(res,z1)])
    d.vertices.append(np.column_stack([pos,np.tile(UP,(res,1)),inner,np.full(res,mat)]))
    d.faces.append(tris+d.n);d.n+=res
    for ba,bb,h0,h1,alpha in [(b,b,z0,z1-bevel,0),(b,inner,z1-bevel,z1,.76)]:
        a,c=np.vstack([ba,ba[0]]),np.vstack([bb,bb[0]])
        p=np.stack([np.column_stack([a,np.full(res+1,h0)]),np.column_stack([c,np.full(res+1,h1)])])
        n=np.vstack([outward,outward[0]])
        n=unit(np.column_stack([n,np.full(res+1,alpha)]))
        d.grid(p,np.broadcast_to(n,p.shape),p[:,:,:2],5 if mat!=19 else 19)

TRAIN=[(.09,-.64),(.19,-.76),(.39,-.73),(.58,-.58),(.75,-.34),(.817,-.07),
       (.80,.17),(.71,.36),(.54,.52),(.36,.53),(.26,.45),(.17,.42),
       (.133,.36),(.166,.292),(.27,.285),(.395,.321),(.519,.267),(.550,.149),
       (.50,.059),(.392,.021),(.317,-.031),(.295,-.112),(.345,-.189),(.49,-.226),
       (.493,-.309),(.397,-.388),(.223,-.438),(.115,-.493)]
BALANCE=[(-.71,-.42),(-.66,-.55),(-.55,-.55),(-.47,-.45),(-.40,-.39),(-.29,-.378),
         (-.224,-.337),(-.224,-.285),(-.274,-.245),(-.354,-.264),(-.424,-.314),
         (-.527,-.328),(-.635,-.31)]
FINGER=[(-.70,.369),(-.64,.492),(-.553,.510),(-.493,.423),(-.45,.323),(-.36,.280),
        (-.293,.256),(-.28,.202),(-.326,.161),(-.41,.172),(-.497,.230),(-.594,.257)]

def disk(d,xy,z,r,h,mat,b=.008):
    d.lathe((*xy,z),[(.001,0),(r-b*.6,0),(r,b*.58),(r,h-b*.56),(r-b,h),(.0001,h)],mat,segments=96)

def movement(d,p):
    wheel(d,-.35,.20,.187,.359,56,26,h=.025,spokes=5)
    wheel(d,.21,.34,.189,.238,42,8,h=.026,spokes=6)
    wheel(d,.38,-.12,.184,.258,40,8,h=.028,spokes=5)
    wheel(d,.075,-.083,.192,.152,19,8,h=.017,spokes=4)
    plate(d,TRAIN,.21,.267,15,bevel=.012)
    c=np.array([-.28,-.32])
    # Central post and rim form the two heights of the balance assembly.
    disk(d,c,.18,.062,.064,5)
    d.lathe((*c,.217),[(.266,0),(.304,0),(.315,.011),(.314,.035),
                        (.308,.045),(.275,.045),(.267,.037),(.266,0)],8)
    for a in [.34,2.434,4.529]:
        xy=c+np.array([cos(a),sin(a)])*np.array([[.028],[.283]])
        d.tube(np.column_stack([xy,[.230,.229]]),.015,8)
    plate(d,BALANCE,.268,.296,16,bevel=.010,res=72)
    plate(d,FINGER,.218,.256,16,bevel=.009,res=72)
    for xy,r in [((.273,-.553),.186),((.584,-.407),.151)]:
        wheel(d,*xy,.267,r,40 if r>.17 else 32,5,h=.027,spokes=6,angle=.33)
        disk(d,xy,.274,r*.85,.021,17)
    gx,gy=p['loose_xy']
    wheel(d,gx,gy,float(cloth_height(gx,gy))+.003,.117,17,8,h=.014,angle=.15)
