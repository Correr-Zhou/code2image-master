"""Garden painting – cypress sprays, flowering apricot, low planting, and cloud collars."""
from math import sin,cos,pi,hypot
from ornament import leaf, flower
from drawing import closed

def cubic(p,t):
    a,b,c,d=p;return tuple((1-t)**3*a[k]+3*t*(1-t)**2*b[k]+3*t*t*(1-t)*c[k]+t**3*d[k] for k in (0,1))
def twig(g,r,x,y,X,Y,w,bloom=True):
    dx=X-x;dy=Y-y;n=hypot(dx,dy)
    bow=r.uniform(-.18,.18)*n
    m=(x+dx*.5-dy*bow/n,y+dy*.5+dx*bow/n)
    g.path(f'M{x} {y}Q{m[0]} {m[1]} {X} {Y}Q{m[0]+w*.15} {m[1]+w*.3} {x+w*.7} {y+w*.5}Z','#66503e','#534739',.42)
    if bloom:
        for j in range(r.randint(3,6)):
            t=(j+r.uniform(.25,.85))/6
            u=(1-t)**2*x+2*t*(1-t)*m[0]+t*t*X;v=(1-t)**2*y+2*t*(1-t)*m[1]+t*t*Y
            side=(-1)**j;xx=u+r.uniform(3,9)*side;yy=v-r.uniform(3,11)
            g.path(f'M{u} {v}Q{xx} {v-4} {xx} {yy}','none','#79604a',.6)
            if j%3==0:leaf(g,xx,yy,r.uniform(.29,.45),r.uniform(-100,120),'#809771','#536957',False)
            flower(g,xx,yy,r.uniform(2.3,4.3),5,r.choice(['#f2c9b7','#f4dbc8','#d99d91','#efb3a9']),'#c18074','#996e62',r.uniform(0,70))
            if j%2==0:g.oval(xx+2,yy-3,1.75,2.1,'#ce9287','#8e6c60',.43)

def blossom_tree(g,r,x,y,scale):
    with g.group(f'translate({x} {y}) scale({scale})','apricot-in-blossom'):
        # Tapered limbs change direction around the old fork rather than radiating from one point.
        limbs=[
            ((-8,0),(26,-40),(-16,-64),(6,-99),11,4.8),
            ((5,-91),(7,-122),(55,-116),(63,-148),6.7,2.2),
            ((4,-94),(-17,-135),(21,-146),(8,-184),6.2,2),
            ((46,-126),(79,-143),(100,-124),(126,-158),4.6,1.5),
            ((62,-147),(72,-173),(98,-172),(111,-191),3.3,1.1),
            ((7,-162),(-8,-178),(-24,-166),(-41,-203),3.5,1.2),
            ((3,-93),(-38,-107),(-42,-132),(-78,-143),5.3,1.7),
            ((-42,-125),(-53,-145),(-36,-155),(-58,-179),3.2,1),
            ((-4,-59),(-19,-93),(-70,-87),(-94,-112),4.4,1.2),
            ((13,-128),(35,-145),(29,-176),(48,-200),3.6,1.2),
            ((99,-139),(125,-138),(142,-145),(161,-163),2.6,.7)]
        for p0,p1,p2,p3,w,W in limbs:
            pts=[];L=[];R=[]
            for j in range(31):
                t=j/30;u,v=cubic((p0,p1,p2,p3),t);v1=cubic((p0,p1,p2,p3),min(1,t+.01));v0=cubic((p0,p1,p2,p3),max(0,t-.01));dx,dy=v1[0]-v0[0],v1[1]-v0[1];ln=hypot(dx,dy);sz=(w*(1-t)+W*t)*.7
                L.append((u-dy/ln*sz,v+dx/ln*sz));R.append((u+dy/ln*sz,v-dx/ln*sz))
            g.poly(L+list(reversed(R)),'#79624b','#504637',.85)
            g.path('M'+' '.join(f'{u:.2f} {v:.2f}' for u,v in L[3:-2]),'none','#aa8c66',1.05)
        for px,py,angle,w in [(4,-94,13,8),(-3,-60,-13,5),(46,-126,45,3.7),(14,-127,26,4),(100,-138,76,2.8)]:
            with g.group(f'translate({px} {py}) rotate({angle}) scale({w/7})'):
                g.path('M-4.5 9Q-4 4 -7 1Q-4 2 -4 -8L2 -9Q1 -2 4 -5Q-.5 2 1 8Z','#79624b','none')
                g.path('M-2 6Q-2 -1 -3 -4','none','#9f8462',.7)
        for idx,(p0,p1,p2,p3,w,W) in enumerate(limbs[1:]):
            for j in range(4):
                t=r.uniform(.23,.37)+j*.19;x0,y0=cubic((p0,p1,p2,p3),t)
                sign=-1 if p3[0]<0 else 1
                a=-pi/2+sign*(.28+.68*(j%2))+r.uniform(-.4,.4)
                ll=r.uniform(16,30);X=x0+cos(a)*ll;Y=y0+sin(a)*ll
                twig(g,r,x0,y0,X,Y,1.85)
                if j%2==0:twig(g,r,X,Y,X+sign*r.uniform(6,13),Y-r.uniform(8,17),.8)
            twig(g,r,*p3,p3[0]+r.uniform(-10,13),p3[1]-r.uniform(9,18),.8)
        g.path('M-6 -21Q-3 -9 -8 -5Q-13 -1 -12 2Q-17 5 -27 6Q-20 8 -11 5Q-5 0 -3 1Q-4 4 -10 9Q-4 9 1 3Q3 0 8 0Q13 3 17 2Q10 0 7 -4Q1 -5 4 -19Z','#79624b','none')
        g.path('M-5 -18Q-2 -7 -10 -2T-25 6M1 -10Q-1 -2 6 -1T16 2 M-2 1Q-5 7 -10 9','none','#584836',.8)
        for xx,yy in [(-11,3),(-8,5),(7,1),(13,4),(-21,7),(5,-2)]:
            g.path(f'M{xx-4} {yy+2}q3 -1 3 -6q2 2 1.4 5q4 -4 6 -4q-2 4 -6 6Z','#607a57','none')
        for _ in range(13):
            xx=r.uniform(-22,15);yy=r.uniform(-1,4)
            g.path(f'M{xx} {yy}q2 -4 4.3 -5.4','none','#4f7058',.8)
def cypress(g,r,x,y,height,wide,base='#285f57',key=None):
    with g.group(f'translate({x} {y}) scale({wide/62} {height/240})',key or ''):
        silhouette='M-5 0Q-3 -8 -12 -14Q-29 -23 -29 -55Q-34 -68 -28 -94Q-30 -110 -22 -135Q-19 -163 -9 -193Q-4 -211 0 -232Q3 -242 6 -249Q4 -226 11 -210Q17 -192 15 -182Q26 -149 24 -136Q31 -117 28 -102Q40 -73 33 -53Q34 -24 15 -12Q5 -6 6 0Z'
        g.path(silhouette,base,'#3e514b',.95)
        with g.clip(silhouette):
            for _ in range(245):
                yy=r.uniform(-237,-10);xx=r.uniform(-31,31);ln=r.uniform(4,15);di=1 if xx>2 else -1
                g.path(f'M{xx} {yy}q{di*ln*.45} {-ln*.3} {di*ln*.58} {-ln}','none',r.choice(['#57816b','#62907b','#407469','#2e544e','#79977b']),r.uniform(.54,1.12))
            g.path('M-1 -5Q4 -65 1 -88T3 -205 M1 -26Q20 -44 22 -68 M1 -46Q-15 -63 -20 -89 M2 -85Q16 -98 18 -122 M1 -112Q-11 -134 -10 -151','none','#96a481',1.15)
def sprig(g,r,x,y,s,kind):
    with g.group(f'translate({x} {y}) scale({s})'):
        for j in range(r.randint(3,6)):
            X=r.uniform(-14,13);Y=-r.uniform(14,36);u=X*.3
            g.path(f'M0 0Q{u} {Y*.75} {X} {Y}','none','#546d52',1.05)
            leaf(g,X*.53,Y*.63,.47,r.choice([-39,46]),'#6d8661','#4e6c52')
            if kind==0:
                g.path(f'M{X} {Y}q-7 -3 -6 -10q4 1 5 4l2 -8 2 7 4 -5q1 9 -7 12Z','#bb6255','#785344',.6)
            elif kind==1:flower(g,X,Y,3.9,6,'#ebd3a4','#b6774d','#8d7e62',j*18)
            else:leaf(g,X,Y,.52,r.uniform(20,160),'#629279','#4f7763')
def clouds(g,x,y,s,flip=1):
    # Interlocking convex lobes and a long turned-back streamer.
    with g.group(f'translate({x} {y}) scale({s*flip} {s})'):
        g.path('M-73 10C-48 11 -40 5 -31 -6Q-23 -16 -14 -11Q-9 -25 3 -23Q13 -22 13 -15Q23 -22 31 -16Q40 -10 37 -5Q47 -8 51 -3Q55 2 49 5Q75 5 96 -9Q86 5 64 9Q47 12 28 7Q18 5 13 11Q6 19 -7 15Q-18 14 -22 9Q-32 14 -40 12Q-51 10 -73 10Z','#ecd294','#bf9c64',1)
        g.path('M-54 9Q-35 8 -25 -4Q-19 -11 -12 -6Q-5 -18 2 -17Q10 -16 8 -11Q3 -10 4 -6Q12 -10 20 -9Q28 -8 27 -3Q23 -4 20 -1Q33 -1 38 3Q51 9 70 5 M-32 9Q-23 5 -15 8T1 10Q7 5 13 5','none','#f7e1ad',1.6)
