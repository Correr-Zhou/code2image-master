# An Island for Two · 两个人的小岛

**Flat vector illustration · 扁平矢量插画**

A slack leash traces the gap from the dry stone to the dog’s lifted paw. The surrounding flat blues hold a second, broken version of the scene in their reflections.  
松弛的牵引绳跨过水面，连着干石上的人和抬爪的小狗。大片蓝色平涂中，倒影把同一场景打散成几块。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 and Python 3. Install the declared npm dependency.  
使用 Node.js 22 和 Python 3，并按随附声明安装 npm 依赖。

```sh
cd source
npm install
node render.cjs
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `island.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `island.svg`。

```sh
cd source
python3 draw.py
node render.cjs
```
