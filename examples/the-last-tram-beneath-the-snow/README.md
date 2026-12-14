# Before the First Shift · 第一班之前

**Pixel art · 像素画**

Amber cabin light interrupts a sequence of blue-gray tracks, plowed banks and unlit sheds. The original 320 × 180 image is enlarged exactly eightfold.  
暖黄的车窗穿过一连串蓝灰色轨道、雪堆和熄灯的车棚。原画在 320 × 180 像素网格上绘制，再整数放大八倍。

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
python3 render.py replayed.png
```
