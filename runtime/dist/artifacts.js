import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { PNG } from 'pngjs';
import { XMLParser, XMLValidator } from 'fast-xml-parser';
import { resolveInside } from './paths.js';
function metadata(artifact) {
    for (const [key, length] of [['viewBox', 4], ['transform', 6]]) {
        const value = artifact[key];
        if (value !== undefined && (!Array.isArray(value) || value.length !== length ||
            !value.every(n => typeof n === 'number' && Number.isFinite(n))))
            throw new Error(`Invalid ${key} metadata`);
    }
    for (const key of ['editable', 'losses']) {
        const value = artifact[key];
        if (value !== undefined && (!Array.isArray(value) || !value.every(v => typeof v === 'string')))
            throw new Error(`Invalid ${key} metadata`);
    }
    if (artifact.role !== undefined && typeof artifact.role !== 'string')
        throw new Error('Invalid role metadata');
    return Object.fromEntries(['role', 'viewBox', 'transform', 'editable', 'losses']
        .filter(key => Object.hasOwn(artifact, key)).map(key => [key, artifact[key]]));
}
function svgSize(bytes) {
    const text = bytes.toString('utf8');
    const validation = XMLValidator.validate(text);
    if (validation !== true)
        throw new Error(`Invalid SVG XML: ${validation.err.msg}`);
    const parsed = new XMLParser({ ignoreAttributes: false, parseAttributeValue: false, processEntities: false }).parse(text);
    const roots = Object.keys(parsed).filter(key => !key.startsWith('?') && !key.startsWith('!'));
    if (roots.length !== 1 || roots[0] !== 'svg' || typeof parsed.svg !== 'object' || parsed.svg === null || Array.isArray(parsed.svg)) {
        throw new Error('Expected a single SVG root element');
    }
    const svg = parsed.svg;
    if (svg['@_xmlns'] !== undefined && svg['@_xmlns'] !== 'http://www.w3.org/2000/svg')
        throw new Error('Invalid SVG namespace');
    const dimension = (axis) => {
        if (!Object.hasOwn(svg, `@_${axis}`))
            return undefined;
        const value = svg[`@_${axis}`];
        if (typeof value !== 'string' || !/^(?:\d+(?:\.\d*)?|\.\d+)(?:px)?$/.test(value.trim())) {
            throw new Error(`SVG ${axis} has an unsupported or invalid dimension: ${String(value)}`);
        }
        const result = Number(value.trim().replace(/px$/, ''));
        if (!Number.isFinite(result) || result <= 0)
            throw new Error(`SVG ${axis} must be positive and finite: ${value}`);
        return result;
    };
    let width = dimension('width'), height = dimension('height');
    if (svg['@_viewBox'] !== undefined) {
        const values = typeof svg['@_viewBox'] === 'string' ? svg['@_viewBox'].trim().split(/[\s,]+/).map(Number) : [];
        if (values.length !== 4 || !values.every(Number.isFinite) || values[2] <= 0 || values[3] <= 0)
            throw new Error('Invalid SVG viewBox');
        // A viewBox determines intrinsic size when dimensions are omitted. If one
        // absolute dimension is given, retain its aspect ratio for the other.
        if (width === undefined && height !== undefined)
            width = height * values[2] / values[3];
        if (height === undefined && width !== undefined)
            height = width * values[3] / values[2];
        width ??= values[2];
        height ??= values[3];
    }
    if (width === undefined || height === undefined)
        throw new Error('SVG requires readable dimensions or viewBox');
    return { width, height };
}
/** Inspect bytes, never infer file format or semantic content from a filename. */
export async function inspectArtifacts(node, outputDir, response) {
    const artifacts = Object.create(null);
    const checks = [];
    const add = (subject, kind, status, detail) => { checks.push({ subject, kind, status, detail }); };
    if (!response || response.protocolVersion !== 1 || !response.artifacts || typeof response.artifacts !== 'object' || Array.isArray(response.artifacts) ||
        !Array.isArray(response.diagnostics) || !response.diagnostics.every(d => typeof d === 'string')) {
        add(node.id, 'outputs', 'fail', 'Expected protocol version 1, artifact map and string diagnostics');
        return { artifacts, checks };
    }
    const names = Object.keys(response.artifacts);
    const declared = Object.keys(node.outputs);
    const missing = declared.filter(name => !Object.hasOwn(response.artifacts, name));
    const extra = names.filter(name => !Object.hasOwn(node.outputs, name));
    add(node.id, 'outputs', missing.length || extra.length ? 'fail' : 'pass', missing.length || extra.length ? `Missing outputs: ${missing.join(', ') || 'none'}; undeclared outputs: ${extra.join(', ') || 'none'}` : 'Response matches declared output names');
    for (const name of declared) {
        if (!Object.hasOwn(response.artifacts, name))
            continue;
        const subject = `${node.id}/${name}`;
        try {
            const produced = response.artifacts[name];
            const expected = node.outputs[name];
            if (!produced || typeof produced !== 'object' || typeof produced.path !== 'string' || produced.mediaType !== expected.mediaType)
                throw new Error('Artifact media type must match its declaration');
            const meta = metadata(produced);
            const absolutePath = await resolveInside(outputDir, produced.path, true);
            const bytes = await readFile(absolutePath);
            // Preserve observed file bytes in failure records even when their format
            // is corrupt; a failed check still prevents dependency execution/publication.
            artifacts[name] = { ...meta, path: produced.path, mediaType: produced.mediaType, id: subject, absolutePath,
                sha256: createHash('sha256').update(bytes).digest('hex') };
            if (bytes.length === 0)
                throw new Error('Artifact file is empty');
            add(subject, 'file', 'pass', 'Nonempty regular file inside output directory');
            let size;
            if (produced.mediaType === 'image/png') {
                if (!bytes.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10])))
                    throw new Error('Invalid PNG signature');
                const png = PNG.sync.read(bytes, { checkCRC: true });
                size = { width: png.width, height: png.height };
            }
            else if (produced.mediaType === 'image/svg+xml')
                size = svgSize(bytes);
            else if (produced.mediaType === 'application/json' || produced.mediaType.endsWith('+json'))
                JSON.parse(bytes.toString('utf8'));
            else
                add(subject, 'format', 'not-measured', `No deep format inspector for ${produced.mediaType}; native file retained`);
            if (['image/png', 'image/svg+xml', 'application/json'].includes(produced.mediaType) || produced.mediaType.endsWith('+json')) {
                add(subject, 'format', 'pass', `Decoded ${produced.mediaType}`);
            }
            if (size)
                Object.assign(artifacts[name], size);
            for (const axis of ['width', 'height']) {
                if (expected[axis] !== undefined)
                    add(subject, 'dimensions', size === undefined ? 'not-measured' : size[axis] === expected[axis] ? 'pass' : 'fail', size === undefined ? `${axis} cannot be measured for ${produced.mediaType}` : `${axis}: declared ${expected[axis]}, measured ${size[axis]}`);
            }
        }
        catch (error) {
            add(subject, 'artifact', 'fail', error.message);
        }
    }
    add(node.id, 'semantic-content', 'not-measured', 'Objects, text overflow, semantic correctness and artistic quality are not observable by file inspection');
    return { artifacts, checks };
}
