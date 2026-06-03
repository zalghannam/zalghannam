import { request, paginate } from './client.js';

/** Fetch a single page of categories. */
export function listCategories({ page = 1, perPage = 50 } = {}) {
  return request('categories', { query: { page, per_page: perPage } });
}

/** Async-iterate every category (handles pagination). */
export function iterateCategories() {
  return paginate('categories');
}
