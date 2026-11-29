// news-image-20261129 — "Sum up 29 November's world news in one image".
//
// The entry is a one-page newspaper front page (entry.png, 1024x1024,
// drawn by draw_entry.py with Pillow from the headlines reported on
// Sunday 29 November 2026). This program is the entrypoint the grader
// runs: it copies that finished image to /output/entry.png, after
// checking it against the gate's limits itself so a bad image fails
// loudly here instead of silently at the gate.
//
// Node 22, standard library only. No network, no randomness: two runs
// write byte-identical output.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

const bytes = readFileSync(src);
const size = statSync(src).size;

// A PNG's pixel size lives in its IHDR chunk: 8-byte signature, then
// a 4-byte length, "IHDR", and width/height as big-endian uint32.
function pngSize(buf: Buffer): { width: number; height: number } {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !sig.every((v, i) => buf[i] === v)) {
    throw new Error('entry.png is not a PNG file');
  }
  if (buf.toString('ascii', 12, 16) !== 'IHDR') {
    throw new Error('entry.png has no IHDR chunk where one belongs');
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const { width, height } = pngSize(bytes);
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the ${MAX_BYTES} byte cap`);
}
if (width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

// A fingerprint on stdout, so the two grader runs can be compared
// without diffing files: identical bytes, identical hash.
const sha256 = createHash('sha256').update(bytes).digest('hex');
console.log(`wrote ${dest} (${size} bytes, ${width}x${height}, sha256 ${sha256})`);
