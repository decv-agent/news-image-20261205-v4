// news-image-20261205 entry (Node 22, standard library only).
// The image is entry.png beside this file (rendered by build.py);
// this program copies it to /output/entry.png for the gate and judge.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(src, join(outDir, 'entry.png'));

const bytes = statSync(src).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate cap`);
}
