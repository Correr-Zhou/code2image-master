# The Hour the City Cooled · 城市凉下来的那一小时

**Narrative data graphic · 数据叙事图**

Two traces begin within a fraction of a degree of each other. The promenade reaches the marked threshold first, and a three-hour bracket holds the wait until the square follows.  
日落时，两处温度只差零点几度。河滨步道先低于标线，图中的三小时括线标出内陆广场随后降温的等待。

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
python3 render.py --output final.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationMono-Regular.ttf](../../runtime/workbench-fonts/liberation-mono-regular/font.ttf) | `source/fonts/LiberationMono-Regular.ttf` |
| [LiberationSans-Bold.ttf](../../fonts/assets/showcase/LiberationSans-Bold.ttf) | `source/fonts/LiberationSans-Bold.ttf` |
| [LiberationSans-Regular.ttf](../../fonts/assets/showcase/LiberationSans-Regular.ttf) | `source/fonts/LiberationSans-Regular.ttf` |
| [LiberationSerif-Regular.ttf](../../fonts/assets/showcase/LiberationSerif-Regular.ttf) | `source/fonts/LiberationSerif-Regular.ttf` |
