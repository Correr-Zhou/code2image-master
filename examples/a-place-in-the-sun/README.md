# A Place in the Sun · 有阳光的座位

**Wordless sequential art · 无字连环叙事**

A worker notices the regular pause beside a shaded chair, moves it into the sun, and the reader sees the same chair quietly occupied. The café window and the shifting relationship to the light tie the three panels together.  
店员注意到熟客在阴影里的空椅旁停下，便把椅子移到阳光里。第三格里，熟客已安静坐下。咖啡馆窗口和椅子相对光线的位置串起了三格。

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
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

The rerun command also generates `artwork.svg` in `source/`.  
上面的复跑命令也会在 `source/` 生成 `artwork.svg`。
