import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { commandContext, nodeIdentity, pythonIdentity } from './identity.js';
import { runCommand } from './command.js';
/** A hint is a candidate, never an override or a reason to mutate its environment. */
export async function discoverBundle(kind, root, options) {
    if (options.isolated || (kind === 'python' && (options.host.python !== undefined || process.env.CODE2IMAGE_PYTHON !== undefined)) ||
        (kind === 'node' && options.host.node !== undefined) || (kind === 'browser' && (options.host.browser !== undefined || process.env.CODE2IMAGE_BROWSER !== undefined)))
        return undefined;
    const hint = process.env.CODE2IMAGE_BUNDLE;
    if (!hint)
        return undefined;
    try {
        const value = JSON.parse(await readFile(hint, 'utf8'));
        if (value.schemaVersion !== 1 || value.kind !== 'code2image-conda-bundle' || value.status !== 'ready' || !path.isAbsolute(value.prefix) ||
            !value.paths || !value.versions || !value.declarations || !value.provenance || !value.checks)
            return undefined;
        for (const key of ['python', 'node', 'npm', 'browser', 'dependencyRoot']) {
            if (typeof value.paths[key] !== 'string' || !path.isAbsolute(value.paths[key]))
                return undefined;
        }
        for (const key of ['python', 'node', 'npm', 'browser'])
            if (typeof value.versions[key] !== 'string' || !value.versions[key])
                return undefined;
        if (kind === 'python') {
            if ((await pythonIdentity(value.paths.python, options, root)).version !== value.versions.python)
                return undefined;
        }
        else {
            if ((await nodeIdentity({ ...options, host: { ...options.host, node: value.paths.node } }, root)).version !== value.versions.node)
                return undefined;
            if (kind === 'node') {
                const version = (await runCommand({ ...commandContext(options, root), executable: value.paths.node, args: [value.paths.npm, '--version', '--logs-max=0'] })).stdout.trim();
                if (version !== value.versions.npm)
                    return undefined;
            }
            else {
                const version = (await runCommand({ ...commandContext(options, root), executable: value.paths.browser, args: ['--version'] })).stdout.trim();
                if (version !== value.versions.browser)
                    return undefined;
            }
        }
        return value;
    }
    catch (error) {
        if (options.signal?.aborted)
            throw error;
        return undefined;
    }
}
export function bundleEvidence(bundle) {
    return { existingEnvironment: 'bundle', bundlePrefix: bundle.prefix, bundleSchemaVersion: 1 };
}
