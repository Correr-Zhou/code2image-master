import { ArtworkError } from '../errors.js';
export class BackendRegistry {
    adapters = new Map();
    register(adapter) {
        if (this.adapters.has(adapter.id))
            throw new ArtworkError('DUPLICATE_BACKEND', adapter.id);
        this.adapters.set(adapter.id, adapter);
    }
    get(id) {
        const adapter = this.adapters.get(id);
        if (!adapter)
            throw new ArtworkError('UNKNOWN_BACKEND', id);
        return adapter;
    }
}
