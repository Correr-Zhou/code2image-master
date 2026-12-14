# A Window for Returning / 归航之窗

Use Python 3.12 with the packages in requirements.txt. From this folder run the commands below.

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output final.png
```

The output is a 2560 × 1440 RGB PNG. The drawing needs no network connection, font, image file or system renderer after the two packages are installed.

Edit parameters.json to change the camera, position and scale of the boat, beacon position, glass thickness variation, lead width or material seed. The wave profiles, individually shaped sailing cloths, hull strakes, quay, tower and sky rings are in geometry.py. They share an orthographic construction and the final visible piece map. In render.py, glass absorption and directional streaks are calculated within the pieces, and the raised lead is calculated along their shared boundaries.

将源文件放入同一文件夹，使用 Python 3.12 安装 requirements.txt 中的依赖，然后运行上方渲染命令。图形、材质与灯光由源码生成。
