import type { PreparationOptions } from './contract.js';
import { type ProviderPlan } from './identity.js';
export declare function browserPlan(root: string, options: PreparationOptions): Promise<ProviderPlan>;
