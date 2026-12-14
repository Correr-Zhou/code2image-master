import { readFile, stat, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { ArtworkError } from '../errors.js';
import { resolveInside } from '../paths.js';
import { runCommand } from './command.js';
import { bundleEvidence, discoverBundle } from './bundle.js';
import { commandContext, environmentIdentity, pythonIdentity, sourceSettings } from './identity.js';
function normalized(name) { return name.toLowerCase().replace(/[-_.]+/g, '-'); }
export async function pythonPlan(root, profile, options) {
    const requirements = await readFile(await resolveInside(root, profile.python.requirements, true));
    const expected = Object.create(null);
    for (const line of requirements.toString().split(/\r?\n/)) {
        const text = line.replace(/\s+#.*$/, '').trim();
        if (!text || text.startsWith('#'))
            continue;
        const match = /^([A-Za-z0-9][A-Za-z0-9._-]*)==([0-9]+(?:\.[0-9]+)*(?:(?:a|b|rc)[0-9]+)?(?:\.post[0-9]+)?(?:\.dev[0-9]+)?(?:\+[A-Za-z0-9]+(?:[._-][A-Za-z0-9]+)*)?)$/.exec(text);
        if (!match || Object.hasOwn(expected, normalized(match[1])))
            throw new ArtworkError('ENVIRONMENT_UNSUPPORTED_DECLARATION', 'Python requirements need unique exact name==version wheel pins; options, URLs, editable installs and local paths are unsupported');
        expected[normalized(match[1])] = match[2];
    }
    const bundle = await discoverBundle('python', root, options);
    try {
        const explicit = options.host.python ?? process.env.CODE2IMAGE_PYTHON;
        const base = await pythonIdentity(bundle?.paths.python ?? explicit ?? options.basePython ?? 'python3', options, root);
        const context = commandContext(options, root);
        const probeEnv = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PIP_LOG: '', PIP_DISABLE_PIP_VERSION_CHECK: '1' };
        const pipVersion = (await runCommand({ ...context, executable: base.executable, args: ['-B', '-m', 'pip', '--version'], env: probeEnv })).stdout.trim();
        const ensurepipVersion = (await runCommand({ ...context, executable: base.executable, args: ['-B', '-c', 'import importlib.util; print(__import__("ensurepip").version() if importlib.util.find_spec("ensurepip") else "unavailable")'], env: probeEnv })).stdout.trim();
        const configuration = (await runCommand({ ...context, executable: base.executable, args: ['-B', '-m', 'pip', 'config', 'list'], env: probeEnv })).stdout;
        const sources = await sourceSettings('python', root, configuration);
        const evidence = { provider: 'python', providerVersion: '1', interpreter: base, pipVersion, ensurepipVersion, packageSourceDigest: sources, functionalImports: 'not-probed' };
        const id = environmentIdentity([requirements], evidence, sources);
        const probeInterpreter = async (executable, dependencyRoot, fromBundle = false) => {
            const actual = await pythonIdentity(executable, options, root);
            const code = `import importlib.metadata as m,json,os
expected=json.loads(${JSON.stringify(JSON.stringify(expected))})
result={}
for name,version in expected.items():
 d=m.distribution(name)
 if d.version != version: raise RuntimeError('Pinned package version mismatch')
 files=list(d.files or [])
 if not files or not any(str(f).endswith(('.py','.so','.pyd')) for f in files): raise RuntimeError('Package contains no importable files')
 for f in files:
  if str(f).endswith(('.py','.so','.pyd')) and not os.path.isfile(d.locate_file(f)): raise RuntimeError('Required package file is missing')
 result[name]=d.version
print(json.dumps(result))`;
            if (actual.version !== (fromBundle ? bundle.versions.python : base.version))
                throw new ArtworkError('ENVIRONMENT_PACKAGE_MISMATCH', 'Cached Python interpreter version differs from the selected base interpreter');
            const result = await runCommand({ ...commandContext(options, root), executable, args: ['-B', '-c', code], env: probeEnv });
            await runCommand({ ...commandContext(options, root), executable, args: ['-B', '-m', 'pip', 'check'], env: probeEnv });
            const actualPipVersion = (await runCommand({ ...commandContext(options, root), executable, args: ['-B', '-m', 'pip', '--version'], env: probeEnv })).stdout.trim();
            return { host: { ...options.host, python: executable }, dependencyRoot, evidence: { ...evidence, ...(fromBundle ? bundleEvidence(bundle) : {}), actualInterpreter: actual, actualPipVersion, packages: JSON.parse(result.stdout) }, hasThirdPartyDependencies: Object.keys(expected).length > 0 };
        };
        const venvEntry = (entry) => path.join(entry, 'venv', process.platform === 'win32' ? 'Scripts/python.exe' : 'bin/python');
        if (bundle) {
            const value = await probeInterpreter(bundle.paths.python, bundle.prefix, true);
            return { id, evidence, explicit: false, existing: async () => value, probe: async () => value,
                install: async () => { throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Existing bundle reuse does not install packages'); } };
        }
        return { id, evidence, explicit: explicit !== undefined,
            existing: async () => {
                try {
                    return await probeInterpreter(base.executable, root);
                }
                catch (error) {
                    if (explicit)
                        throw new ArtworkError('ENVIRONMENT_PACKAGE_MISMATCH', 'Explicit Python environment does not satisfy the declared packages; it was not modified');
                    return undefined;
                }
            },
            probe: async (entry) => { await stat(path.join(entry, 'venv', 'pyvenv.cfg')); return probeInterpreter(venvEntry(entry), entry); },
            install: async (entry, logPath) => {
                const locked = path.join(entry, 'requirements.txt');
                await writeFile(locked, requirements);
                const env = { ...process.env, PIP_REQUIRE_VIRTUALENV: 'true', PIP_DISABLE_PIP_VERSION_CHECK: '1', PIP_NO_INPUT: '1', PIP_LOG: '', PIP_USER: 'false', PIP_TARGET: '', PIP_PREFIX: path.join(entry, 'venv') };
                // Create directly at the final prefix; venv scripts retain this path in their shebangs.
                await runCommand({ ...commandContext(options, entry), executable: base.executable, args: ['-m', 'venv', path.join(entry, 'venv')], logPath });
                await runCommand({ ...commandContext(options, entry), executable: venvEntry(entry),
                    args: ['-m', 'pip', 'install', '--no-deps', '--only-binary=:all:', '--no-cache-dir', '--no-user', '--prefix', path.join(entry, 'venv'), '-r', locked], env, logPath });
                await runCommand({ ...commandContext(options, entry), executable: venvEntry(entry), args: ['-m', 'pip', 'check'], env, logPath });
            } };
    }
    catch (error) {
        if (!bundle || options.signal?.aborted)
            throw error;
        // Initialize ordinary host fallback only after the complete bundle probe fails.
        return pythonPlan(root, profile, { ...options, isolated: true });
    }
}
