# Inside the Last Lifeboat · 最后一艘救生艇的内部

**Cutaway diagram · 剖视图解**

A steep blue swell lifts the lifeboat. The pale cut surface opens onto an amber interior, where the eye can follow four treads from the boarding hatch into the seating aisle.  
深蓝色浪头托起救生艇。浅色剖面打开一间暖亮的舱室，视线可以沿四级台阶从登艇口走到座椅间的过道。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12, Node.js 24.16, and the specified npm dependency.  
请使用 Python 3.12、Node.js 24.16 及随附声明中的 npm 依赖。

```sh
cd source
npm install
python3 -B draw.py final.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [DejaVuSans.ttf](../../fonts/assets/DejaVuSans.ttf) | `source/fonts/DejaVuSans.ttf` |
