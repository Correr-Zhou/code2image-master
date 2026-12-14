# The First Ripe Berry · 第一颗熟浆果

**Petrykivka decorative painting · 乌克兰彼得里基夫卡装饰画**

A blue-green bird reaches across a small gap toward the single red berry on a flowering Petrykivka branch.  
青蓝色的鸟探身向前，喙尖与花枝上唯一一颗红果之间留着一线空隙。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Node.js with npm and the platform-native resvg binding.  
Node.js、npm 及所用平台的 resvg 原生绑定。

```sh
cd source
npm install
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `painting.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `painting.svg`。

```sh
cd source
node generate.cjs painting.svg
node render.cjs final.png
```
