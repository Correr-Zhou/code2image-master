# Room for a Pause · 留一处停顿

**Minimalist graphic design · 极简平面设计**

Two blue uprights suggest a pause sign. The cream interval is also a person in profile, discovered in the space the mark leaves untouched.  
两道蓝色竖形先读成暂停符号。再看一眼，中间留出的米白色也勾勒出一个人的侧脸。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm ci
node render.cjs rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
node render.cjs rendered.png artwork.svg
```
