# Shelter at 03:10 · 凌晨三点十分的屋檐

**Soft-lit 3D illustration · 柔光 3D 插画**

A delivery robot waits with its parcel on the dry side of an awning. The lamp makes a pool of warmth, echoed in rain rings on the pavement beyond.  
送货机器人带着包裹停在屋檐内侧的干燥处。门灯照出一小片暖光，檐外路面积水把它映进雨圈。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 and GNU C++ with OpenMP support and the pinned Python packages.  
请使用 Python 3.12、支持 OpenMP 的 GNU C++ 和随附的固定版本 Python 依赖。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 SHELTER_THREADS=32 python render.py rendered.png
```
