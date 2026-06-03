import 'dotenv/config';

/**
 * Centralised configuration, loaded from environment variables.
 * Copy `.env.example` to `.env` and fill in the values.
 */
function read(name, fallback) {
  const value = process.env[name] ?? fallback;
  return value;
}

export const config = {
  accessToken: read('SALLA_ACCESS_TOKEN', ''),
  apiBase: read('SALLA_API_BASE', 'https://api.salla.dev/admin/v2'),
  storeName: read('SALLA_STORE_NAME', 'rimair.co'),
};

/**
 * Throws a clear error if required config is missing. Call this at the top of
 * any script that talks to the API so failures are obvious instead of cryptic
 * 401s.
 */
export function assertConfigured() {
  if (!config.accessToken) {
    throw new Error(
      'SALLA_ACCESS_TOKEN is not set. Copy .env.example to .env and add your ' +
        'Salla Admin API access token before running store scripts.',
    );
  }
}
