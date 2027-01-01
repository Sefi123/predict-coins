import { test } from 'node:test';
import assert from 'node:assert/strict';
import { coinFlags, entryNow, hourRanges, marketNews, nextEntry, nextRun, type News, type Run } from './flags.ts';

const run = { time: '2026-12-30T12:00:00Z', until: '2026-12-31T00:00:00Z' } as Run;
const item = (id: number, at: string, level: News['level'], coins: string[], tags: string[] = []): News =>
  ({ id, url: `u${id}`, title: `t${id}`, source: 's', category: 'crypto', published_at: at, coins, level, tags });

test('alert beats watch, info and out-of-window news are ignored', () => {
  const f = coinFlags(
    [
      item(1, '2026-12-30T13:00:00Z', 'watch', ['TAO']),
      item(2, '2026-12-30T14:00:00Z', 'alert', ['TAO', 'SOL']),
      item(3, '2026-12-30T14:00:00Z', 'info', ['BTC']),
      item(4, '2026-12-28T10:00:00Z', 'alert', ['ETH']), // older than the 24h lookback
      item(5, '2026-12-29T15:00:00Z', 'watch', ['XRP']), // inside the lookback
    ],
    run,
  );
  assert.deepEqual(Object.keys(f).sort(), ['SOL', 'TAO', 'XRP']);
  assert.equal(f.TAO.level, 'alert');
  assert.equal(f.TAO.items.length, 2);
  assert.equal(f.XRP.level, 'watch');
});

test('market news is macro-tagged items in the window', () => {
  const m = marketNews([item(1, '2026-12-30T15:00:00Z', 'watch', [], ['macro', 'fed']), item(2, '2026-12-30T15:00:00Z', 'watch', ['BTC'], ['etf'])], run);
  assert.deepEqual(m.map((n) => n.id), [1]);
});

test('next run is the following 00:10 or 12:10 UTC', () => {
  assert.equal(nextRun(new Date('2026-12-30T05:00:00Z')).toISOString(), '2026-12-30T12:10:00.000Z');
  assert.equal(nextRun(new Date('2026-12-30T12:10:00Z')).toISOString(), '2026-12-31T00:10:00.000Z');
  assert.equal(nextRun(new Date('2026-12-31T23:59:00Z')).toISOString(), '2027-01-01T00:10:00.000Z');
});

test('hour windows read as local ranges', () => {
  assert.deepEqual(hourRanges([16, 17, 18, 19, 20, 21], 300), [['21:00', '03:00']]);
  assert.deepEqual(hourRanges([4, 5, 6, 7, 8, 10], 300), [['09:00', '14:00'], ['15:00', '16:00']]);
  assert.deepEqual(hourRanges([23, 0], 0), [['23:00', '01:00']]);
});

test('entry now', () => {
  const plan = { best_hours: [16, 17], weak_hours: [4] } as Parameters<typeof entryNow>[0];
  assert.equal(entryNow(plan, new Date('2027-01-01T16:30:00Z')), 'best');
  assert.equal(entryNow(plan, new Date('2027-01-01T04:10:00Z')), 'weak');
  assert.equal(entryNow(plan, new Date('2027-01-01T09:00:00Z')), 'normal');
  const at = (iso: string) => new Date(nextEntry(plan, Date.parse(iso))).toISOString();
  assert.equal(at('2027-01-01T16:30:00.000Z'), '2027-01-01T16:30:00.000Z'); // inside: buy now
  assert.equal(at('2027-01-01T10:05:00.000Z'), '2027-01-01T16:00:00.000Z'); // later today
  assert.equal(at('2027-01-01T18:05:00.000Z'), '2027-01-02T16:00:00.000Z'); // tomorrow
});
