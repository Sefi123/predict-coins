#!/usr/bin/env python3
"""Twice-daily 12-hour calls (scheduled 00:10 and 12:10 UTC = 05:10 and 17:10 Pakistan time).

Uses the formulas picked on 2023-24 and tested on 2025-26 by `review.py build` (reports/tests/model12h.json).
UP   = top 5 of the 40-coin basket by the composite (expected to beat the other coins).
DOWN = bottom 5 (expected to lag; historically more likely than average to fall).
Market direction (BTC up or down) is NO CALL: no tested formula predicted it.

Run:  python3 predict12h.py      -> predictions/12h/<date>_<HH>UTC.md (+ .json, latest.md)
"""
import json, math, os, re, shutil, statistics
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta, timezone

import api
from predict import DATA, OUT, candidates
from review import DAY, HOUR, START, TOPK, coin_features, composite, daily_bars, fng_history, is_pump, load, universe

ROOT = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(ROOT, "reports", "tests", "model12h.json")
DIR = os.path.join(OUT, "12h")
CITE = {
    "R": "[Wu & Pinsky 2026, 12-hour reversal](https://www.mdpi.com/1911-8074/19/9/692)",
    "B": "[Bianchi & Babiak 2021, short-term reversal](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)",
    "L": "[Keyrock 2024: 88.7% of airdropped tokens lower after 90 days](https://dlnews.com/articles/snapshot/keyrock-study-says-most-token-airdrops-crash-after-launch/)",
    "P": "[Merkley et al. 2024, crypto-influencer calls reverse](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4412017)",
    "T": "this project's test: chosen on 2023–24; lines marked * did not hold up on their own in 2025–26 (`reports/tests/Formula tests.md`)",
}


def why(name, v, c):
    """Plain-English reading of one formula value. Tag says which evidence backs the sign."""
    scale, base = ("day", name[2:]) if name.startswith("D·") else ("hour", name[2:])
    if name.startswith("F·"):
        what = {"fund_last": f"Funding rate {v * 100:+.4f}%", "fund_avg7d": f"7-day average funding {v * 100:+.4f}%",
                "fund_pct180": f"Funding at the {v * 100:.0f}th percentile of its 180-day range"}[base]
        return f"{what} — in the 2023–24 test this {'helped' if c > 0 else 'hurt'} 12h performance vs other coins [T]"
    n = "".join(ch for ch in base if ch.isdigit())
    if base.startswith("roc"):
        span = f"the last {scale}" if n == "1" else f"the last {n} {scale}s"
        return f"{'Up' if v > 0 else 'Down'} {abs(v) * 100:.1f}% over {span} — recent moves have tended to reverse [R][B]"
    if base.startswith("psma"):
        return f"Price {abs(v) * 100:.1f}% {'above' if v > 0 else 'below'} its {n}-{scale} average — stretched prices have tended to snap back [R][B]"
    if base == "z20":
        return f"Price {v:+.1f} standard deviations from its 20-{scale} average [R]"
    if base in ("rv20", "bbw20"):
        return f"{'Volatility' if base == 'rv20' else 'Bollinger band width'} {v * 100:.1f}% — jumpier coins have tended to lag [T]"
    if base == "max20":
        return f"Biggest single-{scale} move in the last 20 {scale}s: {v * 100:+.1f}% — lottery-like spikes have tended to be followed by lagging [T]"
    if base == "amihud20":
        return ("Thin trading (large price moves per dollar traded) — illiquid coins have tended to lag [T]" if c < 0 else
                "Deep trading (small price moves per dollar traded) — liquid coins have tended to hold up better [T]")
    if base == "skew20":
        return f"Return skew {v:+.2f} ({'big upside spikes' if v > 0 else 'no big upside spikes'}) — spiky coins have tended to lag [T]"
    if base == "volz20":
        return f"Volume {math.exp(v):.1f}× its 20-{scale} average — volume surges have tended to fade [T]"
    if base == "age":
        d = math.expm1(v)
        return (f"Listed on Binance {'over a year' if d >= 365 else f'{d:.0f} days'} ago — "
                f"{'newer listings have tended to lag older coins' if c < 0 else 'established coins have tended to beat new listings'} [L][T]")
    if base == "brk55":
        return (f"Price {abs(v) * 100:.1f}% {'above' if v > 0 else 'below'} its 55-{scale} high (trader breakout rule) — "
                f"coins {'breaking out' if v > 0 else 'far below their recent high'} have tended to {'keep doing better' if c > 0 else 'keep lagging'} [T]")
    if base == "ichi":
        where = "above" if v > 0 else "below" if v < 0 else "inside"
        return f"Price {where} the Ichimoku cloud on {scale} bars — in our test, coins above the cloud lagged over 12h (the opposite of the usual rule) [T]"
    if base == "fvg":
        if not v:
            return f"No unfilled Smart-Money fair-value gaps on {scale} bars [T]"
        return (f"{abs(int(v))} unfilled {'bullish' if v > 0 else 'bearish'} Smart-Money fair-value gap(s) on {scale} bars — in our test, "
                f"coins with {'bullish gaps went on to lag' if v > 0 else 'bearish gaps went on to do better'} (the opposite of the usual rule) [T]")
    if base == "liqwick":
        return (f"Last {scale}'s candle had a long {'lower' if v > 0 else 'upper'} wick on heavy volume (liquidation-style) — "
                f"{'buyers stepped in' if v > 0 else 'sellers stepped in'} [T]")
    labels = {"rsi14": "RSI(14)", "cci20": "CCI(20)", "mfi14": "Money Flow Index(14)", "dmi14": "Directional movement(14)", "macdh": "MACD histogram/price"}
    return (f"{labels.get(base, base)} on {scale} bars {v:+.3g}, {'above' if c < 0 else 'below'} most coins — "
            f"{'high readings have tended to fall back' if c < 0 else 'low readings have tended to bounce'} over 12h [T]")


def plain(name, v, c):
    """The same reason in everyday words for the app's first screen: what happened to the coin, what usually followed."""
    scale, base = ("day", name[2:]) if name.startswith("D·") else ("hour", name[2:])
    n = "".join(ch for ch in base if ch.isdigit())
    nxt = "the next 12 hours"
    if base.startswith("roc"):
        span = f"the last {scale}" if n == "1" else f"the last {n} {scale}s"
        return (f"It {'rose' if v > 0 else 'fell'} {abs(v) * 100:.0f}% over {span}. Moves like that have often "
                f"{'given some back' if v > 0 else 'bounced back'} over {nxt}.")
    if base.startswith("psma") or base == "z20":
        up = v > 0
        where = f"{abs(v) * 100:.0f}% {'above' if up else 'below'} its {n}-{scale} average price" if base.startswith("psma") else \
            f"well {'above' if up else 'below'} its 20-{scale} average price"
        return f"It trades {where}. Stretched prices have often {'slipped back' if up else 'recovered toward it'} over {nxt}."
    if base in ("rv20", "bbw20", "max20", "skew20"):
        return ("Its price has been swinging hard. Very jumpy coins have often done worse than calmer ones over "
                f"{nxt}." if c < 0 else f"Its price has been calm. Calmer coins have often held up better than jumpy ones over {nxt}.")
    if base == "amihud20":
        return (f"Thin trading: small orders move its price a lot. Such coins have often lagged over {nxt}." if c < 0 else
                f"Deep trading: big orders barely move its price. Such coins have often held up better over {nxt}.")
    if base == "volz20":
        return f"Trading volume jumped to {math.exp(v):.1f} times normal. Volume spikes have often faded over {nxt}."
    if base == "age":
        return (f"A new Binance listing. New listings have often lagged older coins." if c < 0 else
                f"Listed for over a year. Established coins have often beaten new listings.")
    if base == "brk55":
        return (f"It is near its highest price in 55 {scale}s. Coins breaking out like this have often kept doing better." if c > 0 else
                f"It is far below its recent high. Such coins have often kept lagging.")
    if base in ("ichi", "fvg"):
        return f"A popular chart-pattern rule points the other way here; in our test that pattern reversed over {nxt}."
    if base == "liqwick":
        return f"Its last candle shows {'buyers' if v > 0 else 'sellers'} stepping in on heavy volume."
    return (f"Its momentum readings are higher than most coins'. High readings have often fallen back over {nxt}." if c < 0 else
            f"Its momentum readings are lower than most coins'. Low readings have often bounced over {nxt}.")


def cleanup():
    """Keep only the last 2 days of live caches; history lives in data/hist."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=2)).strftime("%Y-%m-%d")
    for d in os.listdir(DATA) if os.path.isdir(DATA) else []:
        if d != "hist" and d < cutoff:
            shutil.rmtree(os.path.join(DATA, d), ignore_errors=True)


def pct(r):
    return f"{r['rate'] * 100:.1f}% (95% range {r['lo'] * 100:.0f}–{r['hi'] * 100:.0f}%)"


def spot_plan(path=os.path.join(os.path.dirname(MODEL), "timing.json"), hold=(2, 4)):
    """Spot timing from `review.py timing-plan`: the entry hours (UTC) after which coins most / least often rose over
    the next 12h (both periods averaged; a market-wide pattern, not per coin) and the hold-time table for the app."""
    t = json.load(open(path))
    rose = {H: statistics.fmean(t["hours"][str(H)]["12h"][p]["all"]["rose"] for p in ("disc", "val")) for H in range(24)}
    by = sorted(rose, key=rose.get)
    holds = {hz: {k: v for k, v in (("up_rose", x["up"]["rose"]), ("any_rose", x["all"]["rose"]), ("down_fell", 1 - x["down"]["rose"]),
                                    ("up_net", x["up"]["ret"] - t["fee"]))}
             for hz, x in ((hz, t["holds"][hz]["val"]) for hz in t["holds"])}
    return {"best_hours": sorted(by[-6:]), "weak_hours": sorted(by[:6]), "rose_by_hour": [rose[H] for H in range(24)],
            "hold_h": list(hold), "fee": t["fee"], "holds": holds}


def main():
    cleanup()
    m = json.load(open(MODEL))
    model, val = m["model"], m["results"]["val"]
    solo = {x[1] for x in json.load(open(os.path.join(os.path.dirname(MODEL), "passed.json")))["passed"] if x[0] == "XS" and x[2] == "12h"}
    # The formulas look back at most ~30 days and the usual-move band 90 days, so ~150 days of hourly bars is plenty
    # (4 years took ~940 MB). Start on the 1000-hour page grid so cached pages are reused; no futures data needed.
    page = 1000 * HOUR
    start = START + (int(datetime.now(timezone.utc).timestamp() * 1000) - 150 * DAY - START) // page * page
    coins = load(candidates(), start, with_funding=False)
    T = coins["BTCUSDT"]["t"][-1] + HOUR  # close time of the latest finished hourly candle
    H = T % DAY // HOUR
    U = universe(coins, T)
    fng = fng_history()
    feats = {}
    for s, i in U.items():
        f = coin_features(coins[s], i, T, daily_bars(coins[s], H), fng if s == "BTCUSDT" else None)
        if f:
            feats[s] = f
    sc = composite(feats, model)
    ranked = sorted(sc, key=lambda s: -sc[s][0])
    up, dn = ranked[:TOPK], ranked[-TOPK:][::-1]
    when = datetime.fromtimestamp(T / 1000, timezone.utc)
    until = when + timedelta(hours=12)
    stamp = when.strftime("%Y-%m-%d_%HUTC")
    base_dn = 1 - val["base_up"]["rate"]

    def band(s, n=12):
        c, i = coins[s]["c"], U[s]
        moves = [c[j + n] / c[j] - 1 for j in range(max(n, i - 90 * 24), i - n + 1)]
        d = statistics.quantiles(moves, n=10)
        return d[0], d[-1]

    L = []
    w = L.append
    w(f"# 12-hour crypto calls — {when:%Y-%m-%d %H:%M} UTC ({(when + timedelta(hours=5)):%H:%M} Pakistan)\n")
    w(f"Window: until {until:%Y-%m-%d %H:%M} UTC ({(until + timedelta(hours=5)):%H:%M} PKT). Basket: the {len(sc)} most-traded "
      "Binance coins. Model calculation for product research, not financial advice; I am not a licensed adviser.\n")
    if H not in m["run_hours"]:
        w(f"> **Off-schedule run ({H:02d}:00 UTC).** Hit rates below were measured only at "
          f"{' and '.join(f'{h:02d}:00' for h in m['run_hours'])} UTC; treat this run as untested.\n")
    w("## What the calls mean and how often they were right (2025–26, out-of-sample)\n")
    w(f"- **DOWN** (bottom {TOPK}): these coins fell over the next 12h {pct(val['bot_down'])} of the time, against "
      f"{base_dn * 100:.1f}% for any coin. They lagged the median coin {pct(val['bot_lag'])} of the time. **This is the strongest part of the model.**")
    w(f"- **UP** (top {TOPK}): these coins beat the median coin {pct(val['top_beat'])} of the time, but rose only "
      f"{pct(val['top_up'])} of the time against {val['base_up']['rate'] * 100:.1f}% for any coin. So UP means "
      "*likely to do better than the other coins*, not *likely to rise*.")
    hr = m["results"].get(f"val_{H:02d}")
    if hr:
        w(f"- **This run time ({H:02d}:00 UTC) on its own:** DOWN calls fell {pct(hr['bot_down'])} vs {(1 - hr['base_up']['rate']) * 100:.1f}% "
          f"for any coin; UP calls beat the median {pct(hr['top_beat'])}. The 00:00 UTC (05:00 PKT) run has the larger edge.")
    w("- **Market direction (BTC up or down): NO CALL.** None of the formulas tested (including funding rates and Fear & Greed) predicted BTC's direction in both periods.")
    w(f"- **Not a money-maker as it stands:** in 2025–26 the top {TOPK} averaged {val['top_excess_bp']:+.1f} bp vs the basket per 12h and "
      f"top-minus-bottom was {val['spread_bp']:+.1f} bp, because the jumpy DOWN coins occasionally spike hard. Fees are ~20 bp per round trip.\n")
    w("## How the score is calculated\n")
    w(f"1. For each coin, compute {len(model)} formulas that passed the 2023–24 test (|t| ≥ 3): recent returns and distance from "
      "short averages (reversal), volatility, biggest recent spike, illiquidity, volume surge, RSI/CCI/MFI/MACD, plus the trader "
      "rules that survived testing: coin age since listing, the 55-hour breakout, Ichimoku cloud and Smart-Money fair-value gaps "
      "(`reports/Popular crypto traders strategy review.md`).")
    w("2. Each formula becomes a z-score across the basket (capped at ±3), flipped so that *higher = expected to do better*. "
      "Most point the same way: what just jumped, is jumpy or is thinly traded has tended to lag over the next 12 hours. "
      "Two point the other way: coins near their 55-hour high and coins listed over a year ago have tended to do better.")
    w("3. The score is the average of those z-scores. Highest 5 = UP, lowest 5 = DOWN, the rest = NO CALL.")
    w("4. Expected 12h range = the coin's 10th–90th percentile 12-hour move over the last 90 days.\n")

    def reasons(s, call):
        contrib = sc[s][1]
        order = sorted(contrib, key=lambda k: contrib[k] if call == "DOWN" else -contrib[k])
        out, seen = [], set()
        for k in order:
            if round(feats[s][k], 9) in seen:
                continue  # D·roc1 and H·roc24 are the same 24h move
            seen.add(round(feats[s][k], 9))
            out.append({"up": contrib[k] > 0, "text": why(k, feats[s][k], contrib[k]), "plain": plain(k, feats[s][k], contrib[k]),
                        "tested_alone": k in solo})
            if len(out) == 3:
                return out
        return out

    def warnings(s):
        f = feats[s]
        if not is_pump(f):
            return []
        return [f"Pump-like spike: {f['D·roc1'] * 100:+.0f}% in 24h on {math.exp(f['D·volz20']):.1f}× normal volume. After spikes like this "
                "in 2025–26, 59% of coins fell over the next 12h and 65% were lower a week later, but the ones that kept running "
                "ran hard: high risk both ways. Influencer and Telegram pumps usually peak within minutes to days [P]"]

    def card(s, call):
        score = sc[s][0]
        lo, hi = band(s)
        w(f"### {s[:-4]} — **{call}** (score {score:+.2f}, rank {ranked.index(s) + 1} of {len(ranked)})\n")
        w(f"- Price {coins[s]['c'][U[s]]:g} USDT · expected 12h range {lo * 100:+.1f}% to {hi * 100:+.1f}%")
        for x in warnings(s):
            w(f"- ⚠ {x}")
        w("- Why:")
        for r in reasons(s, call):
            w(f"  - {'▲' if r['up'] else '▼'} {r['text']}{'' if r['tested_alone'] else ' *'}")
        w("")

    w(f"## DOWN calls (most likely to lag or fall)\n")
    for s in dn:
        card(s, "DOWN")
    w(f"## UP calls (most likely to beat the other coins)\n")
    for s in up:
        card(s, "UP")
    w("## Full ranking\n")
    w("| Rank | Coin | Score | Call | 24h | 12h range |")
    w("|---|---|---|---|---|---|")
    for k, s in enumerate(ranked, 1):
        lo, hi = band(s)
        call = "UP" if s in up else "DOWN" if s in dn else "NO CALL"
        w(f"| {k} | {s[:-4]} | {sc[s][0]:+.2f} | {call} | {feats[s]['D·roc1'] * 100:+.1f}% | {lo * 100:+.1f}% to {hi * 100:+.1f}% |")
    w("")
    w("## Best time to trade (from 2023–26 hourly data, `reports/tests/Trading times.md`)\n")
    w("- **No hour of the day reliably goes up or down**: none of the 24 hours kept the same direction in both 2023–24 and 2025–26.")
    w("- **Deepest liquidity / biggest moves:** 13:00–16:00 UTC (18:00–21:00 PKT): about 19% of daily volume in those 3 hours, vs 12.5% if spread evenly. Cheapest fills, but most news-driven swings.")
    w("- **Thinnest:** 03:00–06:00 UTC (08:00–11:00 PKT, about 10% of volume) and weekends (~0.7× weekday volume): wider spreads, more slippage.")
    def et(h, mi):  # a US Eastern wall-clock time today -> "HH:MM UTC (HH:MM PKT)"
        t = datetime.now(ZoneInfo("America/New_York")).replace(hour=h, minute=mi).astimezone(timezone.utc)
        return f"{t:%H:%M} UTC ({t + timedelta(hours=5):%H:%M} PKT)"
    w(f"- **Scheduled risk (US times follow US daylight saving):** US CPI/jobs {et(8, 30)}; Fed decisions {et(14, 0)}; "
      "Binance funding 00:00/08:00/16:00 UTC (05:00/13:00/21:00 PKT); Deribit expiry Fridays 08:00 UTC (13:00 PKT). "
      "No event calendar is wired in yet, so check whether one of these falls inside this window.")
    w("- The hit rates above were measured from the run time itself. Acting later than the run means a different, untested window.\n")
    w("## Not included\n")
    w("- News, token unlocks and listings (phase 2 live news module). A headline can override any call.")
    w("- Coins outside Binance's top ~40 by volume; delisted coins are missing from the test history (survivorship bias).\n")
    w("## Sources\n")
    for k, v in CITE.items():
        w(f"- [{k}] {v}")
    text = "\n".join(L) + "\n"
    os.makedirs(DIR, exist_ok=True)
    for name in (f"{stamp}.md", "latest.md"):
        with open(os.path.join(DIR, name), "w") as fh:
            fh.write(text)
    r = lambda x: {"rate": x["rate"], "lo": x["lo"], "hi": x["hi"]}
    payload = {
        "time": when.isoformat(), "until": until.isoformat(), "horizon_h": 12, "model_built": m["built"],
        "run_hour": H, "off_schedule": H not in m["run_hours"], "basket": len(sc), "formulas": len(model),
        "stats": {"down_fell": r(val["bot_down"]), "down_base": base_dn, "down_lag": r(val["bot_lag"]),
                  "up_beat": r(val["top_beat"]), "up_rose": r(val["top_up"]), "up_base": val["base_up"]["rate"],
                  "spread_bp": val["spread_bp"], "top_excess_bp": val["top_excess_bp"],
                  "this_run": hr and {"down_fell": r(hr["bot_down"]), "down_base": 1 - hr["base_up"]["rate"], "up_beat": r(hr["top_beat"])}},
        "events": {"us_data": et(8, 30), "fed": et(14, 0)},
        "plan": spot_plan(),
        "sources": {k: dict(zip(("label", "url"), re.fullmatch(r"\[(.*)\]\((.*)\)", v).groups())) if v.startswith("[") else {"label": v}
                    for k, v in CITE.items()},
        "calls": {s: {"call": "UP" if s in up else "DOWN" if s in dn else "NO CALL", "score": sc[s][0],
                      "rank": ranked.index(s) + 1, "close": coins[s]["c"][U[s]], "d1": feats[s]["D·roc1"],
                      "range": band(s), "range2h": band(s, 2), "reasons": reasons(s, "DOWN" if sc[s][0] < 0 else "UP"),
                      "warnings": warnings(s)} for s in ranked},
    }
    with open(os.path.join(DIR, f"{stamp}.json"), "w") as fh:  # track record for scoring later
        json.dump(payload, fh, indent=1)
    try:
        sent = api.post("/api/runs", {"run_at": when.isoformat(), "payload": payload})
    except Exception as e:  # the files above are the record; the app just misses this run
        sent = f"failed: {e}"
    print(f"Backend: {'sent' if isinstance(sent, dict) else sent or 'not sent (no .env)'}")
    print(f"wrote predictions/12h/{stamp}.md  DOWN={[s[:-4] for s in dn]}  UP={[s[:-4] for s in up]}")


if __name__ == "__main__":
    main()
