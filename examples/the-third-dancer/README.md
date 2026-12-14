# The Third Dancer · 第三位舞者

**Narrative silhouette illustration · 剪影叙事插画**

Two dancers meet at their raised hands. Their floor shadows run to the wall, where one larger silhouette borrows the curve of an arm and a lifted leg from the pair.  
两位舞者在抬起的手上相接。地面的影子延伸到墙上，借来一人的手臂弧线和另一人抬起的腿，拼成第三位舞者。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
请使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm install
node render.cjs render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `the-third-dancer.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `the-third-dancer.svg`。

```sh
cd source
node render.cjs vector.png --write-svg the-third-dancer.svg
```
