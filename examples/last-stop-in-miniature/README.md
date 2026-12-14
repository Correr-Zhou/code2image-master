# Last Stop, in Miniature · 微缩终点站

**Miniature model rendering · 微缩模型渲染**

The tram windows and empty shelter glow on a wooden display base. The depth of field leaves the rail stops and wire fittings small enough to feel handmade.  
电车车窗和空候车亭在木制底座上亮着灯。景深的变化让止冲挡和架空线配件显出手作模型的细小尺度。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 and GNU C++ with OpenMP support and the pinned Python packages.  
请使用 Python 3.12、支持 OpenMP 的 GNU C++ 和随附的固定版本 Python 依赖。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
OMP_NUM_THREADS=12 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python render.py final.png
```
