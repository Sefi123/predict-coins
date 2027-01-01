// The backend's data: news headlines and the twice-daily runs, in a key-value store:
// Upstash Redis in the cloud (REST, no client library), a JSON file on the Mac.
// ponytail: whole-value read-modify-write; fine for one writer every 2 min. Use Redis lists/hashes if writers multiply.
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';

export type News = {
  id: number;
  url: string;
  title: string;
  source: string;
  category: 'crypto' | 'exchange' | 'regulator' | 'world';
  published_at: string;
  coins: string[];
  level: 'alert' | 'watch' | 'info';
  tags: string[];
  created_at: string;
};
type Run = { run_at: string; payload: object };
type NewsDoc = { nextId: number; items: News[] };
export type KV = {
  get<T>(key: string): Promise<T | null>;
  set(key: string, value: unknown): Promise<void>;
  /** Atomic: store `until` (a ms timestamp, also the expiry) only if the key is absent (NX) or present (XX). True if set. */
  setUntil(key: string, until: number, now: number, mode: 'NX' | 'XX'): Promise<boolean>;
};

const KEEP_DAYS = 14;
const KEEP_RUNS = 60; // 30 days of twice-daily runs
export const ANALYZE_GAP_MS = 10 * 60e3; // on-demand analysis at most every 10 min (free-tier budgets)
export const ANALYZE_RETRY_MS = 2 * 60e3; // wait after a failed analysis, so failures can't be used to skip the gate
const CATEGORIES = new Set(['crypto', 'exchange', 'regulator', 'world']);
const LEVELS = new Set(['alert', 'watch', 'info']);
const strings = (x: unknown): x is string[] => Array.isArray(x) && x.length <= 50 && x.every((s) => typeof s === 'string' && s.length <= 40);

export function fileKV(file: string): KV {
  const read = () => (existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : {});
  return {
    get: async (key) => read()[key] ?? null,
    async set(key, value) {
      const data = { ...read(), [key]: value };
      mkdirSync(dirname(file), { recursive: true });
      writeFileSync(file + '.tmp', JSON.stringify(data));
      renameSync(file + '.tmp', file); // atomic: a crash mid-write never leaves half a file
    },
    async setUntil(key, until, now, mode) {
      const live = (read()[key] ?? 0) > now; // sync read-check-write: atomic within this single process
      if (live === (mode === 'NX')) return false;
      await this.set(key, until);
      return true;
    },
  };
}

export function upstashKV(url: string, token: string): KV {
  const cmd = async (...args: string[]) => {
    const r = await fetch(url, { method: 'POST', headers: { Authorization: `Bearer ${token}` }, body: JSON.stringify(args) });
    if (!r.ok) throw new Error(`Upstash ${r.status}: ${await r.text()}`);
    return ((await r.json()) as { result: string | null }).result;
  };
  return {
    async get(key) {
      const v = await cmd('GET', key);
      return v == null ? null : JSON.parse(v);
    },
    async set(key, value) {
      await cmd('SET', key, JSON.stringify(value));
    },
    async setUntil(key, until, now, mode) {
      return (await cmd('SET', key, String(until), mode, 'PX', String(Math.max(1, until - now)))) === 'OK';
    },
  };
}

/** Upstash if its settings are present (names from Vercel's Upstash integration or Upstash itself), else the file. */
export function kvFromEnv(file: string): KV {
  const url = process.env.KV_REST_API_URL ?? process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN ?? process.env.UPSTASH_REDIS_REST_TOKEN;
  return url && token ? upstashKV(url, token) : fileKV(file);
}

/** One headline from the fetcher, checked field by field; null if anything is off. Web links only: a
 *  javascript: URL from a feed would run in the web app when tapped. */
export function cleanNews(x: unknown): Omit<News, 'id' | 'created_at'> | null {
  if (!x || typeof x !== 'object') return null;
  const { url, title, source, category, published_at, coins = [], level = 'info', tags = [] } = x as Record<string, unknown>;
  const t = typeof published_at === 'string' ? Date.parse(published_at) : NaN;
  if (typeof url !== 'string' || url.length > 2000 || !/^https?:\/\//i.test(url)) return null;
  if (typeof title !== 'string' || !title || title.length > 500 || typeof source !== 'string' || source.length > 80) return null;
  if (!CATEGORIES.has(category as string) || !LEVELS.has(level as string) || Number.isNaN(t) || !strings(coins) || !strings(tags)) return null;
  return { url, title, source, category, published_at: new Date(t).toISOString(), coins, level, tags } as Omit<News, 'id' | 'created_at'>;
}

export class Store {
  constructor(private readonly kv: KV) {}

  /** Adds headlines not seen before (by URL), drops ones older than 14 days. Returns how many were new. */
  async addNews(rows: unknown[], now = Date.now()): Promise<number> {
    const doc = (await this.kv.get<NewsDoc>('news')) ?? { nextId: 1, items: [] };
    const cutoff = now - KEEP_DAYS * 864e5;
    const seen = new Set(doc.items.map((n) => n.url));
    const before = doc.items.length;
    let added = 0;
    for (const row of rows) {
      const n = cleanNews(row);
      if (!n || seen.has(n.url) || Date.parse(n.published_at) < cutoff) continue;
      seen.add(n.url);
      doc.items.push({ id: doc.nextId++, ...n, created_at: new Date(now).toISOString() });
      added++;
    }
    doc.items = doc.items
      .filter((n) => Date.parse(n.published_at) >= cutoff)
      .sort((a, b) => b.published_at.localeCompare(a.published_at));
    if (added || doc.items.length !== before) await this.kv.set('news', doc);
    return added;
  }

  /** Saves one twice-daily run; a second send for the same hour replaces the first. */
  async putRun(runAt: string, payload: object) {
    const t = Date.parse(runAt);
    if (Number.isNaN(t)) throw new Error('run_at is not a date');
    const run_at = new Date(t).toISOString();
    const runs = [{ run_at, payload }, ...((await this.kv.get<Run[]>('runs')) ?? []).filter((r) => r.run_at !== run_at)]
      .sort((a, b) => b.run_at.localeCompare(a.run_at))
      .slice(0, KEEP_RUNS);
    await this.kv.set('runs', runs);
    await this.kv.set('latest', runs[0].payload); // its own key, so the app's frequent read stays small
  }

  /** On-demand analysis gate, claimed atomically (Redis SET NX PX): ok if none started in the last ANALYZE_GAP_MS.
   *  `until` is when the next analysis is allowed. */
  async claimAnalyze(now = Date.now()): Promise<{ ok: boolean; until: number }> {
    const until = now + ANALYZE_GAP_MS;
    if (await this.kv.setUntil('analyze_until', until, now, 'NX')) return { ok: true, until };
    return { ok: false, until: (await this.kv.get<number>('analyze_until')) ?? until };
  }

  /** After a failed analysis, allow a retry in ANALYZE_RETRY_MS instead of the full gap. Only shortens a live claim
   *  (XX), and that claim is ours: nobody can claim while it exists, and the run's 280 s timeout ends well inside it. */
  failAnalyze(now = Date.now()) {
    return this.kv.setUntil('analyze_until', now + ANALYZE_RETRY_MS, now, 'XX');
  }

  latestRun() {
    return this.kv.get<object>('latest');
  }

  async news(limit = 300) {
    return ((await this.kv.get<NewsDoc>('news'))?.items ?? []).slice(0, limit);
  }

  async stats() {
    const [news, runs] = await Promise.all([this.kv.get<NewsDoc>('news'), this.kv.get<Run[]>('runs')]);
    return { news: news?.items.length ?? 0, runs: runs?.length ?? 0, latest_run: runs?.[0]?.run_at ?? null };
  }
}
