"""The Gorge Opens. All folds and cuts are original centimetre-scale meshes."""
from math import sin, cos, pi, exp, sqrt

def lerp(a,b,t): return a+(b-a)*t
def mixcolor(a,b,t):
    return tuple(round(lerp(x,y,t)) for x,y in zip(a,b))
def col(s):
    return tuple(bytes.fromhex(s))
def linear(c):
    v=c/255
    return v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4
def down(p,d): return (p[0],p[1],p[2]-d)

class Scene:
    def __init__(self):
        self.faces=[]
        self.shading_normals={}
    def tri(self,a,b,c,paper,group): self.faces.append((group,paper,a,b,c))
    def quad(self,a,b,c,d,paper,group):
        self.tri(a,b,c,paper,group); self.tri(a,c,d,paper,group)
    def box(self,x0,x1,y0,y1,z0,z1,paper,group):
        low=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)]
        top=[(x,y,z1) for x,y,z in low]
        self.quad(*low,paper,group); self.quad(*top,paper,group)
        for i in range(4):
            j=(i+1)%4
            self.quad(low[i],low[j],top[j],top[i],paper,group)
    def sheet(self,rows,color,edge,thick,group):
        # A folded grid. The reverse has its own surface and exposed cut edge.
        for a,b in zip(rows,rows[1:]):
            for i in range(len(a)-1):
                q=(a[i],a[i+1],b[i+1],b[i])
                self.quad(*q,color,group)
                self.quad(*(down(p,thick) for p in q),color,group)
        perimeter=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0] for r in rows[-2:0:-1]]
        for p,q in zip(perimeter,perimeter[1:]+perimeter[:1]):
            self.quad(p,q,down(q,thick),down(p,thick),edge,group)

BRIDGE_Y=.57
def center(y):
    return .97*sin(.53*y-.55)+.26*y-.25
def water_half(y):
    return .91+.25*cos(.72*y+.3)+.12*sin(1.32*y)
def inside(s,y,t):
    widen=(2.45+.56*sin(y*.83+s*1.36)+.33*cos(y*1.36-s)+.28*s*sin(.52*y))*t
    return center(y)+s*(water_half(y)+widen+.18*sin(1.07*y+3*t+s)*sin(pi*t))
def outer(s,y):
    return s*(10+.43*cos(y*.47+.7*s)-.033*y*y+.28*s*sin(.65*y))
def ridge(s,y,t):
    return (.42+.32*sin(.60*y+s)+.33*cos(.34*y-s))*t
def bankpoint(s,y,u,t,z):
    ins=inside(s,y,t);out=outer(s,y)
    x=lerp(ins,out,u)
    # Three long scored folds run away from the seat of the bridge.
    peak=1-abs(u-.43)/(.43 if u<=.43 else .57)
    h=peak*ridge(s,y,t)+u*.33*t*sin(y*.75+s)
    y=y+u*(.65*s-.48*cos(.74*y+s))+.11*u*u*y
    return (x,y,z+h)
# The two banks are different constructions. On the right a single folded
# envelope grows from the stepped foot into the seat. At the mouth it opens.
HEIGHTS=[.19,.44,.62,1.04,1.56,1.78,2.42,3.00,3.18,3.83,4.18]
YS=[-5.55,-4.72,-3.73,-2.63,-1.52,-.64,.12,1.04,2.44,3.23,4.86,5.90]
Z_RIGHT=[2.06,2.22,2.83,3.66,4.15,4.15,4.18,4.18,4.48,4.58,4.43,4.77]
RIM_SHIFT=[.83,1.12,.96,.37,-.42,.07,0,0,.29,-.46,.25,.58]
def interp(y,ys,vs):
    if y<=ys[0]:return vs[0]
    for j in range(1,len(ys)):
        if y<=ys[j]:return lerp(vs[j-1],vs[j],(y-ys[j-1])/(ys[j]-ys[j-1]))
    return vs[-1]
def lip(y):
    return inside(1,y,1)+interp(y,YS,RIM_SHIFT)
def ink_at(t):
    return mixcolor(col(P['stock']['deep_bank']),col(P['stock']['pale_rim']),t**.86)
def make_banks(sc):
    for side in [-1,1]:
        for i,z in enumerate(HEIGHTS):
            t=i/(len(HEIGHTS)-1)
            if side==1 and z>1.56:continue
            c=ink_at(t)
            rows=[]
            for j in range(57):
                y=lerp(-5.55,5.9,j/56)
                rows.append([bankpoint(side,y,u,t,z) for u in [0,.43,.75,1]])
            sc.sheet(rows,c,mixcolor(c,col('e8efed'),.5),.045,2 if side==-1 else 3)
            prev=0 if i==0 else HEIGHTS[i-1]
            for k in [1,3]:
                for a,b in zip(rows,rows[1:]):
                    p,q=a[k],b[k];dx=side*.1*(-1 if i%2 else 1)
                    dz=z-prev
                    sc.quad(p,q,(q[0]+dx,q[1],q[2]-dz-.1),(p[0]+dx,p[1],p[2]-dz-.1),mixcolor(c,col('445e6a'),.15),2 if side==-1 else 3)
    rows=[]
    ridge_z=[.84,1.1,.96,1.25,.78,.68,.61,1.34,1.56,1.62,1.07,.95]
    # Traversing a row follows the strip from the narrow return at the water,
    # up the cliff to the rim, across two mountain folds, and down the back.
    for i,y in enumerate(YS):
        x=lip(y);z=Z_RIGHT[i];out=outer(1,y)
        toe=inside(1,y,.31)+(.18 if i%3==0 else -.13)
        bend=toe+.57*(x-toe)+(.38 if i%3==1 else -.28)
        rows.append([(toe+.38,y+.08,1.59),(toe,y,1.69),
                     (bend,y+.14*sin(i),lerp(1.69,z,.42)),(x,y,z),
                     (lerp(x,out,.25),y+.24,z+.11),(lerp(x,out,.56),y+.52,z+ridge_z[i]),
                     (out,y+.64,z+.05),(out-.18,y+.64,1.44)])
    first_face=len(sc.faces)
    sc.sheet(rows,col(P['stock']['folded_bank']),col('e0e7e5'),.055,3)
    # Keep the scores sharp. Between two long scores, a stiff free sheet can
    # curl gradually. Its lighting normal changes along the strip, while the
    # actual cut silhouette and every camera/shadow intersection stay exact.
    def normal(a,b,c):
        v=[b[k]-a[k] for k in range(3)]
        w=[c[k]-a[k] for k in range(3)]
        return unit((v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0]))
    def unit(v):
        m=sqrt(sum(x*x for x in v)) or 1
        return tuple(x/m for x in v)
    stride=(len(rows[0])-1)*4
    for lane in [3,4,5]:
        mid=[]
        for a,b in zip(rows,rows[1:]):
            n=normal(a[lane],a[lane+1],b[lane+1])
            m=normal(a[lane],b[lane+1],b[lane])
            mid.append(unit([n[k]+m[k] for k in range(3)]))
        mean=unit([sum(n[k] for n in mid) for k in range(3)])
        ends=[]
        for j in range(len(rows)):
            before=mid[max(0,j-1)]
            after=mid[min(len(mid)-1,j)]
            ends.append(unit([.39*before[k]+.39*after[k]+.22*mean[k] for k in range(3)]))
        for j in range(len(rows)-1):
            face=first_face+j*stride+lane*4
            sc.shading_normals[face]=(ends[j],ends[j],ends[j+1])
            sc.shading_normals[face+1]=(ends[j],ends[j+1],ends[j+1])


def height_on(sc,x,y,groups):
    """Vertical intersection with a paper triangle, including folded surfaces."""
    best=None
    for group,c,a,b,d in sc.faces:
        if group not in groups:continue
        x1,y1=b[0]-a[0],b[1]-a[1]
        x2,y2=d[0]-a[0],d[1]-a[1]
        det=x1*y2-y1*x2
        if abs(det)<1e-10:continue
        dx,dy=x-a[0],y-a[1]
        u,v=(dx*y2-dy*x2)/det,(x1*dy-y1*dx)/det
        if min(u,v)<-.000001 or u+v>1.000001:continue
        h=a[2]+u*(b[2]-a[2])+v*(d[2]-a[2])
        best=h if best is None else max(h,best)
    return best

def ruled_strip(sc,points,w,depth,paper,group):
    """A folded rectangular strip traveling along a sequence of x-z stations."""
    sections=[[(x,y-w/2,z),(x,y+w/2,z)] for x,y,z in points]
    sc.sheet(sections,paper,mixcolor(paper,col('f3c3a4'),.19),depth,group)

def diagonal(sc,x0,z0,x1,z1,y,gauge,depth,paper):
    length=sqrt((x1-x0)**2+(z1-z0)**2)
    dx=-(z1-z0)/length*gauge/2
    dz=(x1-x0)/length*gauge/2
    a=[(x0-dx,y,z0-dz),(x0+dx,y,z0+dz),(x1+dx,y,z1+dz),(x1-dx,y,z1-dz)]
    b=[(x,y+depth,z) for x,y,z in a]
    sc.quad(*a,paper,5);sc.quad(*b,paper,5)
    for i in range(4):
        j=(i+1)%4
        sc.quad(a[i],a[j],b[j],b[i],paper,5)

def bridge_anchors():
    y=BRIDGE_Y
    return inside(-1,y,1)-.90,lip(y)+.91,y

def make_bridge(sc):
    a,b,y=bridge_anchors()
    w=P['bridge']['width']
    c=col(P['stock']['bridge'])
    pale=mixcolor(c,col('ffd6ae'),.38)
    umber=mixcolor(c,col('742b2d'),.40)
    # A level datum above the two stone-colored folded sills. Both bearings
    # sit landward of the cuts. The weighted deck centroid is between them.
    seats=[]
    for x,side in [(a,-1),(b,1)]:
        seats.append(max(height_on(sc,x+dx,y+dy,[2,3]) or 0
                         for dx in [-.48,0,.48] for dy in [-w,0,w]))
    h=max(seats)+.09
    for (x,side),support in zip([(a,-1),(b,1)],seats):
        apron=x+side*.79
        rows=[]
        for xx,half_width,zz in [(x-side*.41,w*.98,h-.015),
                                (x-side*.27,w*1.10,h),(x+side*.33,w*1.10,h),
                                (apron,w*.88,support+.02)]:
            rows.append([(xx,y-half_width,zz),(xx,y+half_width,zz)])
        sc.sheet(rows,col('90a6aa'),col('c2cfcb'),.095,6)
        sc.box(x-.30,x+.30,y-w*.91,y+w*.91,support-.42,h-.045,col('789299'),6)
    n=12
    spans=[lerp(a,b,i/n) for i in range(n+1)]
    def deck(x):
        t=(x-a)/(b-a)
        return h+.055+P['bridge']['crown']*4*t*(1-t)
    # Cut transverse planks across the curved plate; retain narrow dark joints.
    ruled_strip(sc,[(x,y,deck(x)) for x in spans],w,.069,umber,5)
    for i in range(34):
        x0=lerp(a-.19,b+.19,i/34)+.009
        x1=lerp(a-.19,b+.19,(i+1)/34)-.009
        ends=[(x,y,deck(max(a,min(b,x)))+.026) for x in (x0,x1)]
        ruled_strip(sc,ends,w+.03,.026,mixcolor(c,pale,.16+.16*sin(i*2.3)),5)
    for side in (-1,1):
        yy=y+side*w*.5
        spine=[(x,yy,deck(x)+.007) for x in spans]
        ruled_strip(sc,spine,.079,.145,c,5)
        # The railing is cut from one scored strip: tapered stanchions and a
        # folded cap. The alternating diagonals below it work as a shallow truss.
        for j in range(n):
            x0,x1=spans[j],spans[j+1]
            lower0=deck(x0)-.10
            lower1=deck(x1)-.10
            rail0=deck(x0)+.51
            rail1=deck(x1)+.51
            diagonal(sc,x0,lower0,x0,rail0,yy-.023,.066,.046,c)
            diagonal(sc,x0,deck(x0)+(.405 if j%2 else .078),
                        x1,deck(x1)+(.078 if j%2 else .405),yy-.013,.040,.026,pale if side<0 else c)
        diagonal(sc,b,deck(b)-.10,b,deck(b)+.51,yy-.023,.066,.046,c)
        ruled_strip(sc,[(x,yy,deck(x)+.53) for x in spans],.086,.052,pale,5)
        for x in [a,b]:
            # Broad end tabs turn the corner onto the deck at each sill.
            sc.box(x-.047,x+.047,yy-.049,yy+.049,deck(x)-.02,deck(x)+.56,c,5)
            sc.box(x-.058,x+.058,yy-.06,yy+.06,deck(x)+.54,deck(x)+.57,pale,5)

def conifer(sc,x,y,height,angle,paper,variant):
    z=height_on(sc,x,y,[2,3])
    if z is None:return
    # Two slotted silhouettes share a fold at the stem. On each side of that
    # score, clipped limbs cant forward to catch a different amount of light.
    tiers=[(.10,.09),(.23,.202),(.32,.118),(.34,.217),(.49,.113),
           (.51,.185),(.64,.085),(.66,.136),(.77,.061),(.79,.099),(1,.0)]
    for leaf,theta in enumerate([angle,angle+pi*.49]):
        for sign in [-1,1]:
            dx,dy=cos(theta)*sign,sin(theta)*sign
            bx,by=-sin(theta),cos(theta)
            rows=[]
            for i,(level,rad) in enumerate(tiers):
                offset=.013*sin(i*4.1+variant+sign) if i not in (0,len(tiers)-1) else 0
                zz=z+height*(level+offset)
                width=height*rad*(.97+.12*sin(i+variant+leaf+sign))
                spine=(x+.026*level,y+.017*level,zz)
                wing=(spine[0]+dx*width+bx*width*.34,spine[1]+dy*width+by*width*.34,zz-height*rad*.41)
                rows.append([spine,wing])
            c=mixcolor(paper,col('c7d6d0'),.04*(leaf+1))
            sc.sheet(rows,c,mixcolor(c,col('d9e1d7'),.2),.009,7)
    # Glued foot and two flat trunk planes stand in a slit in the slope.
    sc.box(x-.038,x+.038,y-.024,y+.024,z-.025,z+height*.26,col('677b81'),7)

def boulder(sc,x,y,r,h,angle,groups,paper):
    z=height_on(sc,x,y,groups)
    if z is None:return
    low=[];crown=[]
    for i,v in enumerate([.99,.82,1.13,.9,.95,1.04]):
        t=angle+i*pi/3
        low.append((x+r*v*cos(t),y+.68*r*v*sin(t),z-.006))
        crown.append((x+.07*r+r*v*.64*cos(t+.12),y+.52*r*v*sin(t+.12),z+h*(.53+.15*cos(t))))
    tip=(x-.2*r,y+.06*r,z+h)
    for i in range(6):
        j=(i+1)%6
        sc.quad(low[i],low[j],crown[j],crown[i],paper,8)
        sc.tri(crown[i],crown[j],tip,paper,8)

def water_marks(sc):
    # A few letterpress-like, raised slivers split next to emergent river rocks.
    for y,shift,r,rot in [(-3.64,-.35,.27,.36),(-3.41,-.74,.13,1.6),
                          (-1.02,.41,.20,.84),(1.58,-.46,.145,1.76),(3.40,.32,.26,-.6)]:
        x=center(y)+shift*water_half(y)
        boulder(sc,x,y,r,.59*r,rot,[4],col('88a5a7'))
        # An abbreviated upstream bow is drawn beside the rock, followed by
        # a longer slip of paper that rejoins the river's own local tangent.
        slip=1 if shift<0 else -1
        pieces=[(slip,1.20,0.13,1.0,1.0)]
        if r>.19:
            pieces.append((-slip,1.32,.25,.85,.60))
        if r>.25 and shift>-.5:
            pieces.append((slip,1.91,.43,.92,.57))
        for hand,radius,start,end,strength in pieces:
            rows=[]
            for k in range(33):
                u=k/32
                t=lerp(start,end,u)
                theta=-.17+min(1,t*1.62)*pi*.59
                ny=y+r*(radius*cos(theta)-3.7*max(0,t-.47)**1.4)
                nx=x+center(ny)-center(y)+hand*r*(radius*sin(theta)+.70*t*t)
                m=.027*(sin(pi*u)**.77)*strength
                rows.append([(nx-m,ny,.082),(nx+m,ny,.082)])
            for p,q in zip(rows,rows[1:]):
                sc.quad(*p,q[1],q[0],col('acd0ca'),4)

def setting(sc):
    for x,y,h,angle,tone in P['groves']:
        conifer(sc,x,y,h,angle,col(tone),x+y)
    for x,y,r,h,theta in [(-7.91,-3.04,.27,.21,-.6),(-7.53,-3.10,.12,.08,.80),
                          (-5.48,3.64,.31,.21,.55),(-5.27,3.95,.14,.12,-.2),
                          (5.85,-3.16,.32,.19,-.24),(5.51,-2.91,.16,.13,.66),
                          (7.52,2.39,.28,.23,-.67)]:
        boulder(sc,x,y,r,h,theta,[2,3],col('a5b9bb'))
    water_marks(sc)

def make_river(sc):
    rows=[]
    for j in range(65):
        y=lerp(-5.65,5.95,j/64)
        rows.append([(center(y)+s*(water_half(y)+.28),y,.072) for s in [-1,1]])
    sc.sheet(rows,col(P['stock']['river']),col('a6cccd'),.055,4)
    for j,(y,length,shift) in enumerate([(-4.9,1.15,-.3),(-4.6,.8,.1),(-3.1,1.7,.3),(-2.4,.7,.4),(-.3,1.9,-.14),(2.4,1.75,-.30),(3.4,1.12,.38)]):
        line=[]
        for k in range(17):
            t=k/16; yy=y+t*length
            cx=center(yy)+shift*water_half(yy)+.10*sin(t*pi)
            w=.017*sin(pi*t)
            line.append([(cx-w,yy,.078),(cx+w,yy,.078)])
        for a,b in zip(line,line[1:]):sc.quad(*a,b[1],b[0],col('c1dcdb'),4)
def build(params):
    global HEIGHTS, BRIDGE_Y, P
    P=params
    HEIGHTS=P["leaf_heights"]
    BRIDGE_Y=P["bridge"]["station"]
    sc=Scene()
    sc.quad((-250,-250,-.02),(250,-250,-.02),(250,250,-.02),(-250,250,-.02),col(P["stock"]["table"]),1)
    make_river(sc)
    make_banks(sc)
    make_bridge(sc)
    setting(sc)
    return sc
