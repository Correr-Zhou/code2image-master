# Tide Line · 潮线

**Procedural tessellation · 程序化镶嵌**

Rust shorebirds on sand give way to dark fish in the water. Neighboring animals share one curved outline, down to the notches between the lobes of their tails.  
沙地上的赭红岸鸟渐渐让位给水中的深色鱼群。相邻动物共用同一条曲线，连鱼尾两瓣之间的凹口也由共享轮廓形成。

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
python3 tide.py tide.png
```
