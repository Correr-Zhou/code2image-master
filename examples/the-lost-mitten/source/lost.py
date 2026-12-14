"""A shallow basket of stray things, the mitten, and the fingers crossing its cuff."""
import math,random
import numpy as np
from geometry import V, shape, ellipse, arc
from people import Pieces
from scene import slab

def basket(g):
    g.reset();p=Pieces(g,-51);detail=g.complete
    # The contact shadow falls onto the actual top of the bench.
    slab(g,[(580,-52),(786,-52),(796,-58),(781,-64),(589,-63)],510,'958674',edge='tear')
    p('M 561 453 Q 652 430 782 441 Q 806 442 806 453 L 784 507 Q 697 522 582 511 Z','8d7e69','worn',1.4)
    p('M 566 453 Q 652 437 787 445 L 800 450 Q 716 470 568 463 Z','465258','snip',.45)
    p('M 566 450 Q 665 429 790 440 L 803 445 801 449 Q 682 438 566 457 Z','c7ad87','tear',.8)
    # One striped sock folds at the ankle; the double-headed fabric loop peeks out.
    p('M 583 454 L 594 448 596 428 620 421 628 438 Q 631 443 642 441 L 652 443 656 450 650 459 602 466 Z','9c9993','worn',.8,stock=2)
    p('M 592 427 L 619 419 623 427 596 434 Z','566d75','tear')
    p('M 596 436 L 624 427 626 431 597 441 Z','c0b8a5','snip',.4)
    if detail:
        p('M 597 442 L 626 433 628 437 597 446 Z','657c80','worn',.2)
        p('M 638 442 Q 650 438 655 447 L 649 455 638 455 Z','748082','tear')
        p('M 651 452 Q 645 431 654 423 Q 666 417 673 432 L 674 445 668 446 Q 669 427 660 426 Q 652 427 656 443 Z','4b5d65','snip',.7)
    p('M 663 457 Q 656 442 669 432 L 689 420 Q 701 419 708 430 L 725 425 742 431 744 447 763 457 Z','738f8d','tear',.8)
    p('M 668 444 L 690 427 702 433 693 435 682 449 Z','9aaea0','worn')
    p('M 709 437 L 727 426 740 433 733 443 713 451 Z','556e73','tear')
    p('M 559 456 Q 667 465 806 448 L 790 493 785 507 Q 699 523 584 512 Z','ab9474','worn',1.0,stock=4)
    # Uprights turn into the curve of the woven front. Cross bands interrupt them.
    for j in range(14):
        t=(j+.40)/14;x=562+241*t;xb=584+200*t
        y=458+3*math.sin(math.pi*t)-8*t
        yb=510+6*math.sin(math.pi*t)-5*t
        p([(x,y),(x+8,y-.4),(xb+8,yb-.4),(xb,yb)],['c2ad86','bfaa82','c8ae83'][j%3],'worn',.35,grain=.85)
    if detail:
        for j in range(3):
            t=(j+.7)/3.7
            xx=560+24*t; xx1=805-19*t;y=458+53*t;end=y-8+3*t
            p(f'M {xx} {y} Q 654 {y+10} {xx1} {end} L {xx1-2} {end+6} Q 680 {y+15} {xx+2} {y+6} Z','957f65','tear',.45,stock=4)
            for k in range(7):
                q=(k*2+(j%2)+.4)/14
                x=xx+(xx1-xx)*q;yt=y+7*math.sin(math.pi*q)-8*q
                p([(x,yt),(x+9,yt-1),(x+9,yt+6),(x+1,yt+6)],'bca27c','snip',.2)
    p('M 558 452 Q 666 464 804 445 L 807 450 802 457 Q 661 474 562 462 Z','cab18a','worn',1.25,stock=4)
    p('M 561 461 Q 670 472 802 453 L 801 457 Q 675 478 563 465 Z','83745f','tear',.35)
    if detail:
        # Slender plaid scarf end turns over the lip.
        p('M 704 434 Q 714 425 728 433 L 750 452 764 472 746 485 725 458 Z','799292','tear',.95,stock=3)
        for d in [
          'M 713 434 L 717 434 754 477 751 480 Z',
          'M 721 433 L 725 433 762 470 760 474 Z',
          'M 720 448 L 735 437 739 441 724 452 Z',
          'M 730 460 L 746 447 750 452 734 465 Z',
          'M 740 473 L 756 460 759 464 744 477 Z']:p(d,'afbaaa','worn',.13)
        for x,y in [(745,482),(750,480),(756,476),(759,473)]:p([(x,y),(x+2,y-1),(x+7,y+7),(x+5,y+9)],'8fa59c','tear',.3)
        # Lost keys with the ring straddling the lip.
        p('M 625 451 L 629 450 628 465 623 473 621 470 Z','56676b')
        p(arc(625,465,7.5,9,0,math.tau,2.3),'d5c6a8','snip',.6)
        p('M 627 471 L 632 468 637 471 636 476 633 477 638 487 635 490 631 488 628 482 630 480 627 477 Z','717b7a','snip',.6)
        p('M 620 470 L 626 470 628 475 624 478 620 493 613 491 614 486 617 486 618 482 617 480 620 475 Z','c0b79a','worn',.6)
        p.oval(623,473,1.2,1.4,'677375',lift=0)

def mitten(g):
    g.reset();p=Pieces(g,-29);detail=g.complete;base=g.params['mitten']
    # Only the cuff is pinched. The heavier palm drops away from the pressure point.
    p('M 608 327 Q 618 327 632 332 L 630 349 Q 631 356 636 368 Q 643 384 635 397 Q 627 408 614 405 Q 600 402 594 391 L 585 379 Q 577 373 578 364 Q 578 357 585 357 Q 590 357 596 366 L 599 367 Q 604 353 603 345 Z',base,'worn',1.5,stock=1,grain=1.1)
    if detail:
        p('M 628 348 Q 632 361 636 371 Q 643 386 634 398 Q 623 411 608 401 Q 622 404 628 394 Q 636 385 630 368 L 625 355 Z','cc3b27','tear',.3)
        p('M 579 363 Q 583 356 588 361 L 597 373 595 378 589 369 584 365 Z','ff7950','tear',.35)
        p('M 591 381 Q 599 385 600 374 L 603 369 Q 604 383 596 387 Z','d9432c','worn',.3)
        # The eight-pointed star is cut on a folded square of cream paper.
        a=math.radians(-9)
        def knit(points):return V(points)@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+[616,379]
        star=[(0,-13),(3,-8),(2,-4),(7,-7),(9,-8),(8,-4),(5,-1),(11,-2),(14,1),(8,4),(5,3),(8,7),(8,10),(4,9),(1,5),(2,10),(-1,14),(-4,8),(-3,5),(-7,8),(-10,8),(-9,5),(-5,1),(-10,2),(-14,-1),(-9,-4),(-5,-3),(-8,-7),(-8,-10),(-5,-9),(-1,-5),(-2,-10)]
        p(knit(star),'ffe2a7','snip',.5,stock=2)
        p(knit([(0,-2.4),(2,0),(0,2.5),(-2,0)]),'e76b37','cut',0)
        for x,y in [(607,364),(615,361),(624,364),(609,395),(619,398),(628,391),(591,373),(632,378)]:
            p([(x-2,y-1.4),(x,y),(x+1.6,y-2),(x+1.1,y+.8),(x,y+2),(x-1.7,y+.4)],'ffc081','cut',.15)
    p('M 606 327 Q 616 325 634 331 L 633 337 631 349 Q 618 345 602 344 Z','c63d2c','worn',.85)
    p('M 604 337 Q 615 336 632 341 L 631 346 Q 620 342 603 342 Z','f6ae68','worn',.45)
    if detail:
        for i in range(7):
            x=607+i*3.65;y=328+i*.43
            p([(x,y),(x+1.1,y+.2),(x-1.0,y+9),(x-2.2,y+8.8)],'ed7147','worn',0)
    # The pad and nail wrap onto the near face and obscure a short piece of ribbing.
    p('M 606 324 Q 610 319 615 319 L 625 322 Q 629 324 626 328 L 621 332 Q 618 334 615 330 L 612 330 609 335 Q 606 338 604 334 Z','c18d73','snip',.8)
    if detail:
        p('M 617 328 Q 620 325 623 326 L 624 328 621 331 618 331 Z','dcaf91','snip',.22)
