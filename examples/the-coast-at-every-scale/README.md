# Returning Coast · 回旋海岸

**Fractal graphics · 分形图形**

A great headland, a smaller hooked spit and a tide pool repeat the same turn at three scales. The sea beyond remains an open dark field.  
大岬角、较小的弯沙嘴与潮池在三个尺度上重复同样的回转。远处海面保持为开阔的暗色。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency declarations.  
请使用 Python 3.12 及随附依赖声明。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python render.py --output rendered.png
```
