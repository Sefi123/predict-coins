import { useRouter } from 'expo-router';
import { Pressable, useWindowDimensions, View } from 'react-native';

import { useData } from '@/lib/data';
import { coinFlags, marketNews, nextRun, ticker, type Range } from '@/lib/flags';
import { AnalyzeButton, C, clock, CoinRow, dayClock, Disclaimer, Empty, Icon, Mark, NoCallList, PlanLabel, Screen, Section, T } from '@/lib/ui';

const rate = (r: Range) => `${Math.round(r.rate * 100)}%`;

export default function Calls() {
  const { run, news, live, now } = useData();
  const { width } = useWindowDimensions();
  const router = useRouter();
  if (!run) return <Screen><Empty /></Screen>;

  const flags = coinFlags(news, run);
  const market = marketNews(news, run);
  const pairs = Object.entries(run.calls);
  const up = pairs.filter(([, x]) => x.call === 'UP').sort((a, b) => b[1].score - a[1].score);
  const down = pairs.filter(([, x]) => x.call === 'DOWN').sort((a, b) => a[1].score - b[1].score);
  const rest = pairs.filter(([, x]) => x.call === 'NO CALL').sort((a, b) => a[1].rank - b[1].rank);
  const [top, ...buys] = up;
  const st = run.stats;
  const expired = Date.parse(run.until) < now;
  const wide = width >= 960;

  const head = (
    <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }}>
      <Mark state={live ? 'active' : 'expired'} color={live ? C.green : C.faint} />
      <T v="meta" color={C.sub} style={{ flex: 1 }}>
        {live ? 'Live' : 'Offline'} · {run.off_schedule ? 'analyzed' : 'made'} {dayClock(run.time)} · next {clock(nextRun(new Date(now)))}
      </T>
    </View>
  );

  const marketStrip = market.length > 0 && (
    <Pressable onPress={() => router.push('/news')} accessibilityRole="link"
      style={({ pressed }) => ({ flexDirection: 'row', alignItems: 'center', gap: 12, paddingHorizontal: 14, paddingVertical: 10, borderRadius: 8, backgroundColor: pressed ? C.bottle3 : C.watchBg })}>
      <Icon name="warn" color={C.watch} />
      <T v="meta" color={C.watch} lines={2} style={{ flex: 1 }}>Market-wide: {market[0].title}. Expect bigger swings.</T>
      <Icon name="chevron" size={18} color={C.watch} />
    </Pressable>
  );

  const buySide = (
    <View style={{ gap: 16, flex: wide ? 1 : undefined }}>
      {top && <PlanLabel pair={top[0]} call={top[1]} run={run} flag={flags[ticker(top[0])]} now={now} top />}
      <AnalyzeButton expired={expired} />
      <Section
        title="Other buy candidates"
        note={`Picked to beat most coins (they did ${rate(st.up_beat)} of the time). They rose ${rate(st.up_rose)} of the time, about the same as any coin, so this is not a sure rise.`}>
        <View>{buys.map(([p, x]) => <CoinRow key={p} pair={p} call={x} run={run} flag={flags[ticker(p)]} now={now} />)}</View>
      </Section>
    </View>
  );

  const avoidSide = (
    <View style={{ gap: 16, flex: wide ? 1 : undefined }}>
      <Section
        title="Avoid: don’t buy, take profit if you hold"
        note={`These fell ${rate(st.down_fell)} of the time over 12 h, against ${Math.round(st.down_base * 100)}% for any coin. The model’s strongest part.`}>
        <View>{down.map(([p, x]) => <CoinRow key={p} pair={p} call={x} run={run} flag={flags[ticker(p)]} now={now} />)}</View>
      </Section>
      <NoCallList rows={rest} flags={flags} />
    </View>
  );

  return (
    <Screen wide={wide}>
      {head}
      {marketStrip}
      {wide ? (
        <View style={{ flexDirection: 'row', gap: 32, alignItems: 'flex-start' }}>
          {buySide}
          {avoidSide}
        </View>
      ) : (
        <>
          {buySide}
          {avoidSide}
        </>
      )}
      <Disclaimer />
    </Screen>
  );
}
