"""Equipment at the edge of the action and a court service laid beside the water."""
from math import sin,pi,cos
from ornament import flower,leaf,lotus
EDGE='#574f46'

def perch(g,x,y,s):
    with g.group(f'translate({x} {y}) scale({s})','empty-perch'):
        g.path('M-17 0Q-4 -3 19 0L21 2Q1 4 -21 2Z','#bba589','none')
        g.path('M-4 -21Q-3 -9 -9 -5L-19 -3 -21 0Q-13 1 -2 -2Q6 1 16 0L21 0Q21 -3 15 -4L6 -7Q4 -10 4 -21Z','#97734f',EDGE,.8)
        g.path('M-4 -46Q-2 -36 -4 -30Q-5 -27 -3 -25L-4 -18Q0 -15 5 -19L4 -24Q7 -29 4 -32Q3 -40 5 -45Z','#b88f59',EDGE,.8)
        for yy in [-43,-37,-28,-19]:g.oval(0,yy,5.5,1.4,'#c9a779',EDGE,.55)
        g.path('M-17 -53Q-3 -60 16 -54L17 -47Q4 -38 -18 -46Z','#537b74',EDGE,1)
        g.oval(-.5,-53,17,5.4,'#86a08b',EDGE,.9)
        for j in range(7):g.path(f'M{-13+j*4} -54l4 -2','none','#c7c2a0',.72)
        g.path('M-16 -48Q0 -43 15 -49','none','#caa871',1.15)
        g.oval(5,-31,3.3,3.9,'none','#b29759',1.4)
        g.path('M7 -29C17 -25 20 -16 13 -12Q7 -10 7 -19Q7 -24 12 -22','none','#826745',1.2)
        # A stitched leather falcon hood with a plume, hung on the perch.
        g.path('M10 -20Q8 -27 14 -29Q21 -30 25 -23Q26 -19 23 -16Q18 -14 12 -17L10 -13Z','#a45e45',EDGE,.8)
        g.path('M13 -26Q19 -25 19 -16 M16 -29Q15 -31 18 -34Q24 -42 24 -38Q24 -32 19 -29','none','#705a40',1)
        g.path('M24 -20l4 2 -5 2Z','#e0bf84',EDGE,.6)

def service(g,c):
    # A narrow woven cloth occupies the limestone beside the forward corner of the basin.
    with g.group(name='rosewater-service'):
        with g.group(c.plane(982,397,1,'floor')):
            g.rect(0,0,200,120,'#9e806b',EDGE,1.3);g.rect(2,2,196,116,'#9ba598','#5d7f76',2.1)
            g.rect(7,6,186,108,'url(#celadon-weave)','#e2c99b',1.5)
            g.rect(16,15,168,90,'#8e9f90','#b3b397',1.35)
            for y in [4,116]:g.path(f'M2 {y}H197','none','#e1c99e',1)
            for i in range(38):
                for xx,sg in [(0,-1),(200,1)]:g.path(f'M{xx} {1+i*3.15}l{sg*(5+1.5*sin(i))} .7','none','#b19d7f',1.2)
            for x in [24,175]:
                for y in [24,93]:flower(g,x,y,6.2,8,'#c1b995','#927f69','#869178')
        x,y=c.p(1081,426,1)
        with g.group(f'translate({x} {y}) scale(.85)'):
            # Copper rosewater ewer, blue enamel shoulder, pierced handle, hinged foot and pointed lid.
            g.path('M7 -48C35 -73 44 -33 24 -23Q16 -19 12 -27L13 -32Q18 -26 22 -30C33 -38 30 -58 16 -45Z','#c3a061',EDGE,1)
            g.path('M7 -48C34 -67 36 -33 21 -27','none','#f0d295',1.05)
            g.path('M-12 -25Q-23 -21 -30 -38Q-35 -49 -45 -50L-43 -54Q-32 -55 -24 -44Q-17 -32 -9 -36Z','#d4af69',EDGE,1.1)
            g.path('M-40 -50Q-30 -48 -24 -37Q-20 -29 -13 -30','none','#f1d69a',1.15)
            g.path('M-9 -64Q-5 -55 -9 -48Q-12 -44 -16 -39Q-29 -24 -14 -11Q-9 -6 -6 -5L-7 -2 -14 0Q-4 6 14 2L14 0 7 -3 7 -7Q24 -16 21 -30Q20 -40 12 -45Q7 -48 7 -63Z','#d1ad68',EDGE,1.2)
            g.path('M-14 -40Q0 -34 15 -41Q25 -27 18 -18Q3 -9 -17 -18Q-23 -30 -14 -40Z','#4b7e80',EDGE,.8)
            g.path('M-16 -36Q-2 -30 17 -37 M-17 -21Q2 -13 19 -22','none','#e1c188',.95)
            lotus(g,0,-22,.46,'#cf9b6d','#d8bf83','#e0ca9c')
            for xx in [-13,13]:flower(g,xx,-27,3.1,6,'#d3b683','#a78364','#d1b479')
            g.path('M-7 -60Q-3 -57 5 -60M-7 -51Q-1 -48 7 -51M-7 -9Q0 -5 8 -9 M-12 1Q1 4 12 1','none','#866e4a',.95)
            g.oval(-1,-63,10.4,2.3,'#b89455',EDGE,.75)
            g.path('M-10 -65Q-6 -67 -2 -73Q1 -77 3 -72Q7 -66 10 -65Z','#d3b574',EDGE,.9)
            g.oval(.4,-75,2,2.5,'#d7bb78',EDGE,.7)
        x,y=c.p(1151,468,1)
        with g.group(f'translate({x} {y}) scale(.88)'):
            g.oval(0,0,15.5,3.5,'#c0aa8e','none');g.oval(0,-3,12,3.2,'#ccd0bb',EDGE,.6)
            g.path('M-29 -13Q-27 -4 -12 -3Q4 1 19 -5Q27 -7 29 -14Z','#e3d9bb',EDGE,.9)
            g.oval(0,-13,29.5,8,'#e5dec3',EDGE,.95)
            g.oval(0,-13,26,6,'none','#3f7386',1);g.oval(0,-13,20,4.5,'none','#83a3a2',.65)
            for x,y,sz,col in [(-11,-16,6.9,'#c78f54'),(8,-17.2,6.7,'#c49459'),(-2,-11.4,7.8,'#d29e60'),(10,-10.7,5.6,'#d7aa66')]:
                g.path(f'M{x} {y-sz*.6}c{-sz*.9} {-sz*.6} {-sz*1.42} {sz*.7} {-.17*sz} {sz}q{sz} {.28*sz} {sz} {-.5*sz}q.2 {-sz*.6} {-sz*.83} {-sz*.5}Z',col,'#896b4f',.65)
                g.path(f'M{x} {y-sz*.52}q1.1 -2 0 -3.2','none','#6e654a',.75)
