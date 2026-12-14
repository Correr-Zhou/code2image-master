# Installation & setup · 安装与环境

## Install the local runtime · 安装本地运行时

The release includes the CLI and workbench JavaScript compiled from TypeScript. With Node.js 22 or later and npm, install the locked production dependencies from the repository root.  
发布包已经包含由 TypeScript 编译生成的 CLI 和工作台 JavaScript。使用 Node.js 22 或更高版本和 npm，在仓库根目录安装锁定的运行依赖。

```sh
npm --prefix runtime ci --omit=dev
node scripts/c2i.mjs styles show graphite
```

The README has separate instructions for agent-assisted and manual installation. When using the Codex GitHub Skill installer directly, select the full release with `--path . --name code2image-master --method download` and run the commands above in the installed directory.  
README 分别提供 Agent 安装和手动安装的入口。直接使用 Codex 的 GitHub Skill 安装器时，传入 `--path . --name code2image-master --method download` 获取完整发布包，再在安装目录执行上面的命令。[Installation options · 安装方式](../README.md#install--安装)

If a discovery symlink still points to the former nested Skill directory, recreate it with the repository root as the target. To rebuild after editing runtime source, follow the runtime README.  
如果已有的 Skill 链接指向旧的嵌套目录，请将它重新指向仓库根目录。修改运行时源码后，可以按运行时文档重新构建。[Runtime · 运行时](../runtime/README.md#prepare-the-local-runtime)

## Reuse an existing toolchain · 复用已有工具

For a project with an environment declaration, pass the project directory to `doctor` to check its declared dependencies or `prepare` to reuse or install them. For a standalone script, pass its environment declaration and add `--profile <id>`. Use `render` to run a runtime project and `check` to verify its latest successful run.  
如果作品声明了运行环境，将作品目录传给 `doctor` 检查依赖，或传给 `prepare` 复用或安装依赖。独立脚本可直接传入环境声明，再加 `--profile <id>` 选择配置。用 `render` 运行作品，用 `check` 验证最近一次成功的结果。

Use `--python`, `--browser` or `--node` to select a compatible executable. Runtime Python nodes require Python 3.10 or later. Browser nodes require Chromium compatible with the pinned `playwright-core`. A native script can reuse the interpreter or package directory reported by `prepare`.  
通过 `--python`、`--browser` 或 `--node` 选择兼容的程序。运行时的 Python 节点需要 Python 3.10 或更高版本。浏览器节点需要与锁定版本的 `playwright-core` 兼容的 Chromium。独立脚本可以复用 `prepare` 返回的解释器或包目录。

To run a showcase artwork from its native source, follow the artwork's own setup and rerun commands. The walkthroughs cover a Python virtual environment for *Borrowed Hands* and npm with Python for *The Dandelion Takes Off*.  
要从原生源码复跑作品，请按该作品的环境与复跑说明操作。运行示例演示如何用 Python 虚拟环境复跑《借来的手》，以及如何用 npm 和 Python 复跑《蒲公英起飞了》。[Execution examples · 运行示例](execution-examples.md) · [Environment contract · 环境声明](environment-contract.md)

## Optional Conda setup · 可选 Conda 环境

On macOS or Linux, use the Conda installer to prepare a separate environment with common drawing tools. It needs Python 3 and an existing Conda installation, and creates a new private environment with Node, Python, drawing libraries, basic Chinese and English fonts, and a copy of the runtime. Replace `/path/to/chromium` with your Chromium executable. To preview the install, run just the Python command with `--dry-run`.  
在 macOS 或 Linux 上，可以用 Conda 提前装好常用绘图工具。脚本需要 Python 3 和已有的 Conda，会创建一个独立环境，装入 Node、Python、绘图库、中英基础字体和一份运行时。请将 `/path/to/chromium` 换成你已有的 Chromium 路径。只想预览时，单独运行 Python 命令并加上 `--dry-run`。

```sh
python3 scripts/install-conda.py --prefix "$PWD/.code2image/full"   --conda conda --browser /path/to/chromium
conda activate "$PWD/.code2image/full"
node "$CONDA_PREFIX/code2image/scripts/c2i.mjs" styles show graphite
```

Use the launcher inside `$CONDA_PREFIX/code2image/` to run the copy installed by Conda. To register that copy as a Skill, use `$CONDA_PREFIX/code2image` as the symlink target in the README. If you already set up the runtime in the repository, you can also use its launcher after activating Conda in the same terminal. Activation sets `CODE2IMAGE_BUNDLE` so the runtime can check and reuse compatible dependencies for artwork with a declared environment.  
用 `$CONDA_PREFIX/code2image/` 下的启动脚本运行 Conda 装好的那份工具。如果要把这份工具注册为 Skill，按 README 建立符号链接，目标指向 `$CONDA_PREFIX/code2image`。如果原仓库的运行依赖已经装好，在同一个终端激活 Conda 后也可以继续使用原仓库的启动脚本。激活时会设置 `CODE2IMAGE_BUNDLE`，运行时便可为声明了环境的作品检查并复用兼容依赖。

If you want the installer to download Chromium, use `--allow-large chromium` in place of `--browser /path/to/chromium`. Keep the Conda environment at its original path. Prepare external programs such as Blender and TeX when a project calls for them.  
需要由脚本下载 Chromium 时，用 `--allow-large chromium` 替换 `--browser /path/to/chromium`。安装后请保留 Conda 环境的位置。Blender、TeX 等外部程序按作品需求另行准备。

[Runtime usage · 运行命令](../runtime/README.md) · [Font resources · 字体资源](../fonts/README.md)
