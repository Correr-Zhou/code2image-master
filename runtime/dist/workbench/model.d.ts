export type Renderer = {
    kind: "project";
    root: string;
    target: string;
} | {
    kind: "native";
    root: string;
    program: string;
    args: string[];
    sources: string[];
    paramsFile: string;
    outputs: Record<string, string>;
    preview: string;
    initialImage?: string;
    environment?: {
        file: string;
        profile: string;
    };
} | {
    kind: "image";
    path: string;
};
export type Compositor = {
    kind: "browser";
} | {
    kind: "native";
    root: string;
    program: string;
    args: string[];
    sources: string[];
};
export type Locale = "zh" | "en";
export type Theme = "light" | "dark";
export type Scalar = string | number | boolean;
export type Label = {
    zh: string;
    en: string;
};
export type Box = {
    x: number;
    y: number;
    width: number;
    height: number;
};
export type GeometryKey = "x" | "y" | "width" | "height";
export type NoteShape = {
    kind: "point";
    x: number;
    y: number;
} | {
    kind: "rect";
    x: number;
    y: number;
    width: number;
    height: number;
};
export interface Binding {
    id: string;
    label: Label;
    file: string;
    pointer: string;
    type: "text" | "number" | "color" | "boolean" | "enum";
    min?: number;
    max?: number;
    step?: number;
    options?: Scalar[];
    selectionBox?: Box;
}
export interface TextLayer extends Box {
    visible?: boolean;
    kind: "text";
    id: string;
    name: string;
    text: string;
    fontIds: string[];
    fontSize: number;
    lineHeight: number;
    letterSpacing: number;
    color: string;
    align: "left" | "center" | "right";
    direction: "ltr" | "rtl";
    lang: string;
}
export interface ImageLayer extends Box {
    visible?: boolean;
    kind: "image";
    id: string;
    name: string;
    asset: string;
    editable: GeometryKey[];
}
export type Layer = TextLayer | ImageLayer;
export interface EditDoc {
    schemaVersion: 1;
    layers: Layer[];
}
export interface FontResource {
    id: string;
    family: string;
    file: string;
    licenseFile: string;
    sourceFile: string;
    sha256: string;
    licenseSha256: string;
}
export type ExtraAsset = {
    kind: "file";
    path: string;
} | {
    kind: "native-output";
    output: string;
    initialImage?: string;
} | {
    kind: "project-output";
    node: string;
    output: string;
};
export interface WorkbenchManifest {
    schemaVersion: 1;
    id: string;
    title: string;
    canvas: {
        width: number;
        height: number;
    };
    renderer: Renderer;
    compositor: Compositor;
    editsFile: string;
    bindings: Binding[];
    fonts: FontResource[];
    assets: Record<string, ExtraAsset>;
}
export interface Asset {
    id: string;
    mediaType: string;
    sha256: string;
    width?: number;
    height?: number;
}
export interface Scene {
    width: number;
    height: number;
    layers: Layer[];
    assets: Record<string, Asset>;
    fonts: FontResource[];
}
export interface Version {
    id: string;
    kind: "rendered" | "review";
    parentId: string | null;
    baseId: string;
    editRevision: string;
    createdAt: string;
    image: Asset;
    sceneHash: string;
    sourceHash: string;
    pendingDrawingChanges: boolean;
}
export interface Note {
    id: string;
    viewId: string;
    baseId: string;
    body: string;
    shape: NoteShape;
    imageSize: {
        width: number;
        height: number;
    };
    objectId?: string;
    createdAt: string;
    updatedAt?: string;
    handled?: {
        versionId: string;
        at: string;
    };
}
export interface ViewState {
    artworkId: string;
    title: string;
    revision: string;
    edits: EditDoc;
    values: Record<string, Scalar>;
    scene: Scene;
    baseId: string | null;
    latestVersionId: string | null;
    drawingDirty: boolean;
    compositionDirty: boolean;
    bindings: Binding[];
    versions: Version[];
    notes: Note[];
}
export type PatchCommand = {
    expectedRevision: string;
    kind: "parameter";
    id: string;
    value: Scalar;
} | {
    expectedRevision: string;
    kind: "layers";
    edits: EditDoc;
};
export interface HostOptions {
    node?: string;
    python?: string;
    browser?: string;
    programs?: Record<string, string>;
    adapters?: Record<string, string>;
    cacheRoot?: string;
    timeoutMs?: number;
    allowLarge?: string[];
}
export interface ExportReceipt {
    versionId: string;
    destination: string;
    files: string[];
}
