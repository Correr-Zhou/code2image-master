# The Lotus Leaf Lets Go · 荷叶将珠放下

**Gongbi heavy-color painting · 工笔重彩**

A rain bead rests where the lotus leaf folds over. The four finely veined wings rise beyond it, leaving the rest of the water quiet.  
雨珠停在荷叶卷起的边缘。四片细描翼脉的翅膀从叶尖升起，四周水面保持安静。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm install
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `painting.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `painting.svg`。

```sh
cd source
node render.cjs vector.png painting.svg
```
