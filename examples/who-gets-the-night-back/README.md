# Who Gets the Night Back? · 谁拿回了夜晚？

**ISOTYPE pictorial statistics · ISOTYPE 图像统计**

The night shift. A crescent hangs above Bellwether’s hill, factory roofs and quay. Three rows of twelve streetlamp symbols compare each neighborhood’s progress toward shielded lighting.  
《夜班》以新月下的山坡、厂房和码头描绘虚构小镇 Bellwether。三排各十二盏路灯图符，对照三个街区的遮光改造进度。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Node.js 18+ and npm. / Node.js 18 或更高版本及 npm。

```sh
cd source
npm ci
node render.cjs rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs vector.png poster.svg
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/fonts/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/fonts/LiberationSans-Regular.ttf` |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/fonts/LiberationSerif-Italic.ttf` |
