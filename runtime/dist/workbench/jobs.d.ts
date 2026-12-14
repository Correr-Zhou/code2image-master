export interface JobRecord {
    id: string;
    status: "queued" | "running" | "succeeded" | "failed" | "cancelled";
    versionId?: string;
    error?: {
        code: string;
        message: string;
    };
    expectedRevision: string;
    startedAt: string;
    ownerPid: number;
}
export declare function publicJob(job: JobRecord): {
    id: string;
    status: "cancelled" | "failed" | "queued" | "running" | "succeeded";
    versionId?: string | undefined;
    error?: {
        code: string;
        message: string;
    } | undefined;
};
export declare function saveJob(root: string, job: JobRecord): Promise<void>;
/** Completed work stays queryable when its original server is no longer present. */
export declare function recoverJob(root: string, id: string): Promise<JobRecord | null>;
