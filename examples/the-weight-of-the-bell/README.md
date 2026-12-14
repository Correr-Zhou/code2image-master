# The Weight of the Bell · 钟的重量

**Comic inking · 漫画墨线**

The ringer braces across the platform as the rope pulls taut. Tapered strokes carry the tension up to the swinging wheel and the bell’s dark mouth.  
敲钟人踏稳平台，拉紧的绳索向上牵住视线。粗细变化的墨线把这股力传到摆动的钟轮和浓黑的钟口。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 and Node.js 22 with the included dependency declarations.  
请使用 Python 3.12、Node.js 22 和随附的依赖声明。

```sh
cd source
npm ci
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
python3 -B paint.py artwork.svg
node render.cjs vector.png artwork.svg
```
