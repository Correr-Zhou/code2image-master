# The Paper Boat · 纸船

**Step-by-step diagram · 分步操作图解**

The aligned fold sequence tracks two marked tips from the pocket to the open hull. A dark final panel makes the continuous rim and raised center easy to recognize.  
连贯的折叠步骤追踪两个标记角，从纸袋一直到展开的船身。最后一格用深色背景衬出连续船沿和抬起的船心。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm install --omit=dev
node render.js
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
node render.js final.png artwork.svg
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationMono-Regular.ttf](../../runtime/workbench-fonts/liberation-mono-regular/font.ttf) | `source/fonts/LiberationMono-Regular.ttf` |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/fonts/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/fonts/LiberationSans-Regular.ttf` |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/fonts/LiberationSerif-Italic.ttf` |
| [LiberationSerif-Regular.ttf](../../fonts/assets/showcase/LiberationSerif-Regular.ttf) | `source/fonts/LiberationSerif-Regular.ttf` |
