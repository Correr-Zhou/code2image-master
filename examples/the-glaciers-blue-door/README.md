# The Glacier’s Blue Door · 冰川的蓝门

**Low-poly · 低多边形**

A dark polygonal arch divides the open sky from a narrow daylight passage. Broken ice and gravel bank shapes give the blue wall a sense of scale.  
深蓝色多边形冰拱把开阔天空和另一端的亮处隔开。碎冰与砂砾河滩让冰壁的尺度显出来。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency declarations.  
请使用 Python 3.12 及随附的依赖声明。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 render.py render.png
```
