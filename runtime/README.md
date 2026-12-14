# Code2Image Master runtime

This private local runtime executes artwork projects written in native Node, Python and browser code. It validates their file dependency graph, retains successful source snapshots and native outputs, and exports a portable source bundle. Optional environment declarations prepare isolated npm/Python dependencies for the selected nodes.

## Prepare the local runtime

The release includes compiled JavaScript. With Node.js 22 or newer, install the production dependencies from this directory.

```sh
npm ci --omit=dev
node dist/cli.js --help
```

If you edit the TypeScript source or need to regenerate the release JavaScript, install the development dependencies with `npm ci`, then run `npm run build`.

You can run the built CLI by absolute path from any artwork directory, without a global install:

```sh
node /path/to/code2image-master/runtime/dist/cli.js inspect .
node /path/to/code2image-master/runtime/dist/cli.js render .
node /path/to/code2image-master/runtime/dist/cli.js check .
node /path/to/code2image-master/runtime/dist/cli.js export . --to '../portable artwork'
```

Use the included launcher, or link the local package to use its `code2image` command. When handing off an artwork, share the matching runtime and its lockfile. Run records identify the executing tree by its SHA-256.

Only selected nodes need their backend environment. A Node-only project needs no Python or Chromium. Python nodes need Python 3.10+ and their declared dependencies. Browser nodes need Chromium compatible with the pinned `playwright-core`; set `CODE2IMAGE_BROWSER` or pass `--browser` to reuse an existing installation. Projects without `environmentFile` retain the original detection-only behavior. Declared environments can install lightweight dependencies privately; Chromium downloads require explicit `--allow-large chromium` authorization. Artwork code is trusted native code and is not sandboxed by the runtime.

## Commands and output

```text
catalog search [query] [--limit N] [--catalog dir] [--json]
catalog show <id> [--catalog dir] [--json]
styles search [query] [--tool <technology-id>] [--limit N] [--json]
styles show <style-id> [--json]
inspect <project> [--json]
doctor <project> [preparation options] [--json]
prepare <project> [preparation options] [--json]
doctor|prepare <environment.json> --profile <id> [preparation options] [--json]
render <project> [--target <export-name>] [--cache] [--node <path>]
  [--python <path>] [--browser <path>] [--browser-arg <value>]
  [--timeout-ms <positive-number>] [preparation options] [--json]
check <project> [--json]
export <project> --to <new-or-empty-directory> [--json]
```

`styles` searches metadata from `catalog/styles/*.json` and defaults to five short results. Expand a single ID for its card, techniques and route details. Filtering by tool includes primary and support roles. Among equally strong text matches, the strongest matching route status takes precedence. A suggested route explains how to divide the drawing work. A verified route points to its example and evidence. Style status is recorded separately. `catalog` searches tool names and task keywords; its detail command reads the selected technical guide. Both searches are read-only.

`inspect` validates the complete manifest, graph, parameters and declared files, then lists nodes, inputs, exports and required backends. It launches no backend and can inspect custom backend identifiers. The CLI registers Node, Python and browser adapters for rendering; programmatic callers may extend the registry.

`render` uses all exports by default. Repeat `--target` to select exports and their dependency closure; a partial run is retained but does not replace the latest complete successful run. Cache defaults off. `--cache` also requires each node to declare determinism and its adapter to attest an eligible environment; browser nodes remain ineligible. A failed run keeps its record and logs, while the previous successful latest pointer remains intact.

`doctor` checks declared requirements read-only; `prepare` can install missing lightweight packages into an owned cache. Both accept runtime/target/timeout flags and `--cache-root <directory>`, `--base-python <interpreter>`, `--isolated`, and `--allow-large chromium`. `render` accepts these preparation flags and automatically prepares a project's declared environments before any worker starts. Missing requirements, failed probes/installations, and pending Chromium authorization stop rendering with a concise preparation summary and log/action paths. There is no global dependency installation.

For a native script without `project.json`, use an environment file with empty `nodes` and select `--profile <id>`. Its JSON summary returns one `binding` containing `host` and `dependencyRoot`, so a script can use the actual Python interpreter or npm vendor directory. Routine summaries list profile statuses, sources, timings and logs; package inventories remain in preparation receipts. See [the environment contract](../docs/environment-contract.md) for declarations and discovery precedence.

Per-node bindings preserve distinct package versions and Python venvs in the same graph. npm-bound nodes execute private copies of declared source and input files with their own `node_modules` link; upstream artifacts are passed explicitly. Changed source/input bytes fail before output cache storage, including partial runs. Third-party bindings remain ineligible for drawing cache even when declarations omit dependency files. Environment caches and drawing caches are separate.

Pass native interpreter paths with `--node` / `--python`; path-like values resolve against the original artwork project, and virtual environment symlinks remain intact. Bare names use `PATH`. Python also supports `CODE2IMAGE_PYTHON`; Node defaults to the current CLI interpreter. Supply an absolute Chromium path with `--browser` or `CODE2IMAGE_BROWSER`. Flags override environment selection without falling back if unavailable.

Use equals syntax when a browser argument begins with `--`; repeat the option for multiple arguments:

```sh
node /path/to/runtime/dist/cli.js render . \
  --browser /path/to/chromium \
  --browser-arg=--use-angle=swiftshader \
  --browser-arg=--enable-unsafe-swiftshader \
  --timeout-ms 120000 --json
```

`check` rereads the latest successful run and its saved declarations, verifies actual snapshot bytes and output hashes/formats/dimensions, and reports both current file checks and original loading evidence. It launches no worker/browser; saved font, image and ready checks are historical observations. Changes to the original project since its last success do not alter those declarations. A corrupt saved snapshot or artifact fails the check. Font glyph coverage, semantic text/object correctness and artistic quality remain unmeasured.

Normal output lists the run ID, artifact paths, node rendered/cached/failed status and record location. Detailed worker logs stay at the paths in the record. `--json` emits one object with `schemaVersion: 1`, `status`, concise artifact/node summaries or a structured `{code,message,nodeId?}` error. It contains no SVG source, pixels or worker stdout; failure summaries omit log tails. For `check`, `checks` are current file/source observations, while `savedRunChecks` and `loadingEvidence` describe the original run.

Exit codes are **0** for success or ready preparation, **1** for a failed run, failed preparation install/probe, damaged successful run, bundle validation failure or I/O failure, and **2** for usage, contract, missing requirements, pending large-download confirmation, unavailable legacy environments or missing-success preconditions. See [the protocol contract](../docs/runtime-contract.md) for error identifiers and limits.

## Portable bundles

Export reads the latest successful **snapshot**, including its original parameters, input files and dependency declarations, even if the original project has since changed. It copies only explicitly declared files; dependency trees, virtual environments, caches, machine symlinks and old run directories are excluded. An explicitly declared file inside such a tree is rejected, so adjust the artwork declarations and render again before exporting. `exports/`, `records/` and `RERUN.md` are reserved bundle paths.

`exports/` contains every mapped output, preserving native SVG/JSON/project formats and their recorded handoff metadata. `records/run.json` has `kind: "code2image-source-bundle"`; it records the originating run, runtime/source hashes, source file hashes, mapped outputs, per-node status/environment provenance and historical checks. It is not a generated runtime record or latest pointer. Only provenance stores old executable selections. `RERUN.md` describes preparing the matching local runtime and selecting new environments; it never executes those old paths.

The export is assembled in a sibling temporary directory, then its source digest, file hashes and output formats/dimensions are checked before rename. Existing nonempty destinations and symlink destinations are refused. New runs in a bundle write `generated/`; copied `exports/` remain the original delivery.

Native retention does not guarantee all-vector editing: SVG and HTML may contain bitmap images. Reruns require compatible dependencies, fonts and backends; pixel identity across systems is not promised.

## Optional Conda setup

Optional complete setup: from the repository root run `python3 scripts/install-conda.py --prefix <owned-path> --conda <existing-conda> --browser <existing-chromium>` (or explicitly permit `--allow-large chromium`). It supplies the locked supported drawing libraries, builds a local CLI and records a local bundle receipt. Activation exposes `CODE2IMAGE_BUNDLE`; normal project and standalone preparation can reuse compatible paths read-only. Explicit runtime selections win and `--isolated` skips the hint. See [installation.md](../docs/installation.md) for declarations, sources, native ESM resolution, fonts and prefix lifecycle.

## Optional workbench

Register an existing PNG with `node scripts/c2i.mjs workbench init /path/to/artwork --image artwork.png`, or an already successful standard export with `--target poster.png`. Open it with `node scripts/c2i.mjs workbench open /path/to/artwork --lang zh --browser /path/to/chromium --python /path/to/python --json`. Use en for other task languages. Supply actual Node/Python/browser paths as needed; user interfaces are prebuilt and work offline.

The page supports managed text, declared layer geometry, saved drawing parameters, preview updates, point and region notes, version comparison, and PNG and source downloads. Stop with `workbench stop /path/to/artwork`. See the [workbench contract](../docs/workbench-contract.md) for native registration and remote forwarding, and the [Showcase walkthrough](../docs/execution-examples.md) for opening a finished scientific results figure.
