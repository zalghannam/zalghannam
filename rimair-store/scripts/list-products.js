#!/usr/bin/env node
/**
 * List products from the store.
 *
 * Usage:
 *   npm run products:list            # first 20 products
 *   npm run products:list -- 100     # first 100 products
 */
import { iterateProducts, flattenProduct } from '../src/salla/products.js';
import { log } from '../src/utils/logger.js';

const limit = Number(process.argv[2] ?? 20);

let count = 0;
console.log(['id', 'sku', 'price', 'qty', 'name'].join('\t'));
for await (const product of iterateProducts()) {
  const p = flattenProduct(product);
  console.log([p.id, p.sku || '-', p.price || '-', p.quantity || '-', p.name].join('\t'));
  if (++count >= limit) break;
}
log.ok(`Listed ${count} product(s).`);
