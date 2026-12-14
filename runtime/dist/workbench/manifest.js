import { relativePath, resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
import { json, subroot, validId } from "./io.js";
export function invalid(message) {
    throw new ArtworkError("WB_INVALID", message);
}
export function object(value, fields, required = fields) {
    if (!value || typeof value !== "object" || Array.isArray(value))
        invalid("Expected an object");
    const result = value;
    if (Object.keys(result).some((k) => !fields.includes(k)) ||
        required.some((k) => !Object.hasOwn(result, k)))
        invalid("Unknown or missing fields");
    return result;
}
export function text(value, max = 100000) {
    if (typeof value !== "string" || value.length > max || value.includes("\0"))
        invalid("Expected plain text");
}
function number(value, min, max) {
    if (typeof value !== "number" ||
        !Number.isFinite(value) ||
        value < min ||
        value > max)
        invalid("Number outside allowed range");
}
function strings(value) {
    if (!Array.isArray(value) || !value.every((v) => typeof v === "string"))
        invalid("Expected string list");
}
function file(value) {
    text(value, 1000);
    relativePath(value);
    if (value
        .split("/")
        .some((v) => [".workbench", ".git", "node_modules", "__pycache__"].includes(v)))
        invalid("Private or dependency files cannot be declarations");
}
function rootPath(value) {
    if (value !== ".")
        file(value);
}
export function box(value, canvas) {
    number(value.x, 0, canvas.width);
    number(value.y, 0, canvas.height);
    number(value.width, 1, canvas.width);
    number(value.height, 1, canvas.height);
    if (value.x + value.width > canvas.width ||
        value.y + value.height > canvas.height)
        invalid("Box exceeds artwork bounds");
}
export function pointerParts(pointer) {
    if (!pointer.startsWith("/") || /~(?![01])/u.test(pointer))
        invalid("Invalid JSON Pointer");
    const parts = pointer
        .slice(1)
        .split("/")
        .map((v) => v.replace(/~1/g, "/").replace(/~0/g, "~"));
    if (parts.some((v) => ["__proto__", "prototype", "constructor"].includes(v)))
        invalid("Unsafe JSON Pointer");
    return parts;
}
export function pointerTarget(value, pointer) {
    const parts = pointerParts(pointer);
    let current = value;
    for (const part of parts.slice(0, -1)) {
        if (!current ||
            typeof current !== "object" ||
            !Object.hasOwn(current, part))
            invalid("Binding path missing");
        current = current[part];
    }
    const key = parts.at(-1);
    if (!current || typeof current !== "object" || !Object.hasOwn(current, key))
        invalid("Binding path missing");
    return { parent: current, key };
}
export function bindingValue(binding, value) {
    if (binding.type === "text")
        text(value);
    else if (binding.type === "number")
        number(value, binding.min ?? -Number.MAX_VALUE, binding.max ?? Number.MAX_VALUE);
    else if (binding.type === "boolean") {
        if (typeof value !== "boolean")
            invalid("Expected boolean");
    }
    else if (binding.type === "color") {
        text(value);
        if (!/^#(?:[a-f\d]{3}|[a-f\d]{6}|[a-f\d]{8})$/i.test(value))
            invalid("Expected hexadecimal color");
    }
    else if (!binding.options?.includes(value))
        invalid("Value not in declared choices");
}
export async function loadManifest(root) {
    const m = await json(root, "workbench.json");
    object(m, [
        "schemaVersion",
        "id",
        "title",
        "canvas",
        "renderer",
        "compositor",
        "editsFile",
        "bindings",
        "fonts",
        "assets",
    ]);
    if (m.schemaVersion !== 1)
        invalid("Unsupported workbench schema");
    text(m.id);
    validId(m.id);
    text(m.title);
    object(m.canvas, ["width", "height"]);
    number(m.canvas.width, 1, 16384);
    number(m.canvas.height, 1, 16384);
    file(m.editsFile);
    const r = m.renderer;
    if (r?.kind === "image") {
        object(r, ["kind", "path"]);
        file(r.path);
    }
    else if (r?.kind === "project") {
        object(r, ["kind", "root", "target"]);
        rootPath(r.root);
        text(r.target);
    }
    else if (r?.kind === "native") {
        object(r, [
            "kind",
            "root",
            "program",
            "args",
            "sources",
            "paramsFile",
            "outputs",
            "preview",
            "initialImage",
            "environment",
        ], [
            "kind",
            "root",
            "program",
            "args",
            "sources",
            "paramsFile",
            "outputs",
            "preview",
        ]);
        rootPath(r.root);
        text(r.program);
        if (!/^[A-Za-z0-9._-]+$/.test(r.program))
            invalid("Program must be a logical name");
        strings(r.args);
        strings(r.sources);
        r.sources.forEach(file);
        file(r.paramsFile);
        object(r.outputs, Object.keys(r.outputs));
        for (const [key, val] of Object.entries(r.outputs)) {
            validId(key);
            file(val);
        }
        if (!Object.hasOwn(r.outputs, r.preview))
            invalid("Preview must name a declared output");
        if (r.initialImage !== undefined)
            file(r.initialImage);
        if (r.environment) {
            object(r.environment, ["file", "profile"]);
            file(r.environment.file);
            text(r.environment.profile);
        }
    }
    else
        invalid("Unknown renderer");
    const c = m.compositor;
    if (c?.kind === "browser")
        object(c, ["kind"]);
    else if (c?.kind === "native") {
        object(c, ["kind", "root", "program", "args", "sources"]);
        rootPath(c.root);
        text(c.program);
        if (!/^[A-Za-z0-9._-]+$/.test(c.program))
            invalid("Program must be a logical name");
        strings(c.args);
        strings(c.sources);
        c.sources.forEach(file);
    }
    else
        invalid("Unknown compositor");
    if (!Array.isArray(m.bindings) || !Array.isArray(m.fonts))
        invalid("Expected bindings and fonts");
    const ids = new Set();
    for (const b of m.bindings) {
        object(b, [
            "id",
            "label",
            "file",
            "pointer",
            "type",
            "min",
            "max",
            "step",
            "options",
            "selectionBox",
        ], ["id", "label", "file", "pointer", "type"]);
        text(b.id);
        validId(b.id);
        if (ids.has(b.id))
            invalid("Duplicate binding");
        ids.add(b.id);
        object(b.label, ["zh", "en"]);
        text(b.label.zh);
        text(b.label.en);
        file(b.file);
        text(b.pointer);
        pointerParts(b.pointer);
        if (!["text", "number", "color", "boolean", "enum"].includes(b.type))
            invalid("Unknown binding type");
        if (b.min !== undefined)
            number(b.min, -Number.MAX_VALUE, Number.MAX_VALUE);
        if (b.max !== undefined)
            number(b.max, b.min ?? -Number.MAX_VALUE, Number.MAX_VALUE);
        if (b.step !== undefined)
            number(b.step, Number.MIN_VALUE, Number.MAX_VALUE);
        if (b.type === "enum" &&
            (!Array.isArray(b.options) ||
                !b.options.length ||
                b.options.some((v) => !["string", "number", "boolean"].includes(typeof v) ||
                    (typeof v === "number" && !Number.isFinite(v)))))
            invalid("Invalid enum");
        if (b.selectionBox)
            box(b.selectionBox, m.canvas);
    }
    if (r.kind === "image" && m.bindings.length)
        invalid("Image renderer has no drawing bindings");
    ids.clear();
    for (const f of m.fonts) {
        object(f, [
            "id",
            "family",
            "file",
            "licenseFile",
            "sourceFile",
            "sha256",
            "licenseSha256",
        ]);
        text(f.id);
        validId(f.id);
        if (ids.has(f.id))
            invalid("Duplicate font");
        ids.add(f.id);
        text(f.family);
        [f.file, f.licenseFile, f.sourceFile].forEach(file);
        if (!/^[a-f0-9]{64}$/.test(f.sha256) ||
            !/^[a-f0-9]{64}$/.test(f.licenseSha256))
            invalid("Invalid font hash");
        for (const p of [f.file, f.licenseFile, f.sourceFile])
            await resolveInside(root, p, true);
    }
    object(m.assets, Object.keys(m.assets));
    for (const [id, a] of Object.entries(m.assets)) {
        validId(id);
        if (id === "base")
            invalid("Reserved base asset");
        if (a.kind === "file") {
            object(a, ["kind", "path"]);
            file(a.path);
        }
        else if (a.kind === "native-output") {
            object(a, ["kind", "output", "initialImage"], ["kind", "output"]);
            text(a.output);
            if (r.kind !== "native" || !Object.hasOwn(r.outputs, a.output))
                invalid("Native asset requires a declared native output");
            if (a.initialImage !== undefined)
                file(a.initialImage);
        }
        else if (a.kind === "project-output") {
            object(a, ["kind", "node", "output"]);
            text(a.node);
            text(a.output);
            if (r.kind !== "project")
                invalid("Project output requires project renderer");
        }
        else
            invalid("Unknown asset");
    }
    if (r.kind !== "image")
        await subroot(root, r.root);
    return m;
}
export function validateEdits(value, m) {
    const doc = object(value, ["schemaVersion", "layers"]);
    if (doc.schemaVersion !== 1 ||
        !Array.isArray(doc.layers) ||
        doc.layers.length > 300)
        invalid("Invalid layer document");
    const ids = new Set();
    for (const raw of doc.layers) {
        const l = raw;
        if (l?.kind === "image") {
            const fields = [
                "kind",
                "id",
                "name",
                "asset",
                "x",
                "y",
                "width",
                "height",
                "editable",
            ];
            object(l, [...fields, "visible"], fields);
            strings(l.editable);
            if (l.editable.some((k) => !["x", "y", "width", "height"].includes(k)))
                invalid("Invalid geometry capability");
            if (l.asset !== "base" && !Object.hasOwn(m.assets, l.asset))
                invalid("Unknown asset");
        }
        else if (l?.kind === "text") {
            const fields = [
                "kind",
                "id",
                "name",
                "text",
                "fontIds",
                "fontSize",
                "lineHeight",
                "letterSpacing",
                "color",
                "align",
                "direction",
                "lang",
                "x",
                "y",
                "width",
                "height",
            ];
            object(l, [...fields, "visible"], fields);
            text(l.text);
            strings(l.fontIds);
            if (!l.fontIds.length ||
                l.fontIds.some((id) => !m.fonts.some((f) => f.id === id)))
                invalid("Unknown font");
            number(l.fontSize, 1, 4096);
            number(l.lineHeight, 0.5, 10);
            number(l.letterSpacing, -100, 100);
            bindingValue({ type: "color" }, l.color);
            if (!["left", "center", "right"].includes(l.align) ||
                !["ltr", "rtl"].includes(l.direction))
                invalid("Invalid text layout");
            text(l.lang, 40);
        }
        else
            invalid("Unknown layer");
        if (l.visible !== undefined && typeof l.visible !== "boolean")
            invalid("Layer visibility must be a boolean");
        text(l.id);
        validId(l.id);
        if (ids.has(l.id))
            invalid("Duplicate layer");
        ids.add(l.id);
        text(l.name);
        box(l, m.canvas);
    }
    const base = doc.layers[0];
    if (!base ||
        base.kind !== "image" ||
        base.id !== "base" ||
        base.asset !== "base" ||
        base.editable.length ||
        base.x ||
        base.y ||
        base.width !== m.canvas.width ||
        base.height !== m.canvas.height)
        invalid("Locked base must remain first");
}
