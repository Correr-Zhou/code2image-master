# The Kingfisher’s Wake · 翠鸟留下的水纹

**Embroidery · 刺绣**

Slanting thread follows the kingfisher’s feathers, while crosswise satin stitches catch the light on its fish. A few running stitches carry the ripples into bare linen.  
斜向针脚顺着翠鸟羽毛展开，鱼身的横向缎面绣映出银光。几道平针把水纹带进留白的亚麻布。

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
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python render.py --output final.png
```
