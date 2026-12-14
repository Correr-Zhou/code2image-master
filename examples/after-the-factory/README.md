# After the Factory · 工厂之后

**Brutalist poster · 粗野主义海报**

The headline occupies almost the full canvas, with a narrow band for testimony. A waveform cuts to a flat line where the event block begins.  
大标题几乎占满画面，中间只留一条窄带给口述记录。图形中的声波在展讯块前骤然拉直。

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
node render.cjs poster.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs poster.png poster.svg
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/assets/LiberationSans-Bold.ttf` |
