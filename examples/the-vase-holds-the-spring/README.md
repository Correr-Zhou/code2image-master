# The Vase Holds the Spring · 一瓶留住春天

**Korean minhwa · 朝鲜民画**

A porcelain vase holds a spray of peonies across a six-panel Korean minhwa screen. Two birds perch beside a pierced rock as loose pink petals drift over the folds. Local patches of faded pigment reveal the warm silk beneath.  
六扇民画屏风上，瓷瓶托起盛开的牡丹。双鸟栖在玲珑石旁，几片粉红花瓣随风越过折缝。局部褪色处透出暖黄的绢底。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3 and Node.js with npm.  
需要 Python 3 及带 npm 的 Node.js。

```sh
cd source
npm install --ignore-scripts
python -m pip install -r requirements.txt
python render.py final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
python render.py vector.png --rebuild-svg
```
