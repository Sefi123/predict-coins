import { Stack, useLocalSearchParams } from 'expo-router';
import { View } from 'react-native';

import { useData } from '@/lib/data';
import { coinFlags, pct } from '@/lib/flags';
import { C, Disclaimer, Empty, Icon, NewsRow, PlanLabel, Rule, Screen, Section, Sources, T } from '@/lib/ui';

export default function Coin() {
  const { symbol } = useLocalSearchParams<{ symbol: string }>();
  const { run, news, now } = useData();
  const call = run?.calls[`${symbol}USDT`];
  if (!run || !call) {
    return (
      <Screen>
        <Stack.Screen options={{ title: symbol }} />
        {run ? <T>{symbol} is not in this run’s basket of {run.basket} coins.</T> : <Empty />}
      </Screen>
    );
  }

  const flag = coinFlags(news, run)[symbol];
  const mine = news.filter((n) => n.coins.includes(symbol));
  const [lo, hi] = call.range;

  return (
    <Screen>
      <Stack.Screen options={{ title: symbol }} />
      <PlanLabel pair={`${symbol}USDT`} call={call} run={run} flag={flag} now={now} why={false} />

      <Section title="Why" note={`The three strongest of ${run.formulas} formulas. Rank ${call.rank} of ${run.basket}, score ${call.score.toFixed(2)}.`}>
        {call.reasons.map((r) => (
          <View key={r.text} style={{ flexDirection: 'row', gap: 10, paddingVertical: 8 }}>
            <Icon name={r.up ? 'up' : 'down'} size={18} color={r.up ? C.green : C.red} />
            <View style={{ flex: 1, gap: 4 }}>
              <T>{r.plain ?? r.text}</T>
              {r.plain && <T v="meta" color={C.sub}>{r.text + (r.tested_alone ? '' : ' *')}</T>}
            </View>
          </View>
        ))}
        <T v="meta" color={C.sub}>Up arrow pushes the score toward buy, down arrow toward avoid.</T>
        {call.reasons.some((r) => !r.tested_alone) && (
          <T v="meta" color={C.sub}>* Did not hold up on its own in 2025–26; it counts only as part of the combined score.</T>
        )}
      </Section>

      <Section title="Numbers">
        <Rule />
        <T v="meta" color={C.sub} num>Usual 12 h move (10th–90th percentile, last 90 days): {pct(lo)} to {pct(hi)}</T>
        {call.range2h && <T v="meta" color={C.sub} num>Usual 2 h move: {pct(call.range2h[0])} to {pct(call.range2h[1])}</T>}
        {call.warnings?.map((w) => <T key={w} v="meta" color={C.watch}>{w}</T>)}
      </Section>

      <Section title={`News naming ${symbol} (${mine.length})`}>
        {mine.length ? <View>{mine.map((n) => <NewsRow key={n.id} n={n} />)}</View> : <T v="meta" color={C.sub}>No headlines in the last 14 days.</T>}
      </Section>

      <Section title="Sources">
        <Sources sources={run.sources} />
      </Section>
      <Disclaimer />
    </Screen>
  );
}
