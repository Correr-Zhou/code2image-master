# Public Consultation · 公开征求意见

**Satirical cartoon · 讽刺漫画**

A smiling chamber chair presides over a gilded suggestion box. A glass chute delivers the letters into a full wastebasket.  
笑容满面的议长坐在镀金意见箱旁。投入的信件滑过透明管道，落进装满来信的废纸篓。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Node.js 18 or later, npm and Python 3.  
使用 Node.js 18 或更高版本、npm 和 Python 3。

```sh
cd source
npm install --no-audit --no-fund
node render.cjs
```

## Editable SVG · 可编辑 SVG

After installing the dependencies above, generate `artwork.svg` from the supplied source.  
安装上述依赖后，用随附源码生成 `artwork.svg`。

```sh
cd source
python3 generate.py
node render.cjs
```
