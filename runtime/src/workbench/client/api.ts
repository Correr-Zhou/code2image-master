export class ApiError extends Error {
  constructor(
    public code: string,
    public status: number,
    message: string,
  ) {
    super(message);
  }
}
export class WorkbenchAPI {
  private token: string;
  private blobs = new Map<string, string>();
  constructor() {
    this.token = sessionStorage.getItem("c2i-token") ?? "";
    this.acceptTokenFragment();
    window.addEventListener("hashchange", () => {
      // Reopening an existing tab with a token may only change its fragment.
      if (this.acceptTokenFragment()) location.reload();
    });
  }
  private acceptTokenFragment(): boolean {
    const fragment = new URLSearchParams(location.hash.slice(1)),
      incoming = fragment.get("token");
    if (!incoming) return false;
    this.token = incoming;
    sessionStorage.setItem("c2i-token", incoming);
    history.replaceState(null, "", location.pathname + location.search);
    return true;
  }
  private async failure(response: Response, fallback: string): Promise<ApiError> {
    const error: { code?: string; message?: string } = await response.json().catch(() => ({}));
    const code = response.status === 401 ? "WB_UNAUTHORIZED"
      : response.status === 403 ? "WB_FORBIDDEN" : "WB_FAILED";
    return new ApiError(error.code ?? code, response.status, error.message ?? fallback);
  }
  async request<T>(route: string, method = "GET", value?: unknown): Promise<T> {
    const response = await fetch("/api/" + route, {
      method,
      headers: {
        Authorization: "Bearer " + this.token,
        ...(value === undefined ? {} : { "Content-Type": "application/json" }),
      },
      body: value === undefined ? undefined : JSON.stringify(value),
    });
    if (!response.ok) {
      throw await this.failure(response, `Request failed (${response.status})`);
    }
    return response.json() as Promise<T>;
  }
  async state<T>(etag?: string): Promise<{ value?: T; etag: string }> {
    const response = await fetch("/api/state", {
      headers: {
        Authorization: "Bearer " + this.token,
        ...(etag ? { "If-None-Match": etag } : {}),
      },
    });
    if (response.status === 304) return { etag: etag! };
    if (!response.ok)
      throw await this.failure(response, "Cannot read artwork");
    return {
      value: (await response.json()) as T,
      etag: response.headers.get("etag") ?? "",
    };
  }
  async blob(route: string): Promise<Blob> {
    const response = await fetch("/api/" + route, {
      // Assets are already cached as object URLs for this page.
      cache: "no-store",
      headers: { Authorization: "Bearer " + this.token },
    });
    if (!response.ok)
      throw await this.failure(response, "Cannot read resource");
    return response.blob();
  }
  async asset(id: string): Promise<string> {
    let url = this.blobs.get(id);
    if (!url) {
      url = URL.createObjectURL(await this.blob("assets/" + id));
      this.blobs.set(id, url);
    }
    return url;
  }
  async download(id: string, name: string): Promise<void> {
    const url = URL.createObjectURL(await this.blob("downloads/" + id)),
      a = document.createElement("a");
    a.href = url;
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 10000);
  }
}
