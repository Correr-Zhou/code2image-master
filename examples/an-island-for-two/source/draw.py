"""An Island for Two. Build editable SVG curves on orthographic guides, in cm."""
from pathlib import Path
from math import cos, sin, radians, sqrt, hypot
import json
import sys

HERE = Path(__file__).resolve().parent
PARAM = json.loads((HERE / "parameters.json").read_text())
C = PARAM["colors"]
def fmt(x): return f"{x:.3f}".rstrip("0").rstrip(".") or "0"
def coords(p): return " ".join(fmt(v) for v in p)
def color(c): return C.get(c,c)
def shape(d,fill): return f'<path fill="{color(fill)}" d="{d}"/>'
def stroke(d,fill,width): return f'<path fill="none" stroke="{color(fill)}" stroke-width="{fmt(width)}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
def group(id,content): return f'<g id="{id}">\n{content}\n</g>'
def wrap(t,content): return f'<g transform="{t}">{content}</g>'
def dot(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color(c)}"/>'
def ribbon(pts,ink):return shape('M'+'L'.join(coords(p) for p in pts)+'Z',ink)
def solved_joint(root,end,lengths,side):
    dx,dy=end[0]-root[0],end[1]-root[1];span=hypot(dx,dy)
    a,b=lengths;t=(a*a-b*b+span*span)/(2*span);h=sqrt(a*a-t*t)*side
    return (root[0]+(t*dx-h*dy)/span,root[1]+(t*dy+h*dx)/span)
K=PARAM['camera']['scale']; OX,OY=PARAM['camera']['origin']
AZ,EL=map(radians,(PARAM['camera']['yaw'],PARAM['camera']['elevation']))
def project(x,y,z):
    return (OX+K*(cos(AZ)*x-sin(AZ)*y),OY-K*(sin(EL)*(sin(AZ)*x+cos(AZ)*y)+cos(EL)*z))
def upright(pos,height,depth=0,mirror=False):
    x,y,z=pos;sign=-1 if mirror else 1
    return 'matrix('+coords((K*cos(AZ),-K*sin(EL)*sin(AZ),0,sign*K*cos(EL),*project(x,y+depth,sign*(z+height))))+')'
def soften(pts,fraction=.13):
    corners=[]
    for i,p in enumerate(pts):
        prev,nxt=pts[i-1],pts[(i+1)%len(pts)]
        corners.append(([p[j]+(prev[j]-p[j])*fraction for j in range(2)],p,[p[j]+(nxt[j]-p[j])*fraction for j in range(2)]))
    return 'M'+coords(corners[0][0])+''.join('L'+coords(a)+'Q'+coords(p)+' '+coords(b) for a,p,b in corners)+'Z'
PERSON=(-24,3,6); DOG=(94,-6,2.4); PH=172; DH=52
STONE=[(-67,4),(-60,20),(-17,28),(24,26),(51,15),(56,-6),(42,-22),(1,-29),(-57,-20)]
PAVING=[(77,-26),(75,2),(94,37),(306,95),(452,98),(443,-70),(174,-56)]
def floor_path(pts,z):return soften([project(x,y,z) for x,y in pts])
def leash_curve(reflect=False):
    a=(PERSON[0]+37,PERSON[1]-8,PERSON[2]+PH-92)
    b=(DOG[0]-19.7,DOG[1]-2.5,DOG[2]+DH-27.3)
    mid=[(v+w)/2 for v,w in zip(a,b)];mid[2]-=2*PARAM['leash_sag_cm']
    p=[coords(project(x,y,-z if reflect else z)) for x,y,z in (a,mid,b)]
    return 'M'+p[0]+'Q'+p[1]+' '+p[2]
LEGS=[(6,(-23,95),(-31,165),'farTrouser'),(-5,(-20,94),(-11,165),'trousers')]
def trousers(hip,ankle,c,near):
    x,y=hip; a,b=ankle
    k,l=solved_joint(hip,ankle,(37,38),-1)
    volume=shape(f'M{x-13} {y-5}Q{x-13} {y+11} {k-11} {l-3}Q{k-10} {l} {k-11} {l+4}L{a-5.5} {b-17}l1 5 8.7 1.2 3.4-14.5Q{k+9} {l+7} {k+9.2} {l+.5}q.3-2.4-2-7.5L{x+8} {y-5}Z',c)
    if near:
        volume+=shape(f'M{x-4} {y+3}Q{k-6} {l-11} {k+2} {l-3}l-6 2 5 3-5 1-7 15 3-19Q{k-8} {l-12} {x-4} {y+3}Z','trouserLight')
    return volume
def boot(a,near):
    # The leg disappears under the tilted rim. The toe and outsole share their leading edge.
    s=shape(f'M{a-7.6} 144.4q6 .9 13.5-1l-1.4 16.4q-.2 3.6 4.5 4.8l7.4 1.7q4.9 1.2 4.6 5.6h-30.1l.1-6.2 2.4-6.6Z','boot' if near else 'sole')
    s+=shape(f'M{a-9.1} 169.9q15 .8 29.7-.7l.4 2.7q-12.1 1.1-20.5.7l-1.7-.7-2.1.8-5.8-.1Z','sole')
    s+=stroke(f'M{a-6.8} 146.4q5.1 1 10.5-.5','bootGleam',1.25)
    if near:
        s+=shape(f'M{a-5.4} 148.2l2.3.1-1.9 10.8-1.7 3.1Z','bootGleam')
        s+=stroke(f'M{a+5} 168.2l11.4 1','rubber',.8)
    return s
def head():
    # Small, downturned profile, framed by the underside of an oilskin rain hat.
    s=shape('M-7 8C-10 18-6 26 2 29l9 5 8 1 3-3.7-.1-2.2 2-1.1-1.1-2.6 4.8-.7q1.1-.6.3-1.8l-4.7-5.9.4-5.2Q21 6 15 5Z','skinLight')
    s+=shape('M-5 10 21.4 12.8 23 17.2q-7.5-2.4-11-.4L9.9 24 4 24.6Z','skin')
    s+=shape('M-12 12q-5 4-2.1 10.4-1.8 3.5 2.4 6.2.2 4.2 5.8 4.3 2.1 2.5 6.7 1.4 3.9 2.6 7.2-1.5l3.3-5.8-2.2-4q1.5-4 4.1-4.3l1.1-5.1Z','hair')
    s+=shape('M-13 22q3.8 4.7 8.5 3.9-2.2 2.5-5.4 1.1Z','#40535b')
    s+=shape('M7.9 19.4q4.8-2.5 6.8 1.4 1.2 3.4-2.3 6.4-2.5 1.5-4.4-.7-2-2.7-.1-7.1Z','skinLight')
    s+=stroke('M9.5 22q1.7-2 3.2-.2l-1.1 2.3','skinDark',.88)
    s+=dot(10.4,27,1.15,'hatLight')
    s+=stroke('M19.3 19.1q1.6 1.2 3.4.4','ink',1)
    s+=stroke('M20.9 29.1l2.2-.2','skinDark',.8)
    # Crown, band, brim top and visible lower lip.
    s+=shape('M-12.8 10.7l3.6-12.2q.6-2.3 3.4-2.7l8.6-1.7q6.4-1.4 11.2 2.3l7.4 9.2 4.1 4.5-5.3 5.4Z','hat')
    s+=shape('M-8.3-1.8q6.6-2 11.6-2.8 4.3-.5 7.6 1.7l5.6 6.4q-9.1-7.3-17.4-3.3Z','hatLight')
    s+=shape('M-12.2 8.5q13.7 1.7 31.3.4l3.6 4.7q-19.3 1-36-1.4Z','hatShade')
    s+=shape('M-20.2 12.2q3.7-.7 8.6-2.1 14.6 3 33.8 2.1l12.4 4.3q2.9.8 3.8 2.3-3.9 2.3-11.7 2.1-23-1.2-45.4-5.9-4.9-1.2-1.5-2.8Z','hatLight')
    s+=shape('M-20.6 14.2q21 4.1 42.5 4.9 11 .7 16.5-.3-3.8 2.8-11 2.9-30-1.1-46.2-6.3Z','hatShade')
    # Small downcast eye just below the brim's lit edge.
    s+=stroke('M19.6 21q1.8 1 3 .1','skinDark',.64)
    s+=shape('M20.2 22.9q1.3-.3 2.5-.7-.5 1.4-2.2 1.7Z','ink')
    return s
def person():
    parts=[]
    for i,(depth,hip,ankle,c) in enumerate(LEGS):
        parts.append((depth,trousers(hip,ankle,c,i==1)+boot(ankle[0],i==1)))
    # Far front of the coat and its lining turn away beneath the overlapping outer panel.
    coat=shape('M.3 35.4q14-5 20.2 7.8 8.7 24.1 1.7 40.5l-5.6 18.9-8.9 4.7-19.2-2.8Z','shade')
    coat+=shape('M-5.5 35.5q10.3-3 18.6 5.4c5.1 20.5 4.8 44.6-2.6 64.6q-10 5.3-26 5.2l-4.2-2.1q-15.8 1.7-34.9-2.8 6.9-7.4 11.1-20.3c5.6-17.7 15.1-42.4 38-50Z','coat')
    coat+=shape('M-6 43q-10 22.3-13.6 43.4l-4.5 12.2 2.3-15.3Q-19.5 62.2-6 43Z','yoke')
    coat+=shape('M13 66q2.2 26-3.4 39.2l-13.7 3.4q5-16.3 3.3-29.2Z','shade')
    coat+=stroke('M-49.6 103.8q15.8 2.5 27.3 1.6','shade',.78)
    # Single diagonal welt, let the flap occlude the opening.
    coat+=shape('M-29.1 76.6l15.5-5.1-.8 3.3-15.7 6.2Z','rust')
    coat+=shape('M-30 75.6l17-6.1-.3 3.2-16.9 6.3Z','yoke')
    parts.append((0,coat))
    neck=shape('M0 29.2l16.2-5.1 4.9 10.7-8.2 11.1-16-7.4Z','skin')+shape('M1.1 32l11.3-.3 4.8 4.5-3.4 5.6Z','skinDark')
    parts.append((-1,neck))
    hood=shape('M-12.4 34q9.5-6.4 17.8-4.3l8.8 8.2-7.5 5.3q-15.2 4.3-37.9 19.5.8-13.4 18.8-28.7Z','yoke')
    hood+=shape('M-31.2 62.7q17.6-14.7 37.9-19.5l5.7-4.7 1.4 3.2q-12.8 6.7-25.6 11.8Z','shade')
    hood+=stroke('M-21 47.2q7.1-8 18.4-10.4','coat',1)
    hood+=shape('M-20.8 49.7q-.1 2.5-1.8 3.4-1 .3-.8-.8.4-1.3 2.6-2.6Z','#ffbb80')
    hood+=dot(-18.7,47.7,.62,'#ffbb80')
    parts.append((-1.3,hood))
    parts.append((-2,wrap('translate(7 2) rotate(23 9 30)',head())))
    # Set the curved sleeve around the study's fixed elbow and wrist.
    ex,ey=solved_joint((6,44),(28,87),(29,26),1)
    sleeve=shape(f'M-.4 42.5q3.2-6.7 8.5-4.2 9.6 3.1 8 15.2l-2.8 16.8 4 3.9 17.4 9.8-5.1 9.1Q{ex+5} {ey+11} {ex-3.6} {ey+7.2}q-5.5-1.9-5.9-7.5Q-4 52-.4 42.5Z','sleeve')
    sleeve+=shape('M1.5 70.2l10.8 1.9 5.8 4.8q-8.1-3.3-15.3-3.4Z','shade')
    sleeve+=stroke('M1.4 46.5q2.2-5.5 6.4-5.3','yoke',1.1)
    sleeve+=shape('M25.1 80.6l8.9 4.5-4.4 8.3-9.6-5.1Z','yoke')
    sleeve+=dot(27.5,88.5,1.05,'rust')
    parts.append((-7,sleeve))
    # Fingers behind the handle and a bent thumb on its near side.
    palm=shape('M31.4 84.9q2.5.1 4.7 2.4l3.4 1.4q2.2.3 2.9 2.5l-.3 3.9q-1.1 2.4-3.6 1.3l-4.4-2.6-4.1-1.7-2-1.8Z','skinLight')
    palm+=shape('M38 92.1q1.3 2.8 4.4 1l-.4 2.5q-1.2 1.9-3.3.7l-2.9-1.8Z','skin')
    parts.append((-8,palm))
    thumb=shape('M34.3 88.3q2.9-.4 4.3 1.5l2.6 2.4q.5 1.2-.7 1.7-1 .5-2.4-.8l-3.1-1.4-1.8-1.3Z','skinLight')
    thumb+=stroke('M35.3 91.8l2.9 1.2q1.6 2 2.8.6','skinDark',.55)
    parts.append((-8.15,thumb))
    return parts
def dog():
    # Wire-haired terrier: a long low topline, slightly tucked belly, compressed hock
    # and a raised wrist. Three loaded feet and the decision-making fourth.
    tail=shape('M26.8 26.6q4.1-2.8 8.8-6.9 6.2-5.1 8.2-11.4 1.8-5.1 1.6-9 4.8 3.4 3.8 11.3-.8 6.3-6 12.9-4.3 5.6-12.4 8.2Z','ink')
    tail+=shape('M43.3 9.8q2.6-6.7 2.1-10.5 4.4 3 4 9.2l-1.9-1.2-.2 2.7-1.8-1Z','cream')
    far=shape('M-8.8 26.3l9.9.7-3.4 13.6-3.8 7.4q.9 2.5-.6 3.4l-8 .4q-1-3.6 4-4.5l2.2-9Z','trousers')
    far+=shape('M17.5 28.5l10-3.9 3.3 6.1-5.5 7.2 5.2 7.5 3 1.8-1.6 4.6-9 .2q-.5-2.3 3.3-4l-9.7-9.3Z','trousers')
    body=shape('M-23.1 11.7q8.6-.9 14.6 6.1l4.2.9-1.4 1.2q10.7 3.3 22.4.2 11.9-2.9 15.8 5.3 2.1 5.6-3.7 11.2l-5.4 4.1-3 7.4q1.2 2.5-.9 3.8l-9.1.1q-.6-3.4 4.6-4.7l1.5-9.9q-2-2.4-4.3-3.7-7.1 3.4-16.6 1.5l-5.3-2.4-6.4 7.6q-2 1.4-4 .1l-7.9-3.2q-.1-3.7 3.4-4.1l5.4.8 4.8-9.1-8.7-2.6Z','cream')
    body+=shape('M4.6 21q6.2 1.5 13.3-.6 10.9-2.1 14.4 5 1.7 4.3-2.5 9.3l-6.5 3.3-2.6 4.7q1.7-7.4-4.3-10.9-6.1-3.5-6.6-6.1-1.8-3.2-5.2-4.7Z','ink')
    body+=shape('M-10 31.1q5.2.1 8.9 2.6-3.9.4-7.3-1l-6.7 8.4-3.8-1.1 4.7-3.3Z','furShadow')
    body+=stroke('M12.5 49.9l-.8 1.6m3.6-1.6-.7 1.6','tan',.62)
    # A red leather collar passes under the overlapping ear. Bright clasp at nape.
    collar=shape('M-16.4 14.7q4.2 1 7.7 4.1l-5.8 11.8-5.4-2.2Z','collar')
    collar+=stroke('M-16 23.6l-1.1 2.7','metal',1.6)
    face=shape('M-37.5 13.9l5.6.5 3.1-2.6 1.1-2.8q1.5-3.6 6.9-3.2 3 .2 5.7 3.1 5.5 2.1 7 7.1l-3.8 7.8-3.9 2.1.6 2.4-5.4-2.2-1.5.9-2-2.3q-7.1 1.3-11.8-2.4l-2.5-3.4Z','cream')
    face+=shape('M-27.4 11.1q1.5-5.7 6.8-5.3l6.1 4.2q-2.8 7-6.7 9l.5-3.8q-3.2-2.9-7.9-1.4Z','tan')
    face+=shape('M-19.9 7.5q3.5-4.3 8-.8l5.5 6.7-4.1 8.2q-1.2 1.9-2.8.2-4.4-6-5.7-12.1Z','ink')
    face+=shape('M-18.2 8.5q4.4-.6 7 2.8l-4-.3Z','#41515a')
    face+=shape('M-26.1 13.8q2.4-2 4.3-.3-.4 2.4-3 2.2Z','ink')
    face+=dot(-24.5,13.7,.47,'cream')
    face+=shape('M-39 13.6q1.9-1.1 5.7.1l-.8 3.9-2.5 1.2-2.5-2.8Z','ink')
    face+=stroke('M-35.9 18.7q3.3 2.4 7.1 1.6','ink',.65)
    face+=shape('M-36 19.6l1.4 3.1 2.6-.2 2.5 1.8 1.6-2.6Z','cream')
    hardware=stroke('M-19.9 27.5l2.7-1.1q1.4-.7.9-2l-.2-.9','lead',1.8)
    hardware+=stroke('M-19.5 27.2l2.3-.9q1.3-.5.9-1.6','metal',.8)
    hardware+=stroke('M-17.8 24l2.3.5','metal',1.1)
    return [(3,tail),(4,far),(0,body),(-1,collar),(-2,face),(-2.6,hardware)]
def waves():
    # Reflected sky occupies the far field in long bands with tapered return strokes.
    s=shape('M0 0H1000V562.5H0Z','water')
    s+=shape('M0 0H1000V71c-64-3-104 1-159 8l36 .8c-42 5.8-96 6.9-148 9.7l28-6.3c-74 3.2-139 17-228 14.4l42-6.4c-56 .2-119 9.4-180 9.6l27 1.1C265 115 128 99 0 123Z','sky')
    s+=shape('M0 131c69-11 131-9 202-10.6-22 3.1-39 5.8-65 6.7l176-4.6c-66 11.1-161 7.5-216 14.3l28-.6C91 141 38 139.8 0 147Z','paleWater')
    s+=shape('M822 100c56-5.4 102-8 178-6v4.6l-137 5.6 26-5.1Z','paleWater')
    s+=shape('M0 401c76 0 136-14.6 203-17.6-21 5.3-42 7.5-64 12.2l76-5c-40 9-92 12.7-140 16.7L0 421Z','trough')
    s+=shape('M0 467c44-3.2 61-3.2 90-2.2-27 4-59 7.8-90 9.4Z','trough')
    s+=shape('M778 453.3c83-5.3 151-20.6 222-18.8V447c-51 1.6-91 15.6-143 14.3l34.3-7.4c-34.8 1.8-70.4 5.3-113.3-.6Z','paleWater')
    s+=shape('M1000 510.1c-61 3.2-111 14.2-182 13.3l40-9.9c-94 9.8-137 9.8-201 9.8l51.8-8.1c-57.4 1.1-99.6 9.1-154.8 9l17-7c-80 6.4-124 23.4-224 21.6l37-8.2c-104 2.7-225 28.3-383 23.1V562.5h1000Z','trough')
    return s
def ripple(x,y,rx,ry,strength=1):
    # Each arc is a closed wedge. The far and near edges lose different lengths.
    s=shape('M-1 .02C-.97-.67-.43-1.11.24-.96-.47-.99-.87-.42-1 .02Z','paleWater')
    s+=shape('M-.83 .45C-.44 1.15 .51 1.13 .96 .29 .7 1.27-.39 1.54-.83 .45Z','glint')
    s+=shape('M-.54 .07C-.37 .54 .32 .61 .6 .2 .42 .82-.33 .79-.54 .07Z','trough')
    return f'<g opacity="{strength}" transform="translate({x} {y}) scale({rx} {ry})">{s}</g>'
def water_marks():
    s=ripple(134,201,59,8,.88)+ripple(813,158,54,6,.85)+ripple(783,483,99,13,.78)
    s+=shape('M72 213.9q33.2 4.9 62 2.8-33.6 4.7-62-2.8Z','paleWater')
    s+=shape('M135 197.8q10.2 1 19.3-1.5-5.1 3.1-19.3 1.5Z','glint')
    s+=shape('M690 184q15.4-2.4 23.3-.6-10.2.4-23.3.6Z','glint')
    s+=shape('M79 329q31.9-4.3 66.1-4.5-42.5 5.6-66.1 4.5Z','paleWater')
    s+=shape('M908 126.7q23.5-4.3 47.8-3.9-19.1 1.8-47.8 3.9Z','sky')
    return s
def drift_leaf(x,y,size,angle):
    s=shape('M-13 0q4.4-4.9 8.8-5.5l.5 1 2.3-2.2Q4.3-8 13-6.8 7-1.1 1.6.4L0 .1l-1.9 1.4Q-9.2 3.5-13 0Z','#aa7652')
    s+=shape('M-12.7-.1Q-1.4-1.3 13-6.8 4.8.2-1.9 1.5-8.7 3-12.7-.1Z','#d6a970')
    s+=stroke('M-17.5.1q2.2 1.3 6.1-.4','#8d6e55',.9)
    return wrap(f'translate({x} {y}) rotate({angle}) scale({size})',s)
def submerged_walk():
    # Discontinuous seams under the water give the far blue field a shallow bed.
    s=stroke('M0 242l74-18m19-4.4 97-22.9m-47 11.4-51-15.1m42.5 12.8 3.9 1.1','submerged',1.5)
    s+=stroke('M27 332.5l94-19.5m17-3.5 52-10.2m-28 5.2 55 20','submerged',1.8)
    return s
def figure_defs(parts,id,names):
    return '\n'.join(group(id+'-'+name,s) for (_,s),name in zip(parts,names))
def use(id,transform=''):
    return f'<use xlink:href="#{id}"'+(f' transform="{transform}"' if transform else '')+'/>'
def figures(parts,pos,h,names,id,mirror=False):
    return '\n'.join(use(id+'-'+name,upright(pos,h,d,mirror)) for (d,_),name in zip(parts,names))
def contacts():
    # Small directional footprints from the boot/ankle and paws, clipped to the
    # top of each support. The overcast light descends from upper left.
    out=[]
    for pos,soles,surface in [(PERSON,[(leg[2][0],leg[0],28) for leg in LEGS],'stone-top'),(DOG,[(-9,4,8),(27,4,8),(15,0,9)],'bank-top')]:
        shading=''
        for x,y,width in soles:
            h=16 if pos==PERSON else 5
            pts=[(x-6,y-2),(x+width-9,y-2),(x+width-9+h*.44,y+5+h*.36),(x-6+h*.44,y+6+h*.36)]
            shading+=shape(soften([project(pos[0]+u,pos[1]+v,pos[2]) for u,v in pts],.24),'#d1b78b' if pos==PERSON else '#6b8798')
        out.append(f'<g clip-path="url(#{surface})">{shading}</g>')
    return ''.join(out)
def rock_and_bank():
    # The sides use corresponding top and submerged perimeter points.
    s=shape(floor_path(PAVING,0),'pavingEdge')+shape(floor_path(PAVING,2.4),'paving')
    paving=shape('M524 334c87 4 139-1 234-12l-43.2 8.1c84-3.1 128-13.7 213.9-14.1l-48 6.2q62.9.8 122.3-6.5v13.1c-64.2 1.4-130 10-211 11.6l42.5-7.9q-177.8 21.8-309 10.2Z','pavingLight')
    paving+=shape('M651 370.8q72.2 2.6 124.7-.6l-30 4q36.9-.2 81.5-2.8-93.4 10.9-176.2-.6Z','#90a9b5')
    for x in [168,279]:
        a=project(x,95,2.4); b=project(x-8,-61,2.4)
        paving+=stroke('M'+coords(a)+'L'+coords(b),'pavingEdge',2)
        paving+=stroke('M'+coords((a[0]+1.7,a[1]))+'L'+coords((b[0]+1.7,b[1])),'pavingLight',1)
    # A flush slotted drain on the wet footway, turned in the same ground plane.
    drain=[(229,-4),(253,-4),(253,9),(229,9)]
    paving+=shape(floor_path(drain,2.42),'pavingEdge')
    for x in (231,235,239,243,247,251):
        paving+=stroke('M'+coords(project(x,-1.5,2.43))+'L'+coords(project(x,6,2.43)),'#5f7e8d',1.7)
    s+=f'<g clip-path="url(#bank-top)">{paving}</g>'
    # The water meets the wall in a broken, pale double edge.
    s+=shape('M567 371.1q12.3 9.1 21.7 10.3l-6.5-1q38.8 5.5 69.7 6.8-28.1.8-65.1-3.8-12.3-1.3-19.8-12.3Z','paleWater')
    s+=shape(floor_path(STONE,-.5),'stoneFoot')
    s+=shape(floor_path(STONE,3.3),'stoneEdge')
    s+=shape(floor_path(STONE,6),'stone')
    stone=shape('M268 329q123-15 224.1 6.7l-16-3.1 37.1 8q-18.1.3-48.5-4.9-101.2-9.9-196.7-3.1Z','stoneLight')
    stone+=stroke('M474 364.7l6.3-3.3 6.6.1 5.8-4.7','stoneEdge',.9)
    stone+=shape('M383.3 363.6l4.2-1.3 2.8.5-2.5 1.2Z','stoneEdge')+shape('M396 362.5l1.8-.7 1.9.7-1.4.6Z','stoneEdge')
    stone+=shape('M307.1 367.7l5.1.5-1.4 1.2-5.1-.3Z','stoneLight')
    s+=f'<g clip-path="url(#stone-top)">{stone}</g>'+contacts()
    return s
def mirror_bands():
    # The water-plane mirror is sampled in wide, slightly offset wave facets.
    # Smooth nonparallel cut edges keep red and blue reflections legible between crests.
    bands=[(293,383,0),(383,396,1.6),(397.3,414,-2.8),(416.3,438,1.9),(441,457,-4.9),(460,484,4.3),(487.8,516,-6.4),(520,545,5.5),(548,585,-8.7)]
    masks=[]; body=[]
    for i,(top,bottom,dx) in enumerate(bands):
        edge=f'M-100 {top+5}Q215 {top+5} 399 {top}T790 {top-2}L1100 {top-4}V{bottom-3}Q790 {bottom-7} 603 {bottom-3}T278 {bottom+3}L-100 {bottom+7}Z'
        masks.append(f'<clipPath id="ripple-{i}"><path d="{edge}"/></clipPath>')
        body.append(f'<g clip-path="url(#ripple-{i})">'+use('water-mirror',f'translate({fmt(dx*PARAM["water_distortion"])} 0)')+'</g>')
    # Reflected stone rim is interrupted by the quiet crests along its edge.
    body.append(shape('M236 393.1c31.5 13.9 94.3 13.3 146.5 6.6-32.4 7.5-109.8 11.7-146.5-6.6Z','paleWater'))
    body.append(shape('M456.4 394.1c34.1-4 70.1-14.5 83.5-23.8-6.6 10.8-42.9 21.8-83.5 23.8Z','paleWater'))
    return ''.join(masks),''.join(body)
def build():
    p=person();d=dog()
    pn=['rear-leg','near-leg','raincoat','neck','hood','head-and-hat','reaching-sleeve','palm','thumb']
    dn=['tail','far-legs','body-and-lifted-paw','collar','muzzle-and-ear','lead-clip']
    grip=stroke('M37.1 93.1q-10.6-10.4-7.3-14.1 3.8-4.2 8.3 6.3l2.6 7.8','lead',1.35)
    defs=figure_defs(p,'pedestrian',pn)+figure_defs(d,'terrier',dn)+group('wrist-loop',grip)
    defs+=f'<clipPath id="stone-top"><path d="{floor_path(STONE,6)}"/></clipPath><clipPath id="bank-top"><path d="{floor_path(PAVING,2.4)}"/></clipPath>'
    def actors(ref):
        # Place loop and line behind the fingers, clasp behind the ear.
        lead=stroke(leash_curve(ref),'lead',2.25)
        return lead+figures(p[:-1],PERSON,PH,pn[:-1],'pedestrian',ref)+use('wrist-loop',upright(PERSON,PH,-8.06,ref))+figures(p[-1:],PERSON,PH,pn[-1:],'pedestrian',ref)+figures(d,DOG,DH,dn,'terrier',ref)
    defs+='<filter id="mirror-colors" color-interpolation-filters="sRGB" x="-.08" y="-.08" width="1.16" height="1.16"><feColorMatrix type="matrix" values=".57 .04 .03 0 .19  .14 .31 .18 0 .32  .09 .18 .26 0 .40  0 0 0 1 0"/></filter>'
    defs+=group('water-mirror','<g filter="url(#mirror-colors)">'+actors(True)+'</g>')
    clips,mirror=mirror_bands()
    defs+=clips
    s=group('floodwater',waves()+submerged_walk()+water_marks())
    s+=group('floating-leaves',drift_leaf(134,198.9,.84,-6)+drift_leaf(164,210,.44,16)+drift_leaf(802,481,.79,172))
    s+=group('broken-reflections',mirror)
    s+=group('wet-pavement-and-dry-stone',rock_and_bank())
    s+=f'<g clip-path="url(#bank-top)" opacity=".26">{mirror}</g>'
    s+=group('at-the-crossing',actors(False))
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2560" height="1440" viewBox="0 0 1000 562.5">\n'
            '<title>An Island for Two</title>\n<desc>A pedestrian waits with a loose leash on the far side of a dry stone. A small terrier lifts a paw over the flooded walk.</desc>\n'
            '<defs>\n'+defs+'\n</defs>\n'+s+'\n</svg>\n')
if __name__ == '__main__':
    (Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'island.svg').write_text(build())
