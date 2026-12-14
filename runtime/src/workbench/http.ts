import type { IncomingMessage, ServerResponse } from "node:http";
import { ArtworkError } from "../errors.js";
/** Desktop browsers can forward the service to a different loopback port.
 * API authentication remains required before checking a mutation's origin. */
export function isLoopbackOrigin(origin: string): boolean {
  return /^http:\/\/(?:localhost|127\.0\.0\.1|\[::1\])(?::\d+)?$/.test(origin);
}
export function respond(
  res: ServerResponse,
  status: number,
  value: unknown,
  headers: Record<string, string> = {},
): void {
  res.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store",
    ...headers,
  });
  res.end(JSON.stringify(value));
}
export async function body(req: IncomingMessage): Promise<unknown> {
  if (req.headers["content-type"]?.split(";")[0] !== "application/json")
    throw new ArtworkError("WB_INVALID", "Expected JSON request");
  const chunks: Buffer[] = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 1024 * 1024)
      throw new ArtworkError("WB_INVALID", "Request too large");
    chunks.push(chunk);
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString("utf8"));
  } catch {
    throw new ArtworkError("WB_INVALID", "Malformed JSON");
  }
}
export function errorStatus(e: unknown): number {
  const code = e instanceof ArtworkError ? e.code : "";
  return code === "WB_CONFLICT" || code === "WB_BUSY"
    ? 409
    : code === "WB_NOT_FOUND"
      ? 404
      : code === "WB_PREREQUISITE"
        ? 412
        : code === "WB_INVALID" ||
            code === "INVALID_PATH" ||
            code === "DESTINATION_EXISTS"
          ? 400
          : 500;
}
