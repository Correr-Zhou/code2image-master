"""Original vector construction for The City on Mute. All coordinates are native geometry."""
from pathlib import Path
from math import sin, cos, radians, pi, sqrt
import json, random, sys

ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/'parameters.json').read_text())
paper='#f8ecd6'; ink='#203841'; horizon='#97afa7'; city='#759695'; side='#496e75'; masonry='#789896'; pale='#b3bfb0'
red='#e55039'; gold='#e9a94c'; shadow='#aa653c'; deep='#834b35'
out=[]
def push(s):out.append(s)
def g(name,attr=''):push(f'<g id="{name}" {attr}>')
def end():push('</g>')
def path(d,c,extra=''):push(f'<path d="{d}" fill="{c}" {extra}/>')
def rect(x,y,w,h,c,extra=''):push(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{c}" {extra}/>')
def line(d,c,w,extra=''):path(d,'none',f'stroke="{c}" stroke-width="{w}" {extra}')
def poly(v,c,extra=''):
 path('M'+' '.join(f'{x:.3f},{y:.3f}' for x,y in v)+'Z',c,extra)
def ell(x,y,rx,ry,c):push(f'<ellipse cx="{x:.3f}" cy="{y:.3f}" rx="{rx:.3f}" ry="{ry:.3f}" fill="{c}"/>')
def start():
 push('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="2560" height="1440"><title>The City on Mute</title>')
 rect(0,0,800,450,paper)
a,e=map(radians,(-12,7)); scale=60
def project(x,y,z):
 return (400+scale*(x*cos(a)+y*sin(a)),372+scale*((x*sin(a)-y*cos(a))*sin(e)-z*cos(e)))
def body(x,y,w,h,depth,kind,back,idx):
 face='#8ca6a0' if back else city;shade='#69898b' if back else side;top='#b3bdae' if back else pale
 dx,dy=depth,depth*.56
 poly([(x-dx,y-dy),(x+w-dx,y-dy),(x+w,y),(x,y)],top)
 poly([(x-dx,y-dy),(x,y),(x,y+h),(x-dx,y+h-dy)],shade)
 rect(x,y,w,h,face)
 if DETAIL:decorate(x,y,w,h,kind,back,idx,face,shade)
def street():
 g('distant-street-left','transform="rotate(5 330 308)"')
 for i,row in enumerate([(-35,251,97,215,10,'factory'),(73,246,58,210,9,'piano'),(133,265,65,192,9,'warehouse'),(199,236,66,222,10,'tenement'),(269,259,39,190,5,'piano')]):body(*row,True,i)
 end();g('distant-street-right','transform="rotate(-4 470 310)"')
 for i,row in enumerate([(485,258,72,203,10,'factory'),(559,240,69,220,8,'warehouse'),(633,263,66,185,7,'piano'),(703,232,65,229,9,'tenement'),(766,218,68,222,10,'warehouse')]):body(*row,True,i+5)
 end()
 g('left-street','transform="rotate(5 330 308)"')
 for i,row in enumerate([(-40,299,91,181,10,'warehouse'),(53,306,63,174,9,'piano'),(118,282,63,196,7,'tenement'),(184,309,74,172,8,'factory'),(261,296,48,184,9,'piano')]):body(*row,False,i+10)
 end();g('right-street','transform="rotate(-4 470 310)"')
 for i,row in enumerate([(492,308,60,172,7,'piano'),(552,290,72,188,7,'warehouse'),(626,314,52,161,7,'factory'),(680,287,60,193,8,'tenement'),(742,264,82,210,8,'piano')]):body(*row,False,i+17)
 end()
left='M277 312L396 319 404 328 410 343 391 356 398 366 404 376 386 388 375 397 382 407 367 424 349 450H277Z'
right='M412 307L520 290V450H374L393 423 406 405 397 395 417 380 425 371 415 357 411 350 429 339 417 324Z'
def stone():
 g('broken-civic-block')
 path('M253 297L276 312 278 450H254Z',side)
 # Dark inner cavity only under the roof. The opening below is bare paper.
 path('M254 295L309 272 497 271 522 289 413 320 407 328 397 319 278 315Z',ink)
 path(left,masonry);path(right,masonry)
 if DETAIL:carve()
 path('M254 295L311 275 334 275 350 279 346 285 367 293 397 305 395 316 277 310Z',pale)
 path('M411 302L355 285 360 280 345 274 496 273 520 288 412 307Z','#bcc5b1')
 if DETAIL:roofwear()
 path('M277 310L395 316 400 321 278 315Z','#597980')
 path('M413 307L520 288 520 293 415 313Z','#597980')
 end()
def seats():
 g('bell-bearings')
 path('M323 247L356 247 356 277 348 283 324 280Z',ink);path('M441 249L473 247 474 275 465 279 441 275Z',ink)
 if DETAIL:bearing_details()
 end()
def bell():
 g('signal-bell')
 path('M397 245H402L403 255Q410 259 407 264Q405 271 398 271Q390 270 390 264Q391 260 396 256Z',deep)
 path('M324 246Q326 240 337 234C351 224 355 212 360 190Q364 172 378 165Q383 161 384 146H417Q415 160 423 163C444 169 442 199 452 217Q459 231 472 237Q480 243 474 251C451 264 353 267 325 254Q321 252 324 246Z',gold)
 if DETAIL:bronze()
 end()
def cap():
 g('mute-key')
 path('M371 123L426 121 425 146Q401 151 374 148Z',deep)
 path('M282 48Q281 39 292 36L477 30Q493 30 499 44L517 116Q520 128 508 133L316 144Q300 144 294 135Z','#9c3e33')
 path('M284 45Q285 34 302 34L477 29Q492 30 495 42L513 109Q519 126 504 129L315 138Q304 138 299 127Z','#f18158')
 path('M290 44Q290 35 303 35L476 30Q489 30 493 43L510 109Q514 123 502 125L318 133Q308 133 304 124Z',red)
 if DETAIL:enamel()
 # Inlaid symbol lies in the face plane selected in the shared camera study.
 def mark(v):poly([project(x,y,3.80+1.09+.75*y+.006) for x,y in v],paper)
 mark([(-.90,-.23),(-.58,-.23),(-.12,-.58),(-.12,.58),(-.58,.23),(-.90,.23)])
 mark([(.18,-.28),(.36,-.40),(.60,-.12),(.85,-.40),(1.01,-.26),(.73,.03),(.99,.32),(.82,.45),(.60,.19),(.36,.45),(.18,.31),(.46,.03)])
 end()
DETAIL='--construction' not in sys.argv
def arch(x,y,w,h,fill):
 r=w/2
 path(f'M{x:.3f} {y+h:.3f}v{-h+r:.3f}a{r:.3f} {r:.3f} 0 0 1 {w:.3f} 0v{h-r:.3f}z',fill)
def clipped(name,d):
 push(f'<defs><clipPath id="{name}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{name})">')
def capline(x,y,w,c):
 path(f'M{x} {y}h{w}l-1.4 2h-{w-1.4}z',c)
def upper_window(x,y,w,h,kind,fac,back):
 col='#6b898c' if back else '#456970'; tone='#a0b4a6' if not back else '#a8bab0'
 if kind in ('tenement','piano'):
  arch(x-.9,y-.8,w+1.8,h+2,fac);arch(x,y,w,h,col)
  if not back:
   rect(x+.40*w,y+2,1,h-2,fac);rect(x,y+h*.42,w,.9,tone)
   capline(x-1.4,y+h,w+2.8,tone)
 elif kind=='factory':
  rect(x,y,w,h,col)
  if not back:
   for j in range(1,3):rect(x+j*w/3,y,.7,h,fac)
   rect(x,y+h*.50,w,1,fac);capline(x-.8,y+h,w+1.6,tone)
 else:
  rect(x,y,w,h,col)
  if not back:
   rect(x+.52*w,y,.8,h,fac);rect(x,y+.46*h,w,.75,tone);capline(x-1,y+h,w+2,tone)
def decorate(x,y,w,h,kind,back,idx,face,shade):
 rng=random.Random(CFG['detailSeed']+idx)
 trim='#819c97' if back else '#597b7d'; flash='#a1b6aa' if back else '#b4c1ac'
 # Roof typologies supply distinct civic scale and overlapping silhouettes.
 if kind=='warehouse' and back and idx in (2,9):
  a=x+w*.50;b=y-13
  line(f'M{a-7} {y-4}l2-13m12 13l-2-13m-12 13l12-13m-11 0l10 12',shade,1.5)
  path(f'M{a-10} {b-13}q10 3 21 0v10q-10 4-21 0z',shade)
  ell(a+.5,b-13,10.5,2,flash);path(f'M{a-11} {b-13}l10-6 13 6q-11 3-23 0z',trim)
  line(f'M{a-9} {b-8}q10 3 19 0',flash,.7)
 elif kind=='factory':
  for k in range(2):
   xx=x+8+k*(w*.41); hh=(9 if k==0 else 16)+(idx%3)*2
   path(f'M{xx} {y-2}l.9 {-hh} 5 -.2 1.3 {hh}Z',trim);rect(xx+.5,y-3-hh,6.8,2,shade)
 elif kind=='tenement':
  path(f'M{x-2} {y-1}l6-9h{w-13}l9 8z',shade)
  for k in range(2 if w>52 else 1):
   xx=x+8+(k+0.2)*w*.41
   path(f'M{xx} {y-.1}v-6l4-4 5 4v6z',flash);rect(xx+2.3,y-6,4.8,5,trim)
 elif kind=='piano' and not back:
  for k in [0,1]:
   xx=x+7+k*(w-22);rect(xx,y-7,5.7,7,shade);rect(xx-.8,y-8,7.2,1.4,flash)
 # Stacked cornice, shadow and lintel follow the actual row's rotation.
 rect(x-1,y-1.7,w+2,2.3,flash);rect(x,y+.6,w,2.4,trim)
 if not back:
  for j in range(int(w/6)):rect(x+2+j*6,y+3,1.8,2.8,trim)
 cols={'piano':3,'tenement':3,'factory':2,'warehouse':4}[kind]
 if back and w<50:cols=2
 margin=5 if back else 6
 space=(w-2*margin)/cols
 for row in range(int(h/(19 if back else 23))):
  yy=y+9+row*(17 if back else 22)
  for col in range(cols):
   ww=space*(.47 if back else .61)
   upper_window(x+margin+(col+.5)*space-ww/2,yy,ww,8 if back else 13,kind,face,back)
  if not back and row in (1,4):
   rect(x,yy+16,w,1.8,flash);rect(x,yy+17.8,w,.8,trim)
 if not back:
  for j in range(int(w*.23)):
   xx=rng.uniform(x+1,x+w-4);yy=rng.uniform(y+6,min(455,y+h))
   line(f'M{xx:.2f} {yy:.2f}h{rng.uniform(1.3,4):.2f}',shade,.28,'opacity=".48"')
def carve():
 for nm,d,cx,cy,angle in [('left-court',left,277,315,3.5),('right-court',right,413,313,-10)]:
  clipped(nm+'-clip',d);g(nm,f'transform="rotate({angle} {cx} {cy})"')
  # Parallel ashlar courses disappear into the missing masonry.
  for j in range(18):
   yy=cy+8.5*j
   line(f'M{cx-12} {yy}h171','#557c7e',.65)
   for k in range(7):line(f'M{cx-12+k*29+(j%2)*13} {yy}v8.5','#638789',.58)
  rect(cx-14,cy+5,180,3,'#b3c0ac');rect(cx-13,cy+8,180,1.5,side)
  for k in range(14):rect(cx-8+k*12,cy+10,4.0,3.6,'#55777a')
  for k in range(3):
   xx=cx+6+41*k
   # Tall masonry arches have blind keystones, paired sashes and a deep lintel.
   arch(xx-2,cy+19,26,44,'#9bb1a2');arch(xx,cy+21,22,41,'#496d72')
   arch(xx+2,cy+23,18,36,'#344f59')
   rect(xx+10,cy+23,2.3,36,'#83a39e');rect(xx+2,cy+34,18,1.6,'#87a69f')
   rect(xx+2,cy+45,18,1,'#729395')
   path(f'M{xx+8} {cy+18}h6l-1 6h-4z','#c1c7ae')
   capline(xx-2,cy+62,26,'#bfcaaf')
  rect(cx-15,cy+66,174,3.2,'#526f73');rect(cx-15,cy+65,174,1.7,'#b4c4ad')
  for k in range(3):
   xx=cx+3+k*42
   arch(xx-2,cy+76,30,70,'#aac0ad');arch(xx+.3,cy+78,25.4,66,'#42636b')
   rect(xx+3,cy+96,19,44,'#36565d');rect(xx+12,cy+97,1.8,39,'#8fa99f')
   line(f'M{xx+2} {cy+95}h22','#a8baa7',1.5)
  end();end()
 # The lower opening crosses the fault. Its matching voussoir and glazing are carried with the right fragment.
 clipped('displaced-lower-arch',right)
 g('displaced-arch-fragment','transform="translate(28 -8) rotate(3.5 277 315)"')
 xx=364; cy=315
 arch(xx-2,cy+76,30,70,'#aac0ad');arch(xx+.3,cy+78,25.4,66,'#42636b')
 rect(xx+3,cy+96,19,44,'#36565d');rect(xx+12,cy+97,1.8,39,'#8fa99f')
 line(f'M{xx+2} {cy+95}h22','#a8baa7',1.5)
 end();end()
 # Broken return surfaces at the zigzags have thickness; register their exposed end with the windowed face.
 path('M396 318L406 327 414 343 397 356 403 365 408 376 392 391 383 397 389 406 374 425 356 450H348L367 424 382 407 375 397 386 388 404 376 398 366 391 356 410 343 401 326Z','#536f70')
 path('M418 328L429 339 411 350 415 357 425 371 417 380 397 395 406 405 393 423 374 450H369L387 423 399 406 391 395 410 379 420 371 409 354 407 348 424 338Z','#9daf98')
 for xx,yy,dd in [(396,360,'l-8 -4 -4 2 -9 -5'),(378,397,'l-13 -2 -7 -8 -7 -1'),(414,354,'l10 4 8-5 5 2'),(404,407,'l13 1 7 -6')]:
  line(f'M{xx} {yy}{dd}',ink,.95,'stroke-linejoin="miter"')
def roofwear():
 for v in [('M257 295l26 13 102 6','#d1cfb2',1.2),('M427 302l78-13','#dbd6b7',1.3),('M311 278l14-1','#d1cfb2',.9),('M355 287l-8 4-10 1','#647e7c',.7),('M364 290l5-3 6 1','#647e7c',.6)]:
  line(*v)
 for i in range(10):
  x=282+i*9.2; y=302+(x-282)*.053
  line(f'M{x:.1f} {y:.1f}l5.2 2.3','#a4b3a5',.5)
def bearing_details():
 path('M323 251l8 3v25l-7 1z','#52767a');path('M331 254l25-2v5l-25 2z','#405860')
 path('M441 251l7 2v22l-7 0z','#547378');path('M448 253l26-2v5l-26 2z','#3f575d')
 for x,y in [(329,275),(446,271)]:
  path(f'M{x} {y}l4-1 2 2-2 2-4-1z','#90a69c')
def bronze():
 bellshape='M324 246Q326 240 337 234C351 224 355 212 360 190Q364 172 378 165Q383 161 384 146H417Q415 160 423 163C444 169 442 199 452 217Q459 231 472 237Q480 243 474 251C451 264 353 267 325 254Q321 252 324 246Z'
 clipped('bronze-contour',bellshape)
 # Direct illumination turns across the shared curved bell wall. The printed bands follow the meridian.
 path('M315 240Q344 232 353 204Q367 161 386 159Q379 188 375 211Q370 231 349 245Z','#ffd78a')
 path('M418 143Q419 166 428 177Q438 199 451 227Q458 238 476 243L480 259H435Q438 246 427 230Q415 211 414 188Q414 169 405 163L402 144Z','#c47c41')
 path('M425 157Q441 164 444 187L469 227 487 242 482 255 453 254Q463 243 448 228Q436 213 430 191Q430 176 423 171Z','#a4623e')
 # A projected shadow from the collar on the curved neck is sampled in world space.
 collar=3.8;profile=[(.23,3.80),(.27,3.55),(.41,3.43),(.54,3.34)]
 pts=[]
 for radius,z in profile:
  delta=collar-z
  theta=-pi*.44+.72*min(1,delta/.42)
  pts.append(project(radius*cos(theta)+.12*delta,radius*sin(theta),z))
 poly([(382,144),(418,143),(424,160)]+list(reversed(pts)),shadow)
 path('M373 167Q392 174 426 164L431 170Q408 179 372 172Z',shadow)
 line('M370 173Q399 180 431 170','#f7c573',1.2)
 line('M368 176Q399 183 432 173','#bc7e44',.8)
 # Cast-bronze waist rings, relief frieze and the black return below the strike rim.
 path('M338 224Q395 243 457 223L462 229Q395 249 333 230Z','#cb8643')
 line('M339 222Q393 240 456 221','#ffe09a',1.7)
 line('M337 225Q395 243 457 224','#bb773e',.8)
 path('M321 245Q387 264 477 239L481 245Q400 271 320 250Z','#ffcc78')
 path('M321 251Q391 269 476 246L477 253Q399 276 322 257Z',deep)
 line('M329 253Q389 268 468 248','#df9b53',.9)
 # Restrained directional screen marks in the bronze's receding side.
 rng=random.Random(CFG['detailSeed']+43)
 for i in range(145):
  yy=rng.uniform(176,238);xx=427+(yy-176)*.26+rng.uniform(-1.5,15)
  line(f'M{xx:.2f} {yy:.2f}l{(yy-155)*.020:.2f} {rng.uniform(1.0,3.5):.2f}','#975b3b',rng.uniform(.18,.45),'opacity=".58"')
 # Short incised cracks and a compressed band beneath the central seat.
 line('M383 163l5-4-1-4 4-3','#a96b44',.9)
 line('M422 170l3 8-2 6 5 9','#95613e',.85)
 line('M423 183l6 2 3 3','#95613e',.55)
 end()
def enamel():
 path('M374 143l50-2-.4 5q-25 4-49 2z','#7f4637')
 line('M288 54l14 67q2 10 10 11','#ffab72',1.05,'opacity=".81"')
 line('M309 36l166-4q10 0 14 9','#ff9169',1.25)
 line('M317 136l182-8','#b84a35',1.55)
 # Fine molded rim with registration gaps, substantial at corners and quiet along the long face.
 path('M293 45q1-6 12-7l96-2-94 4q-9 0-12 7z','#fa8963')
 path('M481 34q8 3 10 12l11 42-13-41q-2-8-8-10z','#c94132')
 for x,y,w in [(311,128,4.2),(318,130,1.6),(473,35,4.1),(305,132,1.8),(464,36,2.7),(484,39,1.2)]:
  path(f'M{x} {y}l{w} -.6-.8 1.1z','#fba570')

if __name__=='__main__':
 start();street();stone();seats();bell();cap();push('</svg>')
 target=next((arg for arg in sys.argv[1:] if not arg.startswith('--')),None)
 Path(target or ROOT/'city.svg').write_text('\n'.join(out))
