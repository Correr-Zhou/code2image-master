# Breath Between Bells · 钟声之间

**Typographic poster · 字体主导海报**

The two large B forms act as separate bell strikes. The dwindling outlines and the widely spaced middle word hold the silence between them.  
两个大写 B 像先后落下的两记钟声。逐级缩小的字形和拉开字距的中间词，把停顿留在纸面上。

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
node render.cjs render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs render.png poster.svg
```
