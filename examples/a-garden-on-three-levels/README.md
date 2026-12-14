# A Garden on Three Levels · 三层花园

**Isometric illustration · 等轴插画**

From the cistern, a narrow water path descends beside the stairs and turns through three terraces. People, planters and walkways give each level a different rhythm.  
细水路从蓄水池沿楼梯下行，在三层平台之间转折。园丁、种植槽和步道让每一层有自己的节奏。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12, the pinned Python packages and a C++17 compiler.  
请使用 Python 3.12、随附的固定版本 Python 依赖和 C++17 编译器。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B draw.py --output garden.png
```
