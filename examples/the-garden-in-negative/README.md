# The Garden in Negative · 负片里的花园

**Cyanotype · 蓝晒**

The broken ginkgo branch reads as a contact print. Veins and overlapping leaves leave paler blues, while the lifted curl softens toward the paper.  
折断的银杏枝在纸上留下接触印痕。叶脉和叠叶印出浅蓝，抬起的卷叶边缘渐渐变软。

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
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 render.py --output plate.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/fonts/LiberationSerif-Italic.ttf` |
| [LiberationSerif-Regular.ttf](../../fonts/assets/showcase/LiberationSerif-Regular.ttf) | `source/fonts/LiberationSerif-Regular.ttf` |
