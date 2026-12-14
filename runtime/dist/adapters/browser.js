import { createHash } from 'node:crypto';
import { constants } from 'node:fs';
import { access, mkdir, realpath, rm, stat, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { PNG } from 'pngjs';
import { ArtworkError } from '../errors.js';
import { resolveInside } from '../paths.js';
import { parseBrowserOptions, serveArtwork } from './browser-server.js';
const adapterVersion = '1';
const cacheReason = 'Browser output depends on system fonts, graphics drivers and native rendering facilities outside the cache fingerprint';
async function executable(host) {
    try {
        // Import only for a selected browser backend; reuse its matching cache layout.
        const { chromium } = await import('playwright-core');
        const selected = host.browser ?? process.env.CODE2IMAGE_BROWSER ?? chromium.executablePath();
        const actual = await realpath(selected);
        if (!(await stat(actual)).isFile())
            throw new Error('Browser executable is not a regular file');
        await access(actual, constants.X_OK);
        return actual;
    }
    catch (error) {
        throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', `browser executable unavailable: ${error.message}`);
    }
}
function browserArgs(host) {
    const args = host.browserArgs ?? [];
    if (!Array.isArray(args) || !args.every(arg => typeof arg === 'string')) {
        throw new ArtworkError('BROWSER_OPTIONS', 'browserArgs must be an array of strings');
    }
    return [...args];
}
async function probe(host) {
    const observed = { executable: await executable(host), browserArgs: browserArgs(host),
        version: 'not-measured', versionSource: 'Observed in run without an additional browser launch' };
    return { backend: 'browser', adapterVersion, cacheEligible: false, cacheReason, evidence: observed,
        fingerprint: createHash('sha256').update(JSON.stringify({ adapterVersion, observed })).digest('hex') };
}
async function run(context) {
    const nodeId = context.node.id;
    const options = parseBrowserOptions(context);
    const outputs = Object.entries(context.node.outputs);
    if (outputs.length !== 1 || outputs[0][0] !== 'image' || outputs[0][1].mediaType !== 'image/png') {
        throw new ArtworkError('BROWSER_OPTIONS', 'Browser v1 requires exactly one image output with mediaType image/png', nodeId);
    }
    const timeoutMs = context.host.timeoutMs ?? 60_000;
    if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) {
        throw new ArtworkError('BROWSER_OPTIONS', 'timeoutMs must be positive and finite', nodeId);
    }
    if (context.signal?.aborted)
        throw new ArtworkError('BROWSER_ABORTED', 'Browser aborted before starting', nodeId);
    let browser;
    let browserContext;
    let server;
    const checks = [];
    const log = [];
    const logLine = (line) => { log.push(line); };
    let failure;
    let closing = false;
    let rejectFailure;
    const failed = new Promise((_resolve, reject) => { rejectFailure = reject; });
    void failed.catch(() => { });
    const fail = (code, subject, kind, detail) => {
        if (closing)
            return; // Intentional teardown can cancel irrelevant pending requests.
        logLine(`${kind}: ${detail}`);
        checks.push({ subject, kind, status: 'fail', detail });
        if (!failure) {
            failure = new ArtworkError(code, detail, nodeId);
            rejectFailure(failure);
        }
    };
    const abort = () => fail('BROWSER_ABORTED', nodeId, 'abort', 'Browser aborted');
    const timer = setTimeout(() => fail('BROWSER_TIMEOUT', nodeId, 'readiness', `Browser timed out after ${timeoutMs}ms`), timeoutMs);
    context.signal?.addEventListener('abort', abort, { once: true });
    const deadline = Date.now() + timeoutMs;
    const remaining = () => Math.max(1, deadline - Date.now());
    const guard = (operation) => Promise.race([operation, failed]);
    const checkFailure = () => { if (failure)
        throw failure; };
    const imagePath = path.join(context.request.outputDir, 'image.png');
    try {
        await mkdir(context.workDir, { recursive: true });
        await mkdir(context.request.outputDir, { recursive: true });
        await resolveInside(context.request.outputDir, 'image.png', false);
        await rm(context.responsePath, { force: true });
        await rm(imagePath, { force: true });
        const selected = await executable(context.host);
        const args = browserArgs(context.host);
        checkFailure();
        server = await serveArtwork(context);
        logLine(`server: ${server.origin}`);
        checkFailure();
        const { chromium } = await import('playwright-core');
        // Do not race acquisition: its owner must receive the handle before cleanup.
        // Launch has the remaining deadline; abort is checked as soon as it resolves.
        browser = await chromium.launch({ executablePath: selected, headless: true,
            args: [...args, '--force-color-profile=srgb', '--enable-automation'], timeout: remaining() });
        checkFailure();
        const cdp = await browser.newBrowserCDPSession();
        const { arguments: launchArguments } = await guard(cdp.send('Browser.getBrowserCommandLine'));
        await cdp.detach();
        logLine(`launchArguments: ${JSON.stringify(launchArguments)}`);
        browserContext = await browser.newContext({ viewport: { width: context.request.canvas.width, height: context.request.canvas.height },
            deviceScaleFactor: 1, colorScheme: 'light', serviceWorkers: 'block' });
        checkFailure();
        const origin = server.origin;
        await browserContext.route('**/*', async (route) => {
            const url = route.request().url();
            const parsed = new URL(url);
            if (parsed.protocol === 'data:' || parsed.protocol === 'blob:' || parsed.origin === origin) {
                await route.continue().catch(() => { });
            }
            else {
                fail('BROWSER_RESOURCE', url, 'network-policy', `Blocked external URL; resources must use this artwork origin: ${url}`);
                await route.abort('blockedbyclient').catch(() => { });
            }
        });
        // WebSockets bypass HTTP routing. The artwork server exposes files only.
        await browserContext.routeWebSocket('**/*', socket => {
            fail('BROWSER_RESOURCE', socket.url(), 'network-policy', `Blocked WebSocket URL: ${socket.url()}`);
            socket.close();
        });
        await browserContext.addInitScript(serialized => {
            window.code2image = { request: JSON.parse(serialized), ready: false, error: null };
        }, JSON.stringify(server.request));
        const attach = (page) => {
            page.on('console', message => logLine(`console.${message.type()}: ${message.text()}`));
            page.on('pageerror', error => fail('BROWSER_SCRIPT', nodeId, 'pageerror', error.message));
            page.on('requestfailed', request => fail('BROWSER_RESOURCE', request.url(), 'requestfailed', `${request.url()}: ${request.failure()?.errorText ?? 'Request failed'}`));
            page.on('response', response => {
                if (response.status() >= 400)
                    fail('BROWSER_RESOURCE', response.url(), 'resource-response', `HTTP ${response.status()}: ${response.url()}`);
            });
        };
        browserContext.on('page', attach);
        const page = await browserContext.newPage();
        checkFailure();
        await guard(page.goto(server.entryUrl, { waitUntil: 'domcontentloaded', timeout: remaining() }));
        await guard(page.waitForFunction(() => {
            const state = window.code2image;
            return state?.ready === true || state?.error != null;
        }, undefined, { timeout: remaining(), polling: 'raf' }));
        const explicitError = await guard(page.evaluate(() => window.code2image.error));
        if (explicitError !== null)
            throw new ArtworkError('BROWSER_ARTWORK', `Artwork error: ${String(explicitError)}`, nodeId);
        logLine('readiness: explicit ready received');
        checks.push({ subject: nodeId, kind: 'readiness', status: 'pass', detail: 'Artwork set code2image.ready = true' });
        const measured = await guard(page.evaluate(async ({ fonts }) => {
            await document.fonts.ready;
            await Promise.all(Array.from(document.images, image => image.decode()));
            const results = [];
            for (const font of fonts) {
                const faces = await document.fonts.load(font.css, font.text);
                const checked = document.fonts.check(font.css, font.text);
                // Chromium can return true for a missing family through fallback. A
                // declared font is an explicit FontFace/@font-face loading requirement.
                results.push({ ...font, checked, loadedFaceCount: faces.length,
                    faces: faces.map(face => ({ family: face.family, status: face.status })),
                    loaded: faces.length > 0 && faces.every(face => face.status === 'loaded') && checked });
            }
            await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve())));
            const probeCanvas = document.createElement('canvas');
            const gl = probeCanvas.getContext('webgl2') ?? probeCanvas.getContext('webgl');
            const debug = gl?.getExtension('WEBGL_debug_renderer_info');
            return { fonts: results, imageCount: document.images.length,
                webgl: gl ? { available: true, version: String(gl.getParameter(gl.VERSION)),
                    renderer: String(gl.getParameter(debug?.UNMASKED_RENDERER_WEBGL ?? gl.RENDERER)) } :
                    { available: false, renderer: 'not-measured', version: 'not-measured' } };
        }, { fonts: options.fonts }));
        checks.push({ subject: nodeId, kind: 'image-decode', status: 'pass', detail: `Decoded ${measured.imageCount} document images` });
        for (const font of measured.fonts) {
            checks.push({ subject: font.css, kind: 'font-load', status: font.loaded ? 'pass' : 'fail',
                detail: `${font.loadedFaceCount} explicit faces loaded; check=${font.checked}; required fonts must refer to registered FontFace/@font-face families` });
            checks.push({ subject: font.css, kind: 'font-glyph-coverage', status: 'not-measured',
                detail: 'FontFace loading and FontFaceSet.check do not attest individual glyph coverage or fallback' });
            if (!font.loaded)
                throw new ArtworkError('BROWSER_FONT', `Required font did not load explicit faces: ${font.css}; fallback check alone is insufficient`, nodeId);
        }
        const locator = page.locator(options.selector);
        if (await guard(locator.count()) !== 1)
            throw new ArtworkError('BROWSER_SELECTOR', `Selector must match exactly one element: ${options.selector}`, nodeId);
        const bounds = await guard(locator.boundingBox());
        if (!bounds || bounds.width !== context.request.canvas.width || bounds.height !== context.request.canvas.height) {
            throw new ArtworkError('BROWSER_SELECTOR', `Selector dimensions must equal ${context.request.canvas.width} x ${context.request.canvas.height}; got ${bounds ? `${bounds.width} x ${bounds.height}` : 'no visible bounds'}`, nodeId);
        }
        checks.push({ subject: options.selector, kind: 'selector-size', status: 'pass', detail: `${bounds.width} x ${bounds.height} CSS pixels, deviceScaleFactor=1` });
        checkFailure();
        // Artwork authors freeze their intended frame before ready. Fast-forwarding
        // animations here can change both the scene and its already checked bounds.
        const screenshot = await guard(locator.screenshot({ path: imagePath, type: 'png', omitBackground: true,
            scale: 'css', timeout: remaining() }));
        checkFailure();
        const { width, height } = PNG.sync.read(screenshot);
        if (width !== context.request.canvas.width || height !== context.request.canvas.height) {
            fail('BROWSER_SCREENSHOT', options.selector, 'screenshot-size', `PNG dimensions must equal ${context.request.canvas.width} x ${context.request.canvas.height}; got ${width} x ${height}`);
            checkFailure();
        }
        checks.push({ subject: options.selector, kind: 'screenshot-size', status: 'pass', detail: `${width} x ${height} PNG pixels` });
        checks.push({ subject: nodeId, kind: 'resource-load', status: 'pass', detail: 'No observed page errors, failed requests, blocked external resources or HTTP errors' });
        const response = { protocolVersion: 1, artifacts: { image: { path: 'image.png', mediaType: 'image/png' } }, diagnostics: [] };
        const evidence = { executable: selected, browserVersion: browser.version(), browserArgs: args, launchArguments,
            colorSpace: 'srgb', deviceScaleFactor: 1, viewport: { width: context.request.canvas.width, height: context.request.canvas.height },
            webgl: measured.webgl, packageFiles: server.packageFiles, fonts: measured.fonts,
            fontGlyphCoverage: 'not-measured', cacheEligible: false, cacheReason };
        await writeFile(context.responsePath, JSON.stringify(response, null, 2));
        checkFailure();
        return { response, checks, evidence };
    }
    catch (error) {
        const actual = failure ?? error;
        logLine(`error: ${actual.message}`);
        throw new ArtworkError(actual instanceof ArtworkError ? actual.code : 'BROWSER_RUN', actual.message, nodeId);
    }
    finally {
        closing = true;
        clearTimeout(timer);
        context.signal?.removeEventListener('abort', abort);
        // Close in ownership order even when an earlier close fails.
        const cleanupErrors = [];
        for (const resource of [browserContext, browser, server]) {
            try {
                await resource?.close();
            }
            catch (error) {
                cleanupErrors.push(error.message);
            }
        }
        if (cleanupErrors.length)
            logLine(`cleanup: ${cleanupErrors.join('; ')}`);
        await mkdir(context.workDir, { recursive: true });
        await writeFile(path.join(context.workDir, 'worker.log'), `${log.join('\n')}\n`);
    }
}
export function createBrowserAdapter() { return { id: 'browser', probe, run }; }
