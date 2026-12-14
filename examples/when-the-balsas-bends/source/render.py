"""When the Balsas Bends. Run from any directory, with or without an output argument."""
import argparse, math, random,json
from pathlib import Path
import numpy as np
from PIL import Image
from land import camera, curve, rim, water, atwater, HILLS, LEDGES
from paint import Brush, compose, blend
from plants import tree, tuft, cactus, prickly_pear

ROOT=Path(__file__).resolve().parent
P=json.loads((ROOT/'parameters.json').read_text())
# Formal shoulder has a longer visible toe that crosses the final water reach.
OUTCROP=[(647,221,0),(662,216,9),(676,213,25),(690,213,42),(705,211,56),(720,211,60),(733,212,51),(744,213,40),(753,216,30),(763,216,16),(767,216,7),(775,217,0)]
C,N,H=water(True)
CRESTS=['#b7925e',P['sienna'],'#848451','#a86b48']
ROCK_GROUPS=[(.105,-.38,10),(.119,-.30,6),(.135,-.58,4),(.317,.30,9),(.341,.52,5),(.357,.13,16),(.373,.29,11),(.394,.58,6),(.408,.82,4),(.577,-.55,7),(.596,-.68,4),(.697,.39,5),(.709,.64,3),(.791,-.4,3.4)]
# Species, heights, bank locations and distinct branching seeds remain editable.
GROVES=[(77,386,62,31,'copal'),(108,385,37,37,'fig'),(138,390,20,43,'willow'),
 (302,416,24,47,'fig'),(345,428,45,67,'willow'),(382,428,29,70,'willow'),
 (187,495,25,80,'copal'),(224,500,19,83,'fig'),(267,505,14,88,'willow'),
 (687,483,31,61,'willow'),(713,471,48,60,'willow'),
 (828,380,66,93,'willow'),(886,395,91,94,'copal'),(923,403,35,97,'fig'),
 (747,283,36,101,'fig'),(775,279,25,103,'willow'),(809,279,18,109,'willow'),
 (135,294,29,117,'copal'),(164,294,17,120,'fig'),(190,288,12,129,'copal')]

def pr(a): return camera(a,'C')
def pt(x,y,h=0):return pr([[x,y,h]])[0]
def trace(b,data,c,w,t=.38):
    b.line(pr(data),c,w,t)
def shelf(b,top,color,depth,lip,inner,paint=True):
    a=curve(top);bot=a.copy();bot[:,1]+=np.sin(np.linspace(0,math.pi,len(a)))**.55*depth
    if paint:b.shape(pr(np.vstack((a,bot[::-1]))),color)
    trace(b,a,lip,1.7);trace(b,bot,inner,1.35);return a,bot

def ridge(b,v,face,idx,detail):
    rng=random.Random(845+idx);v=np.asarray(v,float).copy()
    if idx==3:
        # Leave natural bark in the pass even where the nearer hillside occludes the channel.
        v[:,0]+=31*np.exp(-((v[:,0]-763)/47)**2)
    top=curve(v,steps=15);floor=top.copy();floor[:,2]=0
    t=np.linspace(0,1,len(top)); floor[:,1]+=2.7*np.sin(2.4*t*math.pi)*np.sin(math.pi*t)
    b.shape(pr(np.vstack((top,floor[::-1]))),face)
    # Relatively quiet bands, broken in places by soil of a different color and by growth.
    if idx in (1,2,3):
        for j,(lo,hi,g0,g1) in enumerate([(.03,.43,.0,.42),(.20,.71,.28,.51),(.53,.96,.0,.28),(.48,.88,.66,.85)]):
            j0=int(len(t)*lo);j1=int(len(t)*hi);sel=top[j0:j1].copy();u=np.linspace(0,1,len(sel));rr=np.sin(u*math.pi)**.77
            near=sel.copy();far=sel.copy()
            near[:,2]*=g0+.03*np.sin(7*u);far[:,2]*=g0+(g1-g0)*rr+.03*np.sin(7*u)
            shade=blend(face,'#b48c50' if j%2==0 else '#72593f',.28 if idx!=2 else .39)
            b.shape(pr(np.vstack((far,near[::-1]))),shade)
            trace(b,far,'#755335' if idx!=2 else '#666742',1.15,.82)
    trace(b,top,P['ink'] if idx else '#8b6c48',2.1 if idx in (1,3) else 1.55)
    # The ground line opens here and there, as in a pen-drawn terrain vignette.
    for f0,f1 in [(0,.27),(.31,.63),(.70,.94)]:
        trace(b,floor[int(len(t)*f0):int(len(t)*f1)],'#796341',1.15,.8)
    if not detail:return
    # Successive hillside contours change their spacing and stop before adjoining gullies.
    for j in range(3 if idx!=0 else 2):
        for i0,i1 in [(.035,.32),(.37,.63),(.69,.94)]:
            i0+=rng.uniform(-.018,.018);i1+=rng.uniform(-.016,.016)
            sl=slice(int(i0*len(t)),max(3,int(i1*len(t))))
            q=top[sl].copy();u=t[sl];q[:,2]*=(.18+j*.27 + .053*np.sin(u*14+idx+j)+.018*np.cos(u*31))
            trace(b,q,blend(face,'#d9ba79',.67),1.7 if j==0 else 1.18,.72)
    # Painted short upright scrub units cling to each slope. Denser in a gully, open near the crest.
    for i in range(int((top[:,0].max()-top[:,0].min())*.38)):
        ix=rng.randrange(2,len(top)-2);v0=top[ix];hght=v0[2]
        if hght<12:continue
        f=rng.uniform(.06,.95);u=t[ix]
        if math.sin(5.7*u*math.pi+f*4+idx)<-.31:continue
        q=v0.copy();q[2]*=f
        sz=rng.uniform(1.8,4.6)*(1.12 if idx in (1,3) else .9)
        x,y=pr([q])[0]
        if i%4==0:
            b.stroke([(x-sz*.58,y),(x-.4*sz,y-.72*sz),(x,y-sz),(x+.38*sz,y-.4*sz)],blend(face,P['ink'],.59),.8)
        else:
            tuft(b,x,y,sz,'scrub',rng,{'ink':blend(face,P['ink'],.56)})
    # Small patches of standing growth turn with the formed slope. The outlines of the
    # patches remain permeable, while their denser cores carry a regional pen rhythm.
    if idx in (1,2,3):
        patches=([(0.24,.67,.058,.20),(0.55,.36,.049,.18),(.14,.34,.030,.18)] if idx==1 else
                 [(.61,.74,.055,.18),(.72,.31,.050,.15),(.28,.43,.049,.22)] if idx==2 else
                 [(.42,.60,.12,.19),(.76,.28,.10,.18)])
        for cx,cf,span,height in patches:
            for j in range(47 if idx!=3 else 31):
                u=cx+rng.gauss(0,span*.49); f=cf+rng.gauss(0,height*.49)
                if f<.06 or f>.96 or abs(u-cx)>span or abs(f-cf)>height:continue
                ix=min(len(top)-2,max(1,int(u*len(top))));loc=top[ix].copy()
                loc[2]*=f
                x,y=pr([loc])[0];sz=rng.uniform(1.85,3.4)
                c=blend(face,'#473e2e',rng.uniform(.58,.81))
                b.stroke([(x-.67*sz,y),(x-.46*sz,y-.73*sz),(x-.10*sz,y-.98*sz),(x,y-.17*sz)],c,sz*.33,.64)
                if j%3: b.stroke([(x,y),(x+.34*sz,y-.69*sz),(x+.63*sz,y-.72*sz)],c,sz*.31,.78)
    # A ridge can carry a few larger, distinct candelabrum silhouettes.
    if idx in (1,2,3):
        for f,sc in [(.18,10),(.22,6),(.49,8),(.71,12),(.74,6)]:
            ix=int(len(top)*f)
            q=top[ix].copy();q[2]*=.89
            x,y=pr([q])[0];cactus(b,x,y,sc*.75,ix+idx,P)

def terrace(b,detail):
    contour=[(-15,405),(2,385),(28,355),(77,328),(132,312),(175,307),(222,315),(287,326),(337,339),(404,340),(475,350),(550,352),(602,359),(632,368),(655,378),(634,391),(610,398),(554,409),(509,421),(443,430),(359,433),(292,426),(234,416),(162,413),(95,419),(37,417)]
    a=curve(contour,True);b.shape(pr(a),'#a9955e')
    # Near lip is shared with the striated face, while the higher open terrace shelves descend inside.
    outside=[(-15,405),(37,417),(95,419),(162,413),(234,416),(292,426),(359,433),(443,430),(509,421),(554,409),(610,398),(634,391),(655,378)]
    rim1,rim2=shelf(b,outside,'#a7784c',6,'#c9a865','#765337')
    for j,edge in enumerate(LEDGES):
        upper,lower=shelf(b,edge,['#ae7247','#9d6746','#ac8651','#9f7149'][j],8-j*.8,'#d7b276','#765a3a')
        if detail:
            rng=random.Random(289+j)
            for i in range(4,len(upper)-5,3):
                q=upper[i]; l=lower[i];x,y=pr([q])[0]
                if rng.random()<.64:
                    k=rng.uniform(.35,.81); e=q*(1-k)+l*k
                    trace(b,np.array([q+[rng.uniform(-.4,1.3),.6],e+[rng.uniform(-1,.8),0]]),'#85603e',.68)
            # Dry stalks appear in discrete patches, bent toward the slope, never marching from end to end.
            for i in range(4,len(upper)-5,4):
                if math.sin(i*.13+j*1.5)<-.10:continue
                for h in range(rng.randint(1,3)):
                    q=upper[min(len(upper)-2,i+h*2)].copy();q[1]-=rng.uniform(2,5)
                    x,y=pr([q])[0];tuft(b,x,y,rng.uniform(2.9,5.6),'scrub',rng,{'ink':'#776d42'})
    if detail:
        # Crumbling teeth on the main outer escarpment.
        rng=random.Random(119)
        for i in range(2,len(rim1)-2,2):
            if rng.random()<.6: trace(b,np.array([rim1[i]+[0,1],rim2[i]+[rng.uniform(-2,.5),-.5]]),'#825d40',.7)

def bankbed(b,detail):
    # Thin earth washes finish within the paper in fragments rather than one outlined, enclosed foreground mass.
    pads=[
      ([(10,495),(104,488),(201,497),(283,508),(373,505),(469,494),(524,482),(542,485),(468,510),(394,519),(281,523),(195,511),(100,503)],'#bfa16c'),
      ([(497,493),(605,454),(664,430),(707,404),(744,367),(756,345),(748,332),(728,314),(755,318),(797,345),(818,389),(784,424),(735,447),(658,465),(562,490)],'#c7a46a'),
      ([(752,334),(772,321),(814,321),(866,341),(912,349),(963,378),(983,409),(968,424),(919,423),(882,415),(831,396),(785,374)],'#bfa16a'),
      ([(664,485),(707,470),(760,467),(791,485),(770,495),(717,504),(669,500),(628,494)],'#b99c65')]
    for shape,c in pads: b.shape(pr(curve(shape,True)),c)
    for edge in [[(8,496),(91,491),(155,496),(208,501)],[(300,511),(370,509),(445,502),(485,493)],[(551,482),(596,468),(639,451)],[(754,340),(775,345),(793,354)],[(826,379),(856,391),(900,399),(932,412)],[(655,495),(682,491),(700,495),(741,491)]]:
        trace(b,curve(edge),'#9a7952',1.3,.85)
    if detail:
        for x,y,s,seed in [(160,309,16,1),(205,294,13,2),(246,294,8,3),(785,310,15,4),(794,312,8,7),(845,301,21,8),(862,305,12,9),(50,329,17,11),(39,333,9,13),(676,496,16,16),(665,497,11,17)]:
            p=pt(x,y);cactus(b,*p,s,seed,P)
def river(b,detail):
    length=len(C); rng=random.Random(809)
    phase=np.linspace(0,30,length)
    # Seasonal gravel splays widen unevenly along inner banks; water follows one channel.
    pos=1.34+.25*np.sin(phase*.64)+.08*np.sin(phase*2.9)
    neg=1.37+.22*np.cos(phase*.85+1)+.09*np.sin(phase*2.2)
    def ribbon(upper,lower,color):
        b.shape(pr(np.vstack((rim(upper,H),rim(lower[::-1],H[::-1])))),color)
    ribbon(C+N*pos[:,None],C-N*neg[:,None],'#c9a66e')
    for side,arr in [(1,pos),(-1,neg)]:
        for start,end in [(0,.18),(.21,.41),(.43,.57),(.60,.71),(.77,.93)]:
            j,k=int(length*start),int(length*end)
            u=C+side*N*arr[:,None]
            trace(b,rim(u[j:k],H[j:k]),'#98704a',1.2 if start<.5 else .93,.65)
        if detail:
            for patch in range(32):
                start=rng.uniform(.02,.91);end=min(.97,start+rng.uniform(.011,.085));j,k=int(length*start),int(length*end)
                q=C+side*N*(1.06+(arr-1)*rng.uniform(.34,.77))[:,None]
                trace(b,rim(q[j:k],H[j:k]),rng.choice(['#dac191','#ad895e','#bc945f']),rng.uniform(.57,1.25),.75)
    ribbon(C+N,C-N,P['river'])
    # Larger discontinuous swathes of bluer pigment turn with the current.
    for start,end,side,f in [(.015,.186,-.62,.17),(.125,.347,.20,.29),(.24,.443,-.58,.22),(.385,.57,.41,.23),(.54,.65,-.29,.23),(.66,.85,.1,.18),(.76,.98,-.42,.14)]:
        ii=int(start*length);jj=int(end*length);g=np.linspace(0,1,jj-ii);t=side+.085*np.sin(g*6)
        a=C[ii:jj]+N[ii:jj]*t[:,None];z=C[ii:jj]+N[ii:jj]*(t+f*np.sin(g*math.pi))[:,None]
        b.shape(pr(np.vstack((rim(a,H[ii:jj]),rim(z[::-1],H[ii:jj][::-1])))), '#62908a' if side>0 else '#3d6b69')
    trace(b,rim(C+N,H),'#4a5744',1.80);trace(b,rim(C-N,H),'#505b47',1.80)
    if detail:
        for cut in [-.91,.91]:
            for a0,a1 in [(0,.105),(.13,.267),(.294,.392),(.42,.49),(.55,.68),(.735,.84),(.88,.97)]:
                ii,jj=int(length*a0),int(length*a1)
                trace(b,rim(C[ii:jj]+N[ii:jj]*cut,H[ii:jj]),'#a1b19a',.82,.62)
        for lane in range(6):
            start=rng.uniform(-.04,.04)
            while start<.94:
                end=min(.975,start+rng.uniform(.012,.085)*(1.18-start*.48))
                ii=max(0,int(length*start));jj=int(length*end)
                if jj-ii>2:
                    g=np.linspace(0,1,jj-ii); frac=(-.78+lane*.30)+.075*np.sin(g*math.pi)+rng.uniform(-.045,.045)
                    # Water bows outward around the gravel/rocks along its route.
                    fractions=np.arange(ii,jj)/length
                    for fracq,rocklane,sz in ROCK_GROUPS:
                        frac+=.20*(1 if lane%3 else -1)*np.exp(-((fractions-fracq)/.016)**2)*np.exp(-((lane*.3-.78-rocklane)/.42)**2)
                    q=rim(C[ii:jj]+N[ii:jj]*np.clip(frac,-.93,.93)[:,None],H[ii:jj])
                    trace(b,q,rng.choice(['#b3bc9c','#8da79a','#80a49b','#d0bc8d','#355f61']),rng.uniform(.62,1.52)*(1-.42*start),.77)
                start=end+rng.uniform(.012,.055)
    return pos,neg

def rocks(b,detail):
    rng=random.Random(219)
    def rock(x,y,s,seed,inwater):
        rr=random.Random(seed); iw=s*rr.uniform(.88,1.24);ht=s*rr.uniform(.53,.87)
        base=pr([[x,y]])[0];w=iw;h=ht
        outline=np.array([[-.98,-.03],[-.89,-.25],[-.63,-.68],[-.39,-.81],[-.09,-.92],[.16,-.87],[.41,-.95],[.61,-.64],[.82,-.38],[.94,-.13],[.84,-.05],[.36,.014],[-.19,.055],[-.7,.029]])
        outline+=np.array([[rr.uniform(-.07,.07),rr.uniform(-.06,.06)] for j in outline])
        shape=base+outline*np.array([w,h])
        watercol='#aeb7a0'
        if inwater and detail and s>4:
            for ff in [1.12,1.42]:
                b.stroke([base+[-w*ff,-h*.17],base+[-w*.76,h*.18*ff],base+[w*.07,h*.22*ff],base+[w*.94,h*.10]],watercol,.9,.7)
        tone=rr.choice(['#988669','#9c8261','#92846c','#a48b66','#a3805a'])
        b.loop(shape,tone,P['ink'],max(.63,min(1.75,s*.105)))
        if detail and s>=3.5:
            face=np.array([shape[1],shape[3],shape[4],base+[-.16*w,-.56*h],base+[-.35*w,-.3*h],shape[0]])
            b.shape(face,blend(tone,'#d8bd8a',.58))
            b.stroke([shape[4],base+[w*.06,-.51*h],base+[w*.28,-.39*h],base+[w*.55,-.13*h]],'#74654d',max(.53,s*.06),.80)
            b.stroke([base+[w*.70,-.45*h],base+[w*.47,-.28*h],base+[w*.40,-.18*h]],'#806e54',max(.5,s*.038))
            if inwater:b.stroke([shape[-2],base+[0,h*.025],base+[.42*w,-h*.01]],'#55716a',max(.5,s*.069))
    for q,k,s in ROCK_GROUPS:
        x,y=atwater(q,k,True);rock(x,y,s,rng.randrange(10000),True)
    if detail:
        for q,k,num,s0 in [(.07,1.48,17,3.4),(.24,-1.30,23,3.3),(.342,1.51,16,4.6),(.396,1.57,14,3.8),(.49,-1.53,12,3.2),(.68,-1.40,12,3),(.81,1.60,8,2.3)]:
            for i in range(num):
                qq=q+rng.gauss(0,.0046 if .33<q<.41 else .013);kk=k+rng.gauss(0,.205);x,y=atwater(qq,kk,True)
                rock(x,y,s0*rng.uniform(.29,1.14),rng.randrange(10000),False)

def main(output,stage='final',width=None):
    w=width or P['width'];ht=round(w*P['height']/P['width'])
    b=Brush(w,ht,P['seed']);detail=stage!='structure'
    for i,(_,verts,c) in enumerate(HILLS):ridge(b,verts,CRESTS[i],i,detail)
    bankbed(b,detail);terrace(b,detail)
    river(b,detail);rocks(b,detail)
    ridge(b,OUTCROP,'#8f8b54',4,detail)
    if detail:
        rng=random.Random(503)
        for x,y,s,sd in [(48,398,23,34),(160,355,14,39),(671,501,21,48),(843,310,13,54)]:
            px,py=pt(x,y);prickly_pear(b,px,py,s,sd,P)
        # After harvest only loose groups of stalks stand on a few open shelf tops.
        for bx,by,extent in [(188,380,34),(249,384,27),(448,395,22),(116,353,25)]:
            for j in range(13):
                x=bx+rng.uniform(-extent,extent);y=by+rng.uniform(-3.6,2.4)+(x-bx)*.04
                px,py=pt(x,y);s=rng.uniform(2.8,6.8);lean=rng.uniform(-.45,.42)*s
                b.stroke([(px,py),(px+lean*.18,py-.42*s),(px+lean,py-s)],'#826739',.86,.60)
                b.stroke([(px+lean*.18,py-.42*s),(px+.34*s,py-.69*s),(px+.55*s,py-.58*s)],'#927c46',.78,.75)
                if j%3==0:b.stroke([(px+.27*lean,py-s*.51),(px-.34*s,py-.83*s),(px-.50*s,py-.76*s)],'#867546',.69,.77)
        # Broad bank regions are identified by different water-loving vs drought-tolerant plant families.
        for x,y,s,kind in [(39,387,16,'agave'),(56,391,10,'agave'),(148,392,12,'reeds'),(320,424,21,'reeds'),(391,431,18,'reeds'),(411,432,13,'reeds'),(654,489,18,'agave'),(741,470,27,'reeds'),(769,459,15,'reeds'),(804,370,18,'reeds'),(910,406,20,'agave'),(941,405,15,'agave'),(824,296,13,'agave'),(175,301,11,'agave'),(268,514,17,'agave'),(290,510,9,'agave'),(540,497,17,'reeds')]:
            for j in range(3):
                xx=x+rng.uniform(-8,8);yy=y+rng.uniform(-2.3,2.3);px,py=pt(xx,yy);tuft(b,px,py,s*(1 if j==0 else rng.uniform(.29,.68)),kind,rng,P)
    # Draw upright groups in order of their bank contact. Taller foreground bole overlaps near undergrowth.
    for x,y,s,seed,kind in sorted(GROVES,key=lambda g:g[1]):
        px,py=pt(x,y)
        if detail:
            rr=random.Random(seed)
            for j in range(5):
                base=np.array([px+rr.uniform(-s*.25,s*.25),py+rr.uniform(-1,1.2)])
                b.stroke([base+[-rr.uniform(1.7,5),.5],base,base+[rr.uniform(1.6,3.8),-.45]],'#9c8258',rr.uniform(.5,1.2),.7)
        tree(b,px,py,s,seed,kind,P,detail)
    if detail:im=compose(b.im,P)
    else:
        im=Image.new('RGB',(w,ht),P['paper']);im.paste(b.im,mask=b.im.getchannel('A'))
    im.save(output,compress_level=6)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',nargs='?',default='final.png')
    parser.add_argument('--stage',choices=['structure','final'],default='final')
    parser.add_argument('--width',type=int,default=None)
    a=parser.parse_args();main(a.output,a.stage,a.width)
