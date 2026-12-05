// Entry for make.fun news-image-20261204: "Sum up 4 December's world news
// in one image". The picture itself is drawn by render.py (kept in this
// repository) and committed as entry.png; this program's whole job is to
// write those exact bytes to the output directory, identically every run.
import { copyFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

copyFileSync(source, target);

// Guard: the written file must be the committed image, byte for byte in
// size at least; a truncated copy would fail the gate as a broken PNG.
const written = statSync(target).size;
const expected = statSync(source).size;
if (written !== expected) {
  throw new Error(`entry.png copy incomplete: ${written} of ${expected} bytes`);
}
