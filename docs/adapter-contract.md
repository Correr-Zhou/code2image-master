# Explicit external drawing adapters · 显式注册外部绘制适配器

The `render` command accepts trusted local ESM modules. Its adapter flag has the following syntax.  
仅 `render` 命令接受可信的本地 ESM 模块。选项语法为 `code2image render <project> --adapter <backend-id>=<ESM-file> --json`。

```text
code2image render <project> --adapter <backend-id>=<ESM-file> --json
```

*The Lens Comes Apart* ships a native drawing script that compiles a C rasterizer with `cc` on each run. Its own source guide documents that host prerequisite and how to run the artwork directly. [The Lens Comes Apart](../examples/the-lens-comes-apart/source/README.md)  
《透镜散开之后》的原生绘制脚本每次运行时都会调用 `cc` 编译 C 栅格化程序。作品源码说明记录了这项主机要求及直接运行作品的方式。 [透镜散开之后](../examples/the-lens-comes-apart/source/README.md)

Repeat `--adapter id=file` for distinct IDs. Paths relative to the artwork root are supported, including paths containing spaces. IDs use letters, digits, `_` and `-`. Duplicate IDs and overrides of `node`, `python` or `browser` are usage errors. Only the selected export dependency closure requires its adapters; an unselected declaration is neither imported nor checked for existence. `catalog`, `inspect`, `doctor`, `prepare`, `check` and `export` do not import adapter modules. Environment preparation checks declared runtimes and packages; the adapter's render-time probe checks its own application prerequisites.  
可为不同 ID 重复指定 `--adapter id=file`。路径可以相对于作品根目录，也可以包含空格。ID 由字母、数字、`_` 和 `-` 组成。ID 重复或试图覆盖 `node`、`python`、`browser` 会导致用法错误。只导入并检查所选导出项依赖闭包中的适配器模块。`catalog`、`inspect`、`doctor`、`prepare`、`check` 和 `export` 均不导入适配器模块。环境准备验证声明的运行时和软件包，适配器在渲染时通过自己的探测检查应用前提条件。

The module's default export implements the existing `BackendAdapter` from `runtime/src/contract.ts`:  
模块的默认导出实现 `runtime/src/contract.ts` 中的 `BackendAdapter` 接口。JavaScript 对象的结构如下。

```js
export default {
  id: 'custom',
  async probe(host, project) {
    // Check the actual selected application/runtime, without drawing.
    return {
      backend: 'custom', adapterVersion: '1', fingerprint: 'application-identity',
      cacheEligible: false, evidence: { applicationVersion: 'observed-version' }
    };
  },
  async run(context) {
    // Execute native code using context.host, context.dependencyRoot and
    // context.node.entry. Read context.request / requestPath; write artifacts
    // beneath context.request.outputDir and retain native process logs.
    return {
      response: { protocolVersion: 1, artifacts: {}, diagnostics: [] },
      checks: [], evidence: {}
    };
  }
};
```

`probe` receives `HostConfig` and the loaded project, including its selected node order. `run` receives `AdapterContext`, with the source snapshot root, actual dependency root, selected node and parameters, file protocol paths, work directory, host selections, the node's actual `environment` from probe, and an `AbortSignal`. Read the contract for artifact metadata and check fields. This sketch omits drawing; a successful node must return its declared outputs. The runtime validates finite JSON values, environment identity fields, file protocol/artifact metadata, check statuses and evidence. It then checks output paths, bytes, formats and declared dimensions through the same core used by native adapters. Returned strings or shell command descriptions are never executed.  
`probe` 接收 `HostConfig` 和已加载的项目，其中包括所选节点顺序。`run` 接收 `AdapterContext`，内含源码快照根目录、实际依赖根目录、选中的节点和参数、文件协议路径、工作目录、主机设置、该节点探测得到的 `environment` 及 `AbortSignal`。产物元数据和检查字段见运行时契约。上面的代码块仅展示接口形状，成功的节点必须返回所有已声明的输出。运行时校验 JSON 值中的数字是否有限、环境标识字段、文件协议和产物元数据、检查状态与证据。输出路径、实际字节、格式和声明尺寸由内置适配器所用的同一套核心逻辑校验。返回的字符串及 shell 命令描述只作为数据处理。

The optional `context.environment` associates execution with the exact probe returned for that node, including legacy nodes sharing a probe and independently bound nodes with equal host settings. Direct programmatic proxy callers should pass the `EnvironmentInfo` returned by `probe`. Omitting it preserves an unambiguous single matching probe; multiple matching probes return `EXTERNAL_ADAPTER_CONTEXT` with an instruction to supply the selected environment instead of guessing a log association.  
可选的 `context.environment` 会将节点执行关联到该节点对应的确切探测结果，涵盖共享探测的原有节点，以及主机设置相同但分别绑定的节点。直接以编程方式调用代理时，应传入 `probe` 返回的 `EnvironmentInfo`。省略它时，仅可使用唯一匹配的探测结果。存在多个匹配时返回 `EXTERNAL_ADAPTER_CONTEXT`，要求调用方提供选定的环境以确定日志归属。

`createExternalAdapter(id, moduleFile)` returns a proxy without reading or importing the module. Probe and run each launch a fresh child host with operation request and response JSON files. Module globals do not persist between operations. The host checks the default export and matching ID, then calls `probe` or `run`; stdout/stderr never become the response protocol. Source builds use the runtime's local TypeScript loader; compiled builds launch the compiled ESM host. Drawing adapters remain ordinary ESM files.  
`createExternalAdapter(id, moduleFile)` 创建代理时暂不读取或导入模块。探测与执行分别启动新的子进程宿主，使用操作请求和响应 JSON 文件传递数据。模块的全局状态仅在单次操作中有效。宿主检查模块默认导出和 ID 是否匹配，然后调用 `probe` 或 `run`。标准输出与标准错误写入日志，协议响应使用单独文件。直接从源码运行时使用运行时的本地 TypeScript 加载器，构建产物则启动编译后的 ESM 宿主。绘制适配器使用普通 ESM 文件。

Probe import/output logs and operation files are retained under `generated/adapter-hosts/probe-*/`. Run import/output logs are retained in the node's `adapter-host.log`, beside `adapter-run-request.json` and `adapter-run-response.json`. Native worker logs belong in `worker.log`; the proxy appends references to the host and probe logs after the adapter finishes, so workers that open that file with truncation do not erase the references. The CLI returns the normal node log path and a single JSON object; failed early probes include their retained log path in the error.  
探测阶段的导入和输出日志以及操作文件保留在 `generated/adapter-hosts/probe-*/`。执行阶段的导入与输出日志保存为节点目录下的 `adapter-host.log`，与 `adapter-run-request.json` 和 `adapter-run-response.json` 同级。原生工作进程的日志写入 `worker.log`。适配器完成后，代理才把宿主与探测日志的引用追加到 `worker.log`，避免工作进程以截断模式打开此文件时覆盖引用。CLI 返回标准节点日志路径及单个 JSON 对象。若探测早期失败，错误包含已保留的日志路径。

The host process is owned by `runCommand`, using `shell:false`, a timeout and cancellation with process-group termination on POSIX. The host converts SIGTERM/SIGINT into the signal passed to `run`. An extension must observe that signal, stop and await its owned children, and avoid leaving independent background jobs. A child started in the host's process group is covered by host termination; detached children require explicit extension cleanup. `probe` has the configured host timeout; the unchanged `probe(host, project)` interface has no cancellation-signal argument. Extensions are trusted native code, and this host isolation is not a security sandbox.  
`runCommand` 管理宿主进程，以 `shell:false` 启动，支持超时和取消，并在 POSIX 上终止进程组。宿主收到 SIGTERM 或 SIGINT 时会触发传给 `run` 的信号。扩展须响应该信号，终止并等待自行启动的子进程。留在宿主进程组的子进程由宿主终止流程处理，脱离进程组的子进程由扩展显式清理。`probe(host, project)` 受宿主超时限制，该接口没有取消信号参数。扩展按可信原生代码执行，子进程宿主提供进程隔离。

Selected module real paths and SHA-256 values are included in environment evidence and the fingerprint, with separate runtime evidence for the actual run import path. The host rechecks the digest before importing, and the proxy rejects a changed module between probe and run. Explicitly declared project-local modules execute from the captured source tree. Other modules remain external runtime prerequisites. External adapters always have `cacheEligible:false`, even if their probe requests caching: a single module digest does not attest the imported dependency graph or deterministic drawing behavior. Environment preparation caches remain separate.  
所选模块的真实路径及 SHA-256 纳入环境证据和指纹，实际执行时的导入路径另记在运行时证据中。宿主在导入前重新检查摘要，若模块在探测到执行期间发生变化，代理会拒绝运行。在项目清单中明确列出的项目内模块从捕获的源码树执行，其余模块由本地环境另行提供。外部适配器始终为 `cacheEligible:false`，即使探测请求启用缓存，因为单个模块摘要无法验证完整的导入依赖图和绘制确定性。环境准备仍使用自己的缓存。

For source delivery, list project-local adapter code and its required local files explicitly in node `sources` or project `dependencies`. Only declared files enter the source snapshot and portable export. An undeclared file in the artwork directory, or any module outside it, is never automatically copied into a bundle. External application/runtime modules and their dependencies must be provided separately in matching versions.  
交付源码时，应在节点 `sources` 或项目 `dependencies` 中明确列出项目内适配器代码和所需的本地文件。源码快照和可移植导出包仅包含声明的文件。项目目录内未声明的文件及目录外的模块须另行提供。外部应用、运行时模块和其依赖须使用相匹配的版本。

Exported `RERUN.md` identifies each custom backend and asks the recipient to supply its new-location `--adapter id=path`. A declared adapter may use its new bundle-relative path. Machine paths in the handoff record are sanitized provenance, and old absolute adapter paths are never automatic rerun instructions. Changing the toolkit location or moving the bundle requires selecting the new paths explicitly.  
导出的 `RERUN.md` 列出每个自定义后端，接收方须使用 `--adapter id=path` 指定新位置。已声明的适配器可使用相对于新交付包的路径。交接记录中的本机路径是脱敏后的溯源信息。工具包换位置或移动交付包后，复跑时须显式选择新的路径。
