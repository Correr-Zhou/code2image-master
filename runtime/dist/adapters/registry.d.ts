import type { BackendAdapter } from '../contract.js';
export declare class BackendRegistry {
    private readonly adapters;
    register(adapter: BackendAdapter): void;
    get(id: string): BackendAdapter;
}
