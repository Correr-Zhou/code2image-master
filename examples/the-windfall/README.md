# The Windfall · 滚落的橙子

**Oil pastel · 油画棒**

Rounded oranges roll across cool cobbles toward a brilliant torn fruit. The stick marks follow the peel, and the lifted packing paper casts a distinct shadow.  
几颗橙子沿冷色石路滚向裂开的红色果肉。油画棒的笔触顺着果皮转动，被风吹起的包装纸投下一片清晰的影子。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

The renderer compiles two native modules with a C++17 compiler available as `c++`.  
渲染程序用 `c++` 命令编译两个原生模块，需要支持 C++17 的编译器。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B paint.py --out final.png
```
