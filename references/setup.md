# Setup and local discovery

The release root contains SKILL.md, the runtime and the reference library. Use the release root as the target of a discovery symlink. The launcher preserves the caller's working directory.

Use Node.js 22+ and npm. The release includes the compiled JavaScript:

```sh
npm --prefix /absolute/path/to/repository/runtime ci --omit=dev
node /absolute/path/to/repository/scripts/c2i.mjs --help
```

Quote paths containing spaces for the current shell. See the [runtime guide](../runtime/README.md#prepare-the-local-runtime) for rebuilding after editing TypeScript.

For the optional complete Conda bundle, prerequisites, browser reuse, download authorization, and direct-script npm resolution, read [installation](../docs/installation.md). Conda must already exist. The dedicated command with a prepared browser is:

```sh
python3 /absolute/path/to/repository/scripts/install-conda.py \
  --prefix /absolute/path/to/new-owned-prefix \
  --conda /absolute/path/to/conda --browser /absolute/path/to/chrome
```

Use `--allow-large chromium` instead of `--browser` only when the user has authorized that download. The optional full bundle supplies the supported drawing libraries, current visual references, and Chinese/English basic fonts. Other language fonts and external applications such as Blender and TeX remain on demand.

For on-demand setup, `doctor` probes read-only and `prepare` prepares selected requirements. Direct scripts may use `prepare <environment.json> --profile <id> --json` with `nodes: {}`. The returned binding provides interpreter/vendor paths; see the [environment contract](../docs/environment-contract.md) for declarations and [runtime usage](../runtime/README.md) for options. Prepare only what this artwork needs.

Provide the absolute path to SKILL.md in the task or register the release root through the host's discovery path. See [installation](../docs/installation.md) and the [registration commands](../README.md#install--%E5%AE%89%E8%A3%85).
