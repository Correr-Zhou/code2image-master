"""Upper gallery and the entrance beneath it, from the same wall and floor planes."""
from math import sin,cos,pi
from drawing import arch,star,closed
from ornament import flower,leaf,lotus
from figures import person
INK='#4c4844';NAVY='#28485f';GOLD='#dbb36b'
def stile(g,x,top,bottom,width):
    for w,y,h,c in [(width+5,top,4,'#c9ac7b'),(width,top+4,4,'#e1c68f'),(width-4,top+8,bottom-top-12,'#dfc899'),(width+2,bottom-7,4,'#bda179'),(width+6,bottom-3,3,'#e7d4ac')]:
        g.rect(x-w/2,y,w,h,c,INK,.75)
    g.path(f'M{x-2} {top+10}V{bottom-10} M{x+2.5} {top+10}V{bottom-10}','none','#a0886b',.7)

def spandrels(g,x,y,w,h):
    for direction in [1,-1]:
        with g.group(f'translate({x if direction==1 else x+w} {y}) scale({direction} 1)'):
            g.path('M2 40C1 22 17 10 30 16C42 21 32 33 25 27C21 23 26 18 29 22 M10 24Q5 10 18 7T42 6Q49 9 56 4 M20 17Q24 7 35 11','none','#d7b775',.95)
            for u,v,j in [(8,29,40),(12,16,135),(32,17,110),(44,7,82),(18,9,80)]:
                leaf(g,u,v,.34,j,'#8eb49d','#cfba86',False)
            flower(g,6,6,4.8,7,'#d6ae8a','#b27862','#ddbb78')
            lotus(g,30,25,.28,'#c28771','#e0bc77','#dabf97')

def archbay(g,x,front):
    y=22;w=167;h=172
    g.rect(x-5,y-6,w+10,190,front,NAVY,1)
    g.rect(x-2,y-3,w+4,178,'url(#mosaic)',GOLD,.8)
    spandrels(g,x,y,w,h)
    for off,down,c in [(0,0,'#e0b567'),(3.2,3.5,'#2d526a'),(6.3,7,'#e1d1a9'),(10.5,12,'#b89a79'),(14,16,'#684c59')]:
        g.path(arch(x+off,y+down,w-2*off,h-down),c,'#4d4e4f',.62)
    aperture=arch(x+14,y+16,w-28,h-16)
    with g.clip(aperture):
        # Velvet field with a lower dado of geometric inlay, interrupted by the gallery occupant.
        g.rect(x+14,y+17,w-28,h-16,'#72575f')
        g.path(arch(x+31,y+32,w-62,h-31),'#896870','#5e4b53',1.2)
        g.path(arch(x+36,y+38,w-72,h-37),'none','#b39083',.82)
        for u in range(21,158,19):
            for v in range(62,157,23):
                if (u+v)%3: g.path(f'M{x+u} {v}q-4 -1 -2 -4q2 -3 2 -5q0 3 2 5q2 3 -2 4Z','#a78378','none')
        # Recessed curtain drawn up to reveal the gallery, gold tassel and folds.
        g.path(f'M{x+w-45} {y+9}Q{x+w-74} {y+46} {x+w-36} {y+77}Q{x+w-34} {y+103} {x+w-47} {y+144}L{x+w-10} {y+149}V{y+4}Z','#984f4a','#654449',.9)
        g.path(f'M{x+w-48} {y+15}Q{x+w-62} {y+52} {x+w-35} {y+74} M{x+w-31} {y+22}Q{x+w-48} {y+53} {x+w-35} {y+72} M{x+w-35} {y+80}Q{x+w-28} {y+111} {x+w-39} {y+142}','none','#d39870',1)
        g.path(f'M{x+w-40} {y+74}l18 -5 1 3 -19 6Z',GOLD,INK,.65)
        g.path(f'M{x+w-37} {y+77}q-8 10 -5 18l-3 6 6 0 -2 -6','none',GOLD,1.05)
    for z in [0,w]:
        stile(g,x+z,y+71,y+153,10)
    # Rosette voussoirs on the visually important upper curve.
    for dx,dy,a in [(w*.5,4,0),(.26*w,17,-28),(.74*w,17,28),(.095*w,34,-49),(.905*w,34,49)]:
        with g.group(f'translate({x+dx} {y+dy}) rotate({a})'):
            g.poly([(0,-1.5),(2,1.3),(0,3.8),(-2,1.3)],'#a15d50',INK,.45)

def lowerbay(g,x,y,s):
    with g.group(f'translate({x} {y}) scale({s})'):
        g.rect(-8,-4,104,138,'#698d90',INK,1)
        g.rect(-5,-1,98,132,'url(#mosaic)',GOLD,.8)
        g.path(arch(0,5,88,124),'#d6b485',INK,1.2);g.path(arch(5,11,78,119),'#49565a',INK,.85)
        g.path(arch(12,19,65,113),'#ad7751',INK,1)
        with g.clip(arch(12,19,65,113)):
            g.rect(14,21,61,110,'#a27652',INK,1)
            for xx in [15,46]:
                for yy in [30,73,108]:
                    g.rect(xx,yy,27,31,'#b28b61',INK,.85);g.rect(xx+2.5,yy+2.5,22,26,'none','#dbb78a',.65)
                    g.poly(star(xx+13,yy+15,11,6.2,8),'#98714f','#d6b683',.8)
            g.path('M44 21V130','none','#584b3f',1.5)
            g.oval(39,86,1.9,2.4,'#cfad63',INK,.65);g.oval(48,86,1.9,2.4,'#cfad63',INK,.65)

def gallery(g,c,cfg):
    b=c.anchors['gallery'];P=c.p
    with g.group(name='palace-gallery'):
        # Plane of glazed roof tiles and a deep projecting cornice.
        with g.group(c.plane(b,-108,338,'floor')):
            g.rect(0,0,580,131,'#5b989a',INK,1.35)
            for j in range(0,134,13):g.rect(0,j,579,2,'#9cb8ab',INK,.45)
            for j in range(3,581,24):g.path(f'M{j} 0V131','none','#498187',.72)
        with g.group(c.plane(b,20,338,'front')):
            g.rect(0,0,580,338,'#c8ad8f',INK,1.4)
            g.rect(0,196,580,140,'url(#brick)',INK,.85)
            g.rect(0,247,580,88,'url(#dado)',INK,.8)
            for xx in [21,162,303,444]:
                lowerbay(g,xx,217,.89)
            for y,h,co in [(0,14,cfg['palette']['gallery']),(14,6,'#dac38f'),(20,177,'url(#mosaic)')]:
                g.rect(0,y,580,h,co,INK,1)
            for xx in [14,199,384]:archbay(g,xx,cfg['palette']['gallery'])
            for y,h,co in [(-3,4,'#e4cb85'),(1,10,'url(#braid)'),(11,3,'#dcc08a'),(14,5,'#2f7081')]:g.rect(-6,y,594,h,co,INK,.65)
        wx,wy=P(*c.anchors['witness']);person(g,wx,wy,.8*c.zoom,cfg['palette'],True)
        # Fret panels: carved balustrade and a small silk carpet thrown over its far right section.
        with g.group(c.plane(b-11,30,218,'front')):
            g.rect(0,0,594,79,'#cec4a2',INK,1.4)
            g.rect(0,7,594,53,'#918d78',INK,.8)
            for j in range(8):
                xx=6+j*78
                g.rect(xx,10,68,45,'#c4bb96',INK,1.1)
                g.rect(xx+3,13,62,39,'#578585','#687566',1.2)
                for a in range(3):
                    for v in range(2):
                        x=xx+13+a*20;y=23+v*18
                        g.poly(star(x,y,8.8,5.6,8),'#375a65','#e4d3a7',1.15)
                        g.poly(star(x,y,5.2,3.2,8),'none','#99aca0',.6)
            for y,h,co in [(-4,6,'#d7c098'),(2,4,'#eee0bd'),(57,4,'#e3c795'),(61,8,'url(#braid)'),(69,4,'#619393'),(73,5,'#d5ba8c')]:
                g.rect(-3,y,600,h,co,INK,.72)
            for i in range(20):
                xx=3+31*i
                g.path(f'M{xx} 79h21l-2 5 -7 4 -3 9 -4 -11 -5 -2Z','#bb9f79',INK,.66)
            xx=212
            g.path(f'M{xx} -3q24 -2 56 0l3 63q-18 5 -61 1Z','url(#carpet)',INK,1.2)
            g.rect(xx+3,1,49,54,'none','#e7b877',.9)
            for i in range(21):
                y=61+1.5*sin(i*.21);g.path(f'M{xx-1+i*2.9} {y}l.1 4','none','#e5c999',.92)
        # Four explicitly joined risers/treads. Short run leaves a margin at the basin.
        for j in range(4):
            x=b+34-5*j;y=21+j*15; z=26-6*j
            with g.group(c.plane(x,y,z,'floor')):
                g.rect(0,0,571,15,'#dacfaf',INK,.9);g.rect(0,0,571,15,'url(#stone)')
            with g.group(c.plane(x,y+15,z,'front')):
                g.rect(0,0,571,6,'#b79c7f',INK,.75);g.rect(0,0,571,1.8,'#f2dfb7')
            g.poly([P(x,y,z),P(x,y+15,z),P(x,y+15,0),P(x,y,0)],'#b79a79',INK,.65)
