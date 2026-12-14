"""Render the editable paper sculpture with a local C++ compiler."""
import argparse
from binascii import crc32
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib
from sculpture import build,linear

ROOT=Path(__file__).resolve().parent

def write_png(path, width, height, rgb):
    def chunk(name,data):
        return struct.pack('>I',len(data))+name+data+struct.pack('>I',crc32(name+data)&0xffffffff)
    row_length=width*3
    # The Sub filter keeps continuous paper surfaces compact in the PNG.
    scanlines=bytearray()
    for y in range(height):
        row=rgb[y*row_length:(y+1)*row_length]
        scanlines.append(1)
        scanlines.extend(row[:3])
        scanlines.extend((c-b)&255 for c,b in zip(row[3:],row))
    header=struct.pack('>IIBBBBB',width,height,8,2,0,0,0)
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',header)+chunk(b'sRGB',b'\0')+chunk(b'IDAT',zlib.compress(scanlines,8))+chunk(b'IEND',b''))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path,nargs='?',default=Path('final.png'))
    parser.add_argument('--width',type=int,help='Preview width, preserving 16:9')
    parser.add_argument('--samples',type=int,help='Override lighting samples per pixel')
    args=parser.parse_args()
    params=json.loads((ROOT/'parameters.json').read_text())
    scene=build(params)
    width,height=params['canvas']
    if args.width:
        height=round(args.width*height/width)
        width=args.width
    camera=params['camera']
    with tempfile.TemporaryDirectory(prefix='gorge-') as tmp_dir:
        tmp=Path(tmp_dir)
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(ROOT/'trace.cpp'),'-o',str(tmp/'trace')],check=True)
        with (tmp/'scene').open('w') as f:
            print(width,height,args.samples or params['samples'],1,*camera['direction'],*camera['target'],camera['frame_width'],camera['distance'],*params['light']['direction'],params['light']['angular_radius'],file=f)
            for index,(group,paper,a,b,c) in enumerate(scene.faces):
                normals=scene.shading_normals.get(index,())
                print(group,*(round(linear(k),7) for k in paper),*a,*b,*c,int(bool(normals)),
                      *(coord for normal in normals for coord in normal),file=f)
        subprocess.run([str(tmp/'trace'),str(tmp/'scene'),str(tmp/'rgb'),str(tmp/'ids')],check=True)
        write_png(args.output,width,height,(tmp/'rgb').read_bytes())

if __name__=='__main__':main()
