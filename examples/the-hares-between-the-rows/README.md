# The Hares Between the Rows · 田垄间的野兔

**Paper cutting · 剪纸**

A crouching hare stays in the cover of winter stalks while the second breaks into the open. Fine bridges in the cut join the animals to the furrows.  
一只野兔伏在冬季残茎之间，另一只跃入空地。剪纸中的细小连接把两只野兔与田垄连在同一张纸上。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 18 or later and Python 3 with the declared dependencies to generate the cut paths and render the image.  
使用 Node.js 18 或更新版本、Python 3 及声明的依赖生成剪纸路径并渲染图像。

```sh
cd source
python3 -m pip install -r requirements.txt
npm ci
node render.cjs rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `hares.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `hares.svg`。

```sh
cd source
python3 build.py
node render.cjs rendered.png
```
