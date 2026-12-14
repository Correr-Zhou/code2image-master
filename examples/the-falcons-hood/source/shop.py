"""Plaster, joinery and a small group of leatherworking tools, all original SVG geometry."""
from composition import *
def workshop(s):
    wallbase(s)
    plane(s,-365,'walls-and-rack')
    broad='M-650 -200H500V485H-650Z'
    s.path(broad,gradient(s,'quietWall','#344a46','#526e65','#72897b',(0,.2,1,.85)))
    s.hatch(broad,(-180,-90,502,485),3600,lambda x,y:3+5*math.sin(y/60),(3,44),['#a9b09a','#566b61','#8c9884'],(.30,1.55),.135)
    # Thin plaster dragged sideways with a trowel. Separate patches feather into the wall.
    field='M493 -240H1730V463H493Z'
    s.path(field,gradient(s,'distemper','#8d9f8c',params['plaster_light'],'#c9c5a3',(0,1,.9,0)))
    s.hatch(field,(482,-78,1260,466),9300,lambda x,y:4*math.sin(x/130)+3*math.sin(y/120),(2.8,27),['#ece3ba','#637d72','#babca1','#d9d2ab'],(.24,1.06),.15)
    r=s.r
    for i in range(510):
        x=r.uniform(-70,1280);y=r.uniform(-50,460);l=r.uniform(1,14)
        s.path(f'M{x:.1f} {y:.1f}q{l*.7:.1f} -1 {l:.1f} -.5l-{l*.8:.1f} 1.2Z',r.choice(['#596d61','#e5dcba','#929e89']),o=r.uniform(.06,.31))
    # Unequal narrow cracks and rubbed patches high up, away from the interval.
    for d in ['M1084 -10l-5 22 3 17 -8 12 3 12 -6 11','M1074 43l-10 2 -5 7','M1240 236l-22 -5 -7 2 -12 -4 -5 2','M502 57l-6 14 2 10 -4 18']:
        s.line(d,'#6f8473',.7,.45)
    s.path('M-120 442L478 442 492 449 1380 449V480H-120Z','#637363',o=.58)
    for d in ['M-200 64H152L164 69V83H-200Z','M32 79h13l-4 35 -8 -1Z','M133 79h11l-3 18 -8 16Z']:s.path(d,'#3a493e')
    s.path('M-80 63L153 63 162 69H-80Z','#a09370');s.path('M-80 70H162V77H-80Z','#655c46')
    # Crock, wound twine and a squat pot on the shallow shelf.
    s.path('M10 63Q0 58 1 38L4 29 3 23Q16 18 29 22L28 29Q37 43 33 58L31 64Z','#8d7960')
    s.path('M5 24Q15 27 28 23','none','#c0b495',2)
    for i in range(22):
        y=22+i*1.9;s.line(f'M{6+.045*i} {y} q8 2 19 0','#cabc99',.52,.46)
    s.path('M54 63L53 58 58 55V30L53 28 52 24Q65 20 78 24L78 29 73 30V54L78 57V63Z','#695740')
    for i in range(12):s.line(f'M57 {32+1.9*i} q8 1.7 17 -1.2','#b19c71',1.65)
    s.path('M89 63Q81 51 86 42L94 35 93 29Q105 23 115 29L114 35Q130 42 121 60L119 64Z','#867059')
    s.line('M93 28Q105 31 116 27','#b6a285',2);s.line('M90 40Q85 50 89 55','#af9273',2.5)
    # Two leather pattern pieces hung from a peg below the shelf.
    s.path('M51 111Q60 100 68 111L74 148Q78 162 71 185L57 204Q40 197 38 178Q46 163 52 149Z','#403e32',o=.38)
    s.path('M47 111Q52 103 58 112L64 145Q56 163 64 179L53 194Q38 192 34 175Q38 156 46 143Z','#886b50')
    s.path('M63 115Q71 104 75 114L83 154Q74 169 81 184L71 198Q57 194 53 182Q60 164 61 147Z','#9b7d5a')
    s.line('M47 120Q52 144 43 165Q39 178 48 185','#b19167',.9)
    s.line('M67 118Q73 143 65 163Q60 180 69 192','#c4a278',1)
    for k in range(9):
        yy=132+k*6;xx=70+2*math.sin(k*.64);s.oval(xx,yy,.8,1.2,'#69543d')
    for d in ['M65 119L72 152','M68 122Q75 145 69 158','M59 174Q60 184 69 189','M46 123Q50 139 45 152']:
        s.line(d,'#bb986d',.64)
    for x in (51,68):
        s.oval(x,113,2.5,2.6,'#423d30');s.line(f'M{x} 112 Q{x-9} 96 56 90','#af9c76',1.1)
    s.oval(56,90,3,2.7,'#4c4937')
    s.end()
def wood(s):
    benchbase(s);r=s.r
    # Long irregular islands of growth on the table top originate on parallel boards.
    near=C.p((0,480,760))[1];back=C.p((0,480,-85))[1]
    top=f'M-10 {back}H1210V{near}H-10Z'
    s.clip(top)
    for i in range(140):
        x=r.uniform(-55,1190);y=r.uniform(back-1,near);l=r.uniform(8,210);b=r.uniform(-4,3)
        s.line(f'M{x:.1f} {y:.1f}q{l*.34:.1f} {b:.2f} {l*.65:.1f} {b*.5:.2f}t{l*.35:.1f} {-b*.4:.2f}',r.choice(['#6e583c','#e1ba85','#826447','#d3aa78']),r.uniform(.35,1.1),r.uniform(.22,.63))
    for z in (125,354,583):
        y=C.p((0,480,z))[1]
        s.line(f'M-5 {y}Q377 {y+1} 713 {y-.6}T1203 {y}', '#604f39',1.1,.76)
        s.line(f'M-5 {y+1.4}Q377 {y+2.4} 713 {y+1}T1203 {y+1.4}', '#d5b38a',.9,.8)
    for i in range(7):
        x,y=r.choice([(-30,back+46),(767,back+17),(1155,back+60)])
        ax=8+i*4;ay=.7+i*.55
        s.line(f'M{x-ax} {y} Q{x} {y-ay*2} {x+ax} {y} Q{x} {y+ay*1.6} {x-ax*.9} {y}', '#73583e',.63,.48)
    s.end()
    face=f'M-10 {near}H1210V690H-10Z'
    s.hatch(face,(0,near,1210,680),3200,1,(5,96),['#9a7853','#393c2d','#c09266'],(.3,1.25),.28)
    s.path(f'M0 {near}q300 2 586 .7t614 -.7v5q-401 1 -672 1T0 {near+5}Z','#c5a075')
    s.line(f'M0 {near+10}Q550 {near+13} 1200 {near+9}','#493e2f',2,.68)
    s.line('M0 652Q590 655 1200 650','#302e24',4,.75)
    for x in (58,297,901,1146):
        s.oval(x,near+24,5.1,5.5,'#483b2c');s.oval(x-.75,near+23.6,3.8,4.35,'#8c6c48');s.line(f'M{x-2} {near+21}q-1 3 1 6','#b79463',.7)
    # Low geometric ornament carved once into the fascia: repeated stopped gouges.
    for i in range(51):
        x=6+i*24;s.line(f'M{x} 634q6 -2 11 -8l4 -6m-3 5q4 6 10 7','#4a4332',1.05,.65)
        s.line(f'M{x+1} 635q6 -2 10 -6','#b08b62',.72,.66)
def tools_on_bench(s):
    # A folded hide, a brass-wound thread bobbin, an awl and a half-moon leather knife.
    s.group('bench-tools');r=s.r
    d='M109 541Q150 536 172 538L211 535Q244 545 283 537Q302 535 337 541L372 548Q344 547 320 559Q276 557 242 568L211 563Q189 566 159 559L136 558Q139 546 109 541Z'
    s.path('M117 545L341 542 378 552 325 563 245 571 149 562Z','#796145',o=.7)
    s.path(d,gradient(s,'skinCut','#975d42','#b97e54','#8b573f'))
    s.hatch(d,(105,534,376,570),530,1,(2,14),['#daad7b','#82543b'],(.35,.9),.5)
    s.line('M139 555Q171 551 196 557T243 562Q266 556 291 557','#e2b082',1.2)
    # Two slots and an irregular punched edge tell how the remnant was used.
    for x,y in [(273,548),(280,547.6),(288,546.7),(296,546),(304,545.1)]:
        s.oval(x,y,1.9,1,'#65462f')
    s.path('M37 533Q45 538 81 536L90 532Q79 528 48 528Z','#785f43',o=.65)
    s.path('M40 531V527L46 524V506L40 503V499Q60 493 73 499V504L68 506V523L75 526V531Q55 537 40 531Z','#71593f')
    s.oval(57,499,17.3,4.1,'#b29367');s.oval(56,498.8,3.8,1.7,'#51432f')
    for i in range(11):
        y=507+i*1.52;s.path(f'M45 {y}q12 3 24 -.4','none',r.choice(['#b3a888','#ded4a7','#a19a7c']),1.8)
    s.line('M67 518C73 537 124 518 131 530S104 544 115 544Q129 545 148 535','#e0cba3',1.1)
    s.group(t='translate(670,543) rotate(-9)')
    s.path('M-73 10Q-54 5 -24 4L60 2 62 7 -33 11Z','#715d47',o=.58)
    s.path('M-8 -3L48 -4Q57 -7 63 -3Q67 0 61 3L-7 4Z','#885c40');s.line('M-4 -1L57 -3','#be8c5e',1.4)
    s.path('M-16 -4L-6 -4 -6 5 -16 6Z','#c4ac74');s.path('M-16 -2L-73 11 -16 3Z','#5b675f');s.line('M-72 11L-17 0','#d5ceac',.85);s.end()
    s.group(t='translate(408,552) rotate(9)')
    s.path('M-25 3Q-27 -8 -7 -17Q12 -24 25 -18L16 -4 -9 8Z','#5d695f')
    s.path('M-26 2Q-25 -10 -6 -18Q13 -25 25 -18Q2 -19 -15 -5Z','#c4c8ae')
    s.path('M-3 -6L14 -11 60 -3Q70 -1 65 4L59 6 11 -4 -1 0Z','#795134')
    s.oval(20,-6,1.8,1.5,'#cea974');s.end();s.end()
