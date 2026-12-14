from scene import *
class Orchard(Plate):
    def garment(self,which):
        if which=='upper':
            self.path('M373 130 Q381 135 395 132 Q412 141 414 156 Q409 171 397 189 Q388 209 382 233 Q379 249 392 269 L410 301 Q402 311 389 308 L378 312 Q361 308 350 316 Q331 316 316 309 Q310 307 303 303 Q314 280 321 254 Q328 236 336 220 Q346 191 347 170 Q346 149 358 141Z','a85d47')
            self.path('M365 138 Q374 149 393 145 Q382 157 375 174 Q361 197 352 216 Q347 233 340 238 Q344 217 347 197 Q353 163 349 157 Q355 143 365 138Z','bd7758')
            self.path('M393 161 Q393 190 376 227 L371 241 Q368 264 388 301 L376 309 Q367 298 357 269 Q355 257 353 250 Q340 279 333 312 L319 308 Q331 269 343 239 Q361 231 368 208Z','8f5243')
            self.path('M336 224 Q356 231 380 224 L380 230 Q356 240 333 230Z','745846')
            if self.formal:self.upper_tunic()
        else:
            self.path('M571 250 Q581 248 592 253 Q604 256 614 268 Q620 287 623 302 Q629 320 644 340 Q655 357 650 379 Q646 397 627 402 L596 390 L569 395 Q555 397 533 390 Q539 368 555 354 Q575 342 582 333 Q571 318 569 296 Q563 277 564 263Z','6c929b')
            self.path('M581 254 Q587 265 599 262 Q590 271 591 290 Q595 309 609 335 Q590 342 571 359 Q548 369 541 385 L535 388 Q541 365 558 352 Q573 342 582 332 Q572 311 571 292 Q568 268 581 254Z','8ea8a7')
            self.path('M610 278 Q610 308 631 337 Q641 349 639 356 Q625 348 618 358 Q596 371 571 375 Q592 376 609 370 Q625 365 632 366 Q628 387 606 391 L627 402 Q653 395 652 370 Q658 350 644 338 Q629 317 623 300Z','577b84')
            if self.formal:self.lower_tunic()
    def limbs(self,k,cloth,skin,leg=False):
        a,b,c=self.limb(k,cloth,skin,leg)
        if self.formal:self.limb_detail(k,a,b,c,cloth,skin,leg)
    def basket(self):
        dx,dy,_=self.loff; bx,by,bz=self.basket3;self.plane(bz,'harvest-basket');self.loc(bx,by)
        self.path('M-4 5 Q22 -11 60 -3 Q83 1 83 8 Q76 29 68 47 Q34 56 5 46 Q-3 29 -9 12Z','997c55')
        self.ellipse(36,8,46,10,'675a43')
        for x,y,s,c in [(8,6,.65,'bd8b4e'),(24,4,.85,'bf8748'),(40,3,.75,'c89a50'),(55,7,.82,'b87947'),(31,8,.71,'c7a25c'),(66,7,.62,'c4924c')]:self.fruit(x,y,s,c)
        self.path('M-10 8 Q30 20 84 7 Q84 12 80 15 Q30 26 -8 14Z','c0a470')
        if self.formal:self.weave()
        self.end();self.end()
    def hands(self):
        # Thumb from the donor crosses the near flank, lower palm supports the base.
        self.plane(13,'shared-handoff');x,y,z=self.fruit3;self.loc(x,y)
        self.path('M-18 -16 Q-14 -18 -10 -13 Q-6 -12 -3 -9 L4 -7 Q8 -6 7 -4 Q4 -3 -2 -5 L-5 -4 Q-10 -4 -12 -8 L-19 -11Z','c4936c')
        self.path('M22 8 Q19 6 15 7 L10 8 Q8 9 6 8 L1 6 Q-1 5 -2 7 Q-1 9 3 11 Q-1 10 -5 8 Q-8 7 -8 9 Q-4 14 4 16 Q11 18 16 14 L23 14Z','d19b70')
        self.fruit(0,0,.9 if self.rev else .85,'a45e3a' if self.rev else 'c28a48')
        self.path('M-13 -12 Q-10 -12 -7 -10 L-3 -8 Q-1 -7 -2 -5 Q-3 -4 -5 -5 L-8 -6 Q-7 -1 -9 1 Q-11 2 -11 -1 L-13 -6 -16 -9Z','c79670')
        self.path('M17 7 Q13 5 10 6 Q8 8 4 8 L0 8 Q-3 8 -3 10 Q-2 11 1 12 L8 12 Q12 12 15 10Z','d7a77f')
        if self.rev:
            self.path('M-17 -15 Q-14 -18 -10 -15 L-6 -12 Q-3 -12 -1 -11 Q2 -11 3 -9 Q3 -7 1 -7 L-4 -8 Q-6 -8 -6 -5 L-8 -2 Q-10 0 -11 -3 L-11 -7 L-18 -10Z','c89771')
            self.path('M20 11 Q16 8 12 9 L8 11 L2 12 L-4 10 Q-6 10 -6 11 Q-5 14 1 15 Q6 17 12 15 L17 14Z','dbad80')
        if self.formal:
            self.line('M-11 -9 Q-9 -7 -9 -4','aa7457',.55);self.line('M-2 11 Q4 14 11 12','af795b',.65)
        self.end();self.end()
        for k,p in [('b',self.branch3),('w',self.basket3)]:
            self.plane(p[2],'grip-'+k);self.loc(p[0],p[1])
            if k=='b':
                self.path('M-3 15 Q-7 9 -6 4 L-4 -2 Q-4 -5 -2 -5 Q0 -6 0 -3 L0 0 L3 -5 Q4 -8 6 -7 Q8 -6 7 -4 L5 1 L8 -2 Q10 -3 10 -1 Q9 3 7 4 Q6 8 5 13Z','c09370')
                self.line('M-3 4 L0 -1 M0 5 L4 0 M4 5 L7 2','8c654e',.9)
            else:
                self.path('M-6 -9 Q-3 -12 2 -10 L4 -4 Q6 -1 9 0 Q11 3 10 4 Q9 6 6 4 L3 2 L1 7 Q0 9 -2 9 Q-3 9 -3 6 L-4 3 Q-5 6 -7 6 Q-9 5 -8 2 L-6 -3Z','bd8865')
            self.end();self.end()
    def draw_bodies(self):
        self.plane(-3,'seated-support');dx,dy,_=self.loff;self.loc(dx,dy)
        if self.rev:
            self.path('M579 448 Q586 419 594 381 Q604 358 637 358 Q658 361 669 377 Q679 391 698 398 Q736 406 765 395 Q782 388 799 395 Q812 404 826 419 L861 440 Q806 445 763 452 Q693 462 629 460Z','92785c')
            self.path('M596 380 Q609 355 638 360 Q658 363 670 380 Q679 395 703 399 Q743 407 764 396 Q780 391 798 396 Q775 408 740 416 Q695 417 662 402 Q636 382 596 380Z','bd9d77')
        else:self.path('M578 453 Q579 427 589 407 L596 371 Q612 355 637 358 Q659 361 670 380 L693 422 L710 447 Q684 456 636 461Z','9f8262')
        self.path('M589 420 Q597 393 602 375 Q624 358 648 368 Q636 371 631 385 L611 424Z','baa17a')
        self.end();self.end()
        self.limbs('hl0','8b725c','9f785a',True);self.foot(self.points['hl0'][2],1,'8c6952')
        self.limbs('hl1','967657','b28461',True);self.foot(self.points['hl1'][2],1,'966e52')
        self.limbs('ha0','ac795a','b58361');self.plane(0,'worker-upper-tunic');self.garment('upper');self.end()
        self.plane(4,'worker-upper-head');self.head(392,121,.92,1,19,'upper');self.end()
        self.limbs('ha1','ac654e','c3936d')
        self.limbs('ll0','8b795e','9e775c',True);self.foot(self.points['ll0'][2],1,'85664e')
        self.limbs('ll1','998366','bb8a61',True);self.foot(self.points['ll1'][2],-1,'9e7958')
        self.limbs('la0','77959a','ae7c59')
        self.plane(0,'worker-lower-tunic');self.loc(dx,dy);self.garment('lower');self.end();self.end()
        self.plane(10,'worker-lower-head');self.loc(dx,dy);self.head(577,233,.91,-1,-12,'lower');self.end();self.end()
        self.limbs('la1','7b9aa0','d09c73');self.basket();self.hands()
    def distant(self):pass
    def earth(self):pass
    def upper_tunic(self):pass
    def lower_tunic(self):pass
    def weave(self):pass
    def face_detail(self,which):pass
    def limb_detail(self,*args):pass
