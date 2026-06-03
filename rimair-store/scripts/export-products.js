#!/usr/bin/env node
/**
 * Export the full catalog to a CSV you can edit in a spreadsheet, then re-import
 * with `products:import`.
 *
 * Usage:
 *   npm run products:export                      # -> data/export-products-YYYY-MM-DD.csv
 *   npm run products:export -- data/catalog.csv  # custom path
 */
import { iterateProducts, flattenProduct } from '../src/salla/products.js';
import { writeCsv } from '../src/utils/csv.js';
import { log } from '../src/utils/logger.js';

const COLUMNS = [
  'id',
  'sku',
  'name',
  'price',
  'quantity',
  'status',
  'metadata_title',
  'metadata_description',
];

const today = new Date().toISOString().slice(0, 10);
const outPath = process.argv[2] ?? `data/export-products-${today}.csv`;

const rows = [];
for await (const product of iterateProducts()) {
  rows.push(flattenProduct(product));
}

await writeCsv(outPath, rows, COLUMNS);
log.ok(`Exported ${rows.length} product(s) to ${outPath}`);
