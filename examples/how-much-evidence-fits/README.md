# How Much Evidence Fits? · 多少证据才够？

**Scientific results figures · 科研结果图**

A fixed synthetic retrieval benchmark follows the same 240 fictional document questions across four passage budgets. At four passages, reranking raises the hit rate from 60% to 80%.  
这项合成检索基准在四个段落预算下比较同一组 240 道虚构文档问题。每题返回四个段落时，重排将命中率从 60% 提高到 80%。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

CPython 3.12 and the packages pinned in requirements.txt.  
CPython 3.12 及 requirements.txt 指定版本的依赖包。

```sh
cd source
python3 -m pip install -r requirements.txt
python3 render.py final.png
```

## Generated files · 按需生成的文件

From `source/`, run the following command to write `questions.csv`. The renderer uses your edited observation table when it is present.  
在 `source/` 中运行下面的命令即可生成 `questions.csv`。渲染时会优先读取本地的观测表，可直接修改其中的数据。

```sh
python3 make_data.py
```

## Shared fonts · 共享字体

Rendering from the release tree loads these files automatically. For a standalone copy of this artwork, copy the fonts to the listed paths and keep their license notices. The renderer gives local files priority.  
在完整发布目录里复跑时，渲染器会自动读取这些字体。若只下载这件作品，请将字体复制到表中的路径，并保留许可说明。渲染器优先读取本地字体。

| Shared file · 共享文件 | Artwork path · 作品内路径 |
| --- | --- |
| [DejaVuSans-Bold.ttf](../../fonts/assets/showcase/DejaVuSans-Bold.ttf) | `source/fonts/DejaVuSans-Bold.ttf` |
| [DejaVuSans.ttf](../../fonts/assets/DejaVuSans.ttf) | `source/fonts/DejaVuSans.ttf` |
| [DejaVuSerif.ttf](../../runtime/workbench-fonts/dejavu-serif-regular/font.ttf) | `source/fonts/DejaVuSerif.ttf` |
