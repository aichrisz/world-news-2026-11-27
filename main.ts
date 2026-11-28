import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const input = process.env.MAKEFUN_INPUT_DIR ?? '/bot';
const output = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = join(input, 'entry.png');
const bytes = readFileSync(source);
if (bytes.length > 1048576) throw new Error('image exceeds 1 MiB');
if (bytes.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') throw new Error('not a PNG');
mkdirSync(output, { recursive: true });
copyFileSync(source, join(output, 'entry.png'));
