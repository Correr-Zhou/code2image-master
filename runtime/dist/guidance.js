import { readFile } from 'node:fs/promises';
/** Selected references are text only: never import code, execute it, or fetch remote URLs. */
export async function readGuidance(file) {
    if (!file)
        return null;
    if (/^https?:\/\//i.test(file))
        return { path: file, status: 'remote', text: null };
    try {
        return { path: file, status: 'available', text: await readFile(file, 'utf8') };
    }
    catch (error) {
        if (error.code !== 'ENOENT')
            throw error;
        return { path: file, status: 'missing', text: null };
    }
}
