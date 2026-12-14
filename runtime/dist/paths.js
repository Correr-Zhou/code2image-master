import path from 'node:path';
import { lstat, realpath, stat } from 'node:fs/promises';
import { ArtworkError } from './errors.js';
export function relativePath(value) {
    if (!value || value.includes('\\') || value.includes('\0') ||
        path.posix.isAbsolute(value) || /^[A-Za-z]:/.test(value) ||
        value.split('/').some(part => part === '..' || part === '.' || part === '')) {
        throw new ArtworkError('INVALID_PATH', `Expected a project-relative file: ${value}`);
    }
    return value;
}
function isInside(root, candidate) {
    const relative = path.relative(root, candidate);
    return relative === '' || (!path.isAbsolute(relative) && relative !== '..' && !relative.startsWith(`..${path.sep}`));
}
/** Disk paths are literal POSIX paths. URL decoding belongs to the HTTP boundary. */
export async function resolveInside(root, relative, mustExist) {
    relativePath(relative);
    try {
        const canonicalRoot = await realpath(root);
        if (!(await stat(canonicalRoot)).isDirectory())
            throw new Error('Project root is not a directory');
        const absolute = path.resolve(canonicalRoot, ...relative.split('/'));
        let existing = absolute;
        while (true) {
            try {
                // lstat distinguishes missing paths from dangling symlinks: an existing
                // symlink with an unresolved target must never be treated as new output.
                await lstat(existing);
                break;
            }
            catch (error) {
                if (error.code !== 'ENOENT' || mustExist || existing === canonicalRoot)
                    throw error;
                existing = path.dirname(existing);
            }
        }
        const canonical = await realpath(existing);
        if (!isInside(canonicalRoot, canonical))
            throw new Error('Path resolves outside the project');
        const info = await stat(existing);
        if (existing === absolute ? !info.isFile() : !info.isDirectory()) {
            throw new Error(existing === absolute ? 'Expected a regular file' : 'Output parent is not a directory');
        }
        return absolute;
    }
    catch (error) {
        throw new ArtworkError('INVALID_PATH', `${relative}: ${error.message}`);
    }
}
