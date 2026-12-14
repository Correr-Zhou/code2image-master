"""Drawing order and cuts for the finished marquetry."""
import math, random
import numpy as np
from landscape import redesign
from spatial_scene import smooth,project,world

def pieces(detailed=False):
    orig=redesign(); result=[]
    def add(name,poly,col,angle,**kw):
        result.append(dict(name=name,poly=poly,col=col,angle=angle,**kw))
    def curve(name,p,col,a,**extra):add(name,smooth(p),col,a,**extra)
    def sliver(name,spine,widths,col,angle,**kw):
        p=np.asarray(smooth(spine,8))
        d=np.gradient(p,axis=0)
        norm=np.sqrt((d*d).sum(1)); n=np.column_stack([-d[:,1],d[:,0]])/np.where(norm>0,norm,1)[:,None]
        w=np.interp(np.linspace(0,1,len(p)), np.linspace(0,1,len(widths)),widths)
        add(name,list(p)+list((p+n*w[:,None])[::-1]),col,angle,**kw)
    f=world(0,149,47)[1]
    def house(name,hp,col,angle,**kw):
        yaw=math.radians(19)
        cs,sn=math.cos(yaw),math.sin(yaw)
        # Turn the gable toward the viewer around the door hinge/landing.
        add(name,[project((308+cs*(x-308)+sn*(z-47), f+y, 47-sn*(x-308)+cs*(z-47)),'D') for x,y,z in hp],col,angle,**kw)
    def pine_group(i,x,y,h,col):
        rng=random.Random(62+i); width=.20*h
        bend=rng.uniform(-.11,.11)*h
        def stem(t):return x+bend*(1-t)**2
        sides=[]
        for side in (-1,1):
            pts=[(stem(0),y-h)]
            for j in range(1,9):
                t=j/10.4
                arm=(.20+t*.90)*width*rng.uniform(.62,1.22)*side
                pts.extend([(stem(t)+arm*.53,y-h*(1-t)-h*.05),
                            (stem(t)+arm,y-h*(1-t)+rng.uniform(-.018,.035)*h),
                            (stem(t+.055)+arm*.35,y-h*(1-t-.055))])
            pts.extend([(x+side*.027*h,y-h*.14),(x+side*.018*h,y)])
            sides.append(pts)
        add('spruce '+str(i),sides[0]+sides[1][::-1],col,84)
    cool_veins=[([(28,556),(76,503),(114,445),(142,400),(174,371),(194,328),(217,303)], [0,8,13,3,0],'walnut',-59),
        ([(69,590),(109,536),(147,505),(183,464),(212,451),(229,422),(252,400)], [0,6,10,3,0],'bog',-50),
        ([(110,351),(156,322),(183,302),(212,297)], [0,5,2,0],'plum',-33)]
    for p in orig:
        nm=p['name']
        if nm=='sky':
            result.append(p)
            continue
        if nm=='near opposite shoulder':
            # Narrow river turns between the foot of the dark shoulder and the scarp,
            # merging into gravel shelves toward distance.
            if detailed:
                sliver('silvered creek',[(479,567),(543,526),(564,506),(591,494),(599,482),(622,475),(632,459),(653,449),(657,443),(683,432),(689,424),(704,420),(711,413)], [3.8,4,2.8,3.0,1,0], 'ash',-18)
                sliver('creek gravel',[(619,473),(640,460),(651,459),(666,445),(679,444)], [0,2.8,1.8,0], 'buff',-23)
        if nm=='pale horizon' and detailed:
            # Thin, uneven horizontal joins in the sky are different cuts from a common light sheet.
            sliver('morning cloud',[(4,90),(56,88),(112,87),(142,83),(186,84),(218,82)], [0,2.0,3.5,1.5,0],'sun',0)
            sliver('thin cloud',[(222,56),(265,55),(300,53),(317,53)], [0,1.8,.8,0], 'sun',0)
        if nm=='long distant ridge' and detailed:
            sliver('distant ridge shoulder',[(431,102),(461,94),(496,91),(512,85),(552,79)], [0,4.5,3,0], 'ridgegrey',-10)
        if nm=='long distant ridge' and detailed:
            sliver('ridge recess',[(277,109),(309,102),(335,90),(349,90),(371,79)], [0,5,3,0], 'far',-14,within='pale horizon')
        if nm.startswith('fir '):
            if nm=='fir 0':
                for i,(x,y,h,c) in enumerate([(60,191,19,'leaf'),(70,185,29,'olive'),(78,185,38,'dark'),(85,187,16,'leaf'),(94,184,20,'olive'),(101,182,32,'walnut'),(111,183,13,'leaf'),(120,182,17,'leaf'),(133,186,24,'heart'),(143,185,13,'leaf'),(171,183,12,'olive'),(183,182,8,'leaf')]):
                    pine_group(i,x,y,h,c)
            continue
        if nm.startswith('house ') or nm=='landing':
            if nm=='house end far':
                # Slightly richer house proportions, recalculated both end boards and roof edges.
                # The silhouette of the left gable now includes the overhang and exposed soffit.
                house('short wall',[(241,0,4),(241,0,47),(241,23,47),(241,45,25.5),(241,23,4)],'cream',83)
                house('gable louvre',[(241,21,21),(241,21,30),(241,28,30),(241,28,21)],'earth',85)
                if detailed:
                    house('gable slit',[(240.9,23.2,23),(240.9,23.2,28.6),(240.9,26.4,28.6),(240.9,26.4,23)],'bark',82)
                house('long wall',[(241,0,47),(319,0,47),(319,23,47),(241,23,47)],'wheat',0)
                house('foundation',[(241,-1.9,47),(319,-1.9,47),(319,2.3,47),(241,2.3,47)],'burl',-6)
                house('stone threshold',[(303,.1,47),(313,.1,47),(316,-.6,51),(304,-.6,51)],'cream',-8)
                house('door lining',[(302,0,47.3),(314,0,47.3),(314,18,47.3),(302,18,47.3)],'earth',82)
                house('front door',[(304,0,47.5),(312.5,0,47.5),(312.5,16,47.5),(304,16,47.5)],'ebony',83)
                for x in [251,273]:
                    house('window frame',[(x,7,47.2),(x+10,7,47.2),(x+10,17,47.2),(x,17,47.2)],'cream',4)
                    house('window',[(x+1,8.2,47.4),(x+9,8.2,47.4),(x+9,15.8,47.4),(x+1,15.8,47.4)],'dark',5)
                    if detailed:
                        house('sash',[(x+4.5,8.1,47.6),(x+5.3,8.1,47.6),(x+5.3,16,47.6),(x+4.5,16,47.6)],'buff',83)
                        house('sill',[(x-1,6.5,47.3),(x+11,6.5,47.3),(x+11,7.6,47.3),(x-1,7.6,47.3)],'heart',0)
                house('roof main',[(236,22,52),(325,22,52),(325,46,25.5),(236,46,25.5)],'roof',-9)
                if detailed:
                    house('roof flashed eave',[(236,22.15,51.8),(325,22.15,51.8),(325,25.5,48.2),(236,25.5,48.2)],'heart',-10)
                house('roof trim',[(236,21,52),(325,21,52),(325,23.2,52),(236,23.2,52)],'bark',-6)
                house('gable return',[(236,23.2,52),(236,46,25.5),(236,22,0),(236,20.7,0),(236,42.5,25.5),(236,20.5,52)],'heart',65)
                house('chimney side',[(262,38,31),(268,38,31),(268,55,31),(262,55,31)],'cedar',80)
                house('chimney end',[(262,38,25),(262,38,31),(262,55,31),(262,55,25)],'walnut',83)
                house('chimney cap',[(261,54,32),(269,54,32),(269,56,32),(261,56,32)],'heart',-5)
                add('landing',next(q for q in orig if q['name']=='landing')['poly'],'cream',4)
            continue
        result.append(p)
        if nm=='promontory' and detailed:
            for j,(sp,ww) in enumerate([
                ([(-14,208),(33,203),(52,197),(90,196),(132,187)],[0,3,1.3,0]),
                ([(173,205),(204,198),(221,194),(245,192)],[0,1.5,2.5,0]),
                ([(330,187),(361,186),(384,190),(405,194)],[0,2.5,1.4,0])]):
                sliver('shelf cut '+str(j),sp,ww,'gold',-8)
        if nm=='brow' and detailed:
            sliver('buff ledge',[(54,236),(104,222),(140,220),(172,216),(216,218),(269,202),(292,199)], [0,5,2,4,0], 'amber',-14,within=nm)
        if nm=='opposite escarpment' and detailed:
            for j,(sp,ww,cc) in enumerate([
                ([(675,355),(704,336),(716,317),(731,311),(750,287)],[0,3,7,0],'earth'),
                ([(753,347),(793,322),(804,310),(826,300),(840,280),(862,263)],[0,6,13,0],'cut'),
                ([(868,306),(886,292),(913,276),(936,247),(964,231),(976,213)],[0,3,8,0],'earth'),
                ([(952,290),(989,266),(1007,247),(1025,237)],[0,8,4,0],'cut')]):
                sliver('cut bank '+str(j),sp,ww,cc,-56,within=nm)
        if nm=='folded walnut' and detailed:
            # Lose the rim at intervals through matched species on adjacent faces.
            sliver('cliff edge fracture',[(494,252),(503,271),(506,288),(515,303),(522,325),(542,355),(557,384)],[1,5,8,3,0],'earth',73)
        if nm=='near opposite shoulder' and detailed:
            for j,(spine,w,c) in enumerate([
                    ([(625,535),(689,500),(733,469),(781,452),(835,412)], [0,9,6,0],'plum'),
                    ([(747,538),(780,512),(834,491),(882,451),(934,431),(985,397),(1032,382)],[0,8,16,7,0],'heart')]):
                sliver('shaded ravine spur '+str(j),spine,w,c,-33,within=nm)
        if nm=='nearest dark field' and detailed:
            for j,(pts,ww,cc,aa) in enumerate(cool_veins):
                sliver('buttress seam '+str(j),pts,ww,cc,aa,within=nm)
        if nm=='folded walnut' and detailed:
            sliver('worn face',[(460,271),(467,294),(465,323),(476,359),(484,397),(505,435),(529,478)], [0,5,9,5,0], 'cedar',63,within=nm)
            sliver('slipped bedding',[(370,304),(381,325),(389,356),(409,395),(415,427)], [0,2,6,0], 'burl',70,within=nm)
    return result
