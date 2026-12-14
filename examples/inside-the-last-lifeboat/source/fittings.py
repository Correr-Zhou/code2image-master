"""Connected cabin, seats and occupants. Functions use the native projection helpers."""
import math
def two_link(root,target,pole,lengths):
    d=[b-a for a,b in zip(root,target)];r=math.sqrt(sum(a*a for a in d));u=[a/r for a in d]
    p=[b-a for a,b in zip(root,pole)];k=sum(a*b for a,b in zip(p,u));p=[a-k*b for a,b in zip(p,u)]
    norm=math.sqrt(sum(a*a for a in p));r=min(r,sum(lengths)-.00001)
    k=(lengths[0]**2-lengths[1]**2+r*r)/(2*r);h=math.sqrt(max(0,lengths[0]**2-k*k))
    return [root[i]+u[i]*k+p[i]*h/norm for i in range(3)]
def traveler(v,x,base,formal=False):
    from draw import poly,circ,line,path,xy,mix
    # Small occupied rear-facing seat. Boot soles, seat pan and lap determine endpoints.
    def pt(p):return v((x+p[0],p[1],p[2]+base))
    def limb(a,k,b,ra,rk,rb,col):
        t='';pix=[pt(i) for i in (a,k,b)]
        for (p,q,r,s) in zip(pix,pix[1:],(ra,rk),(rk,rb)):
            dx,dy=q[0]-p[0],q[1]-p[1];di=math.hypot(dx,dy);n=(-dy/di,dx/di)
            t+=poly([(p[0]+r*n[0],p[1]+r*n[1]),(q[0]+s*n[0],q[1]+s*n[1]),(q[0]-s*n[0],q[1]-s*n[1]),(p[0]-r*n[0],p[1]-r*n[1])],col)
        return t+circ(*pix[1],rk,col)
    def shape(points,col):return poly([pt(i) for i in points],col)
    out=''
    for side in [-1,1]:
        hip=(side*.105,-.22,.04);foot=(side*.155,.57,-.47);k=two_link(hip,foot,(side*.45,1.4,.35),(.44,.46))
        out+=limb(hip,k,foot,7.1,6.5,4.3,'#253b43' if side==-1 else '#314a51')
        f=pt(foot);out+=line([f,(f[0]+side*3.7,f[1]+1.2)],'#1b3038',6)
    out+=shape([(-.15,-.25,.00),(-.22,-.35,.40),(-.17,-.35,.53),(.16,-.35,.54),(.22,-.34,.40),(.15,-.23,.01)],'#c9643d')
    hx,hy=pt((0,-.33,.72));out+=circ(hx,hy,8.4,'#e5b083')+path(f'M{hx-8} {hy}q-2 -13 8 -13q10 0 9 13q-5 -4 -17 0Z','#2d4449')
    for side in [-1,1]:
        a=(side*.18,-.28,.49);w=(side*.07,.24,.21);k=two_link(a,w,(side*.60,.0,0),(.31,.33))
        out+=limb(a,k,w,5.7,5.1,3.1,'#a45136' if side==-1 else '#e08248')
        out+=circ(*pt(w),3.1,'#dca575')
    if formal:
        out+=shape([(-.16,-.30,.48),(-.10,-.30,.50),(.13,-.25,.03),(.09,-.25,.0)],'#51453d')
    return out
def additions(v,rev,detail):
    from draw import cub,tr,plane,ran,circ
    s=''
    # Portal between wet boarding vestibule and the outfitted seating bay.
    for x in [-2.03]:
        s+=cub(v,x,-.64,-.05,.12,.75,1.94,('#8a4b30','#bc7846','#f1bc77'))
        s+=cub(v,x,-.64,1.65,.12,1.45,.23,('#8a4b30','#ad673c','#e6ae6e'))
    s+=traveler(v,-.10, .54,detail)
    return s
