# The Rice Fields Hold the Sky · 稻田托住天空

**Watercolor · 水彩**

The morning sky fills the terrace pools. The egret breaks their stillness, with a faint reflection and a single gathering of ripples.  
晨光落进层层水田。一只白鹭刚刚起飞，身下淡淡的倒影和水纹打破了平静。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
conda env create -f environment.yml
conda activate rice-fields-watercolor
OPENBLAS_NUM_THREADS=1 python -B paint.py --output final.png
```
