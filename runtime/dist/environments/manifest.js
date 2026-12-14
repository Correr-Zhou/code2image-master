import path from 'node:path';
import { ArtworkError } from '../errors.js';
import { relativePath } from '../paths.js';
function invalid(at, message, nodeId) {
    throw new ArtworkError('INVALID_ENVIRONMENT', `${at}: ${message}`, nodeId);
}
function object(value, at) {
    if (value === null || typeof value !== 'object' || Array.isArray(value) ||
        ![Object.prototype, null].includes(Object.getPrototypeOf(value)))
        invalid(at, 'Expected an object');
    return value;
}
function string(value, at) {
    if (typeof value !== 'string' || value.trim() === '')
        invalid(at, 'Expected a nonempty string');
    return value;
}
function identifier(value, at) {
    const result = string(value, at);
    if (!/^[A-Za-z0-9_-]+$/.test(result))
        invalid(at, 'Expected identifier [A-Za-z0-9_-]+');
    return result;
}
function file(value, at) {
    const result = string(value, at);
    try {
        relativePath(result);
        if (/[*?\[\]{}]/.test(result))
            throw new ArtworkError('INVALID_PATH', 'Glob patterns are not explicit files');
    }
    catch (error) {
        if (error instanceof ArtworkError)
            throw new ArtworkError(error.code, `${at}: ${error.message}`);
        throw error;
    }
    return result;
}
/** Check declarations only; never install, probe, or import artwork code. */
export function validateEnvironmentFile(raw, project) {
    const environment = object(raw, 'environment');
    if (environment.schemaVersion !== 1)
        invalid('schemaVersion', 'Expected environment version 1');
    const profiles = object(environment.profiles, 'profiles');
    const nodes = object(environment.nodes, 'nodes');
    const dependencies = project === undefined ? undefined : new Set(project.dependencies);
    for (const [id, value] of Object.entries(profiles)) {
        const at = `profiles.${id}`;
        identifier(id, at);
        const profile = object(value, at);
        if (!Array.isArray(profile.technologies) || profile.technologies.length === 0)
            invalid(`${at}.technologies`, 'Expected a nonempty array');
        const technologies = new Set();
        for (const [index, value] of profile.technologies.entries()) {
            const technology = string(value, `${at}.technologies[${index}]`);
            if (technologies.has(technology))
                invalid(`${at}.technologies[${index}]`, `Duplicate technology ${technology}`);
            technologies.add(technology);
        }
        if (profile.runtime !== undefined && !['node', 'python', 'browser'].includes(profile.runtime))
            invalid(`${at}.runtime`, 'Expected node, python, or browser');
        if (profile.runtime === undefined && profile.npm === undefined && profile.python === undefined)
            invalid(at, 'Expected at least one runtime, npm, or Python requirement');
        if (profile.npm !== undefined && profile.python !== undefined)
            invalid(at, 'A profile cannot declare both npm and Python requirements');
        const files = [];
        if (profile.npm !== undefined) {
            const npm = object(profile.npm, `${at}.npm`);
            const packageJson = file(npm.packageJson, `${at}.npm.packageJson`);
            const lockFile = file(npm.lockFile, `${at}.npm.lockFile`);
            if (path.posix.basename(packageJson) !== 'package.json')
                invalid(`${at}.npm.packageJson`, 'Expected basename package.json');
            if (path.posix.basename(lockFile) !== 'package-lock.json')
                invalid(`${at}.npm.lockFile`, 'Expected basename package-lock.json');
            if (path.posix.dirname(packageJson) !== path.posix.dirname(lockFile))
                invalid(`${at}.npm`, 'package.json and package-lock.json must be in the same directory');
            if (profile.runtime === 'python')
                invalid(`${at}.runtime`, 'npm requirements need node or browser runtime');
            files.push(packageJson, lockFile);
        }
        if (profile.python !== undefined) {
            const python = object(profile.python, `${at}.python`);
            files.push(file(python.requirements, `${at}.python.requirements`));
            if (profile.runtime !== undefined && profile.runtime !== 'python')
                invalid(`${at}.runtime`, 'Python requirements need python runtime');
        }
        for (const file of files) {
            if (dependencies !== undefined && !dependencies.has(file))
                invalid(at, `${file} must be listed in project dependencies`);
        }
    }
    if (project === undefined) {
        if (Object.keys(nodes).length !== 0)
            invalid('nodes', 'Standalone environment files require empty nodes');
        return raw;
    }
    const byId = new Map(project.nodes.map(node => [node.id, node]));
    for (const [nodeId, value] of Object.entries(nodes)) {
        const at = `nodes.${nodeId}`;
        identifier(nodeId, at);
        const profileId = identifier(value, at);
        const node = byId.get(nodeId);
        if (!node)
            invalid(at, `Unknown node ${nodeId}`, nodeId);
        if (!Object.hasOwn(profiles, profileId))
            invalid(at, `Unknown profile ${profileId}`, nodeId);
        const profile = profiles[profileId];
        if (!['node', 'python', 'browser'].includes(node.backend))
            continue;
        if ((profile.runtime !== undefined && profile.runtime !== node.backend) ||
            (profile.npm !== undefined && node.backend === 'python') ||
            (profile.python !== undefined && node.backend !== 'python')) {
            invalid(at, `Profile ${profileId} is incompatible with ${node.backend} backend for ${nodeId}`, nodeId);
        }
    }
    return raw;
}
/** All declared profile inputs belong to the portable source boundary. */
export function environmentDependencyFiles(environment) {
    const files = new Set();
    for (const profile of Object.values(environment.profiles)) {
        if (profile.npm) {
            files.add(profile.npm.packageJson);
            files.add(profile.npm.lockFile);
        }
        if (profile.python)
            files.add(profile.python.requirements);
    }
    return [...files].sort();
}
