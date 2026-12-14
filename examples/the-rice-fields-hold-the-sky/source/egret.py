"""Editable bird contours on the upright flight plane. Local Y points down."""
import re
import numpy as np
import cv2

def curve(path):
    tokens=iter(re.findall(r'[MLQCZ]|-?\d+(?:\.\d+)?',path))
    points=[]
    xy=lambda:np.array([float(next(tokens)),float(next(tokens))])
    for op in tokens:
        if op in ['M','L']: points.append(xy())
        if op in ['Q','C']:
            a=points[-1];b=xy();c=xy()
            d=xy() if op=='C' else None
            for t in np.linspace(0,1,12)[1:]:
                u=1-t
                points.append(u*u*a+2*u*t*b+t*t*c if op=='Q' else u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d)
    return np.array(points)

FAR_WING='M -29 -5 C -40 -12 -44 -24 -52 -36 C -69 -55 -89 -73 -99 -96 Q -93 -94 -83 -83 Q -91 -97 -89 -102 Q -80 -98 -69 -84 Q -77 -97 -76 -101 Q -58 -93 -47 -82 Q -57 -97 -52 -95 C -31 -86 -20 -68 -13 -54 C -6 -42 -7 -22 5 -12 Q -7 -5 -29 -5 Z'
BODY='M -52 1 Q -43 -3 -37 -8 Q -58 -4 -57 -7 C -42 -11 -36 -18 -21 -19 C -7 -22 2 -14 14 -14 C 24 -16 27 -19 29 -27 C 31 -37 40 -43 48 -41 Q 53 -42 58 -36 L 64 -34 Q 56 -29 49 -31 C 42 -32 42 -21 39 -16 C 36 -7 28 -4 19 -2 C 7 3 -5 5 -17 3 Q -37 2 -52 1 Z'
WING='M -32 -6 C -43 -14 -40 -32 -44 -43 Q -46 -58 -61 -77 Q -70 -87 -72 -98 Q -61 -96 -51 -85 C -58 -98 -65 -107 -64 -115 Q -52 -111 -40 -95 C -44 -106 -52 -121 -51 -126 Q -40 -122 -26 -100 C -32 -116 -36 -127 -33 -133 Q -24 -129 -13 -105 C -17 -120 -18 -127 -16 -129 Q -3 -116 4 -95 C 12 -76 11 -63 8 -50 C 6 -36 12 -25 8 -17 C 2 -7 -12 -2 -21 -4 Q -28 -4 -32 -6 Z'
LAYERS=[
 ('#cad0cd',FAR_WING),
 ('#b4bfbd','M -87 -94 Q -66 -75 -49 -58 Q -32 -39 -22 -27 Q -37 -53 -54 -69 Q -73 -87 -87 -94 Z'),
 ('#dddcd0','M -74 -89 Q -47 -69 -35 -48 Q -45 -71 -60 -85 Q -64 -88 -74 -89 Z'),
 ('#707568','M -5 -1 C -19 2 -32 8 -44 10 Q -58 12 -80 13 L -90 12 L -103 7 L -104 8.5 L -92 15 L -111 14 L -112 15.4 L -94 18 L -107 21 L -107 22.1 L -89 19 L -79 16.6 Q -60 16 -42 14 Q -28 11 -12 6 Z'),
 ('#414b45','M -13 0 C -24 4 -34 16 -44 21 L -73 32 Q -77 34 -81 34 L -94 31 L -96 32 L -83 37 L -102 38 L -103 39.3 L -85 39.7 L -99 46 L -99 47.3 L -79 40 Q -75 37 -72 36 L -42 25 Q -28 19 -11 6 Z'),
 ('#f4edda',BODY),
 ('#c7cec6','M -48 0 Q -26 -2 -11 -9 Q 9 -6 23 -10 Q 33 -11 39 -24 Q 38 -6 21 -2 Q 4 4 -15 3 Z'),
 ('#d0d2c5','M 29 -21 Q 33 -38 46 -37 Q 38 -34 35 -25 Q 31 -16 22 -14 Z'),
 ('#fbf7e5',WING),
 ('#d5d9cf','M -61 -113 Q -47 -95 -38 -84 Q -33 -78 -30 -71 Q -36 -84 -45 -96 Q -53 -107 -61 -113 Z'),
 ('#e2e4d9','M -50 -122 Q -35 -100 -27 -83 Q -21 -72 -17 -66 Q -20 -81 -31 -98 Q -42 -116 -50 -122 Z'),
 ('#e8e7d9','M -32 -130 Q -21 -110 -16 -96 Q -11 -84 -6 -76 Q -10 -94 -17 -107 Q -23 -122 -32 -130 Z'),
 ('#e7e4d4','M -15 -124 Q -4 -98 1 -83 Q 6 -73 7 -65 Q 8 -81 1 -93 Z'),
 ('#c7d1c9','M -71 -97 Q -51 -78 -42 -56 Q -37 -44 -26 -38 Q -36 -51 -39 -60 C -48 -80 -60 -91 -71 -97 Z'),
 ('#dae0d4','M -42 -46 Q -28 -22 -13 -19 Q -18 -30 -23 -38 Q -11 -29 -5 -31 Q 0 -36 1 -44 Q 7 -34 8 -25 C 8 -9 -8 -4 -22 -5 Q -39 -5 -42 -23 Z'),
 ('#f9f6e8','M -40 -32 Q -32 -21 -22 -18 Q -29 -26 -30 -33 Q -21 -22 -12 -22 Q -18 -32 -16 -39 Q -8 -29 -4 -33 Q 3 -40 3 -47 Q 7 -31 3 -24 Q -9 -13 -20 -13 Q -36 -16 -40 -32 Z'),
 ('#b38b4d','M 54 -37 Q 65 -38.1 99 -39.4 L 65 -33 L 57 -32.7 L 53 -33.6 Z'),
 ('#dfb865','M 57 -36.8 L 99 -39.4 L 66 -35.2 L 58 -34.7 Z'),
 ('#869275','M 48 -36 Q 54 -40 60 -36 L 57 -32 Q 52 -34 48 -33 Z'),
 ('#323f37','M 48.2 -36.8 Q 49.3 -38.6 51.1 -37 Q 52.4 -35.2 50.7 -34.4 Q 48.5 -34.2 48.2 -36.8 Z')
]
def rgb(h):return tuple(bytes.fromhex(h.lstrip('#')))

def paint_bird(canvas,camera,g,params,water_y, *, mirror=False):
    origin=np.array(params['takeoff_xz_m']);scale=params['egret_scale']
    center=np.array([origin[0]+.72*scale,water_y+.76*scale,origin[1]+.10*scale])
    def proj(p):
        p=p*.01*scale
        pt=center+np.c_[p[:,0],-p[:,1],-.13*p[:,0]]
        if mirror:pt[:,1]=2*water_y-pt[:,1]
        return camera.project(pt)
    before=canvas.copy() if mirror else None
    for color,path in LAYERS:
        pp=proj(curve(path))
        col=rgb(color)
        cv2.fillPoly(canvas,[np.rint(pp*16).astype('i')],col,cv2.LINE_AA,shift=4)
    if mirror:
        mask=(g[4]==1)&(abs(g[3]-water_y)<.04)
        changed=(canvas!=before).any(axis=2)&mask
        canvas[changed]=np.uint8(canvas[changed]*.23+before[changed]*.77)
        canvas[~changed]=before[~changed]
