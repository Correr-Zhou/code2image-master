# The Greenhouse After the Snow · 雪后的温室

**Crayon · 蜡笔**

Low winter light enters a broken greenhouse roof and reaches three clay pots on a wooden bench. Wax strokes follow the slope of the snowy panes, the turned clay and the young leaves.  
冬日斜光从温室屋顶的缺口落到木台上的三只陶盆。蜡笔笔触顺着积雪的屋面、陶盆的弧度和新叶的叶脉展开。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python -B render.py --output render.png
```
