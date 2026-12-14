# The Falcon Crosses the Court · 隼过庭院

**Persian miniature · 波斯细密画**

The falcon crosses a golden opening between its keeper and a witness in the gallery. The angled pool and tiled surfaces keep both levels of the court in view.  
猎隼掠过一片金色空处，一端是庭院里的驯鸟人，一端是楼廊中的目击者。斜向池面和砖饰把庭院的两层空间放在眼前。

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
python3 -B paint.py
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `court.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `court.svg`。

```sh
cd source
python3 -B paint.py final.png court.svg
```
