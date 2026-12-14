# The Open Interval · 敞开的间隔

**De Stijl · 德斯蒂尔**

A narrow white interval opens between the red and blue planes and widens toward yellow. The unequal lengths of the black rails hold the composition in tension.  
白色窄缝从红蓝两块之间打开，向黄色一侧逐渐放宽。长短不一的黑线保持了画面的张力。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency pins.  
请使用 Python 3.12 及随附的固定版本依赖。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 draw.py --output rendered.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `the-open-interval.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `the-open-interval.svg`。

```sh
cd source
python3 draw.py --output vector.png --svg the-open-interval.svg
```
