# The Clouds Leave a Passage · 云开一径

**Chinese ink painting · 中国水墨**

A small footbridge ties two dark shelves of rock together. The walker and a thinning veil of ink lead into the ridges beyond.  
一座小桥把两侧浓墨岩壁连在一起。桥上的归人和逐渐淡开的墨色把视线引向远山。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency pins.  
请使用 Python 3.12 及随附的固定版本依赖。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -B paint.py final.png
```
