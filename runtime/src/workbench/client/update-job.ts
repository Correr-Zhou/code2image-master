import type { WorkbenchAPI } from "./api.js";
import type { UpdateJob } from "./model.js";
import { ApiError } from './api.js';

/** Retry only the read of a known job; never resubmit the rendering command. */
export async function readUpdateJob(api: Pick<WorkbenchAPI, "request">, id: unknown, pause = (ms: number) => new Promise(resolve => setTimeout(resolve, ms))) {
    if (typeof id !== 'string' || !/^[A-Za-z0-9_-]{1,160}$/.test(id))
        throw new ApiError('WB_JOB_LOST', 404, 'The update did not return a valid task identifier');
    for (let attempt = 0; ; attempt++) {
        try { return await api.request<UpdateJob>('jobs/' + id); }
        catch (error) {
            if (error instanceof ApiError && error.status === 404)
                throw new ApiError('WB_JOB_LOST', 404, error.message);
            const transient = error instanceof TypeError || error instanceof Error && error.name === 'AbortError' || error instanceof ApiError && error.status >= 500;
            if (!transient || attempt >= 2) throw error;
            await pause(400 * (attempt + 1));
        }
    }
}
