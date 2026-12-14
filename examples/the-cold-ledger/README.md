# The Cold Ledger · 冷库的账本

**Financial and business charts · 财务与经营分析图**

A horizontal variance bridge follows a fruit-storage cooperative from an £80k budgeted operating loss to £60k of winter operating profit. The highlighted spot-sales bar crosses break-even.  
这张横向差异桥图展示了一家虚构的水果仓储合作社冬季经营业绩如何从预算亏损 8 万英镑转为实际盈利 6 万英镑。高亮的现货销售条跨过盈亏平衡线。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm ci
npm
ci
node render.cjs
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `ledger.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `ledger.svg`。

```sh
cd source
node render.cjs ledger
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/type/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/type/LiberationSans-Regular.ttf` |
| [LiberationSerif-BoldItalic.ttf](../../fonts/assets/showcase/LiberationSerif-BoldItalic.ttf) | `source/type/LiberationSerif-BoldItalic.ttf` |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/type/LiberationSerif-Italic.ttf` |
