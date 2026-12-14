# The Room That Holds the Tide · 把潮水留住的房间

**Surreal illustration · 超现实插画**

The guesthouse hall is still while a wave rises inside the end mirror. A wash of reflected sea light carries that impossible view back across the floor.  
旅店走廊静着，只有尽头镜子里的浪正在抬头。海色反光从镜前铺回地板，把那片不可能的海带到室内。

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
PYTHONDONTWRITEBYTECODE=1 python paint.py --output final.png
```
