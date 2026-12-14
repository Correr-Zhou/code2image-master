"""Figural and landscape painting over the projected full-scale cartoon."""
from painting import *
class Fresco(Orchard):
    details=True
    def upper_tunic(self):
        # Compacted diagonal tension on the forward shoulder and released waist folds.
        self.path('M361 138 Q370 133 375 133 Q381 140 396 134 Q389 143 387 151 Q378 176 361 201 Q354 212 349 225 L338 223 Q344 213 346 202 Q361 176 365 157 Q367 148 361 138Z','c88465')
        self.path('M351 234 Q360 235 367 230 Q362 249 362 258 Q365 280 379 308 L371 312 Q360 291 354 264 Q350 280 344 301 L341 314 Q336 316 331 312 Q336 301 338 285 Q340 258 351 234Z','c47c5c')
        self.path('M371 237 Q377 234 381 232 Q378 248 387 264 Q401 286 408 300 L402 305 Q397 291 387 282 Q375 268 371 237Z','be7256')
        self.path('M341 226 Q357 230 380 224 L381 228 Q359 238 334 230 L334 226Z','7b5742')
        if self.details:self.upper_folds()
    def lower_tunic(self):
        self.path('M577 255 Q586 259 599 255 Q592 268 590 284 Q588 301 607 333 Q602 337 596 338 Q587 320 583 305 Q580 288 582 274 Q581 266 577 255Z','a3b5ae')
        self.path('M627 323 Q633 332 643 341 Q616 352 592 361 Q556 367 541 385 Q544 369 557 359 Q575 349 591 343 Q618 336 627 323Z','aec0b3')
        self.path('M642 351 Q638 362 620 367 Q608 372 578 380 Q558 385 551 392 Q568 393 578 388 Q602 385 620 381 Q638 376 643 368Z','547885')
        self.path('M632 371 Q624 381 605 388 Q615 388 629 386 Q644 384 649 376 Q647 388 633 397 L626 401 L611 395 L597 390 Q606 386 620 380Z','86a0a1')
        if self.details:self.lower_folds()
    def face_detail(self,which):
        self.path('M8 -29 Q11 -26 16 -24 L19 -15 L19 -11 Q17 -15 13 -15 Q10 -16 6 -13 Q9 -19 8 -22 L0 -20Z','d8aa80')
        self.path('M-8 -10 Q-2 -14 4 -14 Q3 -9 1 -6 Q-2 -2 1 4 Q3 9 12 13 Q9 18 4 15 Q-5 12 -10 3Z','bb835f')
        self.path('M13 -12 Q16 -14 19 -10 L22 -5 Q19 -4 17 -3 Q13 -5 13 -12Z','d8a87b')
        self.path('M7 4 Q13 3 18 1 Q20 1 20 3 Q17 4 15 5 Q18 6 19 6 Q16 10 12 9Z','cc9370')
        if self.details:self.features(which)
    def limb_detail(self,k,a,b,c,cloth,skin,leg):
        def d(A,B,commands):return self.shape_on_axis(A,B,commands)
        if leg:
            # Delineate the long rounded calf and two ankle tendons below the draped breeches.
            self.path(d(b,c,[('M',[(.05,-3)]),('C',[(.17,-9),(.34,-12),(.55,-8)]),('Q',[(.79,-4),(.93,-4)]),('Q',[(.62,-3),(.45,-4)]),('Q',[(.24,-3),(.05,-3)]),('Z',[])]),mix(skin,'e9bb8d',.48))
            if self.details:self.leg_planes(k,a,b,c,cloth,skin)
        else:
            self.path(d(b,c,[('M',[(.14,-5)]),('Q',[(.21,-8),(.32,-7)]),('Q',[(.65,-4),(.94,-2.8)]),('Q',[(.70,-1.1),(.48,-2.7)]),('Q',[(.25,-.5),(.14,-5)]),('Z',[])]),mix(skin,'e1b788',.53))
            if self.details:self.sleeve_planes(k,a,b,c,cloth,skin)
    def upper_folds(self):pass
    def lower_folds(self):pass
    def features(self,*args):pass
    def sleeve_planes(self,*args):pass
    def leg_planes(self,*args):pass
    def features(self,which):
        # Ear concha, orbit, eyelids, shaded nostril, lip break and chin turn.
        self.path('M-13 -9 Q-10 -14 -6 -11 Q-3 -8 -6 -2 Q-8 2 -11 0 Q-13 -2 -13 -9Z','bb825d')
        self.line('M-11 -7 Q-9 -12 -7 -8 Q-5 -6 -8 -4 Q-8 -2 -9 -2','966a51',.9)
        self.path('M5 -16 Q9 -21 15 -20 L18 -17 Q12 -18 7 -14Z','765b48')
        self.path('M7 -11 Q11 -15 16 -13 L18 -12 Q16 -9 12 -9 Q9 -9 7 -11Z','b18165')
        self.path('M8 -11 Q13 -14 17 -12 Q14 -9 10 -10Z','e6c39b')
        self.path('M12 -12.5 Q15 -13.8 16 -12 Q16 -9.6 14 -9.5 Q12 -9.8 12 -12.5Z','584e40')
        self.line('M7 -11 Q12 -14.5 17.7 -12','765640',1.15)
        self.line('M9 -8 Q13 -7 16 -9','cd9b78',.75)
        self.path('M18 -12 Q19 -8 24 -4 Q23 -2.5 20 -2 Q21 -4 21 -5Z','e2b487')
        self.line('M16 -2 Q18 -3.2 20.6 -1.5','94654c',1)
        self.path('M14 4 Q16 2.7 18.2 3.6 L20.2 3.8 Q18 5.5 15.6 5.1Z','a96956')
        self.line('M12.8 5 Q16.5 5.6 20 4.8','865b4a',.76)
        self.line('M15.5 7.3 Q18 7.6 19 6.6','e5b493',.8)
        self.path('M5 10 Q10 13 15 11 Q17 11 17 12 Q11 17 6 15Z','d6a27c')
        if which=='upper':
            self.line('M-6 7 Q0 17 9 17','97664f',1.15)
            for j in range(8):
                x=-3+j*1.6; y=12+j*.46;self.line(f'M{x} {y} l1 2','a7775c',.45)
        else:
            self.path('M-5 -1 Q-1 -5 6 -5 Q9 -5 12 -3 Q4 -3 1 1Z','ce9574')
    def head(self,x,y,s,flip,tilt,which):
        super().head(x,y,s,flip,tilt,which)
        if not self.details:return
        self.loc(x,y,flip*s,s,tilt*flip)
        if which=='upper':
            self.path('M-26 -17 Q-23 -33 -11 -38 Q1 -43 14 -34 Q4 -37 -4 -31 Q-9 -26 -19 -25Z','d4bea0')
            self.line('M-22 -22 Q-11 -25 -7 -30 Q1 -36 12 -34','a88d70',1.1)
            self.line('M-18 -16 Q-8 -24 0 -26 Q9 -29 19 -26','ddc7a4',1)
            self.path('M-21 -10 Q-24 -4 -23 4 Q-23 12 -31 18 Q-26 9 -27 3 Q-28 -4 -24 -12Z','c8ab86')
            self.path('M-8 -19 Q-3 -25 5 -25 Q9 -27 14 -24 Q8 -24 8 -19 Q10 -15 7 -13 Q4 -12 4 -15 Q5 -17 3 -18 Q-1 -17 -4 -12 Q-9 -10 -8 -14Z','665343')
            self.line('M-10 -19 Q-6 -25 1 -24','927257',1.2)
        else:
            self.path('M-22 -24 Q-14 -41 1 -40 Q11 -40 17 -34 Q4 -37 -5 -30 Q-11 -25 -18 -24Z','c9936d')
            self.line('M-22 -20 Q-8 -33 1 -33 Q13 -34 18 -29','e0af7e',1.2)
            self.path('M-18 -14 Q-13 -20 -8 -19 Q-5 -22 -1 -20 Q0 -19 -2 -17 Q-6 -18 -7 -14 Q-12 -17 -13 -10Z','574a3b')
            self.path('M-23 -12 Q-37 -12 -36 -4 Q-39 3 -31 7 Q-23 10 -19 3 Q-16 -4 -23 -12Z','685542')
            for xx,yy in [(-31,-7),(-30,-2),(-27,2),(-24,-3)]:
                self.line(f'M{xx-3} {yy} q3 -5 6 -3','876b50',1.25)
        self.end()
    def upper_folds(self):
        self.garment_brushwork(True)
        self.path('M363 137 Q368 145 373 147 Q381 151 391 146 L388 150 Q373 159 361 143Z','995c48')
        self.line('M360 144 Q374 157 391 148','d79976',1.3)
        self.path('M347 177 Q354 164 358 157 Q352 173 351 187 Q348 206 341 218 Q344 198 347 177Z','d18c68')
        self.path('M355 184 Q369 161 376 156 Q373 167 366 181 Q355 199 352 210 Q353 196 355 184Z','d28e6d')
        self.line('M347 220 Q352 213 356 201','925640',1.1)
        self.path('M371 205 Q377 194 386 180 Q385 191 379 208 L373 220 Q366 220 361 224Z','9e5c46')
        self.path('M331 236 L343 237 Q339 247 332 255 Q325 265 319 283 Q321 262 331 236Z','b86b51')
        self.path('M358 240 Q355 257 350 275 Q345 292 345 310 L339 312 Q339 295 344 273Z','d08b68')
        self.line('M326 302 Q329 280 337 263','8b5144',1.3)
        self.line('M360 269 Q364 290 374 308','d58d69',1.6)
        self.path('M382 260 Q395 279 406 300 L400 304 Q397 290 391 283Z','a35845')
        self.line('M305 302 Q320 311 333 311 Q347 314 353 310 Q363 305 378 309','d3946c',1.9)
        self.line('M309 300 Q321 307 331 308','945843',.85)
        self.path('M333 228 Q345 235 357 234 L345 237 L339 246 L337 244 L340 235 L333 232Z','6b5140')
        self.line('M337 229 Q357 233 379 226','c89a70',1.3)
    def lower_folds(self):
        self.garment_brushwork(False)
        self.path('M573 251 Q581 257 587 254 Q595 252 598 255 L600 259 Q584 266 574 258Z','557d85')
        self.line('M576 257 Q582 262 589 260 L598 258','c1c6b5',1.5)
        self.path('M574 271 Q573 291 577 309 Q580 322 586 331 L580 334 Q574 323 570 309 Q565 283 570 272Z','648991')
        self.path('M598 271 Q595 289 603 305 Q607 316 613 322 Q600 314 596 297 Q591 281 598 271Z','7f9ea2')
        self.path('M618 312 Q625 325 634 333 L623 336 Q614 328 608 320 Q615 325 620 326Z','4e7079')
        self.line('M570 360 Q585 352 597 349 Q612 344 624 339','c4c9b7',2)
        self.path('M598 346 Q579 356 566 362 Q551 370 542 381 Q553 363 570 357Z','6c9096')
        self.line('M550 388 Q561 382 579 378 Q601 373 614 367','9db3ae',1.8)
        self.path('M635 361 Q644 352 645 348 Q650 359 646 369 Q644 375 640 377 Q643 366 635 361Z','648790')
        self.line('M535 389 Q548 395 564 391 Q579 385 593 387 Q611 392 625 400','c1c3ad',1.7)
        self.line('M601 388 Q611 392 624 394','557480',1.1)
    def sleeve_planes(self,k,a,b,c,cloth,skin):
        sc=self.cam[2]*1.09
        def surf(A,B,seq,c):self.path(self.shape_on_axis(A,B,seq),c)
        # Sleeve planes travel from the shoulder head to the compressed elbow drapery.
        surf(a,b,[('M',[(.02,-10*sc)]),('Q',[(.30,-16*sc),(.56,-10*sc)]),('Q',[(.74,-6*sc),(.90,-7*sc)]),('Q',[(.69,-2*sc),(.46,-5*sc)]),('Q',[(.16,-11*sc),(.02,-10*sc)]),('Z',[])],mix(cloth,'e1bf95',.46))
        surf(a,b,[('M',[(.39,8)]),('Q',[(.64,11),(.84,4)]),('L',[(.96,6)]),('Q',[(.61,14),(.39,8)]),('Z',[])],mix(cloth,'665949',.4))
        self.line(self.shape_on_axis(a,b,[('M',[(.86,-9)]),('Q',[(.94,-2),(.89,8)])]),mix(cloth,'ecd4af',.60),1.2)
        self.line(self.shape_on_axis(b,c,[('M',[(.38,3)]),('Q',[(.67,2.9),(.89,2)])]),mix(skin,'8d664e',.33),1)
    def leg_planes(self,k,a,b,c,cloth,skin):
        sc=self.cam[2]
        # Linen breeches end below the tunic in a softly folded knee band.
        def region(A,B,seq,clr):self.path(self.shape_on_axis(A,B,seq),clr)
        col='b8a17c' if k[0]=='h' else ('998665' if k=='ll0' else 'bbaa88')
        region(a,b,[('M',[(.38,-15)]),('Q',[(.64,-20),(.91,-14)]),('Q',[(1.02,-13),(1.025,-7)]),('Q',[(.96,3),(1.015,12)]),('Q',[(.85,18),(.60,14)]),('Q',[(.45,8),(.38,-15)]),('Z',[])],col)
        region(a,b,[('M',[(.56,-13)]),('Q',[(.80,-14),(.92,-8)]),('L',[(.94,-2)]),('Q',[(.8,-7),(.71,-5)]),('Q',[(.64,-9),(.56,-13)]),('Z',[])],mix(col,'ecdbaf',.44))
        region(a,b,[('M',[(.72,6)]),('Q',[(.88,-1),(.97,3)]),('L',[(1.01,10)]),('Q',[(.91,13),(.72,6)]),('Z',[])],mix(col,'705845',.39))
        self.line(self.shape_on_axis(a,b,[('M',[(.98,-9)]),('Q',[(.97,0),(1.015,9)])]),mix(col,'765d48',.6),1.6)
        self.line(self.shape_on_axis(b,c,[('M',[(.33,3)]),('Q',[(.62,3),(.85,4)])]),mix(skin,'88694e',.42),.9)
    def foot(self,p,side,col):
        x,y=self.P(p);sign=side*(-1 if self.direct else 1);self.loc(x,y,sign,1)
        self.path('M-6 -6 Q-4 -8 2 -7 Q6 -6 7 -2 Q7 1 13 4 L20 6 Q25 8 22 11 Q9 13 -1 11 L-11 10 Q-12 7 -9 2Z',mix(col,'d5a779',.37))
        self.path('M-10 7 Q-4 10 5 9 Q17 11 23 8 Q25 11 21 13 Q6 15 -11 11 Q-13 10 -10 7Z','725b46')
        self.path('M-9 -1 L-5 -6 Q-1 -2 1 3 L7 -3 L12 2 Q6 4 3 9 L0 9 Q-2 4 -9 -1Z','8a634a')
        self.line('M-8 -1 Q-2 2 0 7 M7 0 L2 7','c1986c',1)
        self.end()
    def weave(self):
        # Uprights diverge at the rim; courses stop at the shared taper.
        self.o.append('<defs><clipPath id="osiers"><path d="M-7 15 Q29 26 80 15 L68 47 Q34 56 5 46Z"/></clipPath></defs>')
        self.begin('clip-path="url(#osiers)"')
        for j in range(13):
            x=-6+j*7.3
            self.line(f'M{x} 14 Q{x*.83+4} 34 {x*.7+10} 54','796342',1.65)
            self.line(f'M{x+1.7} 14 Q{x*.83+5.6} 34 {x*.7+11.1} 54','b49361',.9)
        for j in range(10):
            y=17+j*3.8
            self.line(f'M-10 {y-3} Q26 {y+9} 85 {y-4}','bd9a65' if j%2 else '8e734e',1.5)
        self.end()
        for x in range(-6,78,7):
            y=10+4.5*sin((x+8)/89*math.pi)
            self.line(f'M{x} {y-2}q2 4 5 5','8b724c',.95)
        self.line('M-7 8 Q27 20 80 9','d8b782',1.3)
    def cypress(self,x,y,s,muted=False):
        self.loc(x,y,s)
        self.path('M-.7 2 L-.4 -10 L.7 -11 L.8 2Z','837961')
        col='87947a' if muted else '64785e'
        self.path('M-.5 -3 Q-4 -2 -3 -8 Q-5 -11 -2.9 -15 Q-4 -17 -2 -21 Q-2.3 -26 0 -33 Q.9 -26 2 -23 L2 -21 Q4 -18 2.7 -15 Q5 -9 3.1 -6 Q3 -3 .5 -3Z',col)
        self.path('M-.8 -4 Q-2.5 -9 -1.5 -12 Q-2 -16 -.6 -20 Q-1 -23 .15 -28 Q.6 -21 .4 -17 Q-1 -12 .15 -9Z',mix(col,'bac09b',.40));self.end()
    def village(self,x,y,s,small=False):
        self.loc(x,y,s);r=random.Random(319 if not small else 91)
        homes=[(-35,-1,12,9),(-21,-4,15,9),(8,-6,13,9),(21,-2,15,10),(-13,3,13,8),(4,3,14,10),(33,3,9,7)]
        for xx,yy,ww,hh in homes:
            c=r.choice(['d1b491','cfb99a','ccb18c','c8ae8f'])
            self.path(f'M{xx} {yy-hh} L{xx+ww*.72} {yy-hh+1}V{yy+1} L{xx} {yy}Z',c)
            self.path(f'M{xx+ww*.72} {yy-hh+1} l{ww*.33} -2 v{hh} l{-ww*.33} 2Z','ab9e87')
            self.path(f'M{xx-1} {yy-hh} l4 -3.6 l{ww*.74} .7 l{ww*.30} 2.8 L{xx+ww*.71} {yy-hh+1}Z','aa846b')
            for off in (2,6):
                self.path(f'M{xx+off} {yy-6}h1.3v2.4h-1.3Z','8f8774')
        self.path('M-3 1V-26H3V1Z','d1bea0');self.path('M3 -26L6 -27V0L3 1Z','a89e89')
        self.path('M-5 -26 L.5 -33 L7 -27 L3 -25Z','997d68')
        self.path('M-.8 -19.4 q0 -3 1.4 -2.4 q.9 0 .9 2.1v3.2H-.8Z','878572')
        self.line('M-4 -24 L3 -23.7','e0cdb0',1);self.end()
    def distant(self):
        if not self.details:return
        # Field color is laid out on the connected hillsides; roads follow their turns.
        self.path('M495 159 Q540 117 568 120 Q592 118 618 132 Q589 125 572 127 Q542 131 527 147Z','afbab0')
        self.path('M713 139 Q744 115 765 111 Q786 100 807 109 Q785 107 770 116 Q749 122 733 137Z','b7bfaf')
        self.path('M-30 232 Q58 215 93 224 Q147 226 194 250 L167 244 Q102 219 51 231Z','bcc0a0')
        self.path('M593 239 Q670 226 723 206 Q767 190 794 188 Q762 198 745 212 Q700 232 658 248Z','c3af80')
        self.path('M681 246 Q724 225 751 219 Q811 206 848 193 Q809 213 781 221 Q746 242 711 250Z','a8a17b')
        self.path('M755 235 Q802 216 827 203 Q865 183 910 181 Q875 188 847 205 L816 220Z','c7b68d')
        self.path('M811 235 Q886 200 934 194 L1015 183 Q968 197 923 210 Q892 222 870 231Z','bba77f')
        self.path('M590 272 Q643 253 711 242 Q672 257 644 266 Q625 275 602 277Z','b9aa80')
        self.path('M856 212 Q816 225 813 231 Q819 235 834 233 Q848 231 842 236 Q829 244 774 261 Q753 269 740 278 L750 273 Q778 263 820 251 Q870 237 851 231 Q840 231 826 232 Q822 232 823 230 Q829 225 862 214Z','d0bd95')
        for i in range(6):
            x=639+i*11; self.line(f'M{x} {246-i*2.2}q25 -8 47 -12', 'b1a37a',.85)
        for i in range(5):
            x=862+i*12;self.line(f'M{x} {219-i*2.3}q21 -10 52 -17','aa9a75',.9)
        for x,y,s in [(706,212,.58),(717,208,.42),(734,204,.49),(788,193,.49),(857,177,.46),(878,177,.41),(889,175,.52),(908,171,.38),(915,170,.25),(105,227,.39),(118,230,.5),(167,240,.43)]:
            self.cypress(x,y,s,True)
        self.village(824,189,.96)
        self.village(174,241,.55,True)
        r=random.Random(152)
        for center,base,count in [(106,247,13),(212,263,13),(714,249,16),(878,218,15),(973,199,14)]:
            for i in range(count):
                xx=center+(i-count/2)*r.uniform(4.8,6.3);yy=base-(xx-center)*.20+r.uniform(-2,3);s=r.uniform(2.4,4.4)
                self.line(f'M{xx} {yy}l.5 {-s}','958b6e',.8)
                self.path(f'M{xx-s} {yy-s}q-1.3 -3 {s*.6} -3.7 q2 -2.8 {s} -.5 q3 -.7 {s*.6} 2.1 q1.8 2.6 -1 3.2 q-2 1 -5 -.1Z',r.choice(['879477','9a9f7c','8e987a']))
        # Natural olive rows and patches in the middle distance, a few distinct pollarded trunks.
        self.path('M-80 272 Q68 246 139 270 Q176 282 223 284 Q147 259 104 256 Q30 247 -80 269Z','c4b38c')
        self.path('M636 320 Q713 288 779 277 Q858 267 914 245 Q962 229 1052 225 Q1006 237 952 248 Q891 274 837 283 Q740 298 691 318Z','c1ac81')
        for i in range(12):
            xx=711+i*20+r.uniform(-4,4);yy=315-(xx-711)*.25+4*sin(i*.55)
            self.orchard_tree(xx,yy,r.uniform(.44,.68),'878e6c')
        for i in range(8):
            xx=766+i*27+r.uniform(-4,4);yy=337-(xx-766)*.23+2*sin(i)
            self.orchard_tree(xx,yy,r.uniform(.63,.86),'7d8768')
        for i in range(8):
            xx=18+i*23;self.orchard_tree(xx,292+(xx-110)*.14,r.uniform(.45,.68),'8c9574')
        self.line('M661 342 Q752 315 816 306 Q881 298 938 274','c9b48e',1.8)
    def orchard_tree(self,x,y,s,col):
        self.loc(x,y,s)
        self.path('M-3 0 Q0 -4 -1 -8 Q-3 -11 -9 -13 Q-2 -13 0 -10 L3 -15 L5 -14 Q1 -8 1 -5 Q1 -2 4 -.2Z','8a795e')
        self.path('M-11 -11 Q-16 -11 -15 -15 Q-16 -19 -11 -20 Q-10 -24 -6 -23 Q-2 -27 2 -24 Q6 -27 10 -22 Q15 -23 15 -18 Q18 -14 13 -12 Q9 -10 6 -13 Q3 -10 0 -13 Q-3 -11 -7 -13Z',col)
        self.path('M-14 -17 Q-14 -20 -10 -20 Q-8 -24 -3 -23 Q1 -26 5 -24 Q0 -24 -1 -21 Q-5 -21 -7 -19Z',mix(col,'c9bc91',.49));self.end()
    def earth(self):
        if not self.details:return
        self.path('M-55 360 Q26 354 59 357 Q104 362 132 376 Q150 384 185 386 Q143 387 112 376 Q73 362 33 364Z','a68261')
        self.path('M95 407 Q124 406 144 411 Q172 421 204 418 Q238 410 270 409 Q216 419 199 425 Q151 426 128 418Z','967459')
        self.path('M292 383 Q337 368 361 379 Q369 382 380 380 L395 383 Q377 389 361 386 Q337 379 306 387Z','bf9e77')
        self.path('M408 412 Q441 414 464 428 Q495 443 533 449 Q506 449 482 442 Q455 430 439 424Z','97745b')
        self.path('M-80 495 Q28 470 76 487 Q131 509 183 500 Q145 517 97 504 Q43 482 -80 507Z','9e805f')
        self.path('M714 489 Q778 462 824 460 Q864 455 899 444 Q869 459 833 466 Q775 472 742 490Z','b69a73')
        r=random.Random(1175)
        for x,y,s,n in [(18,446,1.1,20),(193,432,.58,16),(258,476,.88,16),(315,407,.38,7),(492,496,.44,8),(770,475,.62,10),(888,463,.88,17),(960,422,1.18,16)]:
            for j in range(n):
                a=r.uniform(0,6.28);rad=sqrt(r.random());xx=x+cos(a)*rad*39*s;yy=y+sin(a)*rad*10*s;h=r.uniform(4,17)*s;dr=r.uniform(-4,5)*s
                c=r.choice(['7c795a','8d805e','9a8b62','a1936b'])
                self.path(f'M{xx} {yy} q{dr-4} {-h*.6} {dr-6} {-h} q{5+dr*.35} 3 {6-dr} {h}Z',c)
                if j%3==0:
                    self.line(f'M{xx+1} {yy}q1 {-h*.65} 7 {-h*1.2}',c,.8*s)
                    self.ellipse(xx+7,yy-h*1.2,1.9*s,1.15*s,'bf9c70')
        for i in range(35):
            x=r.uniform(10,1000);y=r.uniform(456,550);n=r.uniform(2,11);self.path(f'M{x} {y}q{n*.4} -1.4 {n} -.4 l{-n*.55} 1.1Z',r.choice(['aa8d67','b39a75','987e61']))
    def branch(self):
        super().branch()
        if not self.details:return
        self.plane(2,'bearing-quince-branches')
        self.path('M86 332 Q87 303 113 272 Q135 246 151 210 Q133 260 119 279 Q97 307 90 331Z','70624a')
        self.path('M92 311 Q107 285 126 262 Q146 235 158 203 Q151 233 137 258 Q117 284 104 301Z','a08a66')
        self.path('M95 329 Q98 304 112 299 Q103 311 102 325 Q103 338 115 348 Q102 345 96 338Z','78684f')
        self.line('M95 341 Q91 324 101 309 M117 277 Q137 253 148 228','524f40',1.4)
        self.path('M139 224 Q147 207 148 184 Q148 165 137 154 Q148 157 154 165 Q158 159 166 157 Q159 168 157 184 Q154 202 139 224Z','786a50')
        self.path('M100 263 Q99 240 89 228 Q79 218 71 195 Q83 219 94 224 Q103 234 105 249Z','75664b')
        self.line('M73 198 Q66 188 49 184 M78 201 Q82 190 78 178','786c50',2.2)
        for x,y,s in [(45,183,.40),(68,176,.46),(81,182,.27),(32,185,.31)]:self.foliage(x,y,s)
        # Localized fruiting spurs: olive-green leaves attach in pairs with different rolls.
        r=random.Random(44)
        for x,y,ang,n,sc in [(66,125,157,7,.83),(132,110,-111,7,.87),(234,118,-27,9,.75),(277,102,-19,4,.72),(40,94,162,6,.94),(114,62,-68,6,.82),(59,183,164,5,.54)]:
            self.loc(x,y,sc,None,ang);self.line(f'M0 0 Q{n*3} -4 {n*7} 0','645f44',1.8)
            for i in range(n):
                xx=i*7+2; yy=-2*sin(math.pi*i/n);sign=(-1)**i
                self.loc(xx,yy,1,sign,r.uniform(-17,19))
                self.path('M0 0 Q0 -7 6 -12 L8 -16 Q13 -8 7 -4 Q4 -2 0 0Z',r.choice(['637352','7a8460','8b9066','677a59']))
                self.line('M1 -.5 Q6 -6 8 -12','a2a176',.7);self.end()
                if i in [2,6] and sc>.7:
                    self.line(f'M{xx} {yy}q2 3 3 8','6c6147',1.25);self.fruit(xx+3,yy+11,.51,r.choice(['c99b52','ba8347']))
            self.end()
        self.end()
    def draw_bodies(self):
        if self.details:
            # Diffuse late-morning light. Project near-foot only onto the local ground patch.
            light=V(-.50,-.84,.35)
            for k in ['hl1','hl0','ll0','ll1']:
                p=self.points[k][-1];zground=p[1]+10
                projected=p+(zground-p[1])/light[1]*light
                a=self.P(projected);self.loc(*a);self.path('M-13 -1 Q-1 -5 11 -3 L28 -1 Q32 1 22 2 Q1 3 -13 1Z','917656' if k[0]=='l' else '876b52');self.end()
        super().draw_bodies()
    def garment_brushwork(self,upper):
        # Short, semi-dry filament bundles follow a few painted folds.
        traces=([(350,196,-7,27,'e5b28c'),(358,173,-6,14,'c9a184'),
                 (349,251,-10,45,'e4ae85'),(356,263,8,31,'e1aa84'),
                 (375,262,13,27,'dca17e'),(335,268,-7,21,'ce9776')]
                if upper else [(578,282,4,33,'c6c9b2'),(597,292,8,24,'a6b9b3'),
                 (607,341,-33,13,'d5d3b7'),(591,362,-35,15,'c2c9b7'),
                 (619,377,-15,9,'b6bfb0')])
        r=random.Random(310 if upper else 187)
        for x,y,dx,dy,c in traces:
            axis=V(dx,dy);n=unit(V(-dy,dx))
            for j in range(16):
                start=r.uniform(0,.54);length=r.uniform(.17,.51)
                p=V(x,y)+start*axis+n*r.gauss(0,1.22)
                end=p+axis*length
                self.path('M'+pt(p)+' Q'+pt((p+end)/2+n*.44)+' '+pt(end),None,c,r.uniform(.22,.69),f'opacity="{r.uniform(.11,.37):.3f}"')
    def hands(self):
        super().hands()
        # The finger pad crosses the first quince. Keep the dark just on the occluding side.
        p=self.basket3;self.plane(p[2],'fingers-on-first-quince');self.loc(p[0],p[1])
        self.path('M.4 -7 Q3 -6 4.2 -2.6 Q6.1 -.5 8.1 .3 Q10.6 1.7 9.9 4.2 Q9.4 5.7 8.0 5.2 L4.8 3.1 L2.3 1.2 Q.2 -.9 .4 -3Z','c48e67')
        self.path('M2.6 .7 Q5.1 2.2 7.6 4 Q9.7 5.7 10.3 2.6 Q11.7 4.1 10.3 5.6 Q9.4 6.9 7.7 6 L4.1 3.6Z','855e48')
        self.path('M6.5 1.3 Q8.9 1.7 9.2 2.7 Q9.9 3.8 8.7 4.1 L6.4 2.8Z','dca980')
        self.line('M-2.6 -2.5 Q-.8 -1.1 .1 .9','a27355',.64)
        self.end();self.end()
    def render(self):
        svg=super().render()
        # Tool marks stop along two short giornata boundaries; untouched pigment continues beyond them.
        marks=[]
        old=self.o;self.o=marks
        self.plane(-9,'local-intonaco-joins')
        self.path('M198 443 Q231 443 251 437 T296 433 M305 431 Q331 430 344 426',None,'e0cbaa',.65,'opacity=".47"')
        self.path('M206 443 Q231 444.2 251 438.2 T290 434.3',None,'816e57',.52,'opacity=".35"')
        self.end()
        self.plane(0,'tunic-edge-join')
        self.path('M340.6 216 Q337.5 221 336.4 225 M332 233 Q326 246 322 257 M319 270 L315.2 281.2',None,'ebc9a0',.68,'opacity=".51"')
        self.end();self.o=old
        return svg.replace('</svg>','\n'.join(marks)+'</svg>')
