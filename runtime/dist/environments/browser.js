import { createRequire } from 'node:module';
import { realpath } from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { runCommand } from './command.js';
import { commandContext, environmentIdentity, nodeIdentity } from './identity.js';
import { bundleEvidence, discoverBundle } from './bundle.js';
import { ArtworkError } from '../errors.js';
export async function browserPlan(root, options) {
    const { chromium } = await import('playwright-core');
    const require = createRequire(import.meta.url);
    const library = pathToFileURL(require.resolve('playwright-core')).href;
    const cli = path.join(path.dirname(require.resolve('playwright-core')), 'cli.js');
    const node = await nodeIdentity(options, root);
    const bundle = await discoverBundle('browser', root, options);
    const configured = options.host.browser ?? process.env.CODE2IMAGE_BROWSER;
    const managedPath = chromium.executablePath();
    const suffix = managedPath.match(/chromium-[^/\\]+[/\\].*$/)?.[0];
    if (!suffix)
        throw new ArtworkError('ENVIRONMENT_UNAVAILABLE', 'Cannot determine the Playwright Chromium cache layout');
    const evidence = { provider: 'browser', providerVersion: '1', node, playwrightExecutable: path.basename(path.dirname(path.dirname(managedPath))) };
    const probeExecutable = async (selected, dependencyRoot, fromBundle = false) => {
        const executable = await realpath(selected);
        const args = options.host.browserArgs ?? [];
        if (!Array.isArray(args) || !args.every(arg => typeof arg === 'string'))
            throw new ArtworkError('ENVIRONMENT_OPTIONS', 'browserArgs must contain strings');
        const source = `const {chromium}=(await import(${JSON.stringify(library)})).default;
let browser;try {browser=await chromium.launch({executablePath:${JSON.stringify(executable)},headless:true,args:${JSON.stringify(args)},timeout:${options.host.timeoutMs ?? 60_000}});console.log(JSON.stringify({browserVersion:browser.version(),startup:'passed'}));}finally{await browser?.close();}`;
        const result = await runCommand({ ...commandContext(options, root), executable: node.executable, args: ['--input-type=module', '-e', source] });
        return { host: { ...options.host, browser: executable }, dependencyRoot, evidence: { ...evidence, ...(fromBundle ? bundleEvidence(bundle) : {}), executable, ...JSON.parse(result.stdout) }, hasThirdPartyDependencies: false };
    };
    const id = environmentIdentity([], evidence, 'playwright-chromium');
    return { id, evidence, explicit: configured !== undefined,
        largeAction: { program: 'chromium', source: 'https://cdn.playwright.dev/', permission: 'chromium',
            destination: 'entry/browsers', command: [node.executable, cli, 'install', 'chromium'] },
        existing: async () => {
            if (configured !== undefined)
                return probeExecutable(configured, root);
            if (bundle) {
                try {
                    return await probeExecutable(bundle.paths.browser, root, true);
                }
                catch (error) {
                    if (options.signal?.aborted)
                        throw error;
                }
            }
            try {
                await realpath(managedPath);
            }
            catch {
                return undefined;
            }
            return probeExecutable(managedPath, root);
        },
        probe: entry => probeExecutable(path.join(entry, 'browsers', suffix), entry),
        install: async (entry, logPath) => {
            // Enforce at the action boundary as well as in the preparation orchestrator.
            if (!options.allowLarge?.includes('chromium'))
                throw new ArtworkError('ENVIRONMENT_CONFIRMATION_REQUIRED', 'Explicit chromium download permission is required');
            await runCommand({ ...commandContext(options, entry), executable: node.executable, args: [cli, 'install', 'chromium'],
                env: { ...process.env, PLAYWRIGHT_BROWSERS_PATH: path.join(entry, 'browsers') }, logPath });
        } };
}
