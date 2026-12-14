# The Lens Comes Apart · 透镜散开之后

**Exploded assembly drawing · 爆炸装配图**

A hand crank drives the shutter of a deck-mounted harbor lamp. Its brass seats, keyed spindle, ridged Fresnel lens and three retaining screws are shown along their assembly paths.  
这盏甲板信号灯由手柄驱动旋转快门。爆炸图沿各自的装配路径展开黄铜配合座、带键主轴、菲涅耳透镜和三枚固定螺钉。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python3 lamp.py lamp.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [DejaVuSans.ttf](../../fonts/assets/DejaVuSans.ttf) | `source/DejaVuSans.ttf` |
