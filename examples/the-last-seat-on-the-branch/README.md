# The Last Seat on the Branch · 枝头最后一个座位

**Geometric picture-book illustration · 几何童书插画**

The broad owl shifts one claw back. The branch sweeps through the gap between the two birds and gives the little arrival a place to land.  
胖圆的猫头鹰把一只爪子往后挪。弧形枝条横过两只鸟之间的留白，给飞来的小鸟留下落脚处。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
请使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm ci
node render.cjs render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `spread.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `spread.svg`。

```sh
cd source
node render.cjs render.png spread.svg
```
