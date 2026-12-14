# Execution examples · 运行示例

Start each walkthrough from the release root in a POSIX shell. The first two rerun the artwork's native source and write a 2560 × 1440 PNG.  
在 POSIX shell 中操作，每节的命令都从发布目录根目录开始。前两个示例复跑作品的原生源码，输出 2560 × 1440 的 PNG。

## Borrowed Hands · 借来的手

Use Python 3.12 with `venv` and install the pinned Pillow, NumPy and OpenCV packages. The Python source draws the graphite illustration. Edit `parameters.json` to change values such as the light position and the scale of the mounted skeleton.  
使用带 `venv` 的 Python 3.12，安装锁定版本的 Pillow、NumPy 和 OpenCV。Python 源码绘制石墨素描。可修改 `parameters.json` 调整光源位置、悬挂骨架的大小等数值。[Artwork · 作品](../examples/borrowed-hands/README.md)

```sh
(
  cd examples/borrowed-hands/source
  python3.12 -m venv .venv
  .venv/bin/python -m pip install -r requirements.txt
  .venv/bin/python render.py --output final.png
)
```

## The Dandelion Takes Off · 蒲公英起飞了

Use Node.js 24 and npm, with Python 3.12 available as `python3` on `PATH`. The Node script runs Python to regenerate `artwork.svg`, then rasterizes the SVG with the platform binding for the locked `@resvg/resvg-js` package. Edit the camera and wind-bent stem in `parameters.json`, or save a separate SVG copy to edit its paths before regenerating.  
使用 Node.js 24 和 npm，并让 `PATH` 中的 `python3` 指向 Python 3.12。Node 脚本调用 Python 重新生成 `artwork.svg`，再用锁定版本的 `@resvg/resvg-js` 对应平台的原生绑定栅格化。可在 `parameters.json` 中调机位和花茎弯曲程度，也可以先另存 SVG，再编辑其中的路径。[Artwork · 作品](../examples/the-dandelion-takes-off/README.md) · [Source guide · 源码说明](../examples/the-dandelion-takes-off/source/README.md)

```sh
(
  cd examples/the-dandelion-takes-off/source
  npm ci
  node render.cjs output.png
)
```

## How Much Evidence Fits? · 多少证据才够？

Install the runtime, then run these commands from the repository root with Python 3.12 available. The Matplotlib source loads the shared Showcase fonts and writes a PNG to a temporary directory. Open the `url` from the final command in your browser.  
安装运行时后，准备好 Python 3.12，并从仓库根目录执行以下命令。Matplotlib 源码会读取共享的 Showcase 字体，并将 PNG 写入临时目录。在浏览器中打开最后一条命令返回的 `url`。[Setup guide · 环境准备](installation.md) · [Artwork · 作品](../examples/how-much-evidence-fits/README.md)

```sh
workbench_root="$(mktemp -d)"
showcase_source="examples/how-much-evidence-fits/source"
python3.12 -m venv "$workbench_root/.venv"
"$workbench_root/.venv/bin/python" -m pip install -r "$showcase_source/requirements.txt"
"$workbench_root/.venv/bin/python" "$showcase_source/render.py" "$workbench_root/rerun.png"
node scripts/c2i.mjs workbench init "$workbench_root" --image rerun.png
node scripts/c2i.mjs workbench open "$workbench_root" --lang en --python "$workbench_root/.venv/bin/python" --json
```

The figure opens as a locked base. Try leaving a point or region note, or add a text layer of your own. To render a new version with text, add `--browser /path/to/chromium` to the `open` command or set `CODE2IMAGE_BROWSER` before launching. For a Chinese interface, use `--lang zh`.  
科研图会作为锁定底图打开。你可以试着添加点批注、框批注，或新增自己的文字图层。要渲染带文字的新版本，请在 `open` 命令中加上 `--browser /path/to/chromium`，也可以在启动前设置 `CODE2IMAGE_BROWSER`。若想切换到中文界面，使用 `--lang zh`。[Workbench guide · 工作台使用指南](workbench-guide.md)

When finished, stop the server from the same terminal. The temporary directory retains your notes and versions.  
体验结束后，在同一个终端停止服务。批注和版本会保留在临时目录中。

```sh
node scripts/c2i.mjs workbench stop "$workbench_root"
```

## Conda checks · Conda 自检

The optional Conda installer checks Pillow and NumPy raster operations, Matplotlib plotting, Rough.js and resvg geometry, and Chromium execution of p5.js, Three.js and p5.brush. The probes read back dimensions or pixels to verify those operations.  
可选 Conda 安装脚本检查 Pillow 和 NumPy 的栅格操作、Matplotlib 绘图、Rough.js 和 resvg 几何，以及 Chromium 中的 p5.js、Three.js 和 p5.brush。自检读取尺寸或像素来验证对应操作。[Python probe · Python 自检](../scripts/conda/probe.py) · [Browser probe · 浏览器自检](../scripts/conda/probe.mjs)
