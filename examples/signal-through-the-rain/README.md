# Signal Through the Rain · 雨中的信号

**ASCII art · ASCII 字符画**

Backslashes carry rain past a radio mast made from X braces, slashes and rails. The same printable grid reads in a one-color terminal and in the color print.  
连续反斜杠带出穿过广播塔的雨，塔身由 X 支撑、斜撑和立柱组成。同一份可打印字符网格在单色终端和彩色成图中都可辨读。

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
python3 typeset.py --output final.png
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationMono-Bold.ttf](../../fonts/assets/showcase/LiberationMono-Bold.ttf) | `source/fonts/LiberationMono-Bold.ttf` |
