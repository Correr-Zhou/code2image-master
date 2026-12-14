# The Hare That Stole the Moon · 兔子偷走了月亮

**Western medieval manuscript illumination · 西欧中世纪彩饰手抄本插画**

The Hare That Stole the Moon. A Gothic manuscript spread pairs a walled town at night with a hare tugging a gilded O from its painted setting.  
《偷月亮的野兔》。哥特式手抄本的左页画着夜色里的城镇，右页的野兔把镀金首字母 O 从彩绘字框里拉向页边。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Node.js 24.16.0, Python 3.12.13 and the pinned packages in source/.  
Node.js 24.16.0、Python 3.12.13，以及 source/ 中固定版本的依赖。

```sh
cd source
npm install
python3 -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python3 render.py render.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `folio.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `folio.svg`。

```sh
cd source
PYTHONDONTWRITEBYTECODE=1 python3 folio.py folio.svg
PYTHONDONTWRITEBYTECODE=1 python3 render.py render.png
```
