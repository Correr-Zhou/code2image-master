# The Shadow of the Stair · 楼梯投下的影子

**Pen and wash · 钢笔淡彩**

The stair casts a wash across the wall and paving. Selective pen lines hold the stonework, broom and drain in place as the caretaker sweeps the fallen blossoms.  
楼梯的阴影以淡彩跨过墙面和石板。钢笔线交代砌石、扫帚和地漏，人物把落花扫向地漏。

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
python render.py --output final.png
```
