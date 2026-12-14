"""A peregrine in profile. Feathers overlap from the primaries upward into the mantle."""
from composition import *
def perch(s):
    # The broad foot and the raised pad are both projected into the table shadow.
    pts=[(921,480,107),(978,480,106),(971,441,101),(973,362,102),(984,353,94),(978,350,74),(925,351,71),(909,356,80),(938,397,84)]
    worldpoly(s,[cast(q) for q in pts],'#746044')
    plane(s,85,'block-perch')
    shaft='M935 359Q949 356 965 360L962 378Q949 385 955 394L961 398 960 403 956 407 956 437 962 445 960 452 957 456Q957 466 978 473L982 477 981 480Q950 486 916 479L915 476 923 471Q938 465 938 457L934 452 935 445 940 438 941 408 936 403 935 398Q947 386 939 381Z'
    s.path(shaft,gradient(s,'turnedWood','#70513a','#a87d51','#684e37',(.02,.2,1,.14)))
    s.hatch(shaft,(912,355,984,482),1100,90,(2,12),['#e0ae75','#574330','#cd9961'],(.3,.9),.40)
    for y,w in [(380,13),(398,13),(404,11),(442,12),(448,13),(453,12),(472,26),(477,32)]:
        x=949;s.line(f'M{x-w} {y}q{w} 4 {2*w} 0','#5e4734',1.8);s.line(f'M{x-w} {y+1.7}q{w} 3.9 {2*w} -.1','#c39a6b',1.1)
    pad='M902 353Q907 345 943 345Q975 343 991 350Q994 357 987 367Q951 380 910 367Z'
    s.path(pad,gradient(s,'pad','#646c55','#899179','#566956',(.1,1,.85,.1)))
    s.hatch(pad,(900,343,994,375),1100,55,(1,5),['#c8c6a2','#3f5346','#9fa485'],(.45,1.05),.64)
    s.line('M904 358Q951 368 991 355','#a9a88a',1.8)
    s.path('M909 365Q950 375 987 363L987 369Q947 380 911 370Z','#765638')
    for i in range(15):
        x=913+4.9*i;y=368+3.6*math.sin(i/14*math.pi);s.line(f'M{x} {y}l2 .4','#c5a271',.85)
    # Loose jess falls under gravity. One narrow strap passes behind the turned block.
    s.path('M951 349C963 375 979 389 971 418Q969 427 964 421Q962 416 966 409Q970 398 966 384L949 351Z','#98784d')
    s.line('M950 351Q980 397 968 421','#c2a36f',.85)
    s.end()
def feather(s,start,end,width,color,shade='#45595b',shaft=False):
    x,y=start;u,v=end;dx=u-x;dy=v-y;h=math.hypot(dx,dy);nx=-dy/h*width;ny=dx/h*width
    d=f'M{x} {y}Q{x+dx*.28+nx} {y+dy*.28+ny} {u} {v}Q{x+dx*.56-nx*.67} {y+dy*.56-ny*.67} {x} {y}Z'
    s.path(d,color)
    s.line(f'M{x+dx*.23+nx*.56} {y+dy*.23+ny*.56}Q{x+dx*.6+nx*.7} {y+dy*.6+ny*.7} {u} {v}',shade,.82)
    if shaft:s.line(f'M{x+dx*.08} {y+dy*.08}Q{x+dx*.6-nx*.13} {y+dy*.6-ny*.13} {u-dx*.08} {v-dy*.08}','#96a197',.68,.86)
def peregrine(s):
    plane(s,85,'watching-peregrine',-142.5,-54,1.15)
    r=s.r
    # Long banded tail behind wing and flank, the tips separated at their very ends.
    tail='M951 310Q966 310 985 324L1044 415Q1049 425 1037 423L1029 418Q1023 423 1018 415L974 362Z'
    s.path(tail,gradient(s,'rectrices','#4a5753','#766e59','#414b48'))
    s.clip(tail)
    for i in range(8):
        x=966+i*8;y=326+i*12
        s.path(f'M{x-15} {y+10}q20 -2 42 -18l4 7q-16 15 -43 20Z','#444d47')
        s.line(f'M{x-13} {y+18}q20 -5 42 -19','#a59b7e',1.2)
    s.end();s.line('M975 337Q1005 379 1030 417','#a29b7f',1)
    body='M882 224Q882 210 888 200Q895 185 910 181Q932 173 948 186Q961 195 962 213Q976 231 982 251Q995 283 1006 316L1012 341Q1001 353 982 354L971 360 960 355 955 357 946 352Q923 347 907 331Q889 315 884 291Q878 275 881 256L879 243 870 238 870 230Z'
    s.path(body,gradient(s,'falconMantle','#304142',params['blue_black'],'#617371',(.3,.88,.71,.02)))
    breast='M880 239Q888 235 899 228Q907 235 915 231Q921 226 930 222Q931 245 942 264Q943 294 968 322Q984 337 985 347L977 356 966 355 960 359 951 352 944 354Q921 344 905 327Q883 304 883 278Q879 261 880 239Z'
    s.path(breast,gradient(s,'breast','#c1ac85','#eddfba','#c7b99b',(1,.95,.18,.2)))
    s.hatch(breast,(876,219,986,361),1850,lambda x,y:78-(y-227)*.25,(1.8,7.7),['#fff2cd','#9f9479','#c5ad85'],(.3,.9),.45)
    s.clip(breast)
    for j in range(13):
        y=243+j*8.6
        for i in range(12):
            x=879+i*9.2+r.uniform(-2.3,2.3)+(j%2)*3.7;yy=y+r.uniform(-2.4,2.4)-.13*(x-905)
            if j<=2 and r.random()<.54:continue
            if x<884+j*.8 and r.random()<.8:continue
            size=.56+.047*j
            s.group(t=f'translate({x:.2f} {yy:.2f}) rotate({-27+(x-895)*.65:.2f}) scale({size})')
            if j<5:
                s.path('M-.8 -3Q1 -.8 3.3 1.1Q4 3.6 1.6 4Q-1.8 3.5 -2.1 1Z',r.choice(['#6a6551','#807863','#554f40']))
            else:
                s.path('M-4 -1.7Q.4 1.9 4.3 -1.8Q3.6 2.2 .9 3Q-1 3.4 -3.5 1.2L-5.5 -.7Z',r.choice(['#5c594a','#716c59','#817b63']))
            s.end()
    s.end()
    # Wing silhouette, long flights and smaller coverts shingle backward over their roots.
    wing='M927 243Q927 225 939 220Q955 214 968 229Q988 253 998 292Q1010 332 1049 398L1039 398 1029 392 1034 404Q1011 395 990 371Q964 348 950 315Q932 280 927 243Z'
    s.path(wing,gradient(s,'wingPigment','#3d5053','#54686a','#34484a',(.15,.1,.95,.85)))
    s.clip(wing)
    for i in range(7):
        t=i/6
        feather(s,(941+t*25,251+t*12),(997+t*53,363+t*42),9-i*.35,['#384d50','#4b5c60','#3e5255'][i%3],'#293d40',True)
    for i in range(7):
        t=i/6;start=(934+28*t,253+3*t);end=(966+42*t,325+28*t)
        feather(s,start,end,11.6,['#516269','#697976','#52666a','#64777a'][i%4],'#344c50',True)
    for j in reversed(range(4)):
        for i in range(5):
            x=931+i*7.1+j*2.7;y=227+j*10+i*1.3
            u=x+9+j*3.4;v=y+17+j*3.4
            feather(s,(x,y),(u,v),7.9,['#788985','#465e60','#687e7c','#586e70'][(i+2*j)%4],'#83948c',True)
    s.end()
    s.hatch(wing,(923,215,1052,405),1400,lambda x,y:70-(y-230)*.12,(2,11),['#aec0af','#364d50','#758e89'],(.27,.72),.31)
    # Head turns down toward the work. Pale throat comes up between the bill and malar stripe.
    cap='M880 224Q880 212 885 202Q889 186 908 180Q929 172 944 181Q959 188 962 208L965 225Q951 216 941 222Q924 223 915 237L914 253Q903 251 896 236L892 230 880 233Z'
    s.path(cap,gradient(s,'crown','#293a3c','#3d5050','#61716c',(.35,.9,.7,.02)))
    s.path('M879 223Q891 202 904 204Q914 205 921 212Q912 210 909 216Q914 230 916 246L912 254Q900 246 897 235Q892 226 880 232Z','#2d3c3b')
    s.hatch(cap,(875,175,967,257),2200,lambda x,y:15+(x-882)*.4+(y-205)*.8,(1.4,5.8),['#83918a','#adb09a','#1b3235','#5b6f6b'],(.21,.63),.40)
    # Beak wax (cere), nostril, horn bill and tomial tooth.
    s.path('M883 220Q878 219 871 223Q862 227 862 235Q863 243 866 247Q867 237 872 234L876 234 880 229 886 228Z','#394849')
    s.path('M880 220Q870 219 866 225Q862 229 863 235Q867 229 873 230Q877 230 882 233L886 227Z','#c3a65c')
    s.oval(875.5,226.5,2.3,1.35,'#625d43');s.oval(875.9,226.6,.7,.65,'#ad9a61')
    s.path('M863 232Q866 228 870 229L871 232Q865 235 865 240Z','#a3a89b')
    s.line('M866 245Q869 235 875 233L877 235 881 231','#313c3c',1.15)
    # Dark brown iris fills the orbit. Its lit lower crescent and the single window light remain legible.
    s.path('M882 218Q884 205 895 204Q906 204 911 214Q907 225 896 226Q887 227 882 223Z','#394541')
    s.path('M884 217Q887 207 895 207Q905 207 908 215Q905 223 895 224Q887 224 884 219Z','#c5a456')
    s.oval(895.5,215.35,8.6,7.3,'#685d40');s.oval(895.3,215.1,7.8,6.8,'#483d2f')
    s.oval(894.1,216.3,5.65,5.9,'#222927')
    s.line('M891 221Q896 224 901 219','#94724b',1.1)
    s.oval(892.2,212.6,1.8,1.55,'#faf0d4');s.oval(895.5,212.2,.56,.55,'#d7d6b7')
    s.line('M883 214Q889 203 900 206Q906 208 910 212','#65756a',1.4)
    # Feet and toes: tibial feathers overlap the scaled tarsi; toes bend over the near pad.
    for x,y,k in [(957,342,-1),(937,339,1)]:
        s.path(f'M{x-3} {y-2}q3 4 7 1l1.8 10 1 4 -4 2 -4 -4Z','#c7a260')
        s.path(f'M{x-2} {y-5}q4 -1 9 2l-2 7 -2 -2 -2 3 -3 -3Z','#c3b79a')
        for j in range(4):s.line(f'M{x+.4} {y+6+2.25*j}l4 -1','#927442',.8)
        fx=x+3;fy=y+15
        for td,drop in [(-11,4),(-4,6),(11,3)]:
            s.path(f'M{fx-1} {fy-1}q{td*.6} -1 {td} {drop}q-2 2 -.4 4l2 -1q.2 -2 2 -2l{-td+1} {-drop+1}Z','#b99250')
            s.line(f'M{fx+td+1} {fy+drop+1}q-2 2 -1.4 5q-2.5 -1.1 -2.1 -3.4','#433e2e',1.25)
    s.end()
