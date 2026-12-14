# Slack Reach · 静水之间

**Generative flow-field art · 流场生成艺术**

Copper and cyan streamlines narrow around an untouched opening and spread back into open water. The native source records the field and regenerates the seeds used to trace it.  
两道铜色与青色的流线在一处静水旁收紧，再向开阔水面散去。源码记录流场，并可重新生成绘制所用的种子。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm install
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
node render.cjs vector.png --svg artwork.svg
```

## Generated files · 按需生成的文件

From `source/`, run the following command to write `seeds.json`. The renderer uses your edited seed table when it is present.  
在 `source/` 中运行下面的命令即可生成 `seeds.json`。渲染时会优先读取本地的种子表，可直接修改其中的流线种子。

```sh
node plant.cjs
```
