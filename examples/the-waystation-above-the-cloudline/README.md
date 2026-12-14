# The Waystation Above the Cloudline · 云海上的中转站

**Modular game environment rendering · 模块化游戏场景渲染**

An empty cable car docks beside a steel platform. Warm step edges lead to a copper-roofed transfer gate as the sun slips behind the cloud sea.  
空车厢停靠在钢制月台旁，暖色的踏步边缘通向铜色顶棚下的换乘门。云海上只余一线落日。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

64-bit CPython 3.12, NumPy 1.26.4, Pillow 11.1.0, Numba 0.59.1 and llvmlite 0.42.0.  
64 位 CPython 3.12，以及 NumPy 1.26.4、Pillow 11.1.0、Numba 0.59.1 和 llvmlite 0.42.0。

```sh
cd source
python -m pip install -r requirements.txt
NUMBA_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 python -B render.py final.png
```
