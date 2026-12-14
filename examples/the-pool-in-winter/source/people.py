"""Work clothes wrapped around the solved joints, with profile and grip drawn for the camera."""
import math
from random import Random
from PIL import Image,ImageDraw
import numpy as np
from geometry import V,unit
from paint import blend,tint
def worker(c,w,palette,detail=True):
    r=np.linalg.norm(c.p(w.base)-c.p(w.base+V(0,0,1)))
    sg=1 if c.p(w.base+w.f)[0]>c.p(w.base)[0] else -1
    def at(p,x,y):return p+r*np.array([sg*x,y])
    def patch(p,coords,col):c.poly([at(p,*t) for t in coords],col)
    def stroke(p,coords,col,wd):c.line([at(p,*t) for t in coords],col,wd*r)
    def axis(a,b,along,across):
        dv=b-a;n=unit(np.array([-dv[1],dv[0]]))*r
        return a+along*dv+across*n
    def ribbon(a,b,points,col):c.poly([axis(a,b,t,f) for t,f in points],col)
    low=w.low;coat=palette['lower_coat' if low else 'upper_coat']
    dark=blend(coat,'#202f36',.53); mid=blend(coat,'#555260',.30); lite=blend(coat,'#ddd4ad',.34)
    trousers='#424e5b' if low else '#48504e'
    far,near=sorted(w.limbs,key=lambda L:-np.linalg.norm(L['sh']-c.cam.eye))
    brush=Random(172 if low else 604)
    def clothwash(poly,direction,weight=1.):
        # Broken strokes carry the earlier cloth planes through each bend.
        # The support mask keeps stray brush hairs inside the drawn sleeve or coat.
        xy=np.array(c.points(poly));x0,y0=xy.min(axis=0)-1;x1,y1=xy.max(axis=0)+2
        patchim=c.im.crop((x0,y0,x1,y1));old=patchim.copy();draw=ImageDraw.Draw(patchim)
        mask=Image.new('L',patchim.size);ImageDraw.Draw(mask).polygon([tuple(v-[x0,y0]) for v in xy],fill=255)
        dx=unit(direction);perp=np.array([-dx[1],dx[0]])
        for k in range(int(150*weight)):
            x=brush.uniform(0,patchim.width-1);y=brush.uniform(0,patchim.height-1)
            if not mask.getpixel((int(x),int(y))):continue
            st=np.array([x,y]);scale=r*c.s
            length=brush.uniform(.023,.132)*scale
            spread=brush.uniform(.002,.012)*scale
            end=st+dx*length+perp*brush.uniform(-.11,.11)*length
            col=old.getpixel((int(x),int(y)));col=blend(col,brush.choice(['#a29883','#a1a9a3','#302e3a']),brush.uniform(.025,.115))
            draw.polygon([tuple(st-perp*spread),tuple(st+perp*spread*.6),tuple(end+perp*spread*.45),tuple(end)],fill=col)
        c.im.paste(patchim,(x0,y0),mask)
    def leg(L,back):
        h,k,f=[c.p(L[n]) for n in ['hip','knee','foot']]
        col=blend(trousers,'#243039',.36 if back else .07);d=blend(col,'#212c36',.50)
        # One continuous leg contour. A long outside fold travels through the knee.
        A=lambda t,s:axis(h,k,t,s);B=lambda t,s:axis(k,f,t,s)
        pts=[A(-.12,.105),A(.36,.13),A(.78,.108),A(.98,.095),B(.20,.103),B(.66,.076),B(.89,.085),B(1.04,.065),B(1.04,-.068),B(.92,-.078),B(.74,-.060),B(.38,-.083),B(.10,-.097),A(.88,-.096),A(.52,-.136),A(-.10,-.11)]
        c.poly(pts,col)
        if detail:
            c.poly([A(.06,-.09),A(.49,-.123),A(.86,-.093),B(.16,-.082),B(.46,-.061),B(.78,-.052),B(.92,-.073),B(.97,-.018),B(.8,-.015),B(.54,-.012),B(.15,.008),A(.76,-.025)],d)
            c.poly([A(.22,.061),A(.52,.117),A(.85,.081),B(.08,.055),A(.9,.022),A(.74,.054)],tint(col,13))
            c.poly([B(.12,.082),B(.31,.07),B(.71,.044),B(.88,.07),B(.79,.000),B(.46,.018)],tint(col,8))
            c.line([B(.85,-.045),B(.89,.058),B(.91,.065)],d,.016*r)
            clothwash(pts,f-h,.85)
        toe=c.p(L['foot']+w.f*.154-V(0,0,.098)); heel=c.p(L['foot']-w.f*.077-V(0,0,.098))
        c.poly([at(f,-.079,-.13),at(f,.053,-.12),at(f,.065,-.014),at(toe,-.015,-.063),at(toe,.030,-.041),at(toe,.034,-.005),toe,heel,at(heel,-.012,-.052)],'#353b3c')
        if detail:
            c.poly([at(f,-.055,-.111),at(f,.030,-.10),at(f,.059,-.011),at(toe,.017,-.045),at(toe,-.005,-.060),at(f,-.014,-.027)],'#5e6057')
            c.line([heel,toe,at(toe,.023,-.012)],'#2e3436',r*.023)
            stroke(f,[(.022,-.051),(.08,-.038),(.042,-.029)],'#878377',.012)
    leg(far,True);leg(near,False)
    def glove(L,back):
        h=c.p(L['hand'])
        patch(h,[(-.073,-.042),(-.025,-.059),(.032,-.035),(.058,-.012),(.057,.024),(.037,.046),(.010,.038),(-.018,.054),(-.051,.033),(-.06,.012)],'#665746' if back else '#8d7152')
        if detail:
            # The folds of a leather palm gather around the thumb and the float.
            stroke(h,[(-.045,.011),(-.013,.012),(.003,.03)],'#74604b',.009)
            stroke(h,[(.027,.038),(.036,.024),(.043,.014)],'#644f41',.008)
            patch(h,[(-.055,-.035),(-.02,-.051),(.036,-.025),(.054,-.008),(.022,.008),(-.008,-.010),(-.039,.006)],'#b19670')
            stroke(h,[(.043,-.008),(.038,.017),(.025,.026)],'#c4a17b',.012)
    def arm(L,back):
        sh,el,h=[c.p(L[n]) for n in ['sh','el','hand']]
        A=lambda t,s:axis(sh,el,t,s);B=lambda t,s:axis(el,h,t,s)
        col=dark if back else mid
        # Shoulder, soft corner of elbow and the compressed underarm.
        sleeve=[A(-.17,.054),A(-.077,.114),A(.25,.12),A(.71,.091),A(.95,.094),B(.26,.091),B(.62,.066),B(.79,.068),B(.88,.054),B(.91,-.053),B(.77,-.064),B(.34,-.080),B(.08,-.091),A(.84,-.071),A(.65,-.094),A(.24,-.102),A(-.08,-.06)]
        c.poly(sleeve,col)
        if detail:
            c.poly([A(.0,.058),A(.24,.095),A(.64,.076),A(.91,.084),B(.22,.065),B(.30,.044),A(.87,.043),A(.55,.024),A(.23,.031)],blend(lite,col,.25))
            c.poly([A(.40,-.082),A(.72,-.073),B(.18,-.069),B(.70,-.051),B(.77,-.012),B(.40,-.019),B(.09,-.032),A(.78,-.003)],dark)
            c.poly([B(.13,.047),B(.32,.065),B(.72,.047),B(.79,.012),B(.50,.020)],blend(lite,coat,.4))
            c.line([A(.64,-.062),A(.74,.022),A(.83,.040)],blend(dark,mid,.55),.014*r)
            ribbon(el,h,[(.77,-.061),(.89,-.058),(.91,.054),(.80,.062)],dark)
            clothwash(sleeve,h-sh,.82)
            c.line([B(.80,-.049),B(.815,-.004),B(.805,.046)],blend(lite,mid,.40),.007*r)
        glove(L,back)
    arm(far,True)
    top=c.p((far['sh']+near['sh'])/2)
    hip=c.p((far['hip']+near['hip'])/2)
    A=lambda t,s:axis(top,hip,t,s*sg)
    # Positive across is the back for a worker facing screen-right.
    def body(points,col):c.poly([A(t,s) for t,s in points],col)
    outline=[(-.19,-.075),(-.21,.046),(-.13,.14),(.04,.177),(.25,.195),(.74,.208),(.96,.205),(1.01,.23),(1.16,.196),(1.18,.068),(1.14,-.12),(1.03,-.17),(.78,-.145),(.58,-.171),(.17,-.158),(-.045,-.125)]
    body(outline,coat)
    if detail:
        body([(-.13,.095),(-.08,.148),(.09,.16),(.27,.178),(.52,.182),(.44,.116),(.05,.08)],lite)
        body([(.21,.159),(.47,.177),(.69,.197),(.87,.191),(.75,.14),(.62,.118),(.45,.113)],blend(coat,lite,.62))
        body([(.13,-.104),(.45,-.158),(.73,-.139),(1.06,-.15),(1.14,-.072),(1.12,.060),(.92,.045),(.83,-.047),(.52,-.02)],dark)
        body([(.84,.15),(.91,.168),(1.055,.19),(1.11,.073),(1.048,.002),(.96,.052)],mid)
        body([(.58,.10),(.61,.019),(.69,-.01),(.88,-.004),(.89,.079),(.74,.105)],blend(mid,coat,.3))
        c.line([A(.63,.093),A(.65,.035),A(.65,.012)],lite,r*.013)
        c.line([A(1.098,.192),A(1.12,.083),A(1.09,-.012)],blend(dark,coat,.38),r*.013)
        if low:
            body([(-.09,.112),(.03,.162),(.23,.172),(.18,.085),(.06,.046)],blend(coat,lite,.64))
            c.line([A(.20,.158),A(.168,.09),A(.08,.044)],blend(dark,coat,.37),.008*r)
            c.line([A(.63,.102),A(.84,.082),A(.90,.035)],blend(lite,coat,.5),.008*r)
        else:
            body([(.48,.14),(.49,.026),(.54,.022),(.55,.135)],blend(coat,dark,.38))
            c.line([A(.506,.129),A(.514,.033)],lite,.013*r)
        clothwash([A(t,v) for t,v in outline],hip-top,1.62)
    h=c.p(w.head())
    # Tilt face toward the work. Link the nape and shirt collar through the shoulder.
    nape=at(h,-.07,.08);throat=at(h,.047,.103)
    c.poly([nape,throat,A(-.04,-.086),A(.018,.059)],'#866c55')
    arm(near,False)
    body([(-.19,.08),(-.23,.019),(-.14,-.084),(-.08,-.11),(.09,-.05),(-.025,.034)],dark)
    body([(-.20,.066),(-.208,.015),(-.15,-.016),(-.085,.033)],lite)
    skin='#b08c71' if low else '#b38f73'
    patch(h,[(-.112,-.055),(-.068,-.12),(.049,-.11),(.105,-.065),(.100,-.024),(.12,.006),(.145,.043),(.123,.060),(.11,.062),(.107,.086),(.077,.118),(.052,.138),(.015,.131),(-.020,.103),(-.056,.083),(-.099,.043)],skin)
    if detail:
        patch(h,[(.028,-.055),(.086,-.044),(.090,-.016),(.082,.005),(.108,.020),(.142,.044),(.12,.051),(.099,.042),(.073,.066),(.040,.064),(.014,.035)],'#caab8b')
        patch(h,[(-.061,.018),(-.014,.047),(.042,.093),(.096,.077),(.084,.108),(.053,.13),(.014,.122),(-.037,.083)],'#8b796a')
        patch(h,[(-.086,-.037),(-.037,-.033),(-.05,.037),(-.084,.054),(-.103,.027)],'#605c54')
        patch(h,[(-.062,-.001),(-.033,-.009),(-.019,.011),(-.026,.044),(-.042,.046),(-.055,.027)],'#bd9678')
        stroke(h,[(.060,-.011),(.085,-.004),(.092,.003)],'#62564c',.014)
        stroke(h,[(.102,.077),(.084,.08)],'#746154',.01)
    cap='#a1553d' if low else '#485554'
    patch(h,[(-.125,.002),(-.14,-.057),(-.123,-.117),(-.090,-.139),(-.074,-.167),(-.008,-.174),(.043,-.15),(.069,-.131),(.104,-.107),(.12,-.064),(.111,-.035),(.066,-.033),(.001,-.041),(-.052,-.018),(-.084,.014)],cap)
    if detail:
        patch(h,[(-.123,-.101),(-.085,-.135),(-.068,-.161),(-.012,-.168),(.045,-.145),(.067,-.124),(.001,-.132),(-.054,-.116)],tint(cap,20))
        patch(h,[(-.134,-.047),(-.072,-.069),(-.009,-.087),(.066,-.081),(.114,-.066),(.110,-.037),(.042,-.049),(-.027,-.037),(-.091,-.004),(-.122,.006)],blend(cap,'#473e3c',.27))
        for i in range(10):
            x=-.106+i*.021;y=-.01-.031*math.sin(i/10*math.pi*.85)
            stroke(h,[(x,y-.024),(x+.004,y-.006)],tint(cap,10),.007)
