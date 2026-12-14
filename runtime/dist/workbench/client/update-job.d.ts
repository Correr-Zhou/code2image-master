import type { WorkbenchAPI } from "./api.js";
import type { UpdateJob } from "./model.js";
/** Retry only the read of a known job; never resubmit the rendering command. */
export declare function readUpdateJob(api: Pick<WorkbenchAPI, "request">, id: unknown, pause?: (ms: number) => Promise<unknown>): Promise<UpdateJob>;
