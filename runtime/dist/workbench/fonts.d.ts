export declare function fontChoices(root: string): Promise<{
    registered: {
        id: string;
        family: string;
    }[];
    available: {
        id: string;
        family: string;
        artwork: boolean;
    }[];
}>;
/** Register a bundled face only when selected. Copy its license and source with it
 * so interactive viewing, headless rendering and source export use the same bytes. */
export declare function registerFont(root: string, request: {
    id: string;
    expectedRevision: string;
}): Promise<import("./model.js").ViewState>;
