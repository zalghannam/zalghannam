#!/usr/bin/env node
/**
 * List store categories (id, name) so you can organise the catalog.
 *
 * Usage:
 *   npm run categories:list
 */
import { iterateCategories } from '../src/salla/categories.js';
import { log } from '../src/utils/logger.js';

let count = 0;
console.log(['id', 'name'].join('\t'));
for await (const c of iterateCategories()) {
  console.log([c.id, c.name ?? '-'].join('\t'));
  count += 1;
}
log.ok(`Listed ${count} categor${count === 1 ? 'y' : 'ies'}.`);
