import { readFile, realpath } from 'node:fs/promises';
import { ArtworkError } from './errors.js';
import { environmentDependencyFiles, validateEnvironmentFile } from './environments/manifest.js';
import { orderNodes, validateJsonObject, validateProject } from './graph.js';
import { resolveInside } from './paths.js';
async function readJson(root, relative) {
    const file = await resolveInside(root, relative, true);
    const contents = await readFile(file, 'utf8');
    try {
        return JSON.parse(contents);
    }
    catch (error) {
        throw new ArtworkError('INVALID_PROJECT', `${relative}: Invalid JSON: ${error.message}`);
    }
}
/** Read and validate a complete project without importing or executing its code. */
export async function loadProject(root) {
    const manifest = validateProject(await readJson(root, 'project.json'));
    const order = orderNodes(manifest);
    const params = validateJsonObject(await readJson(root, manifest.paramsFile), manifest.paramsFile);
    const environment = manifest.environmentFile === undefined ? undefined :
        validateEnvironmentFile(await readJson(root, manifest.environmentFile), manifest);
    const files = new Set([manifest.paramsFile, ...manifest.dependencies]);
    if (manifest.environmentFile !== undefined)
        files.add(manifest.environmentFile);
    if (environment)
        for (const file of environmentDependencyFiles(environment))
            files.add(file);
    for (const node of manifest.nodes) {
        for (const key of node.paramKeys) {
            if (!Object.hasOwn(params, key)) {
                throw new ArtworkError('INVALID_PROJECT', `nodes.${node.id}.paramKeys: Missing top-level parameter ${key}`, node.id);
            }
        }
        for (const source of node.sources)
            files.add(source);
        for (const input of Object.values(node.inputs))
            if ('file' in input)
                files.add(input.file);
    }
    for (const relative of files)
        await resolveInside(root, relative, true);
    // Export names are lexically validated by validateProject; their filesystem
    // containment belongs to the eventual bundle's exports/ directory.
    return { root: await realpath(root), manifest, params, order, ...(environment ? { environment } : {}) };
}
