# The Wind Through the Coats · 风从衣服里经过

**Marker · 马克笔**

Marker planes give shape to the windblown jacket at a winter bus stop.  
雪地与夜色托住一件被风撑起、正递给同伴的外套。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

## Rerun · 复跑

Run the following from this artwork directory. The supplied source includes the drawing parameters.  
在本作品目录运行以下命令。随附源码中保留绘制参数。

```sh
cd source
npm install --ignore-scripts
python3 render.py --output final.png
```

The 16:9 PNG is 2560 × 1440 pixels.  
16∶9 成图为 2560 × 1440 像素。

## Editable SVG · 可编辑 SVG

The rerun command also generates `final.svg` in `source/`.  
上面的复跑命令也会在 `source/` 生成 `final.svg`。

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [PassSans.ttf](../../fonts/assets/showcase/PassSans.ttf) | `source/font/PassSans.ttf` |
