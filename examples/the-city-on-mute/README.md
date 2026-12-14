# The City on Mute · 静音的城市

**Editorial metaphor illustration · 社论隐喻插画**

A red mute key presses a bronze alarm bell into the roof of a civic building. A fissure runs from the bell’s bearing through the arched façade as the neighboring streets tilt inward.  
红色静音键把一口铜制警钟压向市政建筑的屋顶。裂缝从钟座穿过拱窗立面，两侧街区向内倾斜。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js and npm for rasterization and Python 3 for generating the SVG geometry.  
使用 Node.js 和 npm 栅格化，用 Python 3 生成 SVG 几何。

```sh
cd source
npm ci --no-audit --no-fund
node render.cjs render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `city.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `city.svg`。

```sh
cd source
python3 draw.py
node render.cjs render.png
```
