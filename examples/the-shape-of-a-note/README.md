# The Shape of a Note · 音符的形状

**Wireframe rendering · 线框渲染**

Copper mesh lines follow the cello’s arching plates. Cooler lines turn through its ribs, and the highlighted bridge carries the eye into four strings.  
铜色网线沿大提琴琴板的弧面延展，冷色细线绕过侧板。亮起的琴码将视线引向四根琴弦。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 with the included dependency declarations.  
请使用 Python 3.12 及随附的依赖声明。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python render.py final.png
```
