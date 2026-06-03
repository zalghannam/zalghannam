#!/usr/bin/env node
/**
 * Create or update products from a CSV file.
 *   - Rows WITH an `id` are updated.
 *   - Rows WITHOUT an `id` are created.
 *
 * Always preview first with --dry-run.
 *
 * Usage:
 *   npm run products:import -- data/products.sample.csv --dry-run
 *   npm run products:import -- data/products.sample.csv
 */
import { readCsv } from '../src/utils/csv.js';
import { createProduct, updateProduct } from '../src/salla/products.js';
import { log } from '../src/utils/logger.js';

const file = process.argv[2];
const dryRun = process.argv.includes('--dry-run');

if (!file || file.startsWith('--')) {
  log.error('Usage: npm run products:import -- <file.csv> [--dry-run]');
  process.exit(1);
}

/** Build a Salla product payload from a CSV row, dropping empty fields. */
function toPayload(row) {
  const payload = { name: row.name };
  if (row.price) payload.price = Number(row.price);
  if (row.sku) payload.sku = row.sku;
  if (row.quantity) payload.quantity = Number(row.quantity);
  if (row.status) payload.status = row.status;
  if (row.metadata_title) payload.metadata_title = row.metadata_title;
  if (row.metadata_description) payload.metadata_description = row.metadata_description;
  return payload;
}

const rows = await readCsv(file);
log.info(`Loaded ${rows.length} row(s) from ${file}${dryRun ? ' (dry run — no writes)' : ''}`);

let created = 0;
let updated = 0;
let failed = 0;

for (const row of rows) {
  const payload = toPayload(row);
  const action = row.id ? 'update' : 'create';

  if (dryRun) {
    log.info(`[dry-run] ${action} ${row.id ? `#${row.id} ` : ''}${row.name}`, payload);
    continue;
  }

  try {
    if (row.id) {
      await updateProduct(row.id, payload);
      updated += 1;
      log.ok(`Updated #${row.id} — ${row.name}`);
    } else {
      const res = await createProduct(payload);
      created += 1;
      log.ok(`Created #${res.data?.id ?? '?'} — ${row.name}`);
    }
  } catch (error) {
    failed += 1;
    log.error(`Row failed (${row.name}):`, error.status ?? '', JSON.stringify(error.body ?? error.message));
  }
}

if (!dryRun) {
  log.ok(`Done. created=${created} updated=${updated} failed=${failed}`);
}
