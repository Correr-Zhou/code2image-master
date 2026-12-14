# The Bridge Under Moonlight · 月下的拱桥

**String art · 绕线画**

One continuous thread winds across 7,486 pins. The tightly wound stone arch gives way to broken horizontal reflection, together enclosing a dark circle above quiet water.  
一根连续的线绕过 7,486 个钉点。密绕的石拱在水中化成稀疏断续的横线，两者围出一轮暗圆，下方留出静水。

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
python render.py --output bridge.png
```

## Generated files · 按需生成的文件

From `source/`, run the following command to write `winding.json`. The renderer uses your edited winding file when it is present.  
在 `source/` 中运行下面的命令即可生成 `winding.json`。渲染时会优先读取本地的绕线表，可直接修改其中的针点和线段。

```sh
python generate.py --output winding.json
```
