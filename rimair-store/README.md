# rimair.co — Store Ops & Automation

Code-first automation for the **rimair.co** [Salla](https://salla.dev) store, built
around the Salla **Admin API**. The current focus is the **product catalog**:
list, export, bulk import/update, and SEO clean-up.

> Zero heavyweight dependencies — plain Node.js (18+) using the built-in
> `fetch`, plus small CSV helpers.

## Setup

```bash
cd rimair-store
npm install          # installs csv-parse, csv-stringify, dotenv
cp .env.example .env # then paste your Salla Admin API access token
```

Get an access token from your [Salla Partners](https://salla.partners) app
(OAuth2) or a store access token, and put it in `.env`:

```ini
SALLA_ACCESS_TOKEN=your_token_here
```

## Usage

| Command | What it does |
| --- | --- |
| `npm run products:list` | Print products (`npm run products:list -- 100` for more). |
| `npm run products:export` | Dump the catalog to `data/export-products-<date>.csv`. |
| `npm run products:import -- <file.csv> --dry-run` | Preview create/update from CSV. |
| `npm run products:import -- <file.csv>` | Apply the CSV (rows with `id` update, without `id` create). |
| `npm run products:seo` | Preview SEO meta fills for products missing them. |
| `npm run products:seo -- --apply` | Write the SEO changes. |
| `npm run categories:list` | List store categories. |

### Typical catalog workflow

1. `npm run products:export` — pull the current catalog into a CSV.
2. Edit prices, names, quantities, or SEO fields in a spreadsheet.
3. `npm run products:import -- data/export-products-<date>.csv --dry-run` — review.
4. Drop `--dry-run` to apply.

See [`data/products.sample.csv`](data/products.sample.csv) for the column format.

## Project structure

```
rimair-store/
├── config/index.js        # env loading + config guard
├── src/
│   ├── salla/
│   │   ├── client.js      # fetch wrapper + pagination helper
│   │   ├── products.js    # product catalog operations
│   │   └── categories.js  # category operations
│   └── utils/
│       ├── csv.js         # read/write CSV
│       └── logger.js      # timestamped logging
├── scripts/               # runnable CLI entry points
└── data/                  # CSV templates & exports (real exports gitignored)
```

## Notes

- Field names follow the **Salla Admin API v2**. If your store responds with a
  different shape (e.g. SEO under a nested `seo` object, or `price` as
  `{ amount, currency }`), the helpers in `src/salla/products.js` already
  tolerate both — adjust `toPayload`/`flattenProduct` if your store differs.
- **Never commit `.env`** — it holds your API token (already gitignored).
- Always run imports and SEO updates with the preview/`--dry-run` flag first.

## Roadmap

- [ ] Product images upload from CSV/URL
- [ ] Inventory low-stock report + alerts
- [ ] Orders export & fulfillment status sync
- [ ] Scheduled runs (GitHub Actions) for nightly catalog export
