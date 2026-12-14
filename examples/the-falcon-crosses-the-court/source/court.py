"""The enclosing garden court, the octagonal basin and its water."""
from math import sin,cos,pi,hypot
from drawing import closed,arch,star
from geometry import octagon
from ornament import flower,leaf,lotus
from garden import cypress,blossom_tree,sprig,clouds
INK='#554f47'
def sky(g,c,cfg,r):
    with g.group(name='gold-sky-and-distant-garden'):
        g.rect(0,0,1280,720,cfg['palette']['sky'])
        # Small areas of paler leaf and a few burnished flecks remain around the cloud scrolls.
        for _ in range(615):
            x=r.uniform(35,1245);y=r.uniform(37,342);sz=r.uniform(.13,.85)
            g.oval(x,y,sz*1.4,sz,r.choice(['#d3ad6d','#e7c889','#e9cd92']))
        clouds(g,474,79,.85)
        clouds(g,847,135,.62,-1)
        clouds(g,56,94,.68)
        # A low distant orchard tucked *below* the open gold interval of the bird.
        g.path('M-60 295C55 276 129 299 211 284Q303 255 368 277Q399 265 454 274Q511 262 553 269Q605 250 654 268Q703 277 740 263Q786 243 833 261Q889 247 935 267Q989 255 1101 279L1350 287V361H-60Z','#c7b88a','#a39d7b',.88)
        g.path('M0 312C102 273 194 314 300 293Q375 278 411 294Q448 302 525 287Q582 274 623 292Q675 304 733 289Q780 263 866 281Q920 264 992 278L1280 294V345H0Z','#a9ac85','#8e997e',.74)
        for x in [12,26,412,427,438,733,745,761,779,811,825,830]:
            y=296+r.uniform(-3,5);h=r.uniform(12,25)
            with g.group(f'translate({x} {y}) scale({r.uniform(.25,.44)} {h/70})'):
                g.path('M-3 0Q-4 -7 -7 -14Q-15 -24 -8 -41Q-2 -58 0 -71Q2 -59 7 -48Q15 -30 10 -19Q8 -8 2 -5V0Z','#748e78','#737f68',1)
        for _ in range(90):
            x=r.uniform(40,921);y=r.uniform(292,305)
            g.path(f'M{x} {y}q1 -2 3 -2.5','none','#98a183',.5)
def rear_wall(g,c):
    with g.group(c.plane(-1100,-190,32,'front'),'rear-garden-sill'):
        g.rect(0,0,3040,33,'#cbb494',INK,1)
        g.rect(0,5,3040,21,'#d6bea0')
        for i in range(42):
            x=i*75+3
            g.rect(x,8,69,14,'none','#b29a7f',.73)
            g.path(f'M{x+11} 15q13 -3 23 0t22 0','none','#c2a98d',.62)
        g.rect(0,-2,3040,3,'#e4d2ad',INK,.65);g.rect(0,2,3040,3,'#baa582')
        g.rect(0,28,3040,4,'#93a795',INK,.55)
def garden(g,c,cfg,r):
    P=c.p
    with g.group(name='raised-orchard'):
        # Distant cypresses are behind the raised bed; the bases are concealed by its back edge.
        for i,(x,y,z,h,wid) in enumerate([(-115,-142,38,248,72),(4,-105,42,302,83),(119,-121,40,230,71),(214,-155,36,167,51)]):
            xx,yy=P(x,y,z);cypress(g,r,xx,yy,h*c.zoom,wid*c.zoom,['#447562','#315e57','#477564','#477665'][i])
        bed=[(-700,-190),(110,-190),(110,112),(-700,112)]
        bedpath=closed([P(x,y,94) for x,y in bed]);g.path(bedpath,cfg['palette']['garden'],'#665e46',1.05)
        with g.clip(bedpath):
            for _ in range(250):
                x=r.uniform(34,374);y=r.uniform(210,370);s=r.uniform(.38,1)
                g.path(f'M{x} {y}q{-1.9*s} {-3*s} {-3*s} {-3.5*s}m{3*s} {3.5*s}q{.7*s} {-4*s} {2.2*s} {-5*s}','none',r.choice(['#647e60','#adb28a','#b4b28a']),.68)
        # Plant in depth order along the surface, never across its front lip.
        planted=[(-47,-170,.87,0),(66,-168,.53,1),(-25,-101,.8,1),(38,-57,.73,0),(-107,3,.71,0),(59,53,.87,1),(99,103,.53,2),(-56,62,1.05,0),(16,101,.77,1)]
        for X,Y,s,kind in planted[:3]:
            xx,yy=P(X,Y,94);sprig(g,r,xx,yy,s,kind)
        xx,yy=P(79,-93,94);blossom_tree(g,r,xx,yy,.95*c.zoom)
        for X,Y,s,kind in planted[3:]:
            xx,yy=P(X,Y,94);sprig(g,r,xx,yy,s,kind)
        for typ,xx,yy,L in [('return',110,-190,302),('front',-690,112,800)]:
            with g.group(c.plane(xx,yy,97,typ)):
                g.rect(0,0,L,97,cfg['palette']['parapet'],INK,1.2)
                g.rect(0,12,L,67,'url(#brick)','none')
                for i in range(5 if typ=='return' else 9):
                    x=7+i*(60 if typ=='return' else 94);w=47 if typ=='return' else 75
                    g.path(arch(x,17,w,51),'#d8af97','#a7836e',.82)
                    g.path(arch(x+2.8,20,w-5.6,47),'none','#e9c6a6',.75)
                    with g.group(f'translate({x+w/2} 59)'):
                        g.path('M0 1Q1 -10 -6 -16M0 -6Q4 -15 9 -17M-2 -9Q-4 -19 -2 -24','none','#a99172',.8)
                        lotus(g,-1,-19,.24,'#bf9a80','#af8f74','#dcc0a0')
                for y,h,col in [(0,5,'#234d66'),(5,3,'#d9c08b'),(8,3,'#84a29a'),(74,3,'#e3c49a'),(77,12,'url(#dado)'),(89,4,'#345e6c'),(93,4,'#bc967c')]:
                    g.rect(0,y,L,h,col,INK,.58)
def paving(g,c,cfg,r):
    with g.group(c.plane(-1100,-190,0,'floor'),'paved-court'):
        g.rect(0,0,3570,1800,cfg['palette']['paving'])
        g.rect(0,0,3570,1800,'url(#paving)')
        for j in range(250):
            x=r.uniform(650,3100);y=r.uniform(0,1200);s=r.uniform(2,8)
            g.path(f'M{x} {y}q{s} -2 {s+2} .3t{s+5} .8','none','#c5b092',.64)
def fish(g,x,y,size,angle,col):
    with g.group(f'translate({x} {y}) rotate({angle}) scale({size})'):
        g.path('M-9 0Q-2 -9 11 -4Q18 -1 13 3Q4 7 -8 2Q-13 6 -16 5Q-13 0 -17 -4Q-12 -4 -9 0Z',col,'#4e7774',.7)
        g.path('M-3 -3Q0 -8 6 -7L7 -5 M2 2L-2 6Q3 7 7 3','#aca979','#507672',.55)
        g.path('M9 -3Q7 0 10 3 M-6 1Q-1 0 4 1','none','#647e70',.7)
        g.oval(12,-1.2,.9,.9,'#3d5c58')
def basin(g,c,cfg,r):
    P=c.p;box=c.anchors['pool'];x,y,X,Y=box
    with g.group(name='octagonal-basin'):
        # Outer vertical edge, projected coping plane, tiled inset and recessed water line.
        verts=octagon(box)
        g.poly([P(u,v,0) for u,v in verts],'#a29483',INK,1.25)
        for a,b in zip(verts,verts[1:]+verts[:1]):
            g.poly([P(*a,0),P(*b,0),P(*b,11),P(*a,11)],'#bd9f83',INK,1)
        with g.group(c.plane(0,0,11,'floor')):
            land=closed(verts);g.path(land,'#e8d8b3',INK,1.6);g.path(land,'url(#stone)','none')
            for t,col,w in [(3,'#8c816e',1.7),(6,'#f3e5c6',2),(10,'#376475',5.2),(14,'#cfb982',2.1),(18,'#477779',2.3)]:
                g.path(closed(octagon(box,t)),'none',col,w)
            outer=octagon(box,10)
            for a,b in zip(outer,outer[1:]+outer[:1]):
                dx=b[0]-a[0];dy=b[1]-a[1];n=max(1,int(hypot(dx,dy)/15))
                for j in range(n):
                    t=(j+.5)/n;xx=a[0]+dx*t;yy=a[1]+dy*t;g.oval(xx,yy,1.3,1.3,'#e4c47f')
            g.path(closed(octagon(box,20)),'#557b79',INK,1.1)
        waterShape=closed([P(u,v,5) for u,v in octagon(box,24)])
        g.path(waterShape,cfg['palette']['water'],'#497775',1)
        with g.clip(waterShape):
            # Long ripples open and close, travelling along contours in the tilted water plane.
            with g.group(c.plane(0,0,5,'floor')):
                for j in range(58):
                    u=r.uniform(x+13,X-21);v=r.uniform(y+11,Y-9);L=r.uniform(12,88)
                    d=f'M{u} {v}c{L*.31} -8 {L*.52} 8 {L*.8} 1q{L*.21} -4 {L*.36} 0'
                    g.path(d,'none',r.choice(['#61a4a1','#77b1a8','#468f94','#68a8a3']),r.uniform(.95,2.7))
                for j in range(13):
                    xx=r.uniform(x+29,X-81);yy=r.uniform(y+32,Y-25)
                    g.path(f'M{xx} {yy}q13 4 27 -1t29 -1q9 2 16 0','none','#a3c7b4',1.8)
                # Small overlapping waves return from the entrance to a tiled runnel.
                for j in range(4):
                    rx=15+j*17;g.path(f'M{X-94-rx} {y+21}a{rx} {rx*.8} 0 0 0 {rx*1.8} {rx*.23}','none','#b9ceaf',1.5)
            for xx,yy,s,a,col in [(x+140,y+109,.81,13,'#c29c6d'),(x+178,y+139,.61,-21,'#d6b87c'),(X-156,Y-95,.88,-154,'#d0ac70')]:
                ax,ay=P(xx,yy,4);fish(g,ax,ay,s,a,col)
        # Spout nestles into the inner coping; fine silver threads meet the ripple cluster.
        ux,uy=P(X-94,y+15,12)
        with g.group(f'translate({ux} {uy})'):
            g.path('M-8 -2l5 -4 11 0 2 4 -7 4Z','#9a8d64',INK,.75);g.oval(2,0,3.5,1.6,'#536c65',INK,.5)
            g.path('M1 1q2 5 -2 8 M3 1q2 4 -1 7','none','#d2ded0',1.1)
