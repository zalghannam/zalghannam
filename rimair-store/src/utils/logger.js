const stamp = () => new Date().toISOString();

/** Tiny timestamped logger so script output is easy to scan. */
export const log = {
  info: (...args) => console.log(`[${stamp()}] [info]`, ...args),
  warn: (...args) => console.warn(`[${stamp()}] [warn]`, ...args),
  error: (...args) => console.error(`[${stamp()}] [err ]`, ...args),
  ok: (...args) => console.log(`[${stamp()}] [ ok ]`, ...args),
};
