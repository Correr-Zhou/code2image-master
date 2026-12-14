# A Light Beyond the Breakers · 碎浪之外的一盏灯

**1-bit dithering · 1-bit 抖动**

Two inks turn stippled lamplight into a visible fan over the sea. A dark breaking crest crosses the beam, and a thin line of foam follows its curl.  
两色点阵让灯光在海上展开。深色浪峰截断光束，细碎的泡沫沿翻卷的浪尖落下。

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
python3 render.py --output final.png
```
