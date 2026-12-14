"""Compile the original scene in a temporary directory and encode its RGB plate."""
import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent

def chunk(tag, payload):
    return (struct.pack(">I", len(payload)) + tag + payload +
            struct.pack(">I", zlib.crc32(tag + payload) & 0xffffffff))

def write_png(ppm, output):
    with ppm.open("rb") as src:
        if src.readline().strip() != b"P6":
            raise ValueError("Expected binary RGB data")
        width, height = map(int, src.readline().split())
        if src.readline().strip() != b"255":
            raise ValueError("Expected 8-bit channels")
        stride = width * 3
        encoder = zlib.compressobj(8)
        data = bytearray()
        for _ in range(height):
            row = src.read(stride)
            if len(row) != stride:
                raise ValueError("Incomplete rendered row")
            data.extend(encoder.compress(b"\x00" + row))
        data.extend(encoder.flush())
    header = struct.pack(">2I5B", width, height, 8, 2, 0, 0, 0)
    output.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) +
                       chunk(b"sRGB", b"\x00") + chunk(b"IDAT", data) + chunk(b"IEND", b""))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument("--parameters", type=Path, default=ROOT / "parameters.json")
    parser.add_argument("--width", type=int, help="Optional 16:9 preview width")
    parser.add_argument("--samples", type=int, help="Override subpixel samples")
    args = parser.parse_args()
    settings = json.loads(args.parameters.read_text())
    width = args.width or settings["width"]
    if width < 16 or width % 16:
        parser.error("Use a positive multiple of 16 for the 16:9 canvas")
    samples = args.samples or settings["samples"]
    if samples < 1:
        parser.error("Use at least one subpixel sample")
    with tempfile.TemporaryDirectory(prefix="pitcher-") as tmp:
        work = Path(tmp)
        scene, params, plate = work / "scene", work / "settings", work / "plate.ppm"
        params.write_text("".join(f"{k} {v}\n" for k, v in settings["scene"].items()))
        subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                        "-ffp-contract=off", str(ROOT / "pitcher.cpp"), "-o", scene], check=True)
        subprocess.run([scene, params, str(width), str(width * 9 // 16), str(samples),
                        plate], check=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        write_png(plate, args.output)

if __name__ == "__main__":
    main()
