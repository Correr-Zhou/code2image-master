# The Last Wet Margin · 最后一道湿岸

**Reaction–diffusion patterns · 反应扩散纹样**

Rust-colored islands spread across the dry basin and give way to a blue labyrinth at the last wet margin. The source regenerates the concentration arrays from the included initial conditions.  
干涸盐盘上的赭色斑块向仍湿的边缘过渡，在那里连成蓝绿色迷宫。源码可以用随附的初始条件重新生成浓度数组。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3.12 and a C99 compiler available as cc.  
请使用 Python 3.12 和可通过 cc 调用的 C99 编译器。

```sh
cd source
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python3 draw.py --output final.png
```

## Generated files · 按需生成的文件

From `source/`, run the following command to write `terminal-field.npz`. Use the checkpoint to adjust surface color without repeating the simulation.  
在 `source/` 中运行下面的命令即可生成 `terminal-field.npz`。有了检查点，可复用浓度数组调整表面颜色，省去重复模拟。

```sh
python3 draw.py --field terminal-field.npz --output final.png
```
