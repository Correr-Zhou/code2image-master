# Night Garden · 夜间花园

**Riso · Riso**

Indigo moths meet vermilion blooms in a two-ink exhibition poster. The dark overprint at the flower shows the moth feeding.  
靛蓝飞蛾与朱红花朵组成双色展览海报。花心的深色套印显出飞蛾取食的动作。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. Use Node.js 22.22.3 and npm. The PNG is 2560 × 1440.  
从当前作品目录运行。使用 Node.js 22.22.3 和 npm。成图为 2560 × 1440。

```sh
cd source
npm ci
node print.mjs night-garden.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `garden.svg`, `visitors.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `garden.svg`, `visitors.svg`。

```sh
cd source
node compose.mjs
node print.mjs night-garden.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [DejaVuSans.ttf](../../fonts/assets/DejaVuSans.ttf) | `source/DejaVuSans.ttf` |
