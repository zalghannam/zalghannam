#!/usr/bin/env node
/**
 * Find products missing SEO meta title/description and fill them with sensible
 * starter copy derived from the product name. Preview by default; pass --apply
 * to actually write the changes.
 *
 * Usage:
 *   npm run products:seo            # preview what would change
 *   npm run products:seo -- --apply # write the changes
 */
import { iterateProducts, updateProduct } from '../src/salla/products.js';
import { config } from '../config/index.js';
import { log } from '../src/utils/logger.js';

const apply = process.argv.includes('--apply');

let touched = 0;
let failed = 0;

for await (const p of iterateProducts()) {
  const hasTitle = p.metadata_title ?? p.seo?.title;
  const hasDescription = p.metadata_description ?? p.seo?.description;
  if (hasTitle && hasDescription) continue;

  const payload = {};
  if (!hasTitle) {
    payload.metadata_title = `${p.name} | ${config.storeName}`;
  }
  if (!hasDescription) {
    payload.metadata_description = `Shop ${p.name} at ${config.storeName}. Quality you can trust, fast shipping, and easy returns.`;
  }

  if (!apply) {
    log.info(`[preview] #${p.id} ${p.name}`, payload);
    touched += 1;
    continue;
  }

  try {
    await updateProduct(p.id, payload);
    touched += 1;
    log.ok(`SEO updated #${p.id} — ${p.name}`);
  } catch (error) {
    failed += 1;
    log.error(`#${p.id} failed:`, error.status ?? '', JSON.stringify(error.body ?? error.message));
  }
}

if (apply) {
  log.ok(`Done. updated=${touched} failed=${failed}`);
} else {
  log.ok(`Would update ${touched} product(s). Re-run with --apply to write the changes.`);
}
