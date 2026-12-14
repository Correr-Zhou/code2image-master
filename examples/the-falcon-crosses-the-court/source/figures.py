"""Costume, hands and faces. Sleeves and legs follow the solved study joints."""
from math import hypot,atan2,degrees
from geometry import pose
from ornament import flower,leaf
SEP='#614740'; SKIN='#e7bd95'; SHADE='#c69475'; EYE='#312f31'
def shoe(g,x,y,back):
    with g.group(f'translate({x} {y})'):
        g.path('M-5.4 -14Q-1 -16 5 -13L4 -5Q6 -1 12 -1Q17 0 18 -3Q20 3 13 5Q5 6 -7 3Q-8 0 -5 -5Z','#654732' if back else '#775139',SEP,.94)
        g.path('M-6 2 Q9 6 17 2 M-4 -7Q0 -4 4 -6','none','#d3a16b',.8)
def head(g,w):
    with g.group('rotate(11 -3 -140)' if w else 'rotate(-15 -4 -142)'):
        # Neck disappearing into the wrap collar.
        g.path('M-10 -151Q-6 -143 -14 -137Q-10 -128 6 -128L8 -137Q4 -139 8 -150Z',SKIN,SEP,.8)
        g.path('M-7 -148Q1 -141 8 -146L6 -140Q0 -137 -6 -140Z',SHADE,'none')
        g.path('M-15 -160C-16 -172 -3 -175 7 -170Q12 -168 13 -164L13 -160Q14 -158 18 -155Q20 -153.4 16 -152.7L14 -152Q15.6 -150 13.9 -148.5Q15 -147.1 13 -146Q12.7 -140.8 7 -141Q-2 -140.8 -7 -147Q-15 -146 -15 -160Z',SKIN,SEP,.8)
        g.path('M-15 -156Q-11 -160 -8 -153Q-7 -145 -12 -148Q-17 -150 -15 -156Z',SKIN,SEP,.65)
        g.path('M-13 -154Q-11 -157 -10 -152L-12 -151','none','#a77760',.65)
        g.path('M1 -161.8Q6 -165.9 11.6 -162.3Q7.7 -164.3 1.8 -160.8Z','#4e3c3a','none')
        g.path('M2 -159Q6 -162 10.9 -159.8Q8 -156.9 2 -159Z','#f8e7c9',SEP,.6)
        g.oval(8.4,-159.5,1.28,1.48,EYE);g.oval(8.9,-160,.33,.33,'#fbedd1')
        g.path('M11.9 -159.5Q11 -157 13.3 -155 M15.6 -153.7L14.4 -153.1','none','#a27058',.53)
        g.path('M9.2 -149.5Q11.8 -150.1 14 -149.6 M11.5 -147.7L13.5 -147.8','none','#985c50',.58)
        g.oval(.8,-154.7,2.9,1.75,'#dda586')
        if w:
            # A gathered ivory veil over dark waved hair, fillet and a hanging earring.
            g.path('M-17 -159Q-19 -178 -1 -178Q12 -177 13 -166Q8 -169 2 -165Q-3 -162 -7 -157L-8 -148 -13 -145Q-14 -150 -13 -157Z','#49383a',SEP,.9)
            g.path('M-20 -151C-25 -163 -21 -176 -10 -181Q4 -187 12 -176L15 -170Q3 -176 -8 -165Q-16 -153 -13 -140Q-16 -126 -26 -126Q-21 -139 -20 -151Z','#efd7aa',SEP,.95)
            g.path('M-22 -137Q-17 -145 -19 -154T-11 -174 M-17 -141Q-13 -153 -15 -157 M-8 -177Q2 -181 11 -173','none','#c1a27e',.85)
            g.path('M-15 -163Q-4 -174 12 -171L14 -168Q0 -171 -13 -160Z','#cca155',SEP,.55)
            for i in range(7):g.oval(-10+i*3.3,-164-3.2*(1-((i-4)/5)**2),.85,.85,'#ebd6a0')
            g.oval(-10,-147,1.4,1.4,'#d5ad5c',SEP,.45)
            g.path('M-10 -146q2 2 .1 6q-3 -1 -.1 -6Z','#d9b460',SEP,.5)
        else:
            g.path('M-15 -165Q-11 -170 -6 -166Q-7 -159 -9 -154L-11 -155Q-15 -153 -15 -158Z','#50403b')
            g.path('M-9 -151Q-4 -146 1 -147Q6 -146 8 -144Q12 -143 13 -146Q12 -138 5 -136Q-2 -139 -8 -145Z','#514545',SEP,.55)
            g.path('M5 -149.9Q7.4 -153 12.3 -152.2Q12.1 -150 15 -150.3Q12 -148.4 9.4 -150Q7 -149 5 -149.9Z','#45383a','none')
            for i in range(9):g.path(f'M{-6+i*1.9} {-146+(i%3)*.7}q.7 2.7 2 3.8','none','#938071',.5)
            # Red cap and wound white muslin. Each band has its own edge.
            g.path('M-8 -171L-8 -184Q-5 -188 -3 -184L1 -192Q4 -194 5 -188L9 -170Z','#a84638',SEP,.75)
            g.path('M-19 -159Q-27 -172 -17 -177Q-14 -181 -8 -181Q-2 -178 4 -178Q14 -180 18 -171Q20 -166 12 -163Q4 -164 -9 -155Z','#f2e8cd',SEP,1.05)
            g.path('M-20 -163Q-12 -167 -7 -176Q-9 -180 -13 -178Q-20 -171 -22 -169Z','#ded8ba','#9e917c',.68)
            g.path('M-18 -159Q-5 -166 4 -177Q11 -178 13 -174Q2 -164 -10 -157Z','#fcf1d8','#998b78',.74)
            g.path('M-10 -156Q2 -164 16 -173Q20 -170 17 -167Q7 -162 -7 -155Z','#e4dec3','#a4987e',.7)
            g.path('M-16 -173Q-9 -176 -2 -174 M-15 -161Q-5 -167 4 -174 M-2 -160L11 -166','none','#fdf5df',.85)
def sleeve(g,points,color,lining,print_fill=None):
    a,b,c=points
    axes=[]
    for s,t in [(a,b),(b,c)]:
        dx,dy=t[0]-s[0],t[1]-s[1];l=hypot(dx,dy);axes.append((-dy/l,dx/l))
    n,m=axes; v=(n[0]+m[0],n[1]+m[1]);u=hypot(*v); v=(v[0]/u,v[1]/u)
    def off(p,k,vv):return (p[0]+vv[0]*k,p[1]+vv[1]*k)
    def q(p):return f'{p[0]:.2f} {p[1]:.2f}'
    def lerp(a,b,t):return (a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t)
    A,B,C=off(a,10,n),off(b,9,v),off(c,6.4,m)
    a2,b2,c2=off(a,-9.3,n),off(b,-7,v),off(c,-6,m)
    d=f'M{q(A)} Q{q(off(lerp(a,b,.55),10,n))} {q(B)} Q{q(off(lerp(b,c,.36),9,m))} {q(C)} L{q(c2)} Q{q(off(lerp(c,b,.55),-5.3,m))} {q(b2)} Q{q(off(lerp(b,a,.63),-9.5,n))} {q(a2)} C{q((a[0]-(b[0]-a[0])*.38,a[1]-(b[1]-a[1])*.38-7))} {q((a[0]-(b[0]-a[0])*.40,a[1]-(b[1]-a[1])*.40+6))} {q(A)}Z'
    g.path(d,color,SEP,.85)
    if print_fill:g.path(d,print_fill,'none')
    g.path(f'M{q(off(lerp(a,b,.03),5.4,n))}Q{q(B)} {q(off(lerp(b,c,.45),5,m))} Q{q(off(b,3.2,v))} {q(off(lerp(a,b,.25),7,n))}Z',lining,'none')
    g.path(f'M{q(off(lerp(a,b,.72),-4,n))}Q{q(b)} {q(off(lerp(b,c,.32),-4,m))} M{q(off(b,4,v))}L{q(off(lerp(b,c,.28),1,m))}','none',lining,1.05)
    g.poly([C,c2,off(lerp(c,b,.13),-6.1,m),off(lerp(c,b,.13),6.6,m)],'#d9ad65',SEP,.6)
def person(g,x,y,s,palette,witness=False):
    w=witness;flip=-1 if w else 1; chain=pose(w)
    col=palette['witness' if w else 'keeper']; dark='#b17437' if w else '#843d3e'
    with g.group(f'translate({x} {y}) scale({flip*s} {s})','gallery-witness' if w else 'falcon-keeper'):
        for j,key in enumerate(['back_leg','near_leg']):
            a,b,c=chain[key]; g.path(f'M{a[0]} {a[1]}Q{b[0]} {b[1]} {c[0]} {c[1]}','none','#475957' if j else '#3f5152',9.5)
            shoe(g,*c,j==0)
        # Undercoat, overcoat, lining where the skirt lifts over the advancing knee.
        g.path('M-13 -109Q-9 -72 -24 -28Q-7 -11 20 -22L35 -27Q19 -63 12 -103Z','#387c79',SEP)
        g.path('M6 -91Q8 -57 30 -24L38 -27Q24 -54 17 -91Z','#e1b465',SEP,.7)
        robe='M-11 -139Q-22 -136 -22 -121Q-20 -104 -18 -92Q-22 -64 -43 -28Q-36 -23 -32 -24Q-23 -15 -16 -19Q-2 -12 7 -19Q18 -17 24 -23Q30 -20 38 -27Q19 -59 15 -88L18 -115Q20 -134 6 -137Z'
        g.path(robe,col,SEP,1.15);g.path(robe,'url(#brocade)','none')
        g.path('M-13 -87Q-18 -54 -37 -27L-30 -23Q-12 -51 -10 -81Z M-1 -83Q-3 -46 -11 -21Q-4 -19 -1 -23Q4 -50 -1 -83Z M10 -79Q18 -49 25 -26L30 -25Q21 -57 10 -79Z',dark,'none')
        g.path('M-39 -29Q-31 -24 -29 -25Q-18 -17 -14 -21Q-3 -15 6 -22Q14 -19 23 -26','none','#e5bb72',1.4)
        g.path('M-34 -30Q-19 -42 -14 -65 M-7 -30Q-2 -46 -2 -60 M13 -42Q13 -33 17 -27','none','#edb479',.67)
        g.path('M-12 -139L-5 -128 6 -121 10 -135Q10 -138 6 -138L2 -131Z','#ebe1b9',SEP,.75)
        g.path('M4 -127Q0 -110 -2 -91 M7 -123Q3 -110 2 -94','none','#e0b673',.9)
        for i in range(4):g.oval(4-i*.85,-120+i*6,1.05,1.05,'#e9c47c',SEP,.4)
        g.path('M-18 -94Q-2 -89 16 -96L16 -87Q1 -79 -18 -86Z','#326f73',SEP,.95)
        g.path('M-16 -92Q-1 -87 15 -94 M-15 -88L7 -88 M-1 -85L13 -90','none','#a2b8a0',.82)
        g.path('M-13 -88C-20 -75 -10 -67 -23 -51L-24 -60 -29 -55Q-19 -70 -19 -85Z','#458888',SEP,.85)
        g.path('M-16 -84Q-16 -67 -24 -58','none','#c2bb94',1)
        head(g,w)
        sleeve(g,chain['folded_arm'],col,dark,'url(#brocade)')
        if w:
            g.path('M-20 -110Q-18 -106 -12 -106L-14 -101Q-18 -100 -22 -104Z','#d6ae69',SEP,.65)
            g.path('M-20 -108Q-17 -105 -14 -106','none','#edd098',.75)
        if w:
            g.path('M-19.3 -103Q-17 -104 -16 -106Q-14 -107 -12 -110Q-10.7 -111.5 -10 -110Q-10 -109 -12 -106Q-10 -106 -7 -108Q-4.8 -109 -5.5 -107.5Q-7 -105 -10 -103.7Q-6.5 -105.6 -6.2 -104.2Q-6.8 -102.5 -10.5 -101Q-12.5 -98 -15.4 -98.9L-18 -100.5Z',SKIN,SEP,.8)
        else:
            g.path('M-19 -83Q-14 -84 -11 -80L-10 -77Q-6 -77 -6 -75L-9 -74Q-8 -70 -13 -70L-18 -72Q-22 -75 -19 -83Z',SKIN,SEP,.85)
            g.path('M-18 -76Q-14 -78 -11 -76 M-17 -73L-12 -73','none','#a87962',.65)
            # Narrow guards on the hem and a knotted coil at the hip.
            g.path('M-39 -27Q-31 -21 -27 -23M-24 -21Q-18 -16 -14 -19 M-8 -18Q-1 -15 6 -20 M11 -19Q18 -19 21 -23','none','#e5bb72',.75)
            # Bronze swivel ring and a coil held at the waist.
            g.oval(-11,-72,2.8,3.1,'none','#d6b46a',1.15)
            g.path('M-10 -69 C5 -49 -16 -33 -19 -48 Q-22 -60 -11 -69 C-5 -80 -4 -60 -13 -49','none','#74523c',1.4)
        sleeve(g,chain['open_arm'],col,dark,'url(#brocade)')
        if w:
            with g.group('translate(37 -137) rotate(-12)'):
                g.path('M-5 2Q-7 -3 -5 -7L-6 -13Q-6 -15 -4 -14L-1 -8 0 -16Q1 -19 3 -16L3 -10 5 -16Q7 -17 7 -14L7 -8 9 -12Q12 -14 10 -9L7 -1Q5 2 3 4Z',SKIN,SEP,.8)
                g.path('M-2 -6Q2 -4 3 -1 M3 -9L3 -5 M6 -9L5 -5','none','#b48569',.65)
        else:
            with g.group('translate(56 -151) rotate(-39)'):
                g.path('M-9 -7L1 -6Q5 -7 9 -12L12 -16Q14 -17 15 -15Q16 -13 12 -8L11 -6Q20 -11 25 -13Q28 -14 28 -11L19 -5Q28 -9 30 -9Q33 -8 30 -6L21 -1Q30 -4 30 -2Q30 0 23 3Q18 7 10 7L-9 8Z','#826044',SEP,1)
                g.path('M0 -5Q3 0 2 6 M11 -6Q11 -2 14 0 M10 5Q15 6 23 2','none','#b48d60',.8)
                g.path('M-8 -8L-2 -7 -2 7 -8 9Z','#a47b4b',SEP,.7)
                g.path('M-6 -6L-5 7','none','#d5b378',1)
                g.path('M-7 8C-14 15 -19 21 -15 27C-12 29 -15 32 -18 33','none','#806047',1.3)
