# The Dandelion Takes Off · 蒲公英起飞了

**Chibi cel shading · Q版卡通渲染**

A round ghost clutches a bending dandelion as a gust lifts it from a violet grass bank. One eye still squints while the other opens wide.  
一阵风卷起蒲公英，把抓着花茎的圆滚滚小幽灵带离紫色草坡。它一只眼还得意地眯着，另一只已经惊讶地睁大。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3.12, Node.js 24 and npm with the platform binding for @resvg/resvg-js 2.6.2.  
Python 3.12、Node.js 24 和 npm，以及与当前平台对应的 @resvg/resvg-js 2.6.2 原生绑定。

```sh
cd source
npm ci
node render.cjs output.png
```

## Editable SVG · 可编辑 SVG

The rerun command also generates `artwork.svg` in `source/`.  
上面的复跑命令也会在 `source/` 生成 `artwork.svg`。
