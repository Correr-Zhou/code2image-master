import type { BackendAdapter } from '../contract.js';
import { ArtworkError } from '../errors.js';

export class BackendRegistry {
  private readonly adapters = new Map<string, BackendAdapter>();

  register(adapter: BackendAdapter): void {
    if (this.adapters.has(adapter.id)) throw new ArtworkError('DUPLICATE_BACKEND', adapter.id);
    this.adapters.set(adapter.id, adapter);
  }

  get(id: string): BackendAdapter {
    const adapter = this.adapters.get(id);
    if (!adapter) throw new ArtworkError('UNKNOWN_BACKEND', id);
    return adapter;
  }
}
