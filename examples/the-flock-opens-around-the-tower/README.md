# The Flock Opens Around the Tower · 鸟群在钟塔前分开

**Particle systems and flocking graphics · 粒子系统与群集图形**

A dusk flock divides around two warm clock faces and folds back into a single rising stream. The source retains the 3,400 birds' seeded motion and the selected frame.  
暮鸟分成两股，绕过两面暖亮的钟，再汇成一股向上飞去。源码保存了 3,400 只模拟鸟的随机种子和入选帧。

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
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 render.py --output final.png
```
