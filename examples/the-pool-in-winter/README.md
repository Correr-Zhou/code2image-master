# The Pool in Winter · 冬天的泳池

**Acrylic painting · 丙烯画**

An arc of red pool floats links two caretakers across the dry basin and its stairs. Layered acrylic marks separate tile, mineral stains and concrete.  
红色泳道浮标沿弧线连接空池底和台阶上的两名看护员。丙烯色层区分了瓷砖、水垢与混凝土。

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
python3 -B render.py rendered.png
```
