# The Winter Conservatory · 冬日温室

**Etching · 蚀刻版画**

A palm frond reaches toward the arch, where light separates it from the iron ribs. Fine lines carry the eye into the glasshouse.  
棕榈叶伸向拱门，一道亮隙将它与铁架分开。细蚀刻线把视线引向温室深处。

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
npm ci
OPENBLAS_NUM_THREADS=1 python -B draw.py
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `conservatory.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `conservatory.svg`。

```sh
cd source
OPENBLAS_NUM_THREADS=1 python -B draw.py --output vector.png --svg conservatory.svg
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [LiberationSerif-Italic.ttf](../../fonts/assets/showcase/LiberationSerif-Italic.ttf) | `source/assets/LiberationSerif-Italic.ttf` |
