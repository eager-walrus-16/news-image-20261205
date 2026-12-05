// Entry point for the news-image-20261205 entry.
//
// Copies the front-page image (entry.png, built by compose.py and
// committed at the repository root) to the output directory as
// entry.png, so the grader receives exactly the submitted image.
// Deterministic: a plain byte copy, no timestamps, no randomness,
// so the output file is byte-for-byte identical to the source.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

if (!existsSync(outDir)) {
  mkdirSync(outDir, { recursive: true });
}

copyFileSync(src, dst);
console.log(`wrote ${dst}`);
