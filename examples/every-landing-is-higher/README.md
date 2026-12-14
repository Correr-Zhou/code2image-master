# After Hours · 闭馆之后

**Impossible geometry · 不可能几何**

Four flights rise around a dark court. Follow the yellow landing lights and the steps return to the same open book in a room lined with shelves.  
四段楼梯围着暗色中庭不断向上。沿平台上的暖灯走完一圈，最后又回到那间满是书架的阅览室，回到同一本摊开的书。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.11 with the included dependency declarations.  
请使用 Python 3.11 及随附依赖声明。

```sh
cd source
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python render.py --output final.png
```
