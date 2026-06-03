import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { dirname } from 'node:path';
import { parse } from 'csv-parse/sync';
import { stringify } from 'csv-stringify/sync';

/** Read a CSV file into an array of row objects keyed by header. */
export async function readCsv(path) {
  const raw = await readFile(path, 'utf8');
  return parse(raw, { columns: true, skip_empty_lines: true, trim: true });
}

/** Write rows to a CSV file (creating parent dirs as needed). */
export async function writeCsv(path, rows, columns) {
  await mkdir(dirname(path), { recursive: true });
  const out = stringify(rows, { header: true, columns });
  await writeFile(path, out, 'utf8');
}
