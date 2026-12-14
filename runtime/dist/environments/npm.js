import { readFile, realpath, stat, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import { ArtworkError } from '../errors.js';
import { resolveInside } from '../paths.js';
import { runCommand } from './command.js';
import { bundleEvidence, discoverBundle } from './bundle.js';
import { commandContext, environmentIdentity, findExecutable, nodeIdentity, sourceSettings } from './identity.js';
function unsupported() {
    throw new ArtworkError('ENVIRONMENT_UNSUPPORTED_DECLARATION', 'npm preparation requires registry packages and a v2/v3 package lock with integrity; local, workspace, git and URL dependency declarations are unsupported');
}
function registryVersion(value) {
    return typeof value === 'string' && /^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$/.test(value);
}
function matches(values, current) {
    return !values || (!values.includes('!' + current) && (!values.some(v => !v.startsWith('!')) || values.includes(current) || values.includes('any')));
}
function exportFiles(value) {
    if (typeof value === 'string')
        return value.startsWith('./') && !value.includes('*') ? [value] : [];
    if (value === null || typeof value !== 'object')
        return [];
    return Object.values(value).flatMap(exportFiles);
}
export async function npmPlan(root, profile, options) {
    const manifestPath = await resolveInside(root, profile.npm.packageJson, true);
    const lockPath = await resolveInside(root, profile.npm.lockFile, true);
    const declarationRoot = path.dirname(manifestPath);
    const manifestBytes = await readFile(manifestPath);
    const lockBytes = await readFile(lockPath);
    let manifest;
    let lock;
    try {
        manifest = JSON.parse(manifestBytes.toString());
        lock = JSON.parse(lockBytes.toString());
    }
    catch {
        unsupported();
    }
    if (!manifest || typeof manifest !== 'object' || !lock || ![2, 3].includes(lock.lockfileVersion) || !lock.packages || manifest.workspaces)
        unsupported();
    for (const field of ['dependencies', 'devDependencies', 'optionalDependencies']) {
        for (const [name, version] of Object.entries(manifest[field] ?? {})) {
            // The lock pins versions; package.json may retain ordinary registry ranges/tags.
            if (!/^(?:@[a-z0-9._-]+\/)?[a-z0-9._-]+$/i.test(name) || typeof version !== 'string' ||
                !/^[v=~^<>=*0-9A-Za-z.+| -]+$/.test(version))
                unsupported();
        }
    }
    const packages = Object.entries(lock.packages).filter(([relative]) => relative !== '');
    for (const [relative, pkg] of packages) {
        if (!/^node_modules\/(?:@[a-z0-9._-]+\/)?[a-z0-9._-]+(?:\/node_modules\/(?:@[a-z0-9._-]+\/)?[a-z0-9._-]+)*$/i.test(relative) ||
            !pkg || pkg.link || !registryVersion(pkg.version) || typeof pkg.resolved !== 'string' || !/^https?:\/\//.test(pkg.resolved) ||
            typeof pkg.integrity !== 'string' || !/^sha(?:256|384|512)-[A-Za-z0-9+/=]+(?:\s|$)/.test(pkg.integrity))
            unsupported();
    }
    const bundle = await discoverBundle('node', root, options);
    try {
        const node = await nodeIdentity(bundle ? { ...options, host: { ...options.host, node: bundle.paths.node } } : options, root);
        const bundleNode = bundle ? node : undefined;
        const npm = await realpath(bundle?.paths.npm ?? await findExecutable('npm'));
        // Use the selected npm installation's own semver parser, without invoking a mutating dry-run.
        const semver = createRequire(npm)('semver');
        const direct = { ...manifest.dependencies, ...manifest.devDependencies, ...manifest.optionalDependencies };
        for (const [name, declaration] of Object.entries(direct)) {
            const pinned = lock.packages[`node_modules/${name}`];
            if (!pinned && Object.hasOwn(manifest.optionalDependencies ?? {}, name))
                continue;
            if (!pinned || (semver.validRange(declaration) && !semver.satisfies(pinned.version, declaration))) {
                throw new ArtworkError('ENVIRONMENT_LOCK_MISMATCH', 'npm manifest requirements are inconsistent with the supplied lock; regenerate and deliver a matching package-lock.json before preparation');
            }
        }
        const context = commandContext(options, declarationRoot);
        const managerVersion = (await runCommand({ ...context, executable: node.executable, args: [npm, '--version', '--logs-max=0'] })).stdout.trim();
        // npm config list creates its cache directory even with logs-max=0. Read config inputs instead.
        const sources = await sourceSettings('npm', declarationRoot, '', [
            path.join(path.dirname(path.dirname(node.executable)), 'etc/npmrc'), path.join(path.dirname(path.dirname(npm)), 'npmrc'),
            process.env.npm_config_globalconfig, process.env.NPM_CONFIG_GLOBALCONFIG,
        ]);
        const evidence = { provider: 'npm', providerVersion: profile.runtime === 'browser' ? '3' : '2', node, npmVersion: managerVersion, packageSourceDigest: sources, lifecycleScripts: 'disabled', functionalImports: 'not-probed' };
        const id = environmentIdentity([manifestBytes, lockBytes], evidence, sources);
        const probe = async (entry, fromBundle = false) => {
            const observed = {};
            const packageFiles = new Set();
            const browserEntryHashes = {};
            const remember = (file) => packageFiles.add(path.relative(entry, file).split(path.sep).join('/'));
            if (entry !== declarationRoot) {
                let completed;
                try {
                    completed = JSON.parse(await readFile(path.join(entry, 'ready.json'), 'utf8'));
                }
                catch (error) {
                    if (error.code !== 'ENOENT')
                        throw error;
                }
                if (completed?.id === id) {
                    const recorded = completed.evidence?.packageFiles;
                    if (!Array.isArray(recorded) || !recorded.every(file => typeof file === 'string')) {
                        throw new ArtworkError('ENVIRONMENT_PACKAGE_MISMATCH', 'Cached npm required-file evidence is missing or invalid');
                    }
                    for (const relative of recorded) {
                        const file = path.resolve(entry, relative);
                        if (!relative.startsWith('node_modules/') || !file.startsWith(entry + path.sep) || !(await stat(file).then(info => info.isFile(), () => false))) {
                            throw new ArtworkError('ENVIRONMENT_PACKAGES_MISSING', 'A previously observed npm package entry file is missing');
                        }
                        remember(file);
                    }
                }
            }
            for (const [relative, pkg] of packages) {
                if (!matches(pkg.os, process.platform) || !matches(pkg.cpu, process.arch))
                    continue;
                const folder = path.join(entry, relative);
                let metadata;
                try {
                    metadata = JSON.parse(await readFile(path.join(folder, 'package.json'), 'utf8'));
                }
                catch (error) {
                    if (pkg.optional && error.code === 'ENOENT')
                        continue;
                    throw new ArtworkError('ENVIRONMENT_PACKAGES_MISSING', `Declared npm package unavailable: ${relative}`);
                }
                if (metadata.version !== pkg.version)
                    throw new ArtworkError('ENVIRONMENT_PACKAGE_MISMATCH', `npm version mismatch: ${relative}`);
                if (profile.runtime === 'browser' && typeof metadata.browser === 'string') {
                    const file = path.resolve(folder, metadata.browser);
                    if (!file.startsWith(folder + path.sep) || !(await stat(file).then(info => info.isFile(), () => false))) {
                        throw new ArtworkError('ENVIRONMENT_PACKAGES_MISSING', `Required npm browser entry is missing: ${relative}`);
                    }
                    remember(file);
                    browserEntryHashes[path.relative(entry, file).split(path.sep).join('/')] = createHash('sha256').update(await readFile(file)).digest('hex');
                }
                else {
                    for (const target of exportFiles(metadata.exports)) {
                        const file = path.resolve(folder, target);
                        if (!file.startsWith(folder + path.sep) || !(await stat(file).then(info => info.isFile(), () => false))) {
                            throw new ArtworkError('ENVIRONMENT_PACKAGES_MISSING', `Required npm export is missing: ${relative}`);
                        }
                        remember(file);
                    }
                    if (typeof metadata.main === 'string' && !metadata.exports) {
                        const main = path.resolve(folder, metadata.main);
                        if (!main.startsWith(folder + path.sep))
                            throw new ArtworkError('ENVIRONMENT_PACKAGE_MISMATCH', 'npm entry resolves outside its package');
                        const candidates = [main, main + '.js', main + '.cjs', path.join(main, 'index.js')];
                        const present = await Promise.all(candidates.map(file => stat(file).then(s => s.isFile(), () => false)));
                        if (!present.some(Boolean)) {
                            throw new ArtworkError('ENVIRONMENT_PACKAGES_MISSING', `Required npm entry is missing: ${relative}`);
                        }
                        remember(candidates[present.indexOf(true)]);
                    }
                    else if (metadata.main === undefined && metadata.exports === undefined) {
                        const candidates = ['index.js', 'index.json', 'index.node'].map(file => path.join(folder, file));
                        const present = await Promise.all(candidates.map(file => stat(file).then(info => info.isFile(), () => false)));
                        // An implicit root module is optional for data/subpath packages. Once observed,
                        // its chosen file becomes required evidence on subsequent cache probes.
                        if (present.some(Boolean))
                            remember(candidates[present.indexOf(true)]);
                    }
                }
                observed[relative] = metadata.version;
            }
            return { host: { ...options.host, node: fromBundle ? bundle.paths.node : node.executable }, dependencyRoot: entry,
                evidence: { ...evidence, ...(fromBundle ? { ...bundleEvidence(bundle), node: bundleNode, npmVersion: bundle.versions.npm } : {}), packages: observed, packageFiles: [...packageFiles].sort(), ...(Object.keys(browserEntryHashes).length ? { browserEntryHashes } : {}) }, hasThirdPartyDependencies: packages.length > 0 };
        };
        if (bundle) {
            const value = await probe(bundle.paths.dependencyRoot, true);
            return { id, evidence, explicit: false, existing: async () => value, probe: async () => value,
                install: async () => { throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Existing bundle reuse does not install packages'); } };
        }
        return { id, evidence, explicit: options.host.node !== undefined,
            existing: async () => {
                try {
                    return await probe(declarationRoot);
                }
                catch (error) {
                    if (options.host.node)
                        throw error;
                    return undefined;
                }
            }, probe,
            install: async (entry, logPath) => {
                await writeFile(path.join(entry, 'package.json'), manifestBytes);
                await writeFile(path.join(entry, 'package-lock.json'), lockBytes);
                // A declaration-local registry/auth configuration stays local and is never included in receipts.
                try {
                    await writeFile(path.join(entry, '.npmrc'), await readFile(path.join(declarationRoot, '.npmrc')));
                }
                catch (error) {
                    if (error.code !== 'ENOENT')
                        throw error;
                }
                await runCommand({ ...commandContext(options, entry), executable: node.executable,
                    args: [npm, 'ci', '--ignore-scripts', '--no-audit', '--no-fund', '--global=false', '--prefix', entry, '--cache', path.join(entry, '.npm-cache')],
                    env: { ...process.env, PATH: path.dirname(node.executable) + path.delimiter + (process.env.PATH ?? '') }, logPath });
            } };
    }
    catch (error) {
        if (!bundle || options.signal?.aborted || (error instanceof ArtworkError && error.code === 'ENVIRONMENT_LOCK_MISMATCH'))
            throw error;
        return npmPlan(root, profile, { ...options, isolated: true });
    }
}
