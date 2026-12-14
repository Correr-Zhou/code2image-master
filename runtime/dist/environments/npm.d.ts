import type { EnvironmentProfile, PreparationOptions } from './contract.js';
import { type ProviderPlan } from './identity.js';
export declare function npmPlan(root: string, profile: EnvironmentProfile, options: PreparationOptions): Promise<ProviderPlan>;
