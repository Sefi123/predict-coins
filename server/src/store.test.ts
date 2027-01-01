import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

import { cleanNews, fileKV, Store } from './store.js';

const now = Date.parse('2026-12-30T12:00:00Z');
const row = (url: string, at = '2026-12-30T10:00:00Z', extra = {}) =>
  ({ url, title: 't', source: 's', category: 'crypto', published_at: at, coins: ['BTC'], level: 'info', tags: [], ...extra });
const tmpFile = () => join(mkdtempSync(join(tmpdir(), 'store-')), 'kv.json');

test('only web links and known categories get in', () => {
  assert.equal(cleanNews(row('javascript:alert(1)')), null);
  assert.equal(cleanNews(row('https://x/1', undefined, { category: 'gossip' })), null);
  assert.equal(cleanNews(row('https://x/1', 'not a date')), null);
  assert.equal(cleanNews(row('https://x/1'))?.published_at, '2026-12-30T10:00:00.000Z');
});

test('news is deduplicated by URL, pruned after 14 days, newest first, and survives a restart', async () => {
  const file = tmpFile();
  const s = new Store(fileKV(file));
  assert.equal(await s.addNews([row('https://x/1'), row('https://x/2', '2026-12-30T11:00:00Z'), row('https://x/old', '2026-12-01T00:00:00Z')], now), 2);
  assert.equal(await s.addNews([row('https://x/1'), row('https://x/3', '2026-12-30T09:00:00Z')], now), 1);
  assert.deepEqual((await s.news()).map((n) => n.url), ['https://x/2', 'https://x/1', 'https://x/3']);
  assert.deepEqual((await new Store(fileKV(file)).news()).map((n) => n.id), [2, 1, 3]);
});

test('latest run wins; the same hour is replaced, not duplicated', async () => {
  const s = new Store(fileKV(tmpFile()));
  assert.equal(await s.latestRun(), null);
  await s.putRun('2026-12-30T00:00:00Z', { v: 1 });
  await s.putRun('2026-12-30T12:00:00Z', { v: 2 });
  await s.putRun('2026-12-30T12:00:00+00:00', { v: 3 });
  await s.putRun('2026-12-29T12:00:00Z', { v: 0 }); // an older run arriving late doesn't replace the latest
  assert.deepEqual(await s.latestRun(), { v: 3 });
  assert.equal((await s.stats()).runs, 3);
  await assert.rejects(s.putRun('soon', {}));
});

test('analyze gate: once per 10 minutes, freed after a failure', async () => {
  const store = new Store(fileKV(tmpFile()));
  assert.equal((await store.claimAnalyze(now)).ok, true);
  assert.equal((await store.claimAnalyze(now + 60e3)).ok, false);
  assert.equal((await store.claimAnalyze(now + 11 * 60e3)).ok, true);
  await store.releaseAnalyze();
  assert.equal((await store.claimAnalyze(now + 11 * 60e3 + 1)).ok, true);
});
