# The Velodrome Holds Its Breath · 屏息的自行车场

**Halftone printing · 网点印刷**

The banking carries three riders through a sweep of gray tones. The fixed screen carries the bikes, their shadows and the mostly empty seats into the same print.  
倾斜弯道载着三名骑手划过灰阶。固定间距的网点统一印出自行车、投影和大半空着的座席。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python -B render.py --output final.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [FreeSerifItalic.ttf](../../fonts/assets/showcase/FreeSerifItalic.ttf) | `source/FreeSerifItalic.ttf` |
