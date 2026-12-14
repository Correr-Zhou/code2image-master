# Runtime contract · 运行时契约

The TypeScript types in `runtime/src/contract.ts` define the file protocol. This document describes its operational meaning. The runtime coordinates native artwork code through files; it does not define shapes, brush semantics or a universal editable scene.  
`runtime/src/contract.ts` 中的 TypeScript 类型定义了文件协议。运行时通过文件协调原生绘制代码，形状、笔刷语义和场景的编辑方式由作品源码决定。

For a shipped native workflow, see how *The Umbrella Crossing* regenerates its editable SVG and rasterizes it to PNG with its own scripts. Follow the artwork's own rerun instructions. [The Umbrella Crossing](../examples/the-umbrella-crossing/README.md)  
《雨伞过街》通过自身脚本重新生成可编辑 SVG，并将其栅格化为 PNG。复跑时请使用作品页中的命令。 [雨伞过街](../examples/the-umbrella-crossing/README.md)

## Project declarations · 项目声明

An artwork root contains `project.json`, the file named by `paramsFile`, explicit source and input files, and dependency declarations. The following block shows the manifest syntax.  
作品根目录包含 `project.json`、`paramsFile` 指定的文件、明确列出的源文件和输入文件，以及依赖声明。清单字段和 JSON 写法见下面的代码块。

```json
{
  "schemaVersion": 1,
  "canvas": {"width": 32, "height": 24, "colorSpace": "srgb", "alpha": "straight"},
  "paramsFile": "params.json",
  "dependencies": [],
  "nodes": [{
    "id": "draw", "backend": "node", "entry": "src/draw.mjs",
    "sources": ["src/draw.mjs"], "paramKeys": ["title"],
    "inputs": {},
    "outputs": {"image": {"mediaType": "image/svg+xml", "width": 32, "height": 24}},
    "options": {}
  }],
  "exports": {"art.svg": {"node": "draw", "output": "image"}}
}
```

The canvas uses positive integer pixels, sRGB and straight alpha. Node IDs, top-level parameter keys and input/output names match `[A-Za-z0-9_-]+`. Backend identifiers are strings managed by `BackendRegistry`; The CLI registers `node`, `python` and `browser`. `sources` lists exact files and includes `entry`. `paramKeys` selects top-level parameters supplied to that node. Inputs are either `{file: "relative/path"}` or `{node,output}` references. Outputs declare a media type and optional positive integer dimensions. `dependencies` lists files such as package/lock/requirements manifests, not installed environments. Export names are relative paths below the bundle's `exports/` directory.  
画布的宽高为正整数像素，颜色空间为 sRGB，透明度采用非预乘 Alpha。节点 ID、顶层参数键名、输入和输出名称均须匹配 `[A-Za-z0-9_-]+`。后端 ID 是由 `BackendRegistry` 管理的字符串，CLI 注册了 `node`、`python` 和 `browser`。`sources` 精确列出源文件，并包含 `entry`。`paramKeys` 决定向该节点传入哪些顶层参数。输入采用 `{file: "relative/path"}` 或 `{node,output}` 引用。输出声明媒体类型，可选填正整数宽高。`dependencies` 列出包清单、锁文件或 requirements 文件等依赖声明。导出名称是交付包 `exports/` 目录下的相对路径。

File paths are literal relative POSIX paths: no absolute/drive paths, backslashes, empty components, dot/parent traversal or globs. Files must be regular and remain inside the project after symlink resolution. URL decoding occurs only at the browser HTTP boundary. Every node, reference and cycle is validated before selected environments are probed. Execution selects the dependency closure of requested export names, in topological order, serially. A backend omitted from that closure is not probed.  
文件路径为字面量相对 POSIX 路径。绝对路径、盘符路径、反斜杠、空路径段、`.`、`..` 和通配模式均无效。目标须为普通文件，解析符号链接后仍须位于项目内。仅浏览器 HTTP 边界执行 URL 解码。在探测所选环境之前，运行时校验所有节点和引用，并检查是否有环。执行范围为所请求导出项的依赖闭包，按拓扑顺序串行运行，仅探测该范围内的后端。

## Node and Python process protocol · Node 和 Python 进程协议

The adapter invokes an interpreter directly without a shell:  
适配器直接调用解释器，参数依次为 `<entry>`、`<request.json>` 和 `<response.json>`，无需 shell。

```text
<interpreter> <entry> <request.json> <response.json>
```

The process runs in a private source snapshot directory. Request version 1 contains `nodeId`, `canvas`, selected `params`, `inputs`, and absolute `outputDir`. Each input carries a path and SHA-256, and artifact inputs also carry media type, measured dimensions and any handoff metadata. Worker requests contain local execution paths; they are never portable artwork declarations. Node package resolution uses a prepared project dependency installation through a machine link added after snapshot capture. Python environment selection preserves virtual environment executable symlinks.  
工作进程在私有源文件快照目录中运行。版本 1 的请求包含 `nodeId`、`canvas`、选中的 `params`、`inputs` 和绝对 `outputDir`。每个输入包含路径和 SHA-256，产物输入还包含媒体类型、实测尺寸以及交接元数据。工作进程请求中的本地执行路径仅用于该次执行。Node 通过快照生成后添加的本机链接解析已准备好的项目依赖。选择 Python 环境时保留虚拟环境的可执行文件符号链接。

The worker writes outputs inside `outputDir`, then writes a response file:  
工作进程先将产物写到 `outputDir`，再写响应文件。响应字段及格式见下面的代码块。

```json
{
  "protocolVersion": 1,
  "artifacts": {"image": {"path": "art.svg", "mediaType": "image/svg+xml"}},
  "diagnostics": []
}
```

The artifact map must exactly match declared output names. Each artifact path is relative to `outputDir`. Optional metadata includes `role`, four-number `viewBox`, six-number `transform`, `editable` and `losses` string arrays. Use native local coordinates for a viewBox `[x,y,width,height]`; the conventional affine transform `[a,b,c,d,e,f]` maps `(x,y)` to `(a*x+c*y+e,b*x+d*y+f)`. Authors and native compositors own that mapping. The runtime validates finite numeric arrays and preserves them as handoff metadata; it does not transform pixels or perform composition. `diagnostics` is a string array. stdout/stderr are logs, never response JSON. The adapter owns the direct child, applies a default 60-second timeout, and terminates it on timeout/abort with a bounded SIGTERM→SIGKILL escalation. Workers must finish their work before returning and must not leave independent background jobs. Native artwork code is trusted; file containment is not a process sandbox.  
`artifacts` 的键须和声明的输出名称完全一致。每个产物路径均相对于 `outputDir`。可选元数据包括 `role`、四个数字组成的 `viewBox`、六个数字组成的 `transform`，以及两个字符串数组 `editable` 和 `losses`。`viewBox` 采用原生局部坐标 `[x,y,width,height]`。常规仿射变换 `[a,b,c,d,e,f]` 将 `(x,y)` 映射到 `(a*x+c*y+e,b*x+d*y+f)`，由作者和原生合成程序应用。运行时检查数组中的数字为有限值，并保留这些交接元数据。`diagnostics` 为字符串数组。标准输出与标准错误写入日志，响应 JSON 经单独文件传递。适配器管理直接子进程，默认超时为 60 秒。超时或取消时先发 SIGTERM，等待时间有限，再升级到 SIGKILL。工作进程须在返回前完成所有工作和后台任务。原生作品代码以可信代码执行，文件边界用于路径校验。

Interpreter probes require Node 22+ or Python 3.10+, record observed executable/version/platform/architecture and hashes of dependency declarations, and respect explicit overrides. A declaration hash identifies intended dependencies; it does not attest the actual installed native binaries.  
解释器探测要求 Node 22+ 或 Python 3.10+，记录实测的可执行文件、版本、平台和架构，以及依赖声明哈希，并遵循显式解释器选择。声明哈希用于识别预期依赖，已安装原生二进制文件的内容需另行验证。

## Browser protocol and loading evidence · 浏览器协议和加载证据

A browser node uses an HTML entry and exactly one `image` output of media type `image/png`. Its `options.selector` must identify one visible element exactly matching canvas dimensions. Optional `options.fonts` is an array of `{css,text}` required font declarations. Optional `options.packageFiles` maps relative vendor aliases to explicit files inside the prepared project's `node_modules/` tree; their package version and byte hashes are recorded, without copying installations into the bundle.  
浏览器节点采用 HTML 入口，须恰有一个名为 `image`、媒体类型为 `image/png` 的输出。`options.selector` 须选中一个可见元素，且其尺寸与画布一致。可选的 `options.fonts` 以 `{css,text}` 数组声明必要字体。可选的 `options.packageFiles` 将相对资源别名映射到已准备好的项目 `node_modules/` 中的明确文件。运行时记录包版本和字节哈希，交付包省略已安装的依赖目录。

Before page scripts run, `window.code2image` is initialized to `{request, ready: false, error: null}`. The request contains version/node/canvas/params/inputs with local served input URLs and no `outputDir`. Artwork code draws and freezes its intended frame, then sets `code2image.ready = true`; it may set a non-null `code2image.error` to fail explicitly. The runtime waits for ready, `document.fonts.ready`, image decoding and two animation frames. It does not fast-forward artwork animations. It checks the selector's dimensions and captures it at `deviceScaleFactor: 1`, CSS pixel scale, sRGB and transparent background where supported.  
在页面脚本运行前，`window.code2image` 初始化为 `{request, ready: false, error: null}`。请求包含版本、节点、画布、参数和输入；其中输入路径为本地服务 URL，且请求省略 `outputDir`。作品代码画好并固定目标帧后设置 `code2image.ready = true`，也可将 `code2image.error` 设为非空值以报告失败。运行时等待就绪信号、`document.fonts.ready`、图片解码和两次动画帧，动画进度由作品代码控制。随后校验选中元素的尺寸，使用 `deviceScaleFactor: 1`、CSS 像素尺度和 sRGB 截图，在支持时保留透明背景。

Required fonts must refer to explicitly registered `FontFace`/`@font-face` families. A positive `FontFaceSet.check` can come from fallback; passing requires actually loaded explicit faces. Generic/system fonts may be used without a required font declaration. Loading evidence never proves individual glyph coverage or fallback-free text, so glyph coverage remains `not-measured`. Font state, ready/image/resource checks, browser version, launch arguments, graphics renderer, viewport and vendor package evidence are observations of that run. A later `check` reports them as saved evidence and launches no browser.  
必要字体必须引用通过 `FontFace` 或 `@font-face` 明确注册的字体族。回退字体也可能让 `FontFaceSet.check` 返回真，因此以明确注册的字体已实际加载为准。通用或系统字体可直接使用。字体加载证据无法确认单个字形覆盖或文本是否发生字体回退，字形覆盖记作 `not-measured`。字体状态、就绪信号、图片和资源检查、浏览器版本、启动参数、图形渲染器、视口和依赖包证据，都来自当次运行。后续运行 `check` 时直接读取这些历史记录。

The local server serves declared snapshot files, input artifacts and explicit vendor routes. External HTTP(S), WebSocket connections, cross-origin requests, traversal and unexpected files are blocked. Data/blob resources may still contain bitmap images. SVG or HTML source retention does not imply pure vectors or mouse-editable layers.  
本地服务器仅提供已声明的快照文件、输入产物和显式依赖资源路由。外部 HTTP(S)、WebSocket 连接、跨域请求、路径遍历和意外文件均被阻断。data 或 blob 资源仍可能包含位图，是否由纯矢量构成、是否具有可用鼠标编辑的图层，取决于 SVG 或 HTML 的实际内容。

## Validation, records and successful publication · 验证、记录和发布成功结果

Artifact checks read actual bytes. PNG decoding verifies signature/CRC and dimensions. SVG XML must have a single readable SVG root with positive dimensions or a valid viewBox; unsupported units fail. JSON must parse. Unknown native formats are retained with deep-format and unobservable dimension checks marked `not-measured`. File checks do not attest semantic object/text content, text overflow or artistic quality.  
产物检查读取实际字节。PNG 解码验证文件签名、CRC 和尺寸。SVG XML 须有一个可读取的 SVG 根元素，并提供正数尺寸或有效 `viewBox`。不支持的尺寸单位将导致失败。JSON 须能解析。未知的原生格式可保留，其中深入的格式检查以及无法观察到的尺寸记作 `not-measured`。文件检查的范围限于可验证的文件属性，语义对象、文本内容、溢出情况和艺术质量需要分别判断。

Each `generated/runs/<runId>/` contains `snapshot/`, `nodes/<id>/` request/response/output/log files and `record.json`. Generated `RunRecord` schema 1 records runtime version/executing-tree hash, source digest, elapsed time, per-node rendered/cached/failed status, selected parameters, environment/runtime evidence, artifact hashes/dimensions/metadata, checks, export mappings and an optional structured error. Artifact, export and log paths are relative to the run directory. Snapshot digest hashes only explicit declarations and excludes the subsequently attached machine dependency link.  
每个 `generated/runs/<runId>/` 包含 `snapshot/`、`nodes/<id>/` 下的请求、响应、输出和日志，以及 `record.json`。生成的 `RunRecord` 使用 schema 1，保存运行时版本和执行树哈希、源摘要、耗时、各节点的渲染／缓存命中／失败状态、所选参数、环境和运行时证据、产物哈希／尺寸／元数据、检查结果、导出映射以及可选结构化错误。产物、导出和日志路径均相对于运行目录。快照摘要只覆盖显式声明的文件，之后附加的本机依赖链接在摘要范围之外。

`generated/latest.json` contains a run ID and is replaced atomically only after a complete successful run, all exported artifacts and persisted record pass verification. Partial-target runs are diagnostic runs and do not replace latest. Failures retain logs/intermediates and preserve the previous successful latest. Readers recheck artifacts against the saved snapshot and hash/dimension records. CLI check/export additionally verify the actual declared snapshot bytes against `sourceDigest`, so unrendered original edits and corrupted saved source cannot substitute for a successful version.  
`generated/latest.json` 保存运行 ID。只有一次完整运行成功、全部导出产物及落盘记录通过验证后，运行时才会原子替换它。指定部分目标的运行作为诊断记录保留。失败时保留日志和中间文件，继续以先前的完整成功运行作为最新结果。读取方按保存的快照及哈希、尺寸记录复核产物。CLI 的 `check` 和 `export` 还会按 `sourceDigest` 校验已保存快照内的声明文件字节，确保交付来自原验证通过的版本。

The project uses an exclusive `generated/render.lock`. Normal completion/failure removes its own lock. A crash can leave a lock; inspect its recorded PID, host context and active jobs manually before removing it. The runtime does not guess that a lock is stale and steal it.  
项目通过 `generated/render.lock` 互斥运行。正常结束和失败都会释放本次运行持有的锁。发生崩溃时可能留下锁，应核对锁中记录的 PID、所属主机环境及仍在运行的任务，再手动移除。运行时要求对残留锁作人工判断。

## Opt-in cache · 按需启用缓存

Cache defaults off. Reuse requires the run's `cache: true`, the node's `{cache: {deterministic: true}}`, and an adapter with `cacheEligible: true`. Keys include node declarations, source and dependency declaration hashes, selected parameters, upstream content/metadata hashes, canvas and backend/runtime identities. Absolute run paths do not enter input content keys. Cached files are copied privately and revalidated by hash, expected output names, media types and dimensions. Damaged/missing cache entries rerender; cache setup/storage failure may disable caching without failing valid artwork execution.  
缓存默认关闭。复用缓存要求本次运行设置 `cache: true`、节点声明 `{cache: {deterministic: true}}`，且适配器声明 `cacheEligible: true`。缓存键包含节点声明、源码和依赖声明哈希、所选参数、上游内容和元数据哈希、画布、后端及运行时标识。输入内容键独立于本次运行的绝对路径。运行时将缓存文件复制到本次运行的私有目录，并复核哈希、预期输出名称、媒体类型和尺寸。缓存条目损坏或缺失时重新绘制。缓存初始化或存储失败时可以停用缓存，作品仍可正常运行。

Current browser environments are ineligible because fonts, drivers and native rendering resources are not completely attested. Native nodes with declared third-party dependencies are conservatively ineligible until their actual environment contents can be verified. Determinism remains an author assertion; undeclared resources/native side effects cannot be inferred.  
当前浏览器环境无法完整验证字体、驱动和原生渲染资源，因此不支持绘制缓存。声明第三方依赖的原生节点须等到能够验证实际环境内容时才可参与缓存。确定性由作者声明，未声明的资源和原生副作用需要作者自行确认。

## Source bundle and CLI results · 源码交付包和 CLI 结果

Export copies `project.json`, the saved parameter file, declared sources/file inputs and dependency declaration files from the successful snapshot. Mapped exports are copied beneath `exports/`, including native outputs. It excludes installed dependencies, virtual environments, caches, generated state and machine symlinks. Explicit declarations in those excluded trees are rejected; the bundle reserves `exports/`, `records/` and `RERUN.md`. Files are assembled in a sibling temporary directory and verified by source digest, hashes and copied-artifact checks before final rename. Existing nonempty or symlink destinations are rejected.  
导出从成功快照复制 `project.json`、已保存的参数文件、已声明的源文件和文件输入与依赖声明。映射的产物（包括原生输出）复制到 `exports/` 下。交付包排除已安装依赖、虚拟环境、缓存、运行生成状态及本机符号链接，清单也不得声明这些目录中的内容。交付包保留 `exports/`、`records/` 和 `RERUN.md`。文件先在同级临时目录组装，再核验源码摘要、哈希和复制后的产物，最后重命名到目标路径。目标须为空目录或尚未创建，并且不能是符号链接。

`records/run.json` has `schemaVersion: 1` and `kind: "code2image-source-bundle"`. Its originating `runId`, `runtime`, `sourceDigest`, `sourceFiles` hashes, per-node environment/status/timing/parameters, historical `checks`, and `exports` objects describe the delivery. Each export includes its bundle-relative `path`, node/output identity, media type, hash, measured dimensions and native metadata. Original executable paths appear only in environment provenance; machine execution paths and local URLs are omitted from other evidence. This handoff record is not a generated `RunRecord`, executable state or latest pointer. Rerunning creates fresh `generated/` records. `RERUN.md` honestly requires obtaining/preparing the matching private local runtime, declared dependencies and new host selections; no published package or cross-system pixel identity is promised.  
`records/run.json` 的 `schemaVersion` 为 `1`，`kind` 为 `"code2image-source-bundle"`。它记录起始 `runId`、`runtime`、`sourceDigest`、`sourceFiles` 哈希、各节点的环境、状态、耗时、参数以及历史 `checks` 和 `exports`。每项导出包含包内相对 `path`、节点和输出标识、媒体类型、哈希、实测尺寸和原生元数据。原可执行文件路径仅保留在环境溯源信息，其他证据省略本机执行路径和本地 URL。此文件用于交接，复跑会在 `generated/` 中创建新的执行记录和状态。`RERUN.md` 要求准备与原运行匹配的私有本地运行时、声明的依赖，以及新主机上的环境选择。跨系统的像素一致性需要另行验证。

CLI `main(argv)` returns an exit code; the thin direct/symlink-safe ESM entry writes `process.exitCode`. Importing the CLI is inert. Help and parser expose the same inspect/render/check/export flags. `--browser-arg=--flag` accepts flag-shaped values; the spaced form requires a value that does not begin `--`. Repeated target/browser arguments are accepted; duplicate scalar flags, unknown flags, missing values and invalid timeout values are usage errors.  
CLI 的 `main(argv)` 返回退出码。支持直接执行及符号链接调用的轻量 ESM 入口会设置 `process.exitCode`，单独导入 CLI 时不触发执行。帮助与解析器提供一致的 inspect、render、check 和 export 参数。以 `--` 开头的浏览器参数值须使用 `--browser-arg=--flag` 形式。可重复传入目标或浏览器参数。重复的单值选项、未知选项、缺少参数值及无效超时时间均属于用法错误。

Text output is concise. JSON output is one schema-1 object containing `status`, optional `runId`, concise `artifacts`, node statuses/log paths, `recordPath`, or a structured error. It never includes worker stdout, SVG text or pixel arrays. Check additionally supplies current `checks`, `savedRunChecks`, `loadingEvidence` and an explicit `evidenceScope` separating current byte validation from original run observations.  
文本模式提供简洁结果。JSON 模式返回一个 schema 1 对象，包括 `status`、可选 `runId`、简要 `artifacts`、节点状态和日志路径、`recordPath` 或结构化错误。工作进程标准输出、SVG 正文和像素数组通过其他文件保留。`check` 还提供当前 `checks`、`savedRunChecks`、`loadingEvidence` 和明确的 `evidenceScope`，以说明哪些结果来自当前字节校验，哪些来自原运行记录。

## Error identifiers and exit codes · 错误标识和退出码

| Exit · 退出码 | Error or category · 错误或类别 | Meaning · 含义 |
| --- | --- | --- |
| 0 | success | Completed requested operation; partial render is retained without complete latest publication.<br>操作完成。部分渲染仅保留诊断运行结果。 |
| 1 | failed generated run | Worker, browser, artifact or publication failure; inspect the run record/logs.<br>工作进程、浏览器、产物或发布失败。请查看运行记录和日志。 |
| 1 | `INVALID_RUN_RECORD` | Successful pointer/record, source snapshot or artifact integrity failed.<br>成功运行指针、运行记录、源码快照或产物完整性校验失败。 |
| 1 | `BUNDLE_CHECK_FAILED`, `IO_ERROR` | Assembled bundle verification or operating-system I/O failed.<br>组装后的交付包验证失败，或发生操作系统 I/O 错误。 |
| 2 | `CLI_USAGE` | Invalid command/options/values.<br>命令、选项或参数值无效。 |
| 2 | `INVALID_PROJECT`, `INVALID_PATH`, `GRAPH_CYCLE` | Manifest/graph/files violate the contract before execution.<br>清单、依赖图或文件在执行前未通过校验。 |
| 2 | `UNKNOWN_BACKEND`, `DUPLICATE_BACKEND` | Backend registration/selection is invalid.<br>后端注册或选择无效。 |
| 2 | `ENVIRONMENT_UNAVAILABLE`, `BROWSER_OPTIONS` | Selected prepared environment or backend options are unavailable/invalid before execution.<br>执行前发现所选环境不可用或后端选项无效。 |
| 2 | `RUN_IN_PROGRESS`, `RUN_LOCK` | Exclusive render cannot begin.<br>无法取得渲染所需的互斥锁。 |
| 2 | `NO_SUCCESSFUL_RUN` | Check/export needs a complete saved success.<br>检查或导出需要已保存的完整成功运行。 |
| 2 | `DESTINATION_EXISTS`, `BUNDLE_LAYOUT` | Destination or declared source layout cannot be exported safely.<br>目标路径或已声明的源码布局无法安全导出。 |

Native execution errors include `WORKER_START`, `WORKER_EXIT`, `WORKER_RESPONSE`, `WORKER_TIMEOUT`, `WORKER_ABORTED` and `WORKER_LOG`; browser execution errors include readiness, resource, font, script, selector and screenshot failures. Once recorded as a failed run they return exit 1. CLI error messages keep the first bounded line; generated records and logs preserve detailed adapter diagnostics.  
原生执行错误包括 `WORKER_START`、`WORKER_EXIT`、`WORKER_RESPONSE`、`WORKER_TIMEOUT`、`WORKER_ABORTED` 和 `WORKER_LOG`。浏览器执行错误涉及就绪状态、资源、字体、脚本、选择器和截图。记为失败运行后退出码为 1。CLI 错误消息只显示经长度限制的第一行，生成的记录和日志保留更详细的适配器诊断。

Rendering relies on the declared runtimes and dependencies. The file contract describes outputs and does not infer glyph coverage, artistic quality, native editability, or cross-system pixel identity. These limits are recorded as evidence boundaries rather than successful measurements.  
渲染依赖所声明的运行时和依赖项。字形覆盖、艺术质量、原生可编辑性和跨系统像素一致性超出文件契约的验证范围，记录会注明相应的证据边界。
