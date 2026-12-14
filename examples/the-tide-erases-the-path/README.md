# The Tide Erases the Path · 潮水抹去来路

**Monotype · 单版画**

The trail changes from crisp impressions in sand to faint traces under the advancing tide. Sweeps of displaced ink connect the wet and exposed surfaces.  
脚印从沙上清楚的凹痕变成潮水下的淡迹。推抹过的墨色连起露出的沙与漫上来的水。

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
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B print.py --output final.png
```
