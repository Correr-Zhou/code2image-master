"""Ringer, inked over the solved pose. The baseline coordinates are editable drawing knots."""
from construction import *
import re
# Coordinates refer to the approved drawing plane. Nearby solved joints carry pen
# contours along when the shared rope or camera changes.
baseline={'upperGrip':(493,454),'lowerGrip':(484,487),'hip':(372,581),'shoulder':(401,508),'head':(401,476),'shoulderFar':(440,498),'hipFar':(393,578),'ankle':(445,652),'ankleFar':(316,649),'nearWrist':(474,492),'nearElbow':(440,518),'farWrist':(486,460),'farElbow':(453,490),'nearKnee':(419,597),'farKnee':(346,597)}
class Pen:
 def __init__(self,g):
  self.g=g;pose=body();self.moves=[(v,sub(c(pose[k]),v)) for k,v in baseline.items()]
 def point(self,p):
  weights=[1/(6+dot(sub(p,q),sub(p,q)))**1.55 for q,shift in self.moves];s=sum(weights)
  return tuple(p[i]+sum(w*d[i] for w,(q,d) in zip(weights,self.moves))/s for i in [0,1])
 def path(self,d,co,edge='none',w=1):
  # Absolute SVG commands retain direct editorial control of each drawn contour.
  tok=re.findall(r'[MLQCZ]|-?\d+(?:\.\d+)?',d);result=[];i=0
  while i<len(tok):
   if tok[i] in ['M','L','Q','C','Z']:result.append(tok[i]);i+=1;continue
   result.append(fmt(self.point((float(tok[i]),float(tok[i+1])))));i+=2
  self.g.path(' '.join(result),co,edge,w)
 def mark(self,p,w,co=ink):nib(self.g,[self.point(v) for v in p],w,co)
def rope_work(g):
 g.group('hemp-line')
 p=c(touch);q=c(rope(1.383));dx=sub(q,p);v=unit(dx);n=(-v[1],v[0]);L=math.dist(p,q)
 def H(l,ofs):return add(add(p,mul(v,l)),mul(n,ofs))
 w=2.65
 g.poly([H(0,-w),H(L,-w*.9),H(L,w*.95),H(0,w)],ink,ink,.65)
 # Helical strand highlights share the slant and tension of the live line.
 for l in seq(1,L-3,max(2,round(L/6))):
  nib(g,[H(l,-w*.62),H(l+1.5,-.5),H(l+3.1,w*.56)],1.45,P['brass'])
 # Below the low hand the tension vanishes; the rope's free end runs clear over the ledge.
 # Set the tail width on the same centreline as the palm. The transition
 # into its hanging curve retains the actual rope diameter below the fist.
 def curve(a,b,c1,d,t):
  return add(add(mul(a,(1-t)**3),mul(b,3*(1-t)**2*t)),add(mul(c1,3*(1-t)*t*t),mul(d,t**3)))
 runs=[((0,0),(-11,48),(37,71),(50,104)),((50,104),(73,157),(34,191),(59,245))]
 pts=[add(q,curve(*knots,t)) for knots in runs for t in seq(0,1,64)[:-1]]+[add(q,(59,245))]
 side1=[];side2=[]
 for i,o in enumerate(pts):
  u=unit(sub(pts[min(i+1,len(pts)-1)],pts[max(0,i-1)]));N=(-u[1],u[0]);r=2.63-.98*i/(len(pts)-1)
  side1.append(add(o,mul(N,r)));side2.append(sub(o,mul(N,r)))
 g.poly(side1+side2[::-1],ink)
 for i in range(2,len(pts)-3,3):
  nib(g,[mix(side1[i],side2[i],.16),pts[i+1],mix(side1[i+2],side2[i+2],.73)],1.03,P['brass'])
 g.end()
def worker(g):
 g.group('bell-ringer');b=Pen(g);p=b.path;line=b.mark
 skin=P['skin'];bone=P['paper'];shadow='#9b7e68';gray=P['slate'];scarf=P['scarf']
 # Far leg coming from beneath the trouser seat. Strained back boot rolls across its sole.
 p('M372 570 Q389 561 402 574 Q412 587 391 599 Q371 610 353 618 L331 642 Q329 647 325 652 L309 650 Q310 638 318 625 L333 598 Q343 583 354 577 Z',P['deep'],ink,3.1)
 p('M374 581 Q363 592 343 603 Q335 610 329 624 L341 614 L332 629 Q343 623 354 609 Q366 601 379 598 L393 586Z',gray)
 p('M389 584 Q374 600 354 605 L365 602 L351 613 L339 617 Q359 610 369 601 L384 596Z',ink)
 p('M326 628 Q323 637 314 645 L311 641 Q315 633 319 627Z',ink)
 p('M313 635 Q321 637 330 638 L326 649 Q330 654 342 656 L346 659 L345 664 Q332 666 317 664 L305 665 L303 661 L303 656 Q309 649 309 642Z',ink,ink,1.4)
 p('M311 638 L325 641 L323 645 Q314 643 309 648Z',gray)
 line([(306,660),(316,661),(327,662),(342,661)],1.7,gray)
 # Near thigh takes the load, with a pocket and crease drawn into its upper mass.
 p('M351 563 Q372 559 395 568 Q406 573 425 580 Q436 584 435 595 Q435 603 436 610 L451 634 Q455 638 452 646 L448 654 L433 656 Q429 652 427 642 L418 624 Q414 619 410 610 Q393 606 381 606 Q354 606 347 592 Q345 577 351 563Z',ink,ink,3.1)
 p('M358 574 Q368 578 380 576 L394 573 Q387 584 381 588 Q397 582 413 584 L426 587 Q404 585 392 593 Q380 600 368 599 L355 595Z',P['deep'])
 p('M396 597 Q405 590 421 591 Q426 592 429 595 Q421 593 414 601 L417 603 408 603Z',gray)
 p('M426 605 Q435 620 445 632 L439 630 L447 641 Q439 636 435 632 L424 613Z',P['slate'])
 p('M427 638 Q438 635 450 633 L455 640 L452 646 L432 650 L427 647Z',P['deep'],ink,1.8)
 for t in [0,1,2]:
  line([(431,640+t*2.8),(439,640+t*2.3),(451,637+t*2.5)],1.1,gray)
 # Forward boot, toe pushed into the deck, leg leather creased around the ankle.
 p('M434 645 Q442 646 453 640 L454 650 Q457 655 467 657 Q478 657 480 662 L479 667 Q469 670 453 669 L439 667 L430 667 L429 662Z',ink,ink,2)
 p('M444 648 Q450 647 451 645 Q449 651 456 657 L448 655 L445 657 L438 654Z',P['deep'])
 p('M460 659 Q470 658 476 663 L468 662 L458 661Z',P['stone'])
 line([(431,663),(442,663.5),(456,666),(478,665)],1.25,P['stone'])
 for i in range(3):line([(449+i*2,651+i*1.7),(452+i*2,651+i*1.7),(454+i*2,650+i*1.7)],.85,P['pale'])
 # Rear upper arm and a taut bare forearm rising behind the low hand.
 p('M431 492 Q440 484 449 484 Q454 482 461 477 L477 464 Q482 461 485 455 L492 457 Q492 463 486 468 Q476 480 467 487 L458 497 Q452 504 443 504 L429 505Z',skin,ink,2.4)
 p('M452 492 Q460 486 466 484 L480 471 Q475 478 469 485 L457 498 Q451 502 446 501Z',shadow)
 p('M458 483 Q467 475 476 469 L485 460 L486 462 L475 474 L464 483Z',bone)
 p('M420 490 Q431 482 439 484 L449 483 L454 488 L453 495 Q449 501 441 505 L427 506Z',P['pale'],ink,2.2)
 p('M432 486 Q439 485 445 492 L447 498 L440 503 Q440 497 434 493Z',gray)
 p('M444 484 Q448 481 451 482 L457 486 L456 492 L452 497 Q451 492 443 489Z',bone,ink,1.55)
 # Neck, waistcoat, the heavy seat of the trousers and stretched shirt tails.
 p('M398 476 L415 476 Q411 486 419 492 L430 495 Q419 508 402 509 L388 500 Q402 494 398 476Z',skin,ink,2)
 p('M406 480 L415 480 Q409 489 417 493 L407 498 L396 499Z',shadow)
 p('M399 490 Q406 494 414 490 Q426 483 435 487 Q442 493 441 502 Q431 515 417 527 Q404 541 395 553 L390 574 Q379 583 357 578 L344 573 Q350 558 359 542 Q368 523 379 509 Q390 497 399 490Z',bone,ink,3)
 p('M346 568 Q367 571 383 557 L374 569 L390 561 L390 574 Q376 581 351 578 L342 575Z',P['stone'])
 p('M375 537 Q392 531 402 517 L411 516 Q403 533 384 541 L393 540 L369 553Z',P['slate'])
 p('M386 543 Q377 554 363 562 Q376 558 388 549 L397 543Z',ink)
 # Indigo work vest is pulled on a diagonal; lapels overlap the shirt.
 p('M390 497 Q391 496 396 494 L400 502 Q399 515 385 524 L375 532 L367 553 L352 564 L345 579 L334 587 Q338 579 339 569 L347 551 Q351 536 359 524 Q371 509 390 497Z',P['deep'],ink,2.9)
 p('M394 499 L393 507 Q376 519 374 529 L377 531 L366 545 Q371 529 365 529 Q371 517 388 509Z',P['stone'])
 p('M353 538 Q346 556 347 565 L357 556 L352 565 L339 579 Q342 567 342 559Z',ink)
 p('M420 492 Q426 486 437 486 Q442 488 444 493 L432 499 L418 508 L414 504Z',P['deep'],ink,1.8)
 p('M345 568 Q364 575 388 563 L391 573 Q374 582 350 578 L342 575Z',ink,ink,1.2)
 p('M378 570 L386 568 L387 573 L379 576Z',P['brass'],ink,1)
 p('M341 572 Q334 579 324 581 Q333 583 340 578 L329 588 L343 583 L350 576Z',scarf,ink,1.3)
 # Profile under the tied hair. Brow, nose, compressed mouth, jaw and ear each have separate turns.
 p('M385 456 Q393 443 408 447 Q416 448 417 454 L420 461 L420 465 L427 470 Q428 472 424 473 L422 474 L423 477 L420 479 L421 482 Q419 487 412 489 L402 491 Q396 492 390 486 L386 480 L379 475Z',skin,ink,2.1)
 p('M402 452 Q413 451 416 455 L418 461 L415 464 L417 467 L425 470 L419 472 L416 474 L411 474 Q411 470 407 468Z',bone)
 p('M413 477 L419 475 L423 476 L420 478 L414 479Z',ink)
 p('M418 481 Q415 484 409 484 L402 481 L397 476 L395 479 Q401 490 408 488 L416 486Z',shadow)
 p('M378 470 Q374 464 380 456 Q380 447 390 443 Q401 438 413 443 L417 446 L421 448 Q420 452 415 455 L407 453 Q403 454 400 460 L395 463 L393 474 L389 472 L387 480 L381 482 L383 476 L378 478Z',ink)
 p('M389 469 Q386 462 391 461 Q397 459 397 466 Q396 472 393 474Z',skin,ink,1.25)
 p('M391 464 Q395 462 395 467 L393 466 L391 470Z',shadow)
 p('M406 461 Q411 456 419 457 L418 460 L412 461 L407 464Z',ink)
 p('M410 464 Q414 461 418 462 Q416 466 412 466Z',paper,ink,.8)
 p('M415 462 L418 462 L416 465 L414 465Z',ink)
 line([(404,466),(406,467),(409,468)],.9)
 line([(402,472),(408,475),(412,474)],1.15)
 line([(420,472),(422,471.5),(424,472)],1.0)
 # Hair knot and loose kerchief ends lean away from the force.
 p('M386 451 Q382 439 373 442 Q364 443 364 451 Q360 457 367 462 Q372 468 381 463Z',ink,ink,1)
 p('M382 455 Q369 454 362 461 Q351 467 340 462 Q349 472 361 470 Q373 468 381 459Z',scarf,ink,1.3)
 p('M382 457 Q372 465 371 472 Q369 482 357 487 Q363 486 367 486 Q378 480 378 469 L386 462Z',scarf,ink,1.2)
 p('M377 455 Q385 445 396 443 Q409 440 416 445 L418 449 Q403 446 395 451 L383 463 L378 462Z',scarf,ink,1.3)
 line([(381,455),(390,449),(397,446),(405,445)],1.55,P['brass'])
 line([(366,452),(371,447),(377,448)],1.05,gray)
 # Collar with a ragged narrow light break against the jaw.
 p('M395 486 Q400 491 407 492 L402 500 L393 496 L388 500 L390 492Z',scarf,ink,1.9)
 p('M407 492 L413 488 L421 491 L415 499Z',scarf,ink,1.6)
 # Near sleeve turns over the shoulder, compresses at the raised elbow.
 p('M389 501 Q397 493 409 496 Q416 497 422 505 Q433 508 440 507 L449 501 Q458 501 462 508 L449 518 Q445 524 438 527 Q425 526 415 523 L397 522 Q385 518 385 509Z',bone,ink,2.9)
 p('M387 504 Q385 513 396 517 Q407 518 414 516 L429 519 L439 518 L444 523 Q431 528 416 523 L396 522 Q387 520 385 514Z',P['stone'])
 p('M395 501 Q401 497 409 499 L416 505 Q406 501 400 503 L392 508Z',P['pale'])
 p('M413 507 Q424 515 436 512 Q432 518 421 516Z',ink)
 p('M438 509 L450 499 Q457 500 462 506 L460 511 L451 518 L443 520 Q445 514 438 509Z',P['pale'],ink,1.8)
 p('M444 509 Q451 512 452 516 L447 518 Q448 514 444 509Z',gray)
 # Near forearm is a continuous loaded curve from the rolled cuff into the heel of the low hand.
 p('M451 501 Q457 496 463 495 Q470 490 476 484 L481 485 L484 490 Q478 496 470 500 Q464 506 459 509 Q458 503 451 501Z',skin,ink,1.65)
 line([(457,500),(465,497),(475,489)],1.8,bone)
 p('M463 504 Q470 497 479 494 L471 500 L464 506Z',shadow)
 # The rope passes behind the pads of the fingers. The far hand has the more upright wrist.
 for key in ['upperGrip','lowerGrip']:
  x,y=baseline[key]
  def local(d,co,st='none',width=1):
   parts=re.findall(r'[MLQCZ]|-?\d+(?:\.\d+)?',d);out=[];i=0
   while i<len(parts):
    if parts[i] in ['M','L','Q','C','Z']:out.append(parts[i]);i+=1
    else:out.extend([str(float(parts[i])+x),str(float(parts[i+1])+y)]);i+=2
   p(' '.join(out),co,st,width)
  if key=='upperGrip':
   # Heel of the stretched hand stays in line with the high forearm. Two
   # knuckles stand proud at the top and the thumb laps over bent fingers.
   local('M-8 11 Q-10 7 -9 2 L-8 -5 Q-8 -8 -5 -9 L-2 -10 Q0 -13 3 -11 L6 -10 L9 -7 Q10 -5 8 -3 Q10 0 7 2 Q8 5 4 7 L1 10 L-4 12Z',skin,ink,1.85)
   local('M-6 6 Q-8 1 -5 -3 L0 -7 Q3 -9 5 -6 Q6 -4 2 -3 L-2 0 L-3 5Z',bone,ink,.95)
   local('M0 -9 Q2 -11 4 -9 L8 -7 L6 -6Z',bone)
   local('M2 -2 Q5 -3 8 -4 L8 -2 L3 0Z',ink)
   local('M1 2 Q4 2 7 0 L7 2 Q4 4 1 4Z',ink)
   local('M-2 6 Q3 6 6 4 Q3 9 -2 9Z',shadow)
  else:
   # Low hand comes horizontally off the sleeve. The four fingertips turn
   # down the far side, with a diagonal locking thumb across the near face.
   local('M-11 1 Q-8 -4 -7 -7 Q-5 -10 -1 -9 L2 -8 Q4 -9 6 -7 L9 -5 Q11 -3 9 0 Q11 2 8 5 Q8 8 4 9 L-1 10 Q-5 10 -9 7 L-13 8Z',skin,ink,2.05)
   local('M-8 2 Q-5 -5 -2 -7 L2 -7 L-2 -3 L-3 1Z',bone)
   local('M4 -7 Q7 -6 8 -4 L7 -2 L3 -4Z',bone)
   local('M8 -2 Q9 -1 8 0 L5 2 L2 1Z',ink)
   local('M7 3 L6 5 L2 6 L1 5Z',ink)
   local('M-5 4 Q-1 4 3 2 Q5 1 5 -1 Q5 -3 3 -3 L-3 -1 Q-7 -2 -8 0',skin,ink,1.05)
   local('M-4 -1 Q0 -2 3 -2 L4 -1 L1 0Z',bone)
   local('M-9 5 Q-6 6 -2 6 L2 6 Q-2 11 -6 8Z',shadow)
 # Pinched lines under the working wrists and on the compressed cheek.
 line([(473,473),(478,470),(481,466)],1.1,shadow)
 line([(470,494),(474,491),(477,490)],.9,ink)
 line([(419,478),(417,479),(414,479.5)],1.05,ink)
 # Small groups of pen hatching, subordinate to silhouettes.
 for x,y,n,dx,dy in [(393,510,5,2,4),(387,533,5,-4,4),(361,550,5,-3,4),(412,510,4,3,2),(467,500,4,-2,3),(467,480,4,2,1),(348,602,6,3,-2),(421,607,5,4,-1),(401,476,4,2,2)]:
  for i in range(n):
   line([(x+i*1.55,y+i*.35),(x+i*1.55+dx*.44,y+i*.35+dy*.44),(x+i*1.55+dx,y+i*.35+dy)],.65)
 g.end()
