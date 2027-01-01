import { View } from 'react-native';

import { useData } from '@/lib/data';
import { hourRanges, type Range } from '@/lib/flags';
import { C, Disclaimer, Empty, Rule, Screen, Section, Sources, T } from '@/lib/ui';

const r = (x: Range) => `${(x.rate * 100).toFixed(1)}%`;
const p = (x: number) => `${(x * 100).toFixed(1)}%`;
const windows = (hours: number[]) => hourRanges(hours).map(([a, b]) => `${a}–${b}`).join(' and ');

export default function Method() {
  const { run } = useData();
  if (!run) return <Screen><Empty /></Screen>;
  const st = run.stats;
  const plan = run.plan;

  return (
    <Screen>
      <Section title="How a call is made">
        <T color={C.sub}>1. Twice a day (05:10 and 17:10 Pakistan time), or when you tap Analyze now, take the {run.basket} most-traded coins on Binance spot.</T>
        <T color={C.sub}>2. Compute {run.formulas} formulas that passed a test on 2023–24 data: recent moves, distance from short averages, volatility, spikes, thin trading, volume surges, RSI, CCI, MFI, MACD and tested trader rules.</T>
        <T color={C.sub}>3. Score each coin against the others and average the scores. What just jumped, swings wildly or trades thinly has tended to do worse over the next 12 hours.</T>
        <T color={C.sub}>4. Top 5 = buy candidates, bottom 5 = avoid, the rest = no call. Each coin shows its strongest reasons.</T>
      </Section>

      <Section title="How often it was right" note="2025–26, data the model never saw, 12 hours after the call.">
        <Rule />
        <Row k="Avoid coins fell" v={r(st.down_fell)} base={`any coin ${p(st.down_base)}`} />
        <Row k="Buy coins beat the middle coin" v={r(st.up_beat)} base="chance 50%" />
        <Row k="Buy coins rose" v={r(st.up_rose)} base={`any coin ${p(st.up_base)}`} />
        <T color={C.red} style={{ marginTop: 8 }}>
          Not a money-maker yet: buy picks averaged {st.top_excess_bp.toFixed(1)} basis points against the basket per 12 hours, and spot
          fees are about 20 basis points per buy-and-sell.
        </T>
      </Section>

      {plan && (
        <Section title="When to buy on spot, and how long to hold" note="Tested on 4 years of hourly Binance spot prices, at every hour of the day.">
          <Rule />
          <T>Best hours to buy: {windows(plan.best_hours)}. Coins have most often been higher 12 hours after these hours.</T>
          <T>Weakest: {windows(plan.weak_hours)}. Coins have least often been higher afterwards.</T>
          <T color={C.sub}>
            This is a market-wide pattern, about 4 points apart ({p(Math.max(...plan.rose_by_hour))} against {p(Math.min(...plan.rose_by_hour))}),
            not a rule for each coin. No hour has reliably gone up.
          </T>
          <T style={{ marginTop: 8 }}>Hold {plan.hold_h[0]}–{plan.hold_h[1]} hours. Over longer holds the buy picks fell further behind the basket.</T>
          <View style={{ marginTop: 4 }}>
            <View style={{ flexDirection: 'row', paddingVertical: 8 }}>
              <T v="field" color={C.sub} style={{ width: 56 }}>Hold</T>
              <T v="field" color={C.sub} style={{ flex: 1, textAlign: 'right' }}>Buys rose</T>
              <T v="field" color={C.sub} style={{ flex: 1, textAlign: 'right' }}>Any rose</T>
              <T v="field" color={C.sub} style={{ flex: 1, textAlign: 'right' }}>After fees</T>
            </View>
            {Object.entries(plan.holds).map(([hz, x]) => (
              <View key={hz} style={{ flexDirection: 'row', paddingVertical: 8, borderTopWidth: 1, borderColor: C.rule }}>
                <T num style={{ width: 56 }}>{hz}</T>
                <T num style={{ flex: 1, textAlign: 'right' }}>{p(x.up_rose)}</T>
                <T num color={C.sub} style={{ flex: 1, textAlign: 'right' }}>{p(x.any_rose)}</T>
                <T num color={x.up_net < 0 ? C.red : C.green} style={{ flex: 1, textAlign: 'right' }}>{(x.up_net * 100).toFixed(2)}%</T>
              </View>
            ))}
          </View>
          <T v="meta" color={C.sub}>
            After fees = average buy-pick return minus {p(plan.fee)} spot fees (0.1% to buy, 0.1% to sell). It is below zero at every
            hold time, so the calls help you choose among coins; they do not beat fees on their own.
          </T>
          <T v="meta" color={C.sub}>Scheduled risk: US inflation and jobs data at {run.events.us_data}; Fed decisions at {run.events.fed}.</T>
        </Section>
      )}

      <Section title="How news changes a call" note="The model only sees prices. News is checked every 2 minutes and applied on top.">
        <Rule />
        <T color={C.red}>Suspended: a headline in the last 24 hours names the coin with a hack, exploit, delisting, depeg or lawsuit.</T>
        <T color={C.watch}>Check first: a listing, unlock, ETF, upgrade or burn, or market-wide news (Fed, rates, inflation, tariffs, war).</T>
        <T v="meta" color={C.sub}>
          Bitcoin, Ethereum, Solana and BNB are not suspended by hack headlines, because they are usually named as the network where a
          smaller project was hacked. Tagging uses keyword rules, so some flags will be wrong.
        </T>
      </Section>

      <Section title="Sources">
        <Sources sources={run.sources} />
      </Section>
      <Disclaimer />
    </Screen>
  );
}

function Row({ k, v, base }: { k: string; v: string; base: string }) {
  return (
    <View style={{ flexDirection: 'row', alignItems: 'baseline', gap: 12, paddingVertical: 8, borderBottomWidth: 1, borderColor: C.rule }}>
      <T style={{ flex: 1 }}>{k}</T>
      <T v="title" num>{v}</T>
      <T v="meta" color={C.sub} num style={{ width: 96, textAlign: 'right' }}>{base}</T>
    </View>
  );
}
