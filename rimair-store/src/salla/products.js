import { request, paginate } from './client.js';

/**
 * Product catalog operations against the Salla Admin API.
 *
 * Note: field names below follow the Salla Admin API v2. If your store is on a
 * different version, adjust the payload keys in createProduct/updateProduct.
 */

/** Fetch a single page of products. */
export function listProducts({ page = 1, perPage = 50, ...filters } = {}) {
  return request('products', { query: { page, per_page: perPage, ...filters } });
}

/** Async-iterate every product in the catalog (handles pagination). */
export function iterateProducts(filters = {}) {
  return paginate('products', filters);
}

/** Fetch one product by id. */
export function getProduct(id) {
  return request(`products/${id}`);
}

/** Create a product. `payload` follows the Salla product schema. */
export function createProduct(payload) {
  return request('products', { method: 'POST', body: payload });
}

/** Update a product by id. */
export function updateProduct(id, payload) {
  return request(`products/${id}`, { method: 'PUT', body: payload });
}

/** Delete a product by id. */
export function deleteProduct(id) {
  return request(`products/${id}`, { method: 'DELETE' });
}

/**
 * Normalise a raw Salla product into a flat row that's convenient for CSV
 * export and quick inspection. Tolerant of shape differences across API
 * versions (price may be a number or `{ amount, currency }`, SEO may live under
 * `metadata_*` or a nested `seo` object).
 */
export function flattenProduct(p) {
  return {
    id: p.id ?? '',
    sku: p.sku ?? '',
    name: p.name ?? '',
    price: p.price?.amount ?? p.price ?? '',
    quantity: p.quantity ?? '',
    status: p.status ?? '',
    metadata_title: p.metadata_title ?? p.seo?.title ?? '',
    metadata_description: p.metadata_description ?? p.seo?.description ?? '',
  };
}
