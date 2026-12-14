# The Sail Comes Down · 降下风帆

**Woodcut · 木刻版画**

Black cuts carry the wind through the filled sail. Two crew members hold the boom and gather the cloth above the dark hull.  
黑白刀痕沿鼓起的帆布走向展开。暗色船身上，两人分别扶住横杆、收拢风帆。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm ci
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `the-sail-comes-down.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `the-sail-comes-down.svg`。

```sh
cd source
node render.cjs vector.png the-sail-comes-down.svg
```
