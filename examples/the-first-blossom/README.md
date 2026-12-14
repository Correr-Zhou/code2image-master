# The First Blossom · 第一朵梅花

**Glazed ceramic relief · 陶釉浮雕**

A knotted plum bough ends in splintered wood. Beneath it, a slender shoot carries closed buds and one open blossom across a celadon surface.  
苍老的梅枝在木刺处折断，一条细枝从下方绕出，托起青釉上的花苞和一朵初绽的梅花。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3.12 with the exact packages listed in requirements.txt.  
Python 3.12，安装 requirements.txt 所列的确切版本。

```sh
cd source
python -m pip install -r requirements.txt
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python render.py --output rendered.png
```
