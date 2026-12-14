# Side B · 唱片 B 面

**Memphis design · 孟菲斯设计**

Colored impressions collapse into the record’s thin edge and open again into side B. A coral zigzag carries the new beat beyond the disc.  
彩色唱片印象收拢到一条薄边，又翻回完整的 B 面。一道珊瑚红折线把新节奏带出唱片。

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
node render.cjs --out rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `poster.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `poster.svg`。

```sh
cd source
node render.cjs --svg poster.svg --out rendered.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [DejaVuSans.ttf](../../fonts/assets/DejaVuSans.ttf) | `source/assets/DejaVuSans.ttf` |
