export class ArtworkError extends Error {
    code;
    nodeId;
    constructor(code, message, nodeId) {
        super(message);
        this.code = code;
        this.nodeId = nodeId;
        this.name = 'ArtworkError';
    }
}
