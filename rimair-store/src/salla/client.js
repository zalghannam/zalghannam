import { config, assertConfigured } from '../../config/index.js';

/**
 * Thin wrapper around the Salla Admin API using the built-in fetch (Node 18+).
 *
 * @param {string} path   API path, e.g. "products" or "products/123".
 * @param {object} [opts]
 * @param {string} [opts.method]  HTTP method (default GET).
 * @param {object} [opts.query]   Query params; null/undefined values are dropped.
 * @param {object} [opts.body]    JSON body for POST/PUT.
 * @param {object} [opts.headers] Extra headers.
 * @returns {Promise<object>} Parsed JSON response.
 */
export async function request(path, { method = 'GET', query, body, headers } = {}) {
  assertConfigured();

  const base = config.apiBase.endsWith('/') ? config.apiBase : `${config.apiBase}/`;
  const url = new URL(String(path).replace(/^\//, ''), base);
  if (query) {
    for (const [key, value] of Object.entries(query)) {
      if (value !== undefined && value !== null && value !== '') {
        url.searchParams.set(key, value);
      }
    }
  }

  const response = await fetch(url, {
    method,
    headers: {
      Authorization: `Bearer ${config.accessToken}`,
      Accept: 'application/json',
      ...(body ? { 'Content-Type': 'application/json' } : {}),
      ...headers,
    },
    body: body ? JSON.stringify(body) : undefined,
  });

  const text = await response.text();
  let payload;
  try {
    payload = text ? JSON.parse(text) : {};
  } catch {
    payload = { raw: text };
  }

  if (!response.ok) {
    const error = new Error(
      `Salla API ${method} ${path} failed: ${response.status} ${response.statusText}`,
    );
    error.status = response.status;
    error.body = payload;
    throw error;
  }

  return payload;
}

/**
 * Iterate every item of a paginated collection endpoint, yielding one item at a
 * time so callers don't have to hold the whole catalog in memory.
 *
 * Salla returns `{ data: [...], pagination: { currentPage, totalPages, ... } }`.
 *
 * @param {string} path           Collection path, e.g. "products".
 * @param {object} [query]        Extra query params (filters, per_page, ...).
 */
export async function* paginate(path, query = {}) {
  let page = 1;
  for (;;) {
    const res = await request(path, { query: { per_page: 50, ...query, page } });
    const items = Array.isArray(res.data) ? res.data : [];
    for (const item of items) yield item;

    const pg = res.pagination;
    const totalPages = pg?.totalPages ?? pg?.total_pages;
    if (!totalPages || page >= totalPages || items.length === 0) break;
    page += 1;
  }
}
