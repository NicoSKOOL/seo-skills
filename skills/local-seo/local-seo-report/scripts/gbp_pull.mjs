// Pull a Google Business Profile's weekly performance + search keywords from Zernio.
// These two datasets are SDK-only (the zernio CLI does not expose them).
// Reviews and posts are pulled separately via the CLI in the SKILL workflow.
//
// Usage:
//   node gbp_pull.mjs --account <zernioAccountId> --from YYYY-MM-DD --to YYYY-MM-DD
//
// Requires:  npm install @zernio/node   (and an authenticated ~/.zernio/config.json)
// Prints compact JSON: { dateRange, performance, searchKeywords }

import Zernio from '@zernio/node';
import fs from 'fs';
import os from 'os';
import path from 'path';

function arg(name, def = undefined) {
  const i = process.argv.indexOf(`--${name}`);
  return i > -1 ? process.argv[i + 1] : def;
}

const accountId = arg('account');
const startDate = arg('from');
const endDate = arg('to');
if (!accountId || !startDate || !endDate) {
  console.error('Usage: node gbp_pull.mjs --account <id> --from YYYY-MM-DD --to YYYY-MM-DD');
  process.exit(1);
}

const key = JSON.parse(
  fs.readFileSync(path.join(os.homedir(), '.zernio/config.json'), 'utf8')
).apiKey;
const zernio = new Zernio({ apiKey: key, baseURL: 'https://zernio.com/api' });

const out = { dateRange: { startDate, endDate }, performance: null, searchKeywords: null, errors: [] };

try {
  const perf = await zernio.analytics.getGoogleBusinessPerformance({
    query: { accountId, startDate, endDate },
  });
  out.performance = perf.data ?? perf;
} catch (e) {
  out.errors.push(`performance: ${e?.status || ''} ${e?.message || e}`);
}

try {
  const kw = await zernio.analytics.getGoogleBusinessSearchKeywords({
    query: { accountId, startDate, endDate },
  });
  out.searchKeywords = kw.data ?? kw;
} catch (e) {
  out.errors.push(`searchKeywords: ${e?.status || ''} ${e?.message || e}`);
}

console.log(JSON.stringify(out, null, 2));
