"""Peregrine, seen banked into its stroke. Individual remiges build the two wing fans."""
from math import sin,pi,hypot
from drawing import closed
EDGE='#403e3e'
def feather(g,root,tip,width,bow,color,barring,edge=EDGE):
    x,y=root; X,Y=tip;dx,dy=X-x,Y-y
    length=hypot(dx,dy);nx,ny=-dy/length,dx/length
    def p(t,n=0):
        off=sin(pi*t)*bow+n
        return x+t*dx+nx*off,y+t*dy+ny*off
    def w(t):return width*(sin(pi*t)**.72)*(1-.23*t)
    ns=20
    shape=closed([p(i/ns,w(i/ns)) for i in range(ns+1)]+[p(i/ns,-w(i/ns)*.72) for i in range(ns-1,-1,-1)])
    g.path(shape,color,edge,.67)
    with g.clip(shape):
        for j in range(3 if length<45 else 6):
            t=.24+j*.102
            a,b,c,d=p(t,-width),p(t+.06,.3),p(t-.004,width),p(t-.03,width)
            e,f=p(t+.025,0),p(t-.034,-width)
            g.path(f'M{a[0]} {a[1]}L{b[0]} {b[1]} {c[0]} {c[1]} {d[0]} {d[1]} {e[0]} {e[1]} {f[0]} {f[1]}Z',barring,'none')
    g.path('M'+' '.join(f'{X:.2f} {Y:.2f}' for X,Y in [p(i/15) for i in range(2,15)]),'none','#c6b594',.44)

def covert(g,x,y,length,width,angle,base,edge,rim):
    # Imbricated smaller feathers on the wing joint. A soft pale band follows each free edge.
    with g.group(f'translate({x} {y}) rotate({angle})'):
        g.path(f'M{-width*.60} 0Q{-width} {length*.5} {-width*.47} {length*.82}Q0 {length*1.06} {width*.63} {length*.89}Q{width*1.08} {length*.54} {width*.56} 0Z',base,'none')
        g.path(f'M{-width*.73} {length*.46}Q{-width*.49} {length*.95} {width*.43} {length*.94}Q{width*.76} {length*.84} {width*.79} {length*.66}','none',edge,.61)
        g.path(f'M{-width*.65} {length*.55}Q{-width*.37} {length*.87} {width*.40} {length*.84}','none',rim,.70)
        g.path(f'M0 {length*.14}Q{width*.05} {length*.48} {width*.24} {length*.70}','none',rim,.43)

def bird(g,x,y,scale):
    with g.group(f'translate({x} {y}) rotate(2) scale({scale})','falcon'):
        # The further wing is seen foreshortened across its slate upper surface.
        g.path('M-9 1Q-37 -16 -55 -48Q-73 -83 -86 -106Q-46 -90 -26 -58Q-6 -30 17 -11Z','#5e6b70',EDGE,1.35)
        for j in range(8):
            feather(g,(-5+j*1.65,-11-j*.43),(-86+4.6*j,-106+7.0*j),3.1+j*.53,-7+j*.67,
                    ['#455364','#586471','#626e74','#747b7a'][min(j//2,3)],'#354759')
        g.path('M12 -11C-7 -29 -13 -47 -32 -60Q-34 -53 -28 -44Q-25 -37 -22 -34Q-25 -35 -29 -39C-25 -29 -12 -7 1 -5Z','#728088',EDGE,.9)
        for n in range(3):
            for j in reversed(range(6-n)):
                covert(g,-20+j*4.4-n*3.1,-43+j*5.35+n*4.8,10.2+n,2.8,144,'#727e83' if n==1 else '#62717a','#3b505a','#a5ada3')
        # The barred tail is splayed a little by the bank.
        g.path('M-9 -3Q-40 8 -80 18Q-83 21 -78 22L-75 24 -78 26Q-76 29 -72 29L-74 31Q-69 34 -63 32Q-66 36 -61 36Q-27 22 -5 10Z','#9e8f77',EDGE,.9)
        for j in range(5):
            feather(g,(-8,1+j*1.6),(-81+j*4.0,20+j*3.55),4.55,-.7,'#a69376' if j%2 else '#948572','#575556')
        # Yellow anklets and a pair of thin leather jesses coming loose in the wind.
        g.path('M-4 9C-13 21 -33 18 -43 26C-53 35 -62 48 -83 43C-96 40 -101 42 -105 46','none','#8e5836',1.4)
        g.path('M2 11C-3 22 -18 26 -26 29S-47 30 -54 41Q-62 54 -72 52','none','#ad7141',1)
        for xx,yy in [(-7,11),(1,13)]:
            g.path(f'M{xx+4} {yy-3}q-1 6 -6 8q-3 1 -2 -2l4 -4 -6 2q-4 0 -2 -2l7 -4Z','#d3a351',EDGE,.7)
        g.path('M-41 11C-31 5 -23 0 -15 -6Q-1 -13 12 -14C18 -16 19 -26 31 -28Q44 -30 49 -20Q53 -16 51 -12Q44 -8 37 -6C24 4 16 12 -3 14Q-21 17 -41 11Z','#bca68a',EDGE,1.25)
        g.path('M-30 10Q-14 -4 7 -10Q15 -11 24 -20L32 -18Q24 1 6 8Q-10 14 -30 10Z','#6a7378','none')
        g.path('M-14 12Q7 8 18 -7Q23 -13 26 -20Q36 -28 47 -19Q49 -15 46 -12Q36 -10 30 -4Q11 16 -14 12Z','#efddbb',EDGE,.65)
        for i in range(7):
            for k in range(3):
                xx=7+i*3.1-k*3.9;yy=8-i*2.3+k*.4
                g.path(f'M{xx} {yy}q1.3 1.8 3 .5','none','#816e5e',.8)
        # Head and the malar stripe of the peregrine.
        g.path('M20 -16Q20 -26 30 -29Q43 -31 49 -22L49 -17Q44 -21 40 -20Q36 -18 37 -12L36 -6Q29 -6 28 -16Q25 -18 20 -16Z','#374859',EDGE,.8)
        g.path('M29 -23Q35 -27 43 -24','none','#7e8b89',1.35)
        g.path('M42 -20Q47 -23 52 -18L54 -15 47 -15 42 -16Z','#dcb558',EDGE,.6)
        g.path('M50 -18Q60 -17 55 -8Q55 -13 48 -14Z','#484b4d',EDGE,.7)
        g.oval(42.3,-20.1,3.3,2.75,'#d9ac53','#3d4041',.65);g.oval(42.8,-20.1,1.9,2,'#202724');g.oval(43.2,-20.8,.67,.67,'#fbefd0');g.oval(49.2,-17,.8,.48,EDGE)
        # A long pointed near wing with visible trailing vanes, secondary coverts and scalloped wrist.
        g.path('M10 -7Q24 -1 9 16Q-1 33 -29 48Q-53 60 -82 90Q-72 64 -54 40Q-39 10 -11 0Z','#ad9e88',EDGE,1.35)
        for j in range(10):
            tx=-82+3.4*j+.14*j*j;ty=92-6.6*j+.055*j*j
            feather(g,(1+j*.72,1+j*.47),(tx,ty),3.4+j*.43,-6.8+j*.56,
                    ['#4a5965','#5a646c','#6e7375','#938a7c','#ad9f8a'][j//2], '#414e57' if j<5 else '#665f5b')
        g.path('M12 -7Q20 1 11 15Q7 19 -1 22Q-14 32 -30 42Q-32 37 -23 25Q-36 32 -44 41Q-34 20 -18 8Q-5 -4 12 -7Z','#c3b398',EDGE,1)
        for row in range(3):
            for j in reversed(range(7-row)):
                xc=8-j*4.75-row*3.55;yc=-4+j*2.65+row*4.55
                covert(g,xc,yc,11.1+1.1*row-j*.13,2.65+row*.2,43,
                       ['#b5a893','#c6b79c','#b9aa90'][row],'#655f56','#e6cfaa')
        g.path('M-42 40Q-22 12 7 -4','none','#ddc5a3',.83)
