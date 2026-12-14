# The Watchmaker’s Midnight · 钟表匠的午夜

**Copperplate mezzotint · 铜版美柔汀**

The movement and its loose gear emerge from velvety black. A small burnished edge catches light on the open lid.  
怀表机芯和一枚散落的齿轮从绒黑中显出。翻开的表盖只在边缘留下一道擦亮的光。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Linux with Python 3.12 and a C++17 compiler available as `g++`.  
使用 Linux、Python 3.12，以及可通过 `g++` 调用的 C++17 编译器。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B render.py --output final.png
```
