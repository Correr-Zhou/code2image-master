# The Gorge Opens · 峡谷展开

**Paper sculpture · 纸雕**

Folded banks part to reveal a river, while a red paper bridge rests across the gap. The sheet edges and their shadows show the depth of the gorge.  
折叠的两岸向下分开，露出河流，红色纸桥搭在峡谷上。纸边与落影共同交代深度。

[QHD image · QHD 展示图](showcase.jpg) · [Original brief · 原始题目](brief.txt) · [Artwork record · 作品记录](evidence.json)

[Editable source guide · 源码说明](source/README.md)

## Rerun · 复跑

Run from this artwork directory. The PNG is 2560 × 1440.  
从当前作品目录运行。成图为 2560 × 1440。

Use Python 3 and GNU g++ with C++17 and OpenMP support. Run `python3 -B export_mesh.py` from `source/` to export the editable OBJ and MTL.  
需要 Python 3 以及支持 C++17 和 OpenMP 的 GNU g++。在 `source/` 中运行 `python3 -B export_mesh.py` 可导出可编辑的 OBJ 和 MTL。

```sh
cd source
OMP_NUM_THREADS=32 python3 -B render.py final.png
```

## Generated files · 按需生成的文件

From `source/`, run the following command to write `sculpture.obj`, `sculpture.mtl`. Keep both files together when opening the mesh in a 3D editor.  
在 `source/` 中运行下面的命令即可生成 `sculpture.obj`, `sculpture.mtl`。在三维编辑器打开网格时，把两个文件放在同一目录。

```sh
python3 -B export_mesh.py
```
