from geometry import *
from pigment import *
C=Camera(CAMERAS[1])
FOREARM_Z=70
def plane(s,z,name='',dx=0,dy=0,scale=1):s.group(name,C.matrix(z,dx,dy,scale))
def worldpoly(s,points,c):s.poly([C.p(p) for p in points],c)
def gradient(s,n,a,b,c=None,vec=(0,0,1,1)):
    return s.grad(n,[(0,a),(.54,b),(1,c or b)],vec)
def local(x,y,z,target_z):
    X,Y=C.p((x,y,z));u,v=C.p((0,0,target_z));return ((X-u)/C.zoom,(Y-v)/(C.zoom*cos(C.e)))
def arm_points(far):
    z=45 if far else 70
    if far:
        root=(312,327,-90);w=(507,405,45);e=ik(root,w,(379,555,-30),(182,170))
        chain=[root,e,w]
    else:chain=arms((551,368,64))[1]
    return [local(*p,z) for p in chain]
def sleeve_shape(far):
    (rx,ry),(ex,ey),(wx,wy)=arm_points(far)
    # Surface limits around both bones, with a broad gathered turn at the elbow.
    if not far:
        return f'M{rx-46} {ry-12} Q{rx-32} {ry-52} {rx+4} {ry-39} Q{rx+32} {ry-33} {rx+48} {ry+9} C{rx+58} {ry+29} {ex-18} {ey-36} {ex+6} {ey-27} Q{ex+57} {ey-57} {wx-17} {wy-13} L{wx+4} {wy-12} L{wx+14} {wy+8} Q{ex+75} {ey-11} {ex+28} {ey+17} Q{ex+4} {ey+37} {ex-21} {ey+26} C{ex-60} {ey+17} {rx-37} {ry+79} {rx-48} {ry+44} Q{rx-56} {ry+16} {rx-46} {ry-12}Z'
    return f'M{rx-37} {ry-2} Q{rx-23} {ry-38} {rx+7} {ry-37} Q{rx+35} {ry-31} {rx+49} {ry+10} L{ex+23} {ey-37} Q{wx-37} {wy-28} {wx-4} {wy-20} L{wx+8} {wy+10} Q{ex+46} {ey+14} {ex+9} {ey+23} Q{ex-17} {ey+30} {ex-39} {ey+9} Q{rx-20} {ry+90} {rx-37} {ry-2}Z'
TORSO='M72 548 Q88 490 95 412 Q103 314 148 281 Q169 262 207 250 L248 233 Q269 269 314 266 Q348 295 345 356 Q342 409 370 506 L393 548Z'
FACE='M189 299 Q218 268 226 234 Q207 207 206 165 Q201 105 236 78 Q275 40 333 61 Q381 71 401 118 Q411 137 408 154 Q408 166 415 177 Q419 188 434 202 Q440 208 431 212 L421 214 L419 220 Q421 224 414 226 Q417 230 412 234 Q410 251 394 255 Q379 255 358 246 Q344 261 334 293 L304 314 L241 311Z'
HAIR='M217 240 Q195 224 195 200 Q180 173 187 150 Q181 118 199 93 Q207 64 241 51 Q274 33 316 49 Q365 53 393 89 Q408 106 409 130 Q392 119 374 128 Q357 137 353 156 Q344 168 334 178 Q325 176 316 191 Q307 209 296 216 Q281 237 255 246 Q239 255 221 253Z'
HOOD='M520 391 Q518 379 523 364 Q526 346 537 340 Q548 333 557 338 Q575 345 578 366 L582 379 Q579 391 573 397 Q551 407 526 399Z'
NEAR_HAND='M460 329 Q468 321 480 321 Q487 319 496 321 L510 326 Q520 326 524 331 Q525 335 521 336 L506 333 L496 334 Q504 340 513 341 L520 338 Q526 336 527 340 Q527 343 520 348 Q514 351 505 349 L486 344 Q477 349 469 354 L456 348Z'
FAR_HAND='M499 390 Q511 387 522 383 L531 376 Q537 370 542 371 Q547 372 544 377 L536 387 Q551 394 566 390 L584 380 Q589 378 591 382 Q593 385 588 389 L584 394 Q589 390 591 393 Q591 401 577 408 Q555 419 532 415 Q516 413 507 417 L500 409Z'
FALCON='M882 223 Q881 212 886 203 Q894 186 911 182 Q936 177 950 190 Q959 199 962 216 Q974 229 984 251 Q995 277 1003 309 L1021 351 L1053 410 L1029 403 L1038 420 Q1029 423 1019 415 L977 358 Q955 358 939 351 Q916 344 902 327 Q882 303 881 276 Q877 258 882 243 L871 239 L868 245 Q863 239 868 229 Q873 221 882 223Z'
WING='M928 246 Q925 224 944 220 Q959 218 971 234 Q989 264 1000 303 Q1011 339 1046 396 Q1035 398 1020 385 Q986 362 958 325 Q936 289 928 246Z'
BREAST='M880 241 Q892 236 900 233 Q913 243 925 230 L935 228 Q937 270 950 297 Q960 322 981 347 Q968 360 948 351 Q917 345 900 321 Q884 300 883 278 Q878 259 880 241Z'
def wallbase(s):
    plane(s,-365,'plaster')
    gradient(s,'room','#68796e','#849485','#829181',(0,0,1,.6))
    s.path('M-800 -800H1950V750H-800Z','url(#room)')
    gradient(s,'chalk','#899d90',params['plaster_light'],'#d2cfaa',(0,1,1,.13))
    s.path('M480 -400H1700V459H480Z','url(#chalk)')
    s.end()
def torso(s):
    plane(s,-45,'jerkin')
    s.path(TORSO,gradient(s,'jerkinTone','#873a31',params['vermilion'],'#663a2d'))
    s.end()
def face(s):
    plane(s,-45,'apprentice-profile');s.group(t='rotate(21 263 266)')
    s.path(FACE,gradient(s,'flesh','#b07452','#dfa575','#b97e58',(.1,.8,1,.3)))
    s.path(HAIR,'#4c382d')
    s.line('M371 163 Q385 162 403 174 Q395 178 384 174','#4b3d32',3)
    s.end();s.end()
def benchbase(s):
    worldpoly(s,[(-700,480,-85),(1800,480,-85),(1800,480,760),(-700,480,760)],gradient(s,'table','#9a7953','#ae8960','#886846',(.1,0,.8,1)))
    worldpoly(s,[(-700,480,760),(1800,480,760),(1800,940,760),(-700,940,760)],gradient(s,'edge','#635039','#72563e','#423d30',(0,0,.4,1)))
def perchbase(s):
    worldpoly(s,[cast((x,y,z)) for x,y,z in [(926,359,75),(973,359,75),(973,359,107),(926,359,107)]],'#826746')
    plane(s,85,'turned-block')
    s.path('M939 361H960V381Q947 388 954 399L956 402V439L960 446L959 457Q962 469 979 473L980 480Q949 486 918 479L920 474Q938 467 938 457L936 447L941 439V403L944 399Q949 388 938 382Z','#72583c')
    s.path('M908 350 Q943 344 989 351 L986 366 Q946 380 911 365Z','#6b7159');s.end()
def bird_base(s):
    plane(s,85,'peregrine',-142.5,-54,1.15)
    s.path(FALCON,params['blue_black']);s.path(BREAST,'#decea6');s.path(WING,'#53686a')
    s.path('M881 232 Q885 211 904 213 Q914 223 916 248 Q906 246 898 235 Q888 231 881 236Z','#303d3b')
    s.path('M881 221 Q868 221 866 234 L868 245 Q872 235 883 231Z','#aa9b5c')
    s.oval(895,216,8.2,7.3,'#c0a45b');s.oval(895,216,5.9,5.6,'#222829');s.oval(893,214,1.6,1.6,'#fff7db')
    for x,y in [(943,343),(961,348)]:s.path(f'M{x} {y}l1 13 -10 3 m11 -4 10 2','none','#bc9853',4)
    s.end()
def sleeve(s,far):
    plane(s,45 if far else 70,'far-sleeve' if far else 'needle-sleeve')
    s.path(sleeve_shape(far),gradient(s,'farLinen' if far else 'linen','#acaa8e' if far else '#c0b69a','#c6c3a0' if far else params['linen_light'],'#8f927c' if far else '#b8b298'))
    s.end()
def hands(s):
    plane(s,68,'sewing')
    s.path(FAR_HAND,'#ca956c');s.path(HOOD,'#954f32')
    s.path('M521 391 Q544 399 579 382 L576 396 Q547 411 526 400Z','#553a2b')
    s.path(NEAR_HAND,'#dca577')
    s.line('M518 331L537 355','#666853',1.35)
    s.line('M518 332 Q523 324 530 336 Q537 350 534 358','#fff0c3',1)
    s.end()
def jerkin_shoulder(s):
    plane(s,-45,'shoulder-yoke')
    s.path('M150 286 Q187 248 238 239 Q268 266 285 270 L314 260 Q340 272 354 311 L334 331 Q320 305 305 309 Q291 321 286 348 Q252 329 226 295 Q192 284 165 303Z','#914632')
    s.end()
def construction(s):
    wallbase(s);sleeve(s,True);torso(s);face(s);jerkin_shoulder(s);benchbase(s);perchbase(s);bird_base(s);sleeve(s,False);hands(s)
