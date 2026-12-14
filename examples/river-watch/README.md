# River Watch · 河道观测

**Data dashboard design · 数据仪表盘**

Aligned hydrographs, threshold intervals and an hourly log show the same fictional exercise. The downstream crest follows the upstream crest by three hours.  
水位曲线、超警戒区间和逐小时读数都沿同一时间轴排列。在这组演练数据里，下游洪峰比上游晚三小时。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm ci
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `river-watch.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `river-watch.svg`。

```sh
cd source
node render.cjs final.png river-watch.svg
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationMono-Regular.ttf](../../runtime/workbench-fonts/liberation-mono-regular/font.ttf) | `source/fonts/LiberationMono-Regular.ttf` |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/fonts/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/fonts/LiberationSans-Regular.ttf` |
