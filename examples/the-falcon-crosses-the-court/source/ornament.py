"""Painted flowers, strapwork, pages of tiles and small gilded registers."""
from math import pi, sin, cos
from drawing import star
DARK='#263e54'; GOLD='#d5ad61'; LIGHT='#f6dc99'; BLUE='#2a536e'; GREEN='#507d6e'

def leaf(g,x,y,size,angle,color,edge='#625940',vein=True):
    with g.group(f'translate({x} {y}) rotate({angle}) scale({size})'):
        g.path('M0 0C-5 -1 -8 -6 -11 -13C-2 -12 2 -6 0 0Z',color,edge,.65)
        if vein:g.path('M-1 -1 Q-3 -6 -9 -11','none',edge,.55)

def flower(g,x,y,r,petals=6,col='#eee0be',heart='#bb7951',edge='#755d4a',angle=0):
    with g.group(f'translate({x} {y}) rotate({angle}) scale({r/10:.4f})'):
        for j in range(petals):
            with g.group(f'rotate({360*j/petals})'):
                g.path('M0 0C-4 -1 -5 -6 -3.5 -8 Q-2 -11 0 -8.9 Q2.8 -11.3 4 -7.5 Q5.2 -3.5 0 0Z',col,edge,.65)
        g.oval(0,0,2.55,2.55,heart,edge,.48)
        g.oval(-.5,-.6,.7,.7,'#f9e4a5')

def lotus(g,x,y,s,c='#d69b77',edge='#664d4d',accent='#ede0ad'):
    with g.group(f'translate({x} {y}) scale({s})'):
        for flip in [-1,1]:
            with g.group(f'scale({flip} 1)'):
                g.path('M0 2Q-12 3 -17 -4 Q-19 -8 -25 -7 Q-19 -12 -12 -7 Q-11 -13 -16 -16 Q-5 -17 0 -3Z',c,edge,.8)
                g.path('M-1 1 Q-10 0 -14 -7 M-4 -3 Q-8 -9 -11 -11','none',accent,.9)
        g.path('M0 2 Q-10 -6 -4 -13 Q-1 -17 0 -22 Q1 -17 5 -13 Q11 -5 0 2Z',accent,edge,.9)
        g.path('M0 -1 Q-4 -7 0 -12 Q4 -7 0 -1Z',c,edge,.6)

def patterns(g):
    # Eight-point stars and the interstitial cruciform pieces of a cut-tile wall.
    for name,ground,petal,band,light in [('mosaic', '#284f78','#367f8d','#d5b779','#9db4aa'),('dado','#527c7d','#538d87','#c7b78d','#a5beac')]:
        with g.pattern(name,40,40):
            g.rect(0,0,40,40,ground)
            for x,y in [(0,0),(40,0),(0,40),(40,40),(20,20)]:
                g.poly(star(x,y,13,8.6),petal,band,.9)
                g.poly(star(x,y,9.8,6.4),'none',light,.65)
                g.poly(star(x,y,3.5,2.2,4),band,'none')
            for x,y in [(0,20),(40,20),(20,0),(20,40)]:
                g.poly([(x-6,y),(x,y-6),(x+6,y),(x,y+6)],'#284f65',band,.65)
    with g.pattern('braid',24,8):
        g.rect(0,0,24,8,DARK)
        g.path('M-6 4Q0 -2 6 4T18 4T30 4 M-6 4Q0 10 6 4T18 4T30 4','none',GOLD,.85)
        g.oval(6,4,.9,.9,LIGHT);g.oval(18,4,.9,.9,LIGHT)
    with g.pattern('vines',91,19):
        g.rect(0,0,91,19,'#294c65')
        g.path('M-6 11C8 16 12 12 22 8S41 4 49 9S64 15 73 10S86 5 97 9','none',GOLD,1)
        for x,y,deg in [(10,12,-41),(32,6,110),(53,11,-57),(71,11,114),(85,7,86)]:
            leaf(g,x,y,.44,deg,'#aac4a1',GOLD,False)
        lotus(g,24,9,.33,'#d1a67d',GOLD,LIGHT);flower(g,64,12,3.5,5,'#efc794','#c4735e',GOLD)
    with g.pattern('brocade',23,28, 'rotate(-12) scale(.75)'):
        g.path('M2 29Q6 16 13 15T20 3M6 23 Q3 17 2 17 M10 18Q16 18 18 14','none','#ecc879',.65)
        leaf(g,15,13,.29,61,'#f2cd85','#edc17a',False)
        lotus(g,6,23,.18,'#dfaa60','#f2cf8e','#f1cd84')
    with g.pattern('celadon-weave',22,20):
        g.path('M0 10L11 0 22 10 11 20Z','none','#a9b695',.55)
        g.poly(star(11,10,3.8,1.6,4),'#d8c594','none')
    with g.pattern('brick',52,22):
        for d in ['M0 0H52 M0 11H52 M1 0V11 M27 11V22']:
            g.path(d,'none','#ac8c6d',.64)
    with g.pattern('paving',77,77):
        g.rect(0,0,77,77,'#e6cdac')
        # Saffron limestone octagons separated by small blue-green tesserae.
        g.path('M15 0H62L77 15V62L62 77H15L0 62V15Z','#e9d4b5','#b49479',.95)
        g.path('M17 2H61L75 16V61L61 75H16L2 61V17Z','none','#f5e5c8',1.2)
        for x,y in [(0,0),(77,0),(0,77),(77,77)]:
            g.poly([(x,y-13),(x+13,y),(x,y+13),(x-13,y)],'#8eada1','#ab9270',1)
            g.poly(star(x,y,6,2.5,4),'#e3cda1','none')
    with g.pattern('stone',31,31):
        g.path('M-3 17C4 13 7 22 14 19S24 10 32 13 M7 17Q13 17 14 12','none','#bba48c',.55)
    with g.pattern('carpet',35,34):
        g.rect(0,0,35,34,'#863f43');g.path('M0 17Q8 14 17.5 0Q24 11 35 17Q24 22 17.5 34Q11 24 0 17Z','none','#c78e62',.8)
        lotus(g,17.5,21,.32,'#b98165','#e3b678','#cab387')

def frame(g):
    # Four mitred borders, the vine grows along each side of the leaf.
    for inset,c,sw in [(8,'#9d8059',.8),(11,'#725c45',1),(13,'#d9b565',2),(15,DARK,1.1)]:
        g.rect(inset,inset,1280-2*inset,720-2*inset,'none',c,sw)
    for t,length in [('translate(16 16)',1248),('translate(1264 16) rotate(90)',688),('translate(1264 704) rotate(180)',1248),('translate(16 704) rotate(270)',688)]:
        with g.group(t):
            g.poly([(0,0),(length,0),(length-17,17),(17,17)],'url(#vines)',DARK,.6)
            g.path(f'M1 1H{length-1} M16 15.5H{length-16}','none',GOLD,.85)
    g.rect(33,33,1214,654,'none','#503e41',1.5)
    g.rect(35,35,1210,650,'none',LIGHT,2.7)
    g.rect(37,37,1206,646,'none',DARK,1.5)
    for x,y in [(25,25),(1255,25),(1255,695),(25,695)]:
        flower(g,x,y,7.4,8,'#e1c087','#b7864a','#7b643e',22.5)
