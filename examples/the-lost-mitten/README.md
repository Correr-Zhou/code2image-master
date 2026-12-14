# The Lost Mitten · 遗失的手套

**Paper collage · 纸拼贴**

Cut paper shapes bring the mitten between two reaching hands. Torn and layered scraps carry the rain, glass and reflections around the gesture.  
剪切纸片把亮色手套放在两只伸出的手之间。撕纸与叠纸表现雨水、玻璃和周围的倒影。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the pinned dependencies below.  
请使用 Python 3.12，并安装下方声明的依赖。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B render.py final.png
```
