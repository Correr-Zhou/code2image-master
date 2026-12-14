# The River Remembers the Rain · 河流记得雨

**Indian Gond painting · 印度贡德绘画**

Bands and curved marks turn along the large fish’s flank as it meets the muddy pulse. The small fish return in a sweep beneath its belly and tail.  
色带和弧形细纹顺着大鱼的身体转向，迎上混浊水流。小鱼沿其腹部和尾下回旋，接续了流向。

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
python3 -B render.py --output render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
python3 -B render.py --output vector.png --svg artwork.svg
```
