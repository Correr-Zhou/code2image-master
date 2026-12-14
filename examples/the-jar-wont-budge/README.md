# The Jar Won’t Budge · 拧不开的果酱罐

**Clay stop-motion look · 黏土定格质感**

The raccoon leans into the lid while the lower paw holds the jar in place. Compressed clay joints and a warm kitchen set make the pose feel ready for the next frame.  
浣熊一只爪子按着罐盖用力，另一只扶住罐身。受压的黏土关节和暖色厨房布景让这个姿态像定格动画的下一帧就要发生。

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
OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python paint.py final.png
```
