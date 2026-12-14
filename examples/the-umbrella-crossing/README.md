# The Umbrella Crossing · 雨伞过街

**Screen printing · 丝网印刷**

A red umbrella overlaps a smaller yellow canopy on the crossing. The four spot inks keep the moving crowd and street stripes readable.  
红伞在斑马线上遮住一部分小黄伞。四色专色印出雨中行人的走向和条纹节奏。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm ci
python3 -B render.py final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `crossing.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `crossing.svg`。

```sh
cd source
python3 -B render.py vector.png --svg crossing.svg
```
