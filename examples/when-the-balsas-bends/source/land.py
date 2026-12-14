"""Editable terrain, drawn in local land coordinates. h is height in the world.
Ground v is stated in the unrotated reference map's oblique units. Camera
converts that unit to real distance before rotating the world."""
import math
import numpy as np

W, H = 1000, 562.5
CAMERAS = {'A':(8,29,.94), 'B':(-7,34,.94), 'C':(0,34,.97)}
RIVER=[(-4,452,28),(85,445,29),(206,456,30),(347,469,33),(487,458,36),(611,425,35),(677,386,32),(682,352,29),(630,324,24),(536,310,22),(477,289,20),(488,264,17),(563,248,17),(661,242,15),(730,224,12),(750,201,10),(741,176,7),(734,148,4)]
# Low toes of hill profiles lie along these near ground lines. Each triplet gives x, ground v, height.
HILLS=[
 ('farwest',[(20,245,0),(73,237,57),(128,226,87),(178,220,54),(240,206,83),(300,200,60),(361,197,93),(415,194,73),(484,191,41),(548,185,26),(598,185,0)],'tan'),
 ('west',[(15,279,0),(39,277,26),(75,273,48),(117,266,43),(162,258,95),(217,255,152),(250,250,146),(294,245,111),(335,241,98),(391,238,57),(463,233,74),(512,229,54),(572,221,33),(629,212,26),(700,197,0)],'sienna'),
 ('inner',[(221,280,0),(272,274,31),(323,266,59),(381,262,71),(431,253,55),(475,255,63),(519,245,98),(566,239,110),(611,230,103),(661,220,68),(695,204,37),(718,192,0)],'moss'),
 ('east',[(763,201,0),(783,205,31),(808,211,61),(828,215,91),(851,225,122),(886,234,114),(920,244,89),(956,254,45),(986,267,0)],'sienna'),
]
TERRACE=[(20,398),(31,348),(106,326),(195,313),(276,318),(360,329),(456,337),(546,345),(611,361),(635,377),(604,393),(530,412),(426,425),(313,421),(224,409),(132,402),(61,412)]
FORE=[(57,501),(128,495),(228,503),(323,512),(435,508),(527,484),(621,451),(705,413),(751,375),(750,344),(718,321),(742,315),(809,318),(898,337),(969,371),(984,444),(954,491),(862,510),(720,521),(551,526),(358,529),(185,524)]
# Species marks are keyed to bank shelves rather than distributed on a rectangular grid.
TREES=[(69,387,47,1),(105,390,26,2),(298,410,26,4),(355,419,37,6),(396,418,22,9),
 (814,357,61,11),(863,365,33,14),(755,284,37,18),(797,286,21,20),(130,287,25,21),(157,287,19,23),
 (207,505,26,25),(242,508,17,27),(692,471,53,30),(727,470,30,31)]
ROCKS=[(.125,.75,11),(.14,.86,7),(.355,-.02,14),(.369,.24,8),(.379,.6,6),(.40,.92,5),(.64,.66,6),(.75,-.7,4)]

def curve(vertices, closed=False, steps=14):
    p=np.asarray(vertices,float)
    if closed: p=np.concatenate((p[-1:],p,p[:2]))
    else: p=np.concatenate((p[:1],p,p[-1:]))
    u=np.linspace(0,1,steps,endpoint=False)[:,None]
    parts=[]
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
        parts.append(.5*(2*b+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u*u*u))
    return np.vstack(parts+[parts[0][:1] if closed else p[-2:-1]])

def camera(pts,cam):
    a=np.asarray(pts,float)
    x=a[:,0]-500
    depth=(a[:,1]-326)/math.sin(math.radians(34))
    z=a[:,2] if a.shape[1]==3 else 0.
    yaw,elev,scale=CAMERAS.get(cam,(0,34,.97))
    t,e=map(math.radians,(yaw,elev))
    return np.column_stack((500+scale*(math.cos(t)*x-math.sin(t)*depth),
        321+scale*(math.sin(e)*(math.sin(t)*x+math.cos(t)*depth)-math.cos(e)*z)))

def water(revision=False):
    data=np.array(RIVER,float)
    if revision:
        data[0,0]=-45
        data[-3:,:2]=[[750,202],[728,194],[709,186]]
        data[2:9,0]+=np.array([0,8,24,43,44,34,20])
        data[2:11,1]+=np.array([0,3,7,11,9,8,2,-5,-8])
    p=curve(data,steps=23)
    xyz=p[:,:2]
    # solve normals in horizontal world units, then return to the map coordinates
    grad=np.gradient(xyz,axis=0)
    grad[:,1]/=math.sin(math.radians(34))
    normal=np.c_[-grad[:,1],grad[:,0]]
    normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),.001)
    normal[:,1]*=math.sin(math.radians(34))
    return xyz,normal*p[:,2,None],np.linspace(2.2,0,len(p))

def rim(xy,h):
    return np.c_[xy,np.broadcast_to(h,len(xy))]

def atwater(q,k,rev=False):
    c,n,h=water(rev)
    i=min(len(c)-1,max(0,round(q*(len(c)-1))))
    return c[i]+k*n[i]

def terrain(name,rev=False):
    b=np.array(TERRACE if name=='terrace' else FORE,float)
    if rev and name=='terrace':
        b[:,0]+=26*(1-(abs(b[:,0]-425)/475)**2)
        b[:,1]+=5+10*(b[:,0]-100)/560
    return curve(b,True)
# Redrawn connected top and toe of each cultivated/rock ledge.
LEDGES=[
 [(18,385),(87,364),(164,365),(230,373),(322,384),(420,388),(506,388),(595,377),(632,368)],
 [(17,370),(86,346),(147,341),(220,351),(314,365),(420,374),(518,376),(585,369)],
 [(49,348),(102,325),(162,322),(222,329),(286,345),(370,352),(445,356),(493,357)],
 [(117,320),(151,307),(199,306),(241,313),(285,326),(321,331)]]
SHOULDER=[(659,217,0),(675,212,23),(693,204,48),(711,199,62),(729,198,57),(743,200,41),(750,203,22),(749,207,0)]
