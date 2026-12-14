"""Build the native radio model and save its deterministic RGB render as PNG."""
import argparse
import binascii
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent

def chunk(name, data):
    return (struct.pack('>I',len(data)) + name + data +
            struct.pack('>I',binascii.crc32(name + data) & 0xffffffff))

def write_png(ppm, output):
    with ppm.open('rb') as stream:
        assert stream.readline() == b'P6\n'
        width, height = map(int, stream.readline().split())
        assert stream.readline() == b'255\n'
        data = stream.read()
    stride = 3 * width
    assert len(data) == height * stride
    rows = b''.join(b'\0' + data[y*stride:(y+1)*stride] for y in range(height))
    header = struct.pack('>IIBBBBB',width,height,8,2,0,0,0)
    output.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header) +
                       chunk(b'sRGB', b'\0') +
                       chunk(b'tEXt',b'Title\0The After-Hours Radio') +
                       chunk(b'IDAT',zlib.compress(rows,9)) + chunk(b'IEND',b''))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('final.png'))
    parser.add_argument('--parameters', type=Path, default=ROOT/'parameters.txt')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='after-hours-') as folder:
        tmp = Path(folder)
        program = tmp/'render'
        subprocess.run([os.environ.get('CXX','g++'), '-std=c++17','-O3','-ffp-contract=off',
                        '-fopenmp',str(ROOT/'radio.cpp'),'-o',str(program)],check=True)
        subprocess.run([str(program),str(args.parameters),str(tmp/'radio.ppm')],check=True)
        write_png(tmp/'radio.ppm',args.output)
