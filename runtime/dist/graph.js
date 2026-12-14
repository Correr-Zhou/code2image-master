import { ArtworkError } from './errors.js';
import { relativePath } from './paths.js';
const identifier = /^[A-Za-z0-9_-]+$/;
function invalid(at, message, nodeId) {
    throw new ArtworkError('INVALID_PROJECT', `${at}: ${message}`, nodeId);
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
function name(value, at) {
    const result = string(value, at);
    if (!identifier.test(result))
        invalid(at, 'Expected [A-Za-z0-9_-]+');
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
function positiveInteger(value, at) {
    if (typeof value !== 'number' || !Number.isSafeInteger(value) || value <= 0)
        invalid(at, 'Expected a positive integer');
}
function strings(value, at, check) {
    if (!Array.isArray(value))
        invalid(at, 'Expected an array');
    return value.map((item, i) => check(item, `${at}[${i}]`));
}
function json(value, at) {
    if (value === null || typeof value === 'string' || typeof value === 'boolean')
        return;
    if (typeof value === 'number' && Number.isFinite(value))
        return;
    if (Array.isArray(value)) {
        value.forEach((item, i) => json(item, `${at}[${i}]`));
        return;
    }
    for (const [key, item] of Object.entries(object(value, at)))
        json(item, `${at}.${key}`);
}
export function validateJsonObject(value, at) {
    object(value, at);
    json(value, at);
    return value;
}
function artifactRef(value, at) {
    const ref = object(value, at);
    if ('file' in ref)
        invalid(at, 'An artifact reference cannot also contain file');
    return { node: name(ref.node, `${at}.node`), output: name(ref.output, `${at}.output`) };
}
/** Validate every node before selecting an execution dependency closure. */
export function validateProject(value) {
    const project = object(value, 'project');
    if (project.schemaVersion !== 1)
        invalid('schemaVersion', 'Expected protocol version 1');
    const canvas = object(project.canvas, 'canvas');
    positiveInteger(canvas.width, 'canvas.width');
    positiveInteger(canvas.height, 'canvas.height');
    if (canvas.colorSpace !== 'srgb')
        invalid('canvas.colorSpace', 'Expected srgb');
    if (canvas.alpha !== 'straight')
        invalid('canvas.alpha', 'Expected straight');
    file(project.paramsFile, 'paramsFile');
    if (project.environmentFile !== undefined) {
        const environmentFile = file(project.environmentFile, 'environmentFile');
        if (environmentFile === project.paramsFile || environmentFile === 'project.json')
            invalid('environmentFile', 'Must differ from paramsFile and project.json');
    }
    strings(project.dependencies, 'dependencies', file);
    if (!Array.isArray(project.nodes))
        invalid('nodes', 'Expected an array');
    const seen = new Set();
    for (const [i, raw] of project.nodes.entries()) {
        const at = `nodes[${i}]`;
        const node = object(raw, at);
        const id = name(node.id, `${at}.id`);
        if (seen.has(id))
            invalid(`${at}.id`, `Duplicate node ID ${id}`, id);
        seen.add(id);
        string(node.backend, `${at}.backend`);
        const entry = file(node.entry, `${at}.entry`);
        const sources = strings(node.sources, `${at}.sources`, file);
        if (!sources.includes(entry))
            invalid(`${at}.entry`, 'Entry must be listed in sources', id);
        strings(node.paramKeys, `${at}.paramKeys`, name);
        const inputs = object(node.inputs, `${at}.inputs`);
        for (const [key, rawInput] of Object.entries(inputs)) {
            name(key, `${at}.inputs.${key}`);
            const inputAt = `${at}.inputs.${key}`;
            const input = object(rawInput, inputAt);
            if ('file' in input) {
                if ('node' in input || 'output' in input)
                    invalid(inputAt, 'Input must be a file or an artifact reference', id);
                file(input.file, `${inputAt}.file`);
            }
            else
                artifactRef(input, inputAt);
        }
        const outputs = object(node.outputs, `${at}.outputs`);
        if (Object.keys(outputs).length === 0)
            invalid(`${at}.outputs`, 'Expected at least one output', id);
        for (const [key, rawOutput] of Object.entries(outputs)) {
            name(key, `${at}.outputs.${key}`);
            const outputAt = `${at}.outputs.${key}`;
            const output = object(rawOutput, outputAt);
            string(output.mediaType, `${outputAt}.mediaType`);
            if (output.width !== undefined)
                positiveInteger(output.width, `${outputAt}.width`);
            if (output.height !== undefined)
                positiveInteger(output.height, `${outputAt}.height`);
        }
        validateJsonObject(node.options, `${at}.options`);
        if (node.cache !== undefined) {
            const cache = object(node.cache, `${at}.cache`);
            if (cache.deterministic !== true)
                invalid(`${at}.cache.deterministic`, 'Expected true', id);
        }
    }
    for (const [key, value] of Object.entries(object(project.exports, 'exports'))) {
        file(key, `exports.${key}`);
        artifactRef(value, `exports.${key}`);
    }
    return value;
}
export function orderNodes(manifest, targets) {
    validateProject(manifest);
    const byId = new Map(manifest.nodes.map(node => [node.id, node]));
    const checkRef = (ref, at, nodeId) => {
        const source = byId.get(ref.node);
        if (!source)
            invalid(at, `Unknown node ${ref.node}`, nodeId);
        if (!Object.hasOwn(source.outputs, ref.output))
            invalid(at, `Node ${ref.node} has no output ${ref.output}`, nodeId);
    };
    for (const node of manifest.nodes) {
        for (const [key, input] of Object.entries(node.inputs)) {
            if ('node' in input)
                checkRef(input, `nodes.${node.id}.inputs.${key}`, node.id);
        }
    }
    for (const [key, ref] of Object.entries(manifest.exports))
        checkRef(ref, `exports.${key}`);
    const states = new Map();
    const stack = [];
    const ordered = [];
    const visit = (node) => {
        const state = states.get(node.id) ?? 0;
        if (state === 2)
            return;
        if (state === 1) {
            const cycle = [...stack.slice(stack.indexOf(node.id)), node.id];
            throw new ArtworkError('GRAPH_CYCLE', `Dependency cycle: ${cycle.join(' -> ')}`, node.id);
        }
        states.set(node.id, 1);
        stack.push(node.id);
        for (const input of Object.values(node.inputs))
            if ('node' in input)
                visit(byId.get(input.node));
        stack.pop();
        states.set(node.id, 2);
        ordered.push(node);
    };
    for (const node of manifest.nodes)
        visit(node);
    const selected = targets ?? Object.keys(manifest.exports);
    const required = new Set();
    const include = (node) => {
        if (required.has(node.id))
            return;
        required.add(node.id);
        for (const input of Object.values(node.inputs))
            if ('node' in input)
                include(byId.get(input.node));
    };
    for (const target of selected) {
        if (!Object.hasOwn(manifest.exports, target))
            invalid('targets', `Unknown export ${target}`);
        include(byId.get(manifest.exports[target].node));
    }
    return ordered.filter(node => required.has(node.id));
}
