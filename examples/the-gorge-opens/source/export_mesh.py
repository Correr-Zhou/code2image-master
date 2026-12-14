"""Export the procedural sculpture as a grouped OBJ with stock colors and normals."""
import json
from pathlib import Path
from sculpture import build, linear

ROOT=Path(__file__).resolve().parent
NAMES=('','Table','Cut_leaves','Folded_bank','River','Footbridge','Bearing_pads','Conifers','Stones')

def export():
    scene=build(json.loads((ROOT/'parameters.json').read_text()))
    vertices={}
    normals={}
    colors=set()
    triangles=[]
    for index,(group,color,a,b,c) in enumerate(scene.faces):
        corners=[]
        shading=scene.shading_normals.get(index)
        for i,point in enumerate((a,b,c)):
            v=vertices.setdefault(point,len(vertices)+1)
            if shading:
                n=normals.setdefault(shading[i],len(normals)+1)
                corners.append(f'{v}//{n}')
            else:
                corners.append(str(v))
        colors.add(color)
        triangles.append((group,color,' '.join(corners)))
    with (ROOT/'sculpture.mtl').open('w') as f:
        for color in sorted(colors):
            print('newmtl stock_'+bytes(color).hex(),file=f)
            print('Kd',*(f'{linear(k):.7f}' for k in color),file=f)
            print('Ks 0 0 0\nillum 1\n',file=f)
    with (ROOT/'sculpture.obj').open('w') as f:
        print('# The Gorge Opens. Units: cm. Up: Z.\nmtllib sculpture.mtl',file=f)
        for point in vertices:
            print('v',*(f'{k:.8f}' for k in point),file=f)
        for direction in normals:
            print('vn',*(f'{k:.8f}' for k in direction),file=f)
        group_prev,color_prev=None,None
        for group,color,face in sorted(triangles,key=lambda p:(p[0],p[1])):
            if group!=group_prev:
                print('o',NAMES[group],file=f)
                group_prev=group
            if color!=color_prev:
                print('usemtl stock_'+bytes(color).hex(),file=f)
                color_prev=color
            print('f',face,file=f)

if __name__=='__main__':
    export()
