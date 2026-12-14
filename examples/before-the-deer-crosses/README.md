# Before the Deer Crosses · 鹿未渡河

**Dunhuang mural painting · 敦煌壁画**

A spotted, pale deer holds a forehoof above a bend in a green river. Swept antlers, mineral outcrops and worn red pigment recall the Northern Wei painting in Mogao Cave 257.  
浅色斑鹿在青绿河湾前抬起一只前蹄。向后舒展的鹿角、赋以矿物色的山石和局部剥蚀的红地取意于莫高窟第257窟北魏壁画。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm install
python3 -m pip install -r requirements.txt
python render.py final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `painting.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `painting.svg`。

```sh
cd source
python paint_geometry.py
python render.py final.png
```
