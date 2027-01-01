// Shared pieces of the Night Pharmacy Label look: tokens, text, icons, state marks, the label, rows and the Analyze button.
// Each buy call is "dispensed" like a prescription label: what to buy, when, how long to hold, and the warnings.
import { useRouter } from 'expo-router';
import { SymbolView, type AndroidSymbol, type SFSymbol } from 'expo-symbols';
import * as WebBrowser from 'expo-web-browser';
import { useState, type ReactNode } from 'react';
import { ActivityIndicator, Pressable, RefreshControl, ScrollView, StyleSheet, Text, View, type TextStyle, type ViewStyle } from 'react-native';

import { useData } from './data';
import { entryNow, hourRanges, nextEntry, pct, ticker, type Call, type Flag, type News, type Run } from './flags';

/** One dark scheme: the app is read on a phone at night. Amber-bottle ground, dimmed ivory label stock. */
export const C = {
  bottle: '#17110A', bottle2: '#221A0F', bottle3: '#2E2314', rule: '#3A2E1D',
  text: '#EFE6D2', sub: '#B3A386', faint: '#908168',
  label: '#D8CEB7', ink: '#1C170F', inkSub: '#5A503E', labelRule: '#B0A58C',
  amber: '#E0912F', amberPressed: '#C97E22', onAmber: '#1A1107', amberTonal: '#3A2A12',
  red: '#E0674F', redInk: '#9E2E1C', redBand: '#A8321F', onRed: '#F6ECDA',
  green: '#86C99C', greenInk: '#1F5E39', watch: '#E8B659', watchInk: '#6B4400', watchBg: '#2E2210',
};

type Variant = 'display' | 'headline' | 'title' | 'body' | 'meta' | 'field';
const sizes: Record<Variant, TextStyle> = {
  display: { fontSize: 44, lineHeight: 48, fontWeight: '800', letterSpacing: -1 },
  headline: { fontSize: 24, lineHeight: 30, fontWeight: '700', letterSpacing: -0.3 },
  title: { fontSize: 18, lineHeight: 24, fontWeight: '700' },
  body: { fontSize: 16, lineHeight: 23 },
  meta: { fontSize: 15, lineHeight: 21 },
  field: { fontSize: 12, lineHeight: 16, fontWeight: '700', letterSpacing: 0.9, textTransform: 'uppercase' },
};

export function T({ v = 'body', color = C.text, num, lines, style, children }: {
  v?: Variant; color?: string; num?: boolean; lines?: number; style?: TextStyle; children: ReactNode;
}) {
  return (
    <Text numberOfLines={lines} style={[sizes[v], { color }, num && { fontVariant: ['tabular-nums'] }, style]}>
      {children}
    </Text>
  );
}

const ICONS = {
  calls: ['pills', 'prescriptions'], news: ['newspaper', 'newspaper'], method: ['info.circle', 'info'],
  time: ['clock', 'schedule'], hold: ['hourglass', 'hourglass_top'], exit: ['flag', 'logout'], move: ['arrow.up.arrow.down', 'swap_vert'],
  warn: ['exclamationmark.triangle', 'warning'], refresh: ['arrow.clockwise', 'refresh'], chevron: ['chevron.right', 'chevron_right'],
  link: ['arrow.up.right', 'open_in_new'], up: ['arrow.up', 'arrow_upward'], down: ['arrow.down', 'arrow_downward'],
  more: ['chevron.down', 'expand_more'], less: ['chevron.up', 'expand_less'], block: ['nosign', 'block'], offline: ['wifi.slash', 'wifi_off'],
} as const satisfies Record<string, readonly [string, string]>;
export type IconName = keyof typeof ICONS;

export function Icon({ name, size = 20, color = C.sub }: { name: IconName; size?: number; color?: string }) {
  const [ios, material] = ICONS[name];
  return <SymbolView name={{ ios: ios as SFSymbol, android: material as AndroidSymbol, web: material as AndroidSymbol }} size={size} tintColor={color} />;
}

/** Call state as a mark in a fixed cell: filled = active, hollow = expired, struck = suspended by news. */
export type MarkState = 'active' | 'expired' | 'suspended';
export function Mark({ state, color }: { state: MarkState; color: string }) {
  return (
    <View
      accessibilityLabel={state === 'active' ? 'Active' : state === 'expired' ? 'Expired' : 'Suspended'}
      style={[s.mark, { borderColor: color, backgroundColor: state === 'active' ? color : 'transparent' }]}>
      {state === 'suspended' && <View style={[s.strike, { backgroundColor: color }]} />}
    </View>
  );
}

export const Rule = ({ color = C.rule, style }: { color?: string; style?: ViewStyle }) => (
  <View style={[{ height: StyleSheet.hairlineWidth, backgroundColor: color }, style]} />
);

/** Local clock time, 24-hour: the phone shows Pakistan time. */
export const clock = (d: string | number | Date) =>
  new Date(d).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', hour12: false });
export const dayClock = (d: string | number | Date) =>
  new Date(d).toLocaleString([], { weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false });
export function ago(iso: string) {
  const m = Math.round((Date.now() - Date.parse(iso)) / 60000);
  return m < 60 ? `${Math.max(m, 0)} min ago` : m < 48 * 60 ? `${Math.round(m / 60)} h ago` : `${Math.round(m / 1440)} d ago`;
}
export const price = (x: number) => (x >= 100 ? x.toFixed(2) : x >= 1 ? x.toFixed(4) : x.toPrecision(4));

/** Scrolling page with pull-to-refresh, centred and width-capped so it also reads well in a desktop browser. */
export function Screen({ children, wide }: { children: ReactNode; wide?: boolean }) {
  const { refreshing, refresh } = useData();
  return (
    <ScrollView
      style={{ backgroundColor: C.bottle }}
      contentContainerStyle={[s.page, { maxWidth: wide ? 1120 : 640 }]}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={refresh} tintColor={C.amber} colors={[C.amber]} />}>
      {children}
    </ScrollView>
  );
}

export function Section({ title, note, children }: { title: string; note?: ReactNode; children?: ReactNode }) {
  return (
    <View style={s.section}>
      <T v="title">{title}</T>
      {note ? <T v="meta" color={C.sub}>{note}</T> : null}
      {children}
    </View>
  );
}

function Field({ icon, label, value, note, tone = C.ink, noteTone = C.inkSub }: { icon: IconName; label: string; value: string; note?: string; tone?: string; noteTone?: string }) {
  return (
    <View style={s.field}>
      <View style={s.row}>
        <Icon name={icon} size={16} color={C.inkSub} />
        <T v="field" color={C.inkSub}>{label}</T>
      </View>
      <T v="title" color={tone} num>{value}</T>
      {note ? <T v="meta" color={noteTone}>{note}</T> : null}
    </View>
  );
}

export function callState(run: Run, flag: Flag | undefined, now: number): MarkState {
  return flag?.level === 'alert' ? 'suspended' : Date.parse(run.until) < now ? 'expired' : 'active';
}

/** The prescription label for one coin: what to do, when, for how long, the usual move, why, and the warnings. */
export function PlanLabel({ pair, call, run, flag, now, top, why = true }: { pair: string; call: Call; run: Run; flag?: Flag; now: number; top?: boolean; why?: boolean }) {
  const sym = ticker(pair);
  const state = callState(run, flag, now);
  const plan = run.plan;
  const buy = call.call === 'UP';
  const avoid = call.call === 'DOWN';
  const heading = buy ? (top ? 'Spot buy · top pick' : `Spot buy · rank ${call.rank}`) : avoid ? 'Avoid · don’t buy' : 'No call';
  const window = plan && hourRanges(plan.best_hours).map(([a, b]) => `${a}–${b}`).join(', ');
  const moment = plan && entryNow(plan, new Date(now));
  const entry = plan ? nextEntry(plan, now) : now;
  const inRun = entry < Date.parse(run.until);
  const hold = plan ? plan.hold_h[1] * 3600e3 : 0;
  const opens = moment === 'best' ? 'Now is inside it' : inRun ? `Opens ${clock(entry)}${moment === 'weak' ? ' · weak hours now' : ''}` : 'Opens after these calls expire';
  const sellBy = moment === 'best' ? { v: clock(now + hold), n: 'at the latest' }
    : inRun ? { v: clock(entry + hold), n: `if you buy at ${clock(entry)}` }
    : { v: `${plan?.hold_h[1]} h after buying`, n: 'analyze again when the window opens' };
  const share = (x: number) => `${Math.round(x * 100)}%`;
  const odds = buy ? `Not a sure rise: buy picks rose ${share(run.stats.up_rose.rate)} of the time, about the same as any coin (${share(run.stats.up_base)}).`
    : avoid ? `Avoid picks fell ${share(run.stats.down_fell.rate)} of the time over 12 h, against ${share(run.stats.down_base)} for any coin.` : null;
  const [lo2, hi2] = call.range2h ?? call.range;
  const caution =
    flag?.level === 'alert' ? { t: `Call suspended by news: “${flag.items[0].title}”`, tone: C.redBand }
    : call.warnings?.length ? { t: 'Pump-like spike in the last 24 h: big moves both ways are likely.', tone: C.redBand }
    : flag ? { t: `Check the news first: “${flag.items[0].title}”`, tone: C.watchInk }
    : state === 'expired' ? { t: 'These calls have expired. Tap Analyze now for fresh ones.', tone: C.watchInk }
    : null;

  return (
    <View style={s.label} accessibilityLabel={`${sym}: ${heading}`}>
      <View style={s.labelHead}>
        <Icon name="calls" size={18} color={C.ink} />
        <T v="field" color={C.ink} style={{ flex: 1 }}>{heading}</T>
        <Mark state={state} color={state === 'active' ? (avoid ? C.redInk : C.greenInk) : C.inkSub} />
        <T v="meta" color={C.inkSub}>{state === 'active' ? `until ${clock(run.until)}` : state}</T>
      </View>
      <View style={s.labelBody}>
        <View style={[s.row, { alignItems: 'flex-end' }]}>
          <T v="display" color={C.ink} style={{ flex: 1 }}>{sym}</T>
          <View style={{ alignItems: 'flex-end' }}>
            <T v="title" color={C.ink} num>{price(call.close)}</T>
            <T v="meta" color={C.inkSub} num>USDT · 24h {pct(call.d1)}</T>
          </View>
        </View>
        <View style={s.grid}>
          {buy && plan ? (
            <>
              <Field icon="time" label="Buy window" value={window!} note={opens} noteTone={moment === 'weak' || !inRun ? C.redInk : moment === 'best' ? C.greenInk : C.inkSub} />
              <Field icon="hold" label="Hold" value={`${plan.hold_h[0]}–${plan.hold_h[1]} h`} note="then sell" />
              <Field icon="exit" label="Sell by" value={sellBy.v} note={sellBy.n} />
            </>
          ) : avoid ? (
            <>
              <Field icon="block" label="Skip until" value={clock(run.until)} note="don’t buy before this" tone={C.redInk} />
              <Field icon="exit" label="If you hold it" value="Take profit" note="it tends to lag the others" />
            </>
          ) : null}
          <Field icon="move" label="Usual 2 h move" value={`${pct(lo2)} to ${pct(hi2)}`} note="normal swing, not a target" />
        </View>
        {why && call.reasons[0] && (
          <>
            <Rule color={C.labelRule} />
            <View style={{ gap: 4 }}>
              <T v="field" color={C.inkSub}>Why</T>
              <T color={C.ink}>{call.reasons[0].plain ?? call.reasons[0].text}</T>
            </View>
          </>
        )}
        {odds && (
          <View style={[s.row, { alignItems: 'flex-start' }]}>
            <Icon name="warn" size={16} color={C.inkSub} />
            <T v="meta" color={C.inkSub} style={{ flex: 1 }}>{odds}</T>
          </View>
        )}
      </View>
      {caution && (
        <View style={[s.caution, { backgroundColor: caution.tone }]}>
          <Icon name="warn" size={18} color={C.onRed} />
          <T v="meta" color={C.onRed} style={{ flex: 1 }}>{caution.t}</T>
        </View>
      )}
    </View>
  );
}

/** One coin in a list, with fixed furniture: state mark, rank, ticker, price, right-aligned hold time, one reason. */
export function CoinRow({ pair, call, run, flag, now }: { pair: string; call: Call; run: Run; flag?: Flag; now: number }) {
  const sym = ticker(pair);
  const state = callState(run, flag, now);
  const avoid = call.call === 'DOWN';
  const right = avoid ? `skip to ${clock(run.until)}` : run.plan ? `hold ${run.plan.hold_h[0]}–${run.plan.hold_h[1]} h` : '';
  const router = useRouter();
  return (
    <Pressable onPress={() => router.push({ pathname: '/coin/[symbol]', params: { symbol: sym } })} accessibilityRole="link"
      accessibilityLabel={`${sym}, ${avoid ? 'avoid' : 'buy candidate'}, rank ${call.rank}`}
      style={({ pressed, hovered }) => [s.coinRow, (pressed || hovered) && { backgroundColor: C.bottle2 }]}>
        <View style={s.rowTop}>
          <Mark state={state} color={state === 'active' ? (avoid ? C.red : C.green) : C.faint} />
          <T v="meta" color={C.faint} num style={{ width: 28 }}>{call.rank}</T>
          <T v="title" style={{ flex: 1 }}>{sym}</T>
          <T v="meta" color={avoid ? C.red : C.green} num style={s.rightCol}>{right}</T>
          <Icon name="chevron" size={18} color={C.faint} />
        </View>
        <T v="meta" color={C.sub} num style={s.indent}>{price(call.close)} USDT · 24h {pct(call.d1)}</T>
        {call.reasons[0] && <T color={C.text} lines={2} style={s.indent}>{call.reasons[0].plain ?? call.reasons[0].text}</T>}
        {(flag || (call.warnings?.length ?? 0) > 0) && (
          <View style={[s.row, s.indent]}>
            <Icon name="warn" size={16} color={flag?.level === 'alert' ? C.red : C.watch} />
            <T v="meta" color={flag?.level === 'alert' ? C.red : C.watch} lines={1} style={{ flex: 1 }}>
              {flag ? `${flag.level === 'alert' ? 'Suspended' : 'News'}: ${flag.items[0].title}` : 'Pump-like spike: risky both ways'}
            </T>
          </View>
        )}
    </Pressable>
  );
}

/** "Analyze now": runs the full calculation on live prices (~1 min), at most once every 10 minutes. */
export function AnalyzeButton({ expired }: { expired?: boolean }) {
  const { analyze, runAnalyze } = useData();
  const busy = analyze.state === 'running';
  return (
    <View style={{ gap: 8 }}>
      <Pressable onPress={runAnalyze} disabled={busy} accessibilityRole="button" accessibilityState={{ busy, disabled: busy }}
        style={({ pressed }) => [s.analyze, { backgroundColor: busy ? C.bottle3 : pressed ? C.amberPressed : C.amber }]}>
        {busy ? <ActivityIndicator color={C.amber} /> : <Icon name="refresh" size={22} color={C.onAmber} />}
        <View>
          <T v="title" color={busy ? C.text : C.onAmber}>{busy ? 'Analyzing live prices…' : expired ? 'Calls expired: Analyze now' : 'Analyze now'}</T>
          <T v="meta" color={busy ? C.sub : C.onAmber}>{busy ? 'About a minute. Keep the app open.' : 'Fresh calls from live spot prices'}</T>
        </View>
      </Pressable>
      {analyze.message && (
        <T v="meta" color={analyze.state === 'error' ? C.red : C.sub}>{analyze.message}</T>
      )}
    </View>
  );
}

/** The coins with no call, folded away: 35 rows the buy decision does not need. */
export function NoCallList({ rows, flags }: { rows: [string, Call][]; flags: Record<string, Flag> }) {
  const [open, setOpen] = useState(false);
  const router = useRouter();
  return (
    <View>
      <Pressable onPress={() => setOpen(!open)} accessibilityRole="button" accessibilityState={{ expanded: open }} style={s.foldRow}>
        <T style={{ flex: 1 }} color={C.sub}>{rows.length} more coins with no call</T>
        <Icon name={open ? 'less' : 'more'} color={C.sub} />
      </Pressable>
      {open && rows.map(([p, x]) => {
        const f = flags[ticker(p)];
        return (
            <Pressable key={p} onPress={() => router.push({ pathname: '/coin/[symbol]', params: { symbol: ticker(p) } })} accessibilityRole="link"
              style={({ pressed, hovered }) => [s.foldRow, (pressed || hovered) && { backgroundColor: C.bottle2 }]}>
              <T v="meta" color={C.faint} num style={{ width: 28 }}>{x.rank}</T>
              <T style={{ flex: 1 }}>{ticker(p)}</T>
              {f && <Icon name="warn" size={16} color={f.level === 'alert' ? C.red : C.watch} />}
              <T v="meta" color={C.sub} num>{pct(x.d1)} 24h</T>
            </Pressable>
        );
      })}
    </View>
  );
}

/** [R] Wu & Pinsky 2026 ... — the papers behind the reason tags; tappable where there is a link. */
export function Sources({ sources }: { sources: Run['sources'] }) {
  return Object.entries(sources).map(([k, v]) =>
    v.url ? (
      <Pressable key={k} onPress={() => openExternal(v.url!)} accessibilityRole="link" style={s.sourceRow}>
        <T v="meta" color={C.amber} style={{ flex: 1, textDecorationLine: 'underline' }}>[{k}] {v.label}</T>
        <Icon name="link" size={16} color={C.amber} />
      </Pressable>
    ) : (
      <T key={k} v="meta" color={C.sub} style={{ paddingVertical: 6 }}>[{k}] {v.label.replace(/ \(`.*`\)/, '')}</T>
    ),
  );
}

/** Open only web links: headline URLs come from outside feeds, and a javascript: URL would run in the web app. */
export function openExternal(raw: string) {
  let u: URL;
  try {
    u = new URL(raw);
  } catch {
    return;
  }
  if (u.protocol === 'https:' || u.protocol === 'http:') void WebBrowser.openBrowserAsync(u.href, { windowFeatures: 'noopener,noreferrer' });
}

const SOURCE_LABEL: Record<News['category'], string> = { crypto: 'Crypto', exchange: 'Exchange', regulator: 'Regulator', world: 'World' };

export function NewsRow({ n }: { n: News }) {
  const dot = n.level === 'alert' ? C.red : n.level === 'watch' ? C.watch : C.faint;
  return (
    <Pressable onPress={() => openExternal(n.url)} accessibilityRole="link"
      style={({ pressed, hovered }) => [s.newsRow, (pressed || hovered) && { backgroundColor: C.bottle2 }]}>
      <View style={{ paddingTop: 4 }}>
        {n.level === 'info' ? <View style={s.dash} /> : <Mark state="active" color={dot} />}
      </View>
      <View style={{ flex: 1, gap: 6 }}>
        <T>{n.title}</T>
        <T v="meta" color={C.sub}>
          {n.source} · {SOURCE_LABEL[n.category]} · {ago(n.published_at)}
          {n.level === 'alert' ? ' · suspends calls' : n.tags.includes('macro') ? ' · market-wide' : ''}
        </T>
        {n.coins.length > 0 && (
          <View style={[s.row, { flexWrap: 'wrap' }]}>
            {n.coins.map((x) => (
              <View key={x} style={s.chipSmall}><T v="field" color={C.text}>{x}</T></View>
            ))}
          </View>
        )}
      </View>
    </Pressable>
  );
}

/** Loading = label-shaped skeleton; failure = what went wrong and a retry. */
export function Empty() {
  const { error, refresh } = useData();
  if (error) {
    return (
      <View style={[s.section, { paddingTop: 24 }]}>
        <Icon name="offline" size={28} color={C.sub} />
        <T v="headline">Can’t reach the server</T>
        <T color={C.sub}>{error}. Check the connection; the app retries every 30 seconds.</T>
        <Pressable onPress={refresh} accessibilityRole="button" style={[s.analyze, { backgroundColor: C.amberTonal }]}>
          <Icon name="refresh" color={C.amber} />
          <T v="title" color={C.amber}>Try again</T>
        </Pressable>
      </View>
    );
  }
  return (
    <View style={{ gap: 16 }} accessibilityLabel="Loading calls">
      <View style={[s.skeleton, { height: 340, backgroundColor: C.bottle3 }]} />
      <View style={[s.skeleton, { height: 56, borderRadius: 28 }]} />
      {[0, 1, 2].map((i) => <View key={i} style={[s.skeleton, { height: 64 }]} />)}
    </View>
  );
}

export const Disclaimer = () => (
  <T v="meta" color={C.faint} style={{ marginTop: 16 }}>
    Model calculations for research, not financial advice. Spot only: nothing here suggests shorting. The model does not see
    news; the news layer only flags or suspends calls. Past hit rates do not guarantee future ones.
  </T>
);

const s = StyleSheet.create({
  page: { padding: 16, gap: 16, width: '100%', alignSelf: 'center', paddingBottom: 48 },
  row: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  section: { gap: 6, marginTop: 8 },
  mark: { width: 14, height: 14, borderRadius: 7, borderWidth: 2, alignItems: 'center', justifyContent: 'center', overflow: 'visible' },
  strike: { position: 'absolute', width: 20, height: 2, transform: [{ rotate: '-45deg' }] },
  label: {
    backgroundColor: C.label, borderRadius: 8, overflow: 'hidden',
    shadowColor: '#000', shadowOffset: { width: 0, height: 8 }, shadowOpacity: 0.45, shadowRadius: 18, elevation: 8,
  },
  labelHead: { flexDirection: 'row', alignItems: 'center', gap: 8, paddingHorizontal: 16, paddingVertical: 12, borderBottomWidth: StyleSheet.hairlineWidth, borderColor: C.labelRule },
  labelBody: { padding: 16, gap: 16 },
  grid: { flexDirection: 'row', flexWrap: 'wrap', rowGap: 16, columnGap: 16 },
  field: { flexBasis: '45%', flexGrow: 1, gap: 2 },
  caution: { flexDirection: 'row', alignItems: 'center', gap: 10, paddingHorizontal: 16, paddingVertical: 12 },
  analyze: { flexDirection: 'row', alignItems: 'center', gap: 14, minHeight: 60, borderRadius: 30, paddingHorizontal: 22, paddingVertical: 10 },
  coinRow: { paddingVertical: 12, paddingHorizontal: 4, gap: 4, minHeight: 64, borderBottomWidth: StyleSheet.hairlineWidth, borderColor: C.rule, borderRadius: 4 },
  rowTop: { flexDirection: 'row', alignItems: 'center', gap: 10, minHeight: 32 },
  rightCol: { minWidth: 92, textAlign: 'right' },
  indent: { paddingLeft: 66 },
  dash: { width: 12, height: 2, marginTop: 5, backgroundColor: C.faint },
  foldRow: { flexDirection: 'row', alignItems: 'center', gap: 10, minHeight: 48, paddingHorizontal: 4, borderBottomWidth: StyleSheet.hairlineWidth, borderColor: C.rule },
  sourceRow: { flexDirection: 'row', alignItems: 'center', gap: 8, minHeight: 44 },
  newsRow: { flexDirection: 'row', gap: 14, paddingVertical: 14, paddingHorizontal: 4, borderBottomWidth: StyleSheet.hairlineWidth, borderColor: C.rule },
  chipSmall: { borderRadius: 4, paddingHorizontal: 8, paddingVertical: 3, backgroundColor: C.bottle3 },
  skeleton: { borderRadius: 8, backgroundColor: C.bottle2 },
});
