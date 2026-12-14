# The Field Before Snow · 落雪前的原野

**Lithography · 石版画**

Three different horse strides lead toward the stone wall opening. The grain of the moor and the cold sky sit behind darker drawn contours.  
三匹马不同的步态把视线带向石墙缺口。原野与寒空的细颗粒衬出较深的马身轮廓。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python -B render.py final.png
```
