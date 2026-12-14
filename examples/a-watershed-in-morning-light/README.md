# The Serein Watershed · 塞兰分水岭

**Shaded relief map · 地形晕渲地图**

Morning light picks out an arête between the Serein and Vesper glaciers. Below their confluence the river threads between two close walls into Needle Gate.  
晨光勾出塞兰冰川与维斯珀冰川之间的刃脊。两股融水汇合后，在针门峡谷的两道岩壁间穿行。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency declarations.  
请使用 Python 3.12 及随附依赖声明。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python3 plate.py --out relief.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/type/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/type/LiberationSans-Regular.ttf` |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/type/LiberationSerif-Italic.ttf` |
| [LiberationSerif-Regular.ttf](../../fonts/assets/showcase/LiberationSerif-Regular.ttf) | `source/type/LiberationSerif-Regular.ttf` |
