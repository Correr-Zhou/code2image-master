# At the Edge of the Sky · 天幕边缘

**Art Deco · Art Deco**

The fan of night sky grows from a small, lit entrance. Steps, mirrored wings, and original lettering give the planetarium the scale of a public hall.  
深蓝星空从亮着灯的入口向上展开。阶梯、对称侧翼和原创字形给天文馆以公共建筑的尺度。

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
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs final.png poster.svg
```
