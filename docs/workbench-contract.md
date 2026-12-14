# Workbench contract · 工作台约定

The optional single-artwork workbench uses HTML, CSS, JavaScript modules and the local Node.js runtime. It starts on demand on a loopback port. Install the runtime dependencies with Node.js 22 or later and npm. The default browser compositor needs a compatible Chromium to render updated versions.  
可选工作台用 HTML、CSS、JavaScript 模块和本地 Node.js 运行时处理单幅作品，按需在回环端口启动。使用 Node.js 22 或更高版本和 npm 安装运行时依赖。默认浏览器合成器需要兼容的 Chromium 才能渲染更新版本。[Installation · 安装](installation.md) · [Runtime usage · 运行命令](../runtime/README.md)

## Open a showcase artwork · 打开示例作品

Follow the Showcase walkthrough to register and open a PNG, then use the guide to edit, review and export artwork in the browser.  
按 Showcase 示例登记并打开 PNG，再按指南在浏览器中编辑、评审和导出作品。[Showcase walkthrough · 示例操作](execution-examples.md#how-much-evidence-fits--多少证据才够) · [Workbench guide · 工作台使用指南](workbench-guide.md)

## Entry points · 命令入口

```text
code2image workbench init <root> (--image <relative-png> | --target <project-export>)
code2image workbench inspect <root> --json
code2image workbench open <root> --lang zh|en [--port N] --json
code2image workbench serve <root> --lang zh|en
code2image workbench status <root> --json
code2image workbench stop <root>
code2image workbench patch <root> --file <patch.json>
code2image workbench render <root> --browser <chromium> --python <python>
code2image workbench feedback <root> --pending --json
code2image workbench handled <root> --ids <id1,id2> --version <rendered-id>
code2image workbench export <root> --version <rendered-id> --format png|source --to <new-path>
```

Use `node scripts/c2i.mjs workbench ...` from the release root or the directory where the Skill was installed. The `open`, `serve` and `render` commands accept `--node`, `--python`, `--browser`, `--timeout-ms`, `--cache-root`, `--program name=path` and `--adapter backend=module`. The foreground `serve` command shows startup logs. The `open` command launches or reuses an authenticated instance and returns its URL. The page removes the authentication token from the URL fragment after reading it. Portable exports and feedback omit the token.  
在发布根目录或 Skill 安装目录中运行 `node scripts/c2i.mjs workbench ...`。`open`、`serve` 和 `render` 支持 `--node`、`--python`、`--browser`、`--timeout-ms`、`--cache-root`、`--program name=path` 和 `--adapter backend=module`。前台运行的 `serve` 显示启动日志。`open` 启动或复用需要认证的实例并返回其 URL。页面读取 URL 片段中的认证令牌后会移除它。便携导出和反馈均省略令牌。

On a remote machine, forward the returned loopback port over your existing SSH connection with `ssh -L <local-port>:127.0.0.1:<remote-port> <host>`. Open `http://127.0.0.1:<local-port>` with the same path, query and fragment. Keep the service private on loopback. The `stop` command closes only the verified session for the artwork and its owned tasks.  
在远程机器上运行时，用现有的 SSH 连接转发返回的回环端口，命令是 `ssh -L <local-port>:127.0.0.1:<remote-port> <host>`。访问 `http://127.0.0.1:<local-port>`，保留原 URL 的路径、查询参数和片段。服务应留在回环地址上。`stop` 只关闭经验证属于该作品的会话及其任务。

## Registration · 登记

The `workbench.json` file contains `schemaVersion: 1`, `id`, `title`, `canvas`, `renderer`, `compositor`, `editsFile`, `bindings`, `fonts` and `assets`. The `workbench.edits.json` file stores managed layers. Drawing parameters stay in their original JSON files. The `.workbench` directory holds immutable assets, bases, versions, execution logs, notes and the local session. Source delivery excludes machine links, authentication and caches.  
`workbench.json` 包含 `schemaVersion: 1`、`id`、`title`、`canvas`、`renderer`、`compositor`、`editsFile`、`bindings`、`fonts` 和 `assets`。`workbench.edits.json` 保存工作台管理的图层。绘图参数仍保存在原 JSON 文件中。`.workbench` 目录存放不可变的素材、底图与版本，以及运行日志、批注和本地会话。交付源码时会排除指向本机的链接、认证信息和缓存。

Renderer kinds are `project`, `native` and `image`. Project and native roots are relative to the artwork directory, with `.` referring to the directory itself. A project target names a real export. The preview expects a decoded PNG that matches the declared canvas size. The `image` renderer declares an existing PNG and leaves generator sources and drawing bindings empty.  
渲染器类型有 `project`、`native` 和 `image`。前两种的根目录相对于作品目录，`.` 表示作品目录本身。`project` 的目标必须是实际存在的导出项。预览需要能够解码且尺寸符合声明画布的 PNG。`image` 渲染器声明一张现有 PNG，生成器源码和绘图参数绑定留空。

A native renderer declares `program`, `args`, `sources`, `paramsFile`, `outputs` and `preview`. The logical program name resolves through `--program` or the Node.js and Python host options. The preview names one `outputs` key. Output paths are relative to a dedicated execution directory. The runtime substitutes only whole arguments `{params}`, `{outputDir}` and `{output:<declared-name>}`. It passes other arguments literally and runs the program directly. Include all scripts, dependencies and inputs in `sources`. An optional `environment` declares `file` and `profile`. An optional `initialImage` opens an existing PNG before the script runs. It serves as an observation baseline with an unverified source relationship. The first requested update regenerates the base.  
原生渲染器声明 `program`、`args`、`sources`、`paramsFile`、`outputs` 和 `preview`。逻辑程序名由 `--program` 或 Node.js、Python 的宿主选项解析。`preview` 指向 `outputs` 中的一个键。输出路径相对于专用运行目录。运行时仅替换作为完整参数传入的 `{params}`、`{outputDir}` 和 `{output:<declared-name>}`，其他参数按原值直接传给程序。将所有脚本、依赖和输入文件都列入 `sources`，也可用 `environment` 声明 `file` 和 `profile`。可选的 `initialImage` 让工作台在脚本运行前就能打开现有 PNG，作为尚未核验源码关系的查看底图。第一次请求更新时会重新生成底图。

Register each layer supplied by the author in its original order, preserving its identity and supported geometry. Use assets of the form `{kind:"native-output", output:"declared-output-key", initialImage:"optional-delivered-layer.png"}` for images produced by a native renderer. When an update runs the native renderer, it captures these assets from that run's immutable output directory and preserves layer placement edits. The optional `initialImage` supports immediate viewing. A fixed transparent base can sit below all movable author layers. Treat multiple formats of the same layer as alternate representations of that layer.  
按作者交付的顺序登记每个图层，保留每层的标识和支持的几何属性。原生渲染器生成的图像素材使用 `{kind:"native-output", output:"declared-output-key", initialImage:"optional-delivered-layer.png"}`。更新触发原生渲染时，从本次运行的不可变输出目录获取素材，并保留对图层位置和尺寸的编辑。可用 `initialImage` 立即查看。所有可移动图层下方可以放置固定的透明底图。同一图层的多种格式属于该图层的不同表示。

Bindings declare an ID, a bilingual label, a relative file path, a JSON Pointer, a type (`text`, `number`, `color`, `boolean` or `enum`), and optional bounds or choices. The workbench rejects unsafe pointers and undeclared writes. The drawing tool applies registered parameter changes when the user updates the preview.  
绑定声明 ID、双语标签、相对文件路径、JSON Pointer、类型（`text`、`number`、`color`、`boolean` 或 `enum`），以及可选的数值范围或选项。工作台拒绝不安全的指针和未经声明的写入。用户更新预览时，绘图工具应用已登记的参数改动。

Font entries declare `id`, `family`, `file`, `licenseFile`, `sourceFile`, `sha256` and `licenseSha256`. Initialization copies the bundled Chinese and English basic fonts. Prepare other fonts with the font helper and register them. Text composition checks glyph coverage and actual `FontFace` loading. Complex shaping falls outside those checks.  
字体条目声明 `id`、`family`、`file`、`licenseFile`、`sourceFile`、`sha256` 和 `licenseSha256`。初始化时复制随包提供的中英基础字体。其他字体可用字体工具准备并登记。文字合成会检查字形覆盖和实际的 `FontFace` 加载。复杂文字塑形不在这些检查范围内。[Font resources · 字体资源](../fonts/README.md)

## Editing and source ownership · 编辑与源文件

The first layer is a locked base image. Separate image assets expose only explicitly enabled `x`, `y`, `width` and `height` edits. Plain text layers retain a stable ID, `text`, `fontIds`, `fontSize`, `lineHeight`, `letterSpacing`, `color`, `align`, `direction`, `lang` and a pixel box. Only managed text layers can be added or removed. To edit pixels or individual paths inside an image layer, use its native source.  
第一层是锁定的底图。单独登记的图像素材仅开放明确启用的 `x`、`y`、`width` 和 `height` 修改。纯文本图层保留稳定的 ID、`text`、`fontIds`、`fontSize`、`lineHeight`、`letterSpacing`、`color`、`align`、`direction`、`lang`，以及以像素计的位置和尺寸。只有受工作台管理的文本图层可以新增或删除。修改图像内部的像素或路径时，请使用原生源码。

The browser displays text and geometry changes immediately using the same scene module as headless composition. Autosave writes only to the authoritative JSON file. Saving drawing parameters records them for the next preview update. An update freezes the inputs, runs any necessary drawing, composes the managed layers and publishes a checked immutable version. A failure or cancellation preserves the previous version and saved edits. Changes made during the run remain pending.  
浏览器与无界面合成共用同一个场景模块，即时显示文字和几何属性的改动。自动保存只写入对应的权威 JSON 文件。保存绘图参数会将其留待下一次预览更新。更新时锁定本次输入，按需执行绘图，然后合成受管理的图层，发布经过检查且不可变的版本。失败或取消时会保留前一个版本和已保存的改动。运行期间做出的改动留待下次更新。

Register original text as an independent text layer only when the renderer supplies a text-free base or separates the text output. An embedded title can be exposed as a drawing parameter that regenerates the image. To replace such text accurately, regenerate the underlying image from source.  
只有当渲染器能提供无字底图或单独输出文字时，才能将原文字登记为独立文本图层。已经绘制到图像里的标题可以作为绘图参数开放，更新时重新生成图像。准确替换这类文字需要从源码重新生成底图。

The default compositor is `browser`. A tool restriction such as “only Python” requires a registered native compositor with `root`, `program`, `args` and `sources`. It receives `{scene}` as a whole argument containing JSON with `scene` and `assetFiles`, accepts `{outputDir}` and writes `artwork.png`. Composition uses the user's selected tool throughout.  
默认合成器是 `browser`。如果用户要求「只用 Python」等限制，就需要登记原生合成器的 `root`、`program`、`args` 和 `sources`。合成器接收作为完整参数传入的 `{scene}`，其 JSON 包含 `scene` 和 `assetFiles`，并接收 `{outputDir}`，输出 `artwork.png`。合成过程始终使用用户指定的工具。

## Notes and version delivery · 批注与版本交付

Point and rectangle notes use normalized coordinates from 0 to 1 and retain the image dimensions. Draft text stays in the current tab. A note becomes feedback when explicitly saved. Each saved note captures the visible base and saved text in a review PNG. Pending drawing parameters apply at the next preview update. Opening an old note restores its original view. The feedback command reports snapshot paths. The handled command records the actual new rendered version, and user approval is a separate step.  
点选和框选批注使用 0 到 1 的归一化坐标，并记录图像尺寸。草稿留在当前标签页，明确保存后才会成为反馈。每条已保存的批注把当时显示的底图与已保存文字固定为供审阅的 PNG。待应用的绘图参数要等到下一次更新预览才生效。打开旧批注会恢复当时的画面。反馈命令返回快照路径。标为已处理时记录实际渲染的新版本，用户验收是独立步骤。

The user copies a short handoff and returns to the agent conversation to continue. The agent passes `zh` for a Chinese conversation and `en` otherwise. The page defaults to `en`. Manually selected language and theme survive a refresh in the same tab. Language selection applies only to the interface.  
用户复制简短的交接信息，回到 agent 会话继续处理。中文会话由 agent 指定 `zh`，其他会话指定 `en`，页面默认使用 `en`。手动选择的语言和主题在当前标签页刷新后保留。语言选择只影响界面。

PNG and source exports require an exact rendered version. The CLI writes a source export to a new directory and the browser downloads `source.zip`. A source bundle includes captured generator declarations, original native outputs, the selected edits, fonts and licenses, the final PNG, relative provenance and `RERUN.md`. It can reopen the retained image before regeneration. In an image-only bundle the PNG is the original source asset. The final PNG contains the composed layers and the source bundle retains the managed text data. A native format may omit independently composed text.  
导出 PNG 和源码包都必须指定确切的已渲染版本。CLI 将源码包写入新目录，浏览器下载 `source.zip`。源码包包含已捕获的生成器声明、原生输出、选定版本的改动、字体及许可证、最终 PNG、相对路径形式的来源记录和 `RERUN.md`。重新生成前可以先打开包里保留的图像。纯图像模式的源码包以 PNG 为原始素材。最终 PNG 包含合成后的图层，源码包保留工作台管理的文本数据。原生格式可能省略独立合成的文字。
