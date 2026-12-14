# The House Above the Ravine · 峡谷上的房子

**Wood marquetry · 木片镶嵌**

A pale gabled house stands on a honey-colored shelf. Its staircase disappears behind a walnut cliff above a layered ravine.  
浅色山墙小屋坐落在蜜色台地上，一列台阶隐入峡谷上方的胡桃木色崖褶。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3.12, NumPy 1.26.4 and Pillow 11.1.0.  
Python 3.12、NumPy 1.26.4 和 Pillow 11.1.0。

```sh
cd source
python3 -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python3 render.py --output final.png
```
