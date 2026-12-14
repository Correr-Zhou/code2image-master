# The Orchard on the Stair · 楼梯上的果园

**Fresco · 湿壁画**

Two orchard workers pass a russet quince from a raised earth bank toward a woven basket on a stone ledge. Terracotta and mineral-blue garments carry the descending gesture across a mottled lime ground.  
两位果园工人将一枚褐红色榅桲从高处的土坡递向下方石台上的编篮。两人的陶红与矿物蓝衣褶在斑驳的石灰底上勾出向下的动作。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Python 3.12 and Node.js with npm. Install requirements.txt and package.json dependencies in source/.  
需要 Python 3.12 和含 npm 的 Node.js，请在 source/ 中安装 requirements.txt 和 package.json 所列依赖。

```sh
cd source
npm install
python3 -m pip install -r requirements.txt
python3 render.py --output final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `orchard.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `orchard.svg`。

```sh
cd source
python3 render.py --output vector.png --svg orchard.svg
```
