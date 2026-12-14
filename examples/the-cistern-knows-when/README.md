# The Cistern Knows When · 水满之后

**Mechanism and principle diagrams · 机制与原理示意图**

A cutaway teaching plate follows the rising float, turning lever and rubber seal that stop the flow into a cistern.  
剖面教学图对照水箱进水阀的开启与关闭，展示浮球如何随水位上升，带动杠杆将密封垫压在进水口上。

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

After installing the dependencies above, generate `float-valve.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `float-valve.svg`。

```sh
cd source
node render.cjs float-valve.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/fonts/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/fonts/LiberationSans-Regular.ttf` |
| [LiberationSerif-Regular.ttf](../../fonts/assets/showcase/LiberationSerif-Regular.ttf) | `source/fonts/LiberationSerif-Regular.ttf` |
