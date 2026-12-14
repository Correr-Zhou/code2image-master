# Sound in Space · 空间里的声音

**Bauhaus · 包豪斯**

An orange pulse moves toward a vertical wall and returns in a second rhythm. The original headline shares the poster’s large, spare geometry.  
橙色声波向黑色墙面推进，折回后形成第二段节奏。原创标题字沿用海报简洁而有力的几何形态。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm install
node render.cjs --output poster.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs --write-svg poster.svg --output poster.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/assets/LiberationSans-Bold.ttf` |
