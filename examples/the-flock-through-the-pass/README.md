# The Flock Through the Pass · 羊群穿过山口

**Weft-faced tapestry · 织锦挂毯**

The gathering of sheep at the cypress gap opens into a spread of pale fleece across the terrace. Colored wefts and a hanging edge keep the view on cloth.  
羊群从柏树林间的窄口涌出，在阶地上渐渐散开。彩色纬线和垂下的织物边缘保留了挂毯的实物感。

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
PYTHONDONTWRITEBYTECODE=1 python render.py --output final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `cartoon.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `cartoon.svg`。

```sh
cd source
PYTHONDONTWRITEBYTECODE=1 python export_svg.py
PYTHONDONTWRITEBYTECODE=1 python render.py --output final.png
```
