// Pure logic shared by the screens: which calls the news touches. No React here, so `npm test` can run it.

export type Level = 'alert' | 'watch' | 'info';

export type News = {
  id: number;
  url: string;
  title: string;
  source: string;
  category: 'crypto' | 'exchange' | 'regulator' | 'world';
  published_at: string;
  coins: string[];
  level: Level;
  tags: string[];
};

export type Range = { rate: number; lo: number; hi: number };

export type Reason = { up: boolean; text: string; plain?: string; tested_alone: boolean };

export type Call = {
  call: 'UP' | 'DOWN' | 'NO CALL';
  score: number;
  rank: number;
  close: number;
  d1: number;
  range: [number, number];
  range2h?: [number, number]; // usual 2-hour move; absent in runs made before the trade plan existed
  reasons: Reason[];
  warnings?: string[]; // e.g. pump-like spike; absent in runs made before it existed
};

export type Run = {
  time: string;
  until: string;
  run_hour: number;
  off_schedule: boolean;
  basket: number;
  formulas: number;
  stats: {
    down_fell: Range;
    down_base: number;
    down_lag: Range;
    up_beat: Range;
    up_rose: Range;
    up_base: number;
    spread_bp: number;
    top_excess_bp: number;
    this_run: { down_fell: Range; down_base: number; up_beat: Range } | null;
  };
  events: { us_data: string; fed: string };
  plan?: Plan;
  sources: Record<string, { label: string; url?: string }>;
  calls: Record<string, Call>;
};

/** Spot timing from the 4-year backtest: market-wide entry hours (UTC) and the hold-time table (2025–26). */
export type Plan = {
  best_hours: number[];
  weak_hours: number[];
  rose_by_hour: number[];
  hold_h: [number, number];
  fee: number;
  holds: Record<string, { up_rose: number; any_rose: number; down_fell: number; up_net: number }>;
};

export type Flag = { level: 'alert' | 'watch'; items: News[] };

// A hack two hours before the run is still playing out, so news from the day before counts too.
export const LOOKBACK_HOURS = 24;

const inWindow = (n: News, run: Run) => {
  const t = Date.parse(n.published_at);
  return t >= Date.parse(run.time) - LOOKBACK_HOURS * 3600e3 && t <= Date.parse(run.until);
};

/** Coin ticker -> the news that flags it. `alert` = the call is suspended, `watch` = check before acting. */
export function coinFlags(news: News[], run: Run): Record<string, Flag> {
  const out: Record<string, Flag> = {};
  for (const n of news) {
    if (n.level === 'info' || !inWindow(n, run)) continue;
    for (const c of n.coins) {
      const f = (out[c] ??= { level: 'watch', items: [] });
      f.items.push(n);
      if (n.level === 'alert') f.level = 'alert';
    }
  }
  return out;
}

/** Market-wide news (Fed, rates, inflation, tariffs, war ...) in the call window: affects every coin, suspends none. */
export const marketNews = (news: News[], run: Run) =>
  news.filter((n) => n.tags.includes('macro') && inWindow(n, run));

export const ticker = (pair: string) => pair.replace(/USDT$/, '');

export const pct = (x: number, digits = 1) => `${x > 0 ? '+' : ''}${(x * 100).toFixed(digits)}%`;

/** Consecutive UTC hours as ranges in the phone's local time: [16..21] -> [[21:00, 03:00]] in Pakistan. */
export function hourRanges(hours: number[], offsetMin = -new Date().getTimezoneOffset()): [string, string][] {
  const set = new Set(hours);
  const clock = (h: number) => {
    const m = (((h * 60 + offsetMin) % 1440) + 1440) % 1440;
    return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
  };
  return hours
    .filter((h) => !set.has((h + 23) % 24))
    .map((start) => {
      let end = start;
      while (set.has((end + 1) % 24) && (end + 1) % 24 !== start) end = (end + 1) % 24;
      return [clock(start), clock(end + 1)];
    });
}

/** Where `now` falls: inside a best or weak entry window, or neither. */
export function entryNow(plan: Plan, now: Date): 'best' | 'weak' | 'normal' {
  const h = now.getUTCHours();
  return plan.best_hours.includes(h) ? 'best' : plan.weak_hours.includes(h) ? 'weak' : 'normal';
}

/** When to buy: now if inside the best hours, else the start of the next best hour (ms). */
export function nextEntry(plan: Plan, now: number): number {
  const top = Math.floor(now / 3600e3) * 3600e3;
  for (let i = 0; i < 24; i++) {
    if (plan.best_hours.includes(new Date(top + i * 3600e3).getUTCHours())) return i ? top + i * 3600e3 : now;
  }
  return now;
}

/** Next scheduled run: 00:10 or 12:10 UTC. */
export function nextRun(now: Date): Date {
  const next = new Date(now);
  next.setUTCSeconds(0, 0);
  for (const h of [0, 12, 24]) {
    next.setUTCHours(h, 10);
    if (next > now) return next; // h = 24 rolls over to 00:10 tomorrow
  }
  return next;
}
