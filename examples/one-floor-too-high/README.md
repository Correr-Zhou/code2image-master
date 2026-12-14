# One Floor Too High · 多走了一层

**Ligne claire comics · 清线漫画**

The courier is poised at the wrong bell while the resident gestures from below. The clear stair, evenly outlined fittings and red parcel let the reader catch the mistake at a glance.  
快递员停在按错门铃之前，楼下的住户朝他招手。清楚的楼梯、均匀勾线的陈设和红色包裹交代了这个小误会。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 and Node.js 22 with the included dependency declarations.  
请使用 Python 3.12、Node.js 22 和随附的依赖声明。

```sh
cd source
npm install
node render.cjs rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `one-floor-too-high.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `one-floor-too-high.svg`。

```sh
cd source
node render.cjs rendered.png one-floor-too-high.svg
```
