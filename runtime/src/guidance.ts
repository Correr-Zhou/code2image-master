import { readFile } from 'node:fs/promises';

export interface Guidance { path: string; status: 'available' | 'missing' | 'remote'; text: string | null }

/** Selected references are text only: never import code, execute it, or fetch remote URLs. */
export async function readGuidance(file?: string): Promise<Guidance | null> {
  if (!file) return null;
  if (/^https?:\/\//i.test(file)) return { path: file, status: 'remote', text: null };
  try { return { path: file, status: 'available', text: await readFile(file, 'utf8') }; }
  catch (error) {
    if ((error as NodeJS.ErrnoException).code !== 'ENOENT') throw error;
    return { path: file, status: 'missing', text: null };
  }
}
