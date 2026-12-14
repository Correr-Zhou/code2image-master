# Magnolia at Midnight · 午夜玉兰

**Mother-of-pearl inlay in lacquer · 漆器螺钿**

Magnolia at Midnight follows a flowering branch across black lacquer. Three loose petals carry the sweep to the right. Narrow cut lines divide the silvery, pink and green nacre along each petal’s turn.  
《午夜玉兰》里，一枝玉兰从黑漆左下方斜伸而出，三片落瓣把花势引向右侧。细窄的拼缝顺着花瓣转折，分隔银白、粉红和青绿的螺钿。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3.12 with NumPy 1.26.4 and Pillow 11.1.0.  
Python 3.12，以及 NumPy 1.26.4 和 Pillow 11.1.0。

```sh
cd source
python3 -m pip install -r requirements.txt
python3 -B render.py magnolia.png
```
