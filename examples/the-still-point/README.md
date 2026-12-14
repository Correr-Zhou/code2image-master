# The Still Point · 静止之点

**Op art · 欧普艺术**

Regular stripes crowd together and curl around a light opening. The staggered orange and blue bends make the quiet center seem to change the surrounding field.  
规则条纹在浅色开口周围压紧、弯转。橙色与蓝色的弯折错开，让静止的中心像在推开周围的条纹。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 22 with the included dependency declarations.  
使用 Node.js 22，并按随附声明安装依赖。

```sh
cd source
npm ci
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `still-point.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `still-point.svg`。

```sh
cd source
node draw.cjs > still-point.svg
node render.cjs vector.png still-point.svg
```
