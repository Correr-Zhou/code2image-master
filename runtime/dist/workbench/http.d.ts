import type { IncomingMessage, ServerResponse } from "node:http";
/** Desktop browsers can forward the service to a different loopback port.
 * API authentication remains required before checking a mutation's origin. */
export declare function isLoopbackOrigin(origin: string): boolean;
export declare function respond(res: ServerResponse, status: number, value: unknown, headers?: Record<string, string>): void;
export declare function body(req: IncomingMessage): Promise<unknown>;
export declare function errorStatus(e: unknown): number;
