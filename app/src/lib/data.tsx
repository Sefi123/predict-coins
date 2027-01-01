// The latest run and the news feed for the whole app, fetched from the backend (server/) and refreshed every 30 s.
import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from 'react';

import type { News, Run } from './flags';

// Empty = same site: the published web app is served by the backend itself. Phone builds and local dev set it in app/.env.
const API = process.env.EXPO_PUBLIC_API_URL ?? '';
// ponytail: polling. News only arrives every 2 minutes, so 30 s adds little delay; use SSE/WebSocket if seconds matter.
const POLL_MS = 30_000;

async function get<T>(path: string): Promise<T> {
  const r = await fetch(API + path);
  if (!r.ok) throw new Error(`${r.status} ${path}`);
  return r.json();
}

/** "Analyze now": idle, running (~1 min), or a short message after it ends. */
export type Analyze = { state: 'idle' | 'running' | 'done' | 'error'; message?: string };

type Data = {
  run: Run | null; news: News[]; error: string | null; live: boolean; refreshing: boolean; refresh: () => Promise<void>; now: number;
  analyze: Analyze; runAnalyze: () => Promise<void>;
};
const Ctx = createContext<Data | null>(null);

export function DataProvider({ children }: { children: ReactNode }) {
  const [run, setRun] = useState<Run | null>(null);
  const [news, setNews] = useState<News[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [live, setLive] = useState(false);
  const [refreshing, setRefreshing] = useState(false);
  const [now, setNow] = useState(() => Date.now()); // ticks so 'expired' and 'next run' stay true
  const [analyze, setAnalyze] = useState<Analyze>({ state: 'idle' });

  const load = useCallback(async () => {
    try {
      const [r, n] = await Promise.all([get<Run>('/api/run'), get<News[]>('/api/news')]);
      setRun((cur) => (cur && Date.parse(cur.time) > Date.parse(r.time) ? cur : r)); // the CDN may serve a run older than one Analyze just returned
      setNews(n);
      setError(null);
      setLive(true);
    } catch (e) {
      setError((e as Error).message); // keep showing the last data we had
      setLive(false);
    }
    setNow(Date.now());
  }, []);

  const refresh = useCallback(async () => {
    setRefreshing(true);
    await load();
    setRefreshing(false);
  }, [load]);

  // The server runs the full calculation (~1 min) and answers with the new run; it allows one every 10 minutes.
  const runAnalyze = useCallback(async () => {
    setAnalyze({ state: 'running' });
    try {
      const r = await fetch(API + '/api/analyze', { method: 'POST' });
      const body = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(body.message ?? `Server answered ${r.status}`);
      if (body.run) setRun(body.run);
      const wait = body.next_at && Math.ceil((Date.parse(body.next_at) - Date.now()) / 60000);
      setAnalyze(
        body.started
          ? { state: 'done', message: 'Fresh calls calculated from the latest prices.' }
          : { state: 'done', message: `Just analyzed. Showing that result; a new analysis is possible in ${wait} min.` },
      );
    } catch (e) {
      setAnalyze({ state: 'error', message: `${(e as Error).message}. Try again in a minute.` });
    }
    setNow(Date.now());
  }, []);

  useEffect(() => {
    const first = setTimeout(load, 0);
    const poll = setInterval(load, POLL_MS);
    return () => {
      clearTimeout(first);
      clearInterval(poll);
    };
  }, [load]);

  return <Ctx.Provider value={{ run, news, error, live, refreshing, refresh, now, analyze, runAnalyze }}>{children}</Ctx.Provider>;
}

export function useData() {
  const d = useContext(Ctx);
  if (!d) throw new Error('useData outside DataProvider');
  return d;
}
