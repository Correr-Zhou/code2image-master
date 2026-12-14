# Berth Folio · 卧铺折叠灯

**Engineering blueprint · 工程蓝图**

The bright double diffuser unfolds from a narrow sleeper-compartment fitting. Aligned views and a shared wall datum show how the two pivots produce a 178 mm reach and leave 422 mm to the assumed aisle limit.  
双片发光板从卧铺车厢的薄壁盒中展开。对齐的视图和共同墙面基准说明两个转轴如何实现 178 毫米伸出量，并留出 422 毫米通道空间。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm install
python3 draw.py --output final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `berth-folio.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `berth-folio.svg`。

```sh
cd source
python3 draw.py --output berth-folio.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationMono-Regular.ttf](../../runtime/workbench-fonts/liberation-mono-regular/font.ttf) | `source/type/LiberationMono-Regular.ttf` |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/type/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/type/LiberationSans-Regular.ttf` |
