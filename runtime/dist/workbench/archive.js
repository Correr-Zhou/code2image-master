import { createReadStream, createWriteStream } from "node:fs";
import { readdir, lstat } from "node:fs/promises";
import { finished } from "node:stream/promises";
import { Zip, ZipPassThrough } from "fflate";
import path from "node:path";
import { resolveInside } from "../paths.js";
import { ArtworkError } from "../errors.js";
/** Stream only an already verified portable export; no archive format implementation. */
export async function zipDirectory(root, destination) {
    const files = [];
    const walk = async (dir) => {
        for (const e of await readdir(path.join(root, dir), {
            withFileTypes: true,
        })) {
            const relative = path.posix.join(dir, e.name);
            if (e.isDirectory())
                await walk(relative);
            else if (e.isFile())
                files.push(relative);
            else
                throw new ArtworkError("WB_INTEGRITY", "Archive cannot include links");
        }
    };
    await walk("");
    const output = createWriteStream(destination, { flags: "wx" });
    let failure;
    const completion = finished(output);
    void completion.catch(() => { });
    const zip = new Zip((error, data, final) => {
        if (error) {
            failure = error;
            output.destroy(error);
            return;
        }
        output.write(data);
        if (final)
            output.end();
    });
    try {
        for (const relative of files) {
            const file = await resolveInside(root, relative, true);
            if (!(await lstat(file)).isFile())
                throw new ArtworkError("WB_INTEGRITY", "Archive file changed");
            const entry = new ZipPassThrough(relative);
            zip.add(entry);
            for await (const chunk of createReadStream(file)) {
                if (failure)
                    throw failure;
                entry.push(new Uint8Array(chunk), false);
                if (output.writableLength > 1024 * 1024)
                    await new Promise((resolve, reject) => {
                        output.once("drain", resolve);
                        output.once("error", reject);
                    });
            }
            entry.push(new Uint8Array(), true);
        }
        zip.end();
        await completion;
    }
    catch (e) {
        zip.terminate();
        output.destroy();
        await completion.catch(() => { });
        throw e;
    }
}
