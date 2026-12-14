export class ApiError extends Error {
    code;
    status;
    constructor(code, status, message) {
        super(message);
        this.code = code;
        this.status = status;
    }
}
export class WorkbenchAPI {
    token;
    blobs = new Map();
    constructor() {
        this.token = sessionStorage.getItem("c2i-token") ?? "";
        this.acceptTokenFragment();
        window.addEventListener("hashchange", () => {
            // Reopening an existing tab with a token may only change its fragment.
            if (this.acceptTokenFragment())
                location.reload();
        });
    }
    acceptTokenFragment() {
        const fragment = new URLSearchParams(location.hash.slice(1)), incoming = fragment.get("token");
        if (!incoming)
            return false;
        this.token = incoming;
        sessionStorage.setItem("c2i-token", incoming);
        history.replaceState(null, "", location.pathname + location.search);
        return true;
    }
    async failure(response, fallback) {
        const error = await response.json().catch(() => ({}));
        const code = response.status === 401 ? "WB_UNAUTHORIZED"
            : response.status === 403 ? "WB_FORBIDDEN" : "WB_FAILED";
        return new ApiError(error.code ?? code, response.status, error.message ?? fallback);
    }
    async request(route, method = "GET", value) {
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
        return response.json();
    }
    async state(etag) {
        const response = await fetch("/api/state", {
            headers: {
                Authorization: "Bearer " + this.token,
                ...(etag ? { "If-None-Match": etag } : {}),
            },
        });
        if (response.status === 304)
            return { etag: etag };
        if (!response.ok)
            throw await this.failure(response, "Cannot read artwork");
        return {
            value: (await response.json()),
            etag: response.headers.get("etag") ?? "",
        };
    }
    async blob(route) {
        const response = await fetch("/api/" + route, {
            // Assets are already cached as object URLs for this page.
            cache: "no-store",
            headers: { Authorization: "Bearer " + this.token },
        });
        if (!response.ok)
            throw await this.failure(response, "Cannot read resource");
        return response.blob();
    }
    async asset(id) {
        let url = this.blobs.get(id);
        if (!url) {
            url = URL.createObjectURL(await this.blob("assets/" + id));
            this.blobs.set(id, url);
        }
        return url;
    }
    async download(id, name) {
        const url = URL.createObjectURL(await this.blob("downloads/" + id)), a = document.createElement("a");
        a.href = url;
        a.download = name;
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 10000);
    }
}
