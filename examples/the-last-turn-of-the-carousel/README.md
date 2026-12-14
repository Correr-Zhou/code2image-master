# The Last Turn of the Carousel · 旋转木马的最后一圈

**Airbrush illustration · 喷枪插画**

The last warm bulbs glaze the carousel horse from mane to shoulder. Soft spray and sharply masked edges carry its final stride into the quieter pavilion.  
最后几盏暖灯照亮木马的鬃毛和肩部。柔和喷涂与锐利遮罩边缘共同描出停下来的最后一步。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

```sh
cd source
npm ci
node render.cjs final.png
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `carousel.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `carousel.svg`。

```sh
cd source
node render.cjs vector.png --svg carousel.svg
```
