#!/usr/bin/env python3
"""Calculated 7-day UP / DOWN / NO CALL for the 40 most-traded Binance coins.

Strategy (see reports/Crypto price prediction factors.md, "v1 core"):
  1. 10 trend/momentum factors per coin from daily candles.
  2. Cross-sectional z-score of each factor, averaged -> composite rank (CTREND-lite).
  3. Time-series agreement = share of the 10 factors pointing up.
  4. UP   = top third by composite AND >= 70% of factors up.
     DOWN = bottom third AND <= 30% of factors up.  Otherwise NO CALL.
  5. Hit rates measured on non-overlapping weekly calls since 2023-01-01
     (after the factor papers' samples end, so out-of-sample for the rule).
Risk flags (funding extremes, volatility) are context only, not direction.

Run:   python3 predict.py             fetch data, backtest, write predictions/<date>.md/.json
       python3 predict.py --selftest  check indicator and rule logic
"""
import json, math, os, random, statistics, sys, time, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "/tmp" if os.environ.get("VERCEL") else ROOT  # serverless: only /tmp is writable (and it is a cache)
DATA, OUT = os.path.join(BASE, "data"), os.path.join(BASE, "predictions")
# data-api.binance.vision is Binance's public market-data mirror: same data, and not blocked for cloud/US servers
SPOT, FUT = "https://data-api.binance.vision/api/v3", "https://fapi.binance.com/fapi/v1"
CANDIDATES, UNIVERSE, HORIZON = 80, 40, 7
FETCH_START, OOS_START = "2022-09-01", "2023-01-01"
# ponytail: hand list of stables/wrapped; the <0.5% 30-day price-variation filter catches new ones
EXCLUDE = {"USDC", "FDUSD", "TUSD", "USDP", "DAI", "BUSD", "EUR", "AEUR", "USDE", "PYUSD", "USD1",
           "BFUSD", "RLUSD", "EURI", "XUSD", "USDS", "WBTC", "WBETH", "BETH", "PAXG", "XAUT", "BNSOL",
           # bStocks tokenized stocks/ETFs (not crypto), confirmed on CoinGecko 2026-12-30; new ones must be added here
           "MUB", "SPCXB", "SNDKB", "KORUB", "SOXLB", "SOXSB", "NVDAB", "ANTB", "MSTRB", "CRCLB", "GOOGLB"}
FEATS = ["psma5", "psma10", "psma20", "psma50", "mom7", "mom14", "mom28", "rsi", "stoch", "cci"]
NEUTRAL = {"rsi": 50, "stoch": 50}  # every other factor is neutral at 0

REF = {
    "T": "[Fieberg et al., JFQA 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)",
    "M": "[Liu, Tsyvinski & Wu, J. Finance 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)",
    "P": "[Detzel et al., Financial Management 2021](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html)",
    "C": "[Schmeling, Schrimpf & Todorov, BIS WP 1087](https://www.bis.org/publ/work1087.htm)",
    "A": "[Jaquart, Köpke & Weinhardt 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)",
    "F": "[Fear & Greed Index by alternative.me](https://alternative.me/crypto/fear-and-greed-index/)",
}


def get(url, name, permanent=False):
    """GET JSON, cached under data/<UTC day>/, or data/hist/ for closed history that never changes."""
    folder = "hist" if permanent else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    path = os.path.join(DATA, folder, name + ".json")
    if os.path.exists(path):
        with open(path) as fh:
            return json.load(fh)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                body = json.load(r)
            break
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(body, fh)
    time.sleep(0.1)
    return body


def candidates():
    t = get(f"{SPOT}/ticker/24hr", "ticker24h")
    rows = [x for x in t if x["symbol"].isascii() and x["symbol"].isalnum() and x["symbol"].endswith("USDT") and x["symbol"][:-4] not in EXCLUDE]
    rows.sort(key=lambda x: -float(x["quoteVolume"]))
    return [x["symbol"] for x in rows[:CANDIDATES]]


def klines(sym):
    start = int(datetime.fromisoformat(FETCH_START).replace(tzinfo=timezone.utc).timestamp() * 1000)
    rows = []
    while True:
        page = get(f"{SPOT}/klines?symbol={sym}&interval=1d&startTime={start}&limit=1000", f"k_{sym}_{start}")
        rows += page
        if len(page) < 1000:
            break
        start = page[-1][6] + 1
    rows = [k for k in rows if k[6] < time.time() * 1000]  # closed candles only
    s = {"date": [datetime.fromtimestamp(k[0] / 1000, timezone.utc).strftime("%Y-%m-%d") for k in rows]}
    for key, col in (("h", 2), ("l", 3), ("c", 4), ("qv", 7)):
        s[key] = [float(k[col]) for k in rows]
    s["idx"] = {d: i for i, d in enumerate(s["date"])}
    s["rsi"] = rsi_series(s["c"])
    return s


def rsi_series(c, n=14):
    """Wilder RSI."""
    out = [None] * len(c)
    if len(c) <= n:
        return out
    gains = [max(c[i] - c[i - 1], 0) for i in range(1, len(c))]
    losses = [max(c[i - 1] - c[i], 0) for i in range(1, len(c))]
    ag, al = sum(gains[:n]) / n, sum(losses[:n]) / n
    for i in range(n, len(c)):
        if i > n:
            ag, al = (ag * (n - 1) + gains[i - 1]) / n, (al * (n - 1) + losses[i - 1]) / n
        out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def features(s, i):
    c, f = s["c"], {}
    for n in (5, 10, 20, 50):
        f[f"psma{n}"] = c[i] / (sum(c[i - n + 1:i + 1]) / n) - 1
    for n in (7, 14, 28):
        f[f"mom{n}"] = c[i] / c[i - n] - 1
    f["rsi"] = s["rsi"][i]
    lo, hi = min(s["l"][i - 13:i + 1]), max(s["h"][i - 13:i + 1])
    f["stoch"] = 50.0 if hi == lo else 100 * (c[i] - lo) / (hi - lo)
    tp = [(s["h"][j] + s["l"][j] + s["c"][j]) / 3 for j in range(i - 19, i + 1)]
    m = sum(tp) / 20
    md = sum(abs(x - m) for x in tp) / 20
    f["cci"] = 0.0 if md == 0 else (tp[-1] - m) / (0.015 * md)
    return f


def score(coins, d, need_future=False):
    """Factors, composite rank and call for every coin in the universe on date d."""
    rows = {}
    for sym, s in coins.items():
        i = s["idx"].get(d)
        if i is None or i < 59 or (need_future and i + HORIZON >= len(s["c"])):
            continue
        w = s["c"][i - 29:i + 1]
        if statistics.pstdev(w) / statistics.fmean(w) < 0.005:
            continue  # stablecoin-like
        rows[sym] = {"i": i, "qv30": statistics.fmean(s["qv"][i - 29:i + 1]), "f": features(s, i), "z": {}}
    rows = {k: rows[k] for k in sorted(rows, key=lambda k: -rows[k]["qv30"])[:UNIVERSE]}
    if len(rows) < 10:
        return {}
    for name in FEATS:
        xs = [r["f"][name] for r in rows.values()]
        mu, sd = statistics.fmean(xs), statistics.pstdev(xs) or 1.0
        for r in rows.values():
            r["z"][name] = max(-3.0, min(3.0, (r["f"][name] - mu) / sd))
    for r in rows.values():
        r["composite"] = statistics.fmean(r["z"].values())
        r["ts"] = sum(r["f"][x] > NEUTRAL.get(x, 0) for x in FEATS) / len(FEATS)
    ranked = sorted(rows, key=lambda k: -rows[k]["composite"])
    n = len(ranked)
    for pos, k in enumerate(ranked):
        r = rows[k]
        r["rank"], r["n"] = pos + 1, n
        top, bottom = pos < n / 3, pos >= n - n / 3
        r["call"] = "UP" if top and r["ts"] >= 0.7 else "DOWN" if bottom and r["ts"] <= 0.3 else "NO CALL"
    return rows


def backtest(coins, dates):
    recs = []
    for d in dates[::HORIZON]:  # non-overlapping 7-day windows
        rows = score(coins, d, need_future=True)
        if not rows:
            continue
        rets = {k: coins[k]["c"][r["i"] + HORIZON] / coins[k]["c"][r["i"]] - 1 for k, r in rows.items()}
        med = statistics.median(rets.values())
        third = len(rows) / 3
        for k, r in rows.items():
            recs.append({"date": d, "sym": k, "call": r["call"], "ret": rets[k], "beat": rets[k] > med,
                         "bucket": "top" if r["rank"] <= third else "bottom" if r["rank"] > len(rows) - third else "mid"})
    return recs


def rate(recs, hit, boot=1000):
    """Hit rate with a 95% interval from resampling whole weeks (coins in one week move together)."""
    if not recs:
        return None
    weeks = {}
    for r in recs:
        weeks.setdefault(r["date"], []).append(hit(r))
    keys, rng, sims = list(weeks), random.Random(7), []
    for _ in range(boot):
        hs = [h for k in (rng.choice(keys) for _ in keys) for h in weeks[k]]
        sims.append(sum(hs) / len(hs))
    sims.sort()
    return {"rate": sum(hit(r) for r in recs) / len(recs), "lo": sims[int(boot * .025)],
            "hi": sims[int(boot * .975)], "n": len(recs), "weeks": len(weeks)}


def summarize(recs):
    up = [r for r in recs if r["call"] == "UP"]
    dn = [r for r in recs if r["call"] == "DOWN"]
    nc = [r for r in recs if r["call"] == "NO CALL"]
    mean = lambda rs: statistics.fmean(r["ret"] for r in rs) if rs else float("nan")
    return {
        "base_up": rate(recs, lambda r: r["ret"] > 0),
        "up_hit": rate(up, lambda r: r["ret"] > 0), "up_beat": rate(up, lambda r: r["beat"]),
        "dn_hit": rate(dn, lambda r: r["ret"] < 0), "dn_lag": rate(dn, lambda r: not r["beat"]),
        "nc_up": rate(nc, lambda r: r["ret"] > 0),
        "mean_up": mean(up), "mean_dn": mean(dn), "mean_all": mean(recs),
        "top_beat": rate([r for r in recs if r["bucket"] == "top"], lambda r: r["beat"]),
        "bottom_lag": rate([r for r in recs if r["bucket"] == "bottom"], lambda r: not r["beat"]),
    }


def funding_flag(sym):
    try:
        fr = get(f"{FUT}/fundingRate?symbol={sym}&limit=1000", f"f_{sym}")
    except Exception:
        return None  # no perpetual for this coin
    cutoff = time.time() * 1000 - 180 * 86400 * 1000
    xs = [float(x["fundingRate"]) for x in fr if x["fundingTime"] >= cutoff]
    if len(xs) < 30:
        return None
    last, pct = xs[-1], sum(x <= xs[-1] for x in xs) / len(xs)
    if pct >= 0.9 and last > 0.0001:  # above Binance's 0.01% default, not just high for this coin
        return f"Funding {last * 100:.3f}% is in the top 10% of its 180-day range: crowded longs; high carry has preceded crashes [C]"
    if pct <= 0.1 and last < 0:
        return f"Funding {last * 100:.3f}% is in the bottom 10% of its 180-day range: crowded shorts, squeeze risk (weak evidence)"
    return None


def reason(name, f):
    v = f[name]
    if name.startswith("psma"):
        return f"Price {abs(v) * 100:.1f}% {'above' if v > 0 else 'below'} its {name[4:]}-day average [T][P]"
    if name.startswith("mom"):
        return f"{'Up' if v > 0 else 'Down'} {abs(v) * 100:.1f}% over the last {name[3:]} days [M]"
    if name == "rsi":
        return f"RSI(14) {v:.0f}: {'strong' if v > 50 else 'weak'} momentum (in 2014–2022 studies, high RSI was followed by outperformance, not reversal) [T]"
    if name == "stoch":
        return f"Stochastic %K {v:.0f}: closing near the {'top' if v > 50 else 'bottom'} of its 14-day range [T]"
    return f"CCI(20) {v:.0f}: price {'above' if v > 0 else 'below'} its 20-day typical level [T]"


def pct(x):
    return f"{x * 100:+.1f}%"


def fmt_rate(r):
    return "n/a (no such calls)" if not r else f"{r['rate'] * 100:.1f}% (95% range {r['lo'] * 100:.0f}–{r['hi'] * 100:.0f}%, {r['n']} calls over {r['weeks']} weeks)"


def write_report(coins, today, rows, full, last12, fng, btc_days):
    btc = coins["BTCUSDT"]
    bi = btc["idx"][today]
    btc_f = features(btc, bi)
    up = sorted([k for k in rows if rows[k]["call"] == "UP"], key=lambda k: rows[k]["rank"])
    dn = sorted([k for k in rows if rows[k]["call"] == "DOWN"], key=lambda k: rows[k]["rank"])
    vols = sorted(r["vol30"] for r in rows.values())
    hi_vol = vols[int(len(vols) * 0.8)]
    L = []
    w = L.append
    w(f"# Crypto 7-day prediction — data to {today} close (UTC)\n")
    w(f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC by `predict.py`. "
      f"Horizon: **7 days** (to {btc_days}). Universe: the {len(rows)} most-traded Binance USDT coins "
      "(stablecoins and wrapped tokens excluded).\n")
    w("> This is a model calculation for product research, not financial advice. I am not a licensed adviser.\n")
    base = full["base_up"]["rate"]
    edges = [name for name, r, bar in (("UP", full["up_hit"], base), ("DOWN", full["dn_hit"], 1 - base),
                                       ("ranking", full["top_beat"], 0.5)) if r and r["lo"] > bar]
    w("## Verdict on this rule\n")
    w(("**No proven edge.** " if not edges else f"**Edge found for: {', '.join(edges)}.** ") +
      f"Since 2023, coins this rule called UP were higher 7 days later {full['up_hit']['rate'] * 100:.1f}% of the time, "
      f"against {base * 100:.1f}% for any coin in the list. DOWN calls were right {full['dn_hit']['rate'] * 100:.1f}% of the time, "
      f"against {(1 - base) * 100:.1f}% for any coin. Top-third coins beat the median coin {full['top_beat']['rate'] * 100:.1f}% of the time. " +
      ("So the calls below show how the method works; they are not a reliable forecast. " if not edges else "") +
      "Full numbers are in the track-record table.\n")

    w("## How each call is calculated\n")
    w("1. **Ten trend and momentum factors per coin** from daily candles: price vs its 5/10/20/50-day average, "
      "return over 7/14/28 days, RSI(14), Stochastic %K(14) and CCI(20). These are the factors with the strongest "
      "peer-reviewed support in the research: 1–4 week momentum [M] and a trend composite of moving-average ratios and "
      "oscillators [T][P]. Note: high RSI is treated as *bullish* — in the evidence it was followed by outperformance, not reversal [T].")
    w("2. **Rank against the other coins.** Each factor is turned into a z-score across the universe (capped at ±3) and "
      "the ten are averaged into one composite. Coins are ranked 1 (strongest) to N.")
    w("3. **Check the coin's own trend.** Trend agreement = share of the ten factors pointing up "
      "(price above average, positive return, RSI/Stochastic above 50, CCI above 0).")
    w("4. **Decide.** UP = top third of the ranking **and** ≥70% of factors up. DOWN = bottom third **and** ≤30% up. "
      "Everything else is NO CALL: the signals disagree or are not strong enough.")
    w("5. **Attach the track record.** Every 7th day since 2023-01-01 was scored with the same "
      "fixed rule using only data available that day, then checked 7 days later. Those hit rates are the confidence "
      "shown with each call. Typical honest accuracy for daily crypto direction is only ~52–55% [A].")
    w("6. **Risk flags (context, not direction):** perpetual-futures funding at an extreme of its 180-day range [C], "
      "and 30-day volatility in the top 20% of the universe. Expected 7-day range = the coin's 10th–90th percentile "
      "7-day move over the last 365 days.\n")

    w("## Track record of this exact rule\n")
    w("| Measure | Since 2023-01-01 | Last 12 months |")
    w("|---|---|---|")
    rowsfmt = [
        ("Baseline: any coin was higher after 7 days", "base_up"),
        ("**UP calls**: coin was higher after 7 days", "up_hit"),
        ("UP calls: coin beat the median coin", "up_beat"),
        ("**DOWN calls**: coin was lower after 7 days", "dn_hit"),
        ("DOWN calls: coin lagged the median coin", "dn_lag"),
        ("Top third (all, not only calls) beat the median", "top_beat"),
        ("Bottom third (all) lagged the median", "bottom_lag"),
    ]
    for label, key in rowsfmt:
        w(f"| {label} | {fmt_rate(full[key])} | {fmt_rate(last12[key])} |")
    w(f"| Average 7-day return: UP calls / DOWN calls / all coins | {pct(full['mean_up'])} / {pct(full['mean_dn'])} / {pct(full['mean_all'])} "
      f"| {pct(last12['mean_up'])} / {pct(last12['mean_dn'])} / {pct(last12['mean_all'])} |\n")
    w("How to read it: a call is only useful where its hit rate is clearly above the baseline row. The 95% ranges come "
      "from resampling whole weeks, because coins in the same week move together. Limits: the coin list is today's "
      "top coins, so delisted coins are missing (survivorship bias); no trading costs; Binance-listed coins only.\n")

    w("## Market context\n")
    w(f"- **BTC**: {btc['c'][bi]:,.0f} USDT; {pct(btc_f['mom7'])} over 7 days, {pct(btc_f['mom28'])} over 28 days; "
      f"{abs(btc_f['psma50']) * 100:.1f}% {'above' if btc_f['psma50'] > 0 else 'below'} its 50-day average.")
    if fng:
        w(f"- **Fear & Greed**: {fng['value']} ({fng['value_classification']}) [F]. Context only — its predictive value is weak.")
    w(f"- **Calls today**: {len(up)} UP, {len(dn)} DOWN, {len(rows) - len(up) - len(dn)} NO CALL.\n")

    def card(k):
        r, s = rows[k], coins[k]
        order = sorted(FEATS, key=lambda x: -r["z"][x] if r["call"] == "UP" else r["z"][x])
        rs = r["f"]["mom28"] - btc_f["mom28"]
        w(f"### {k[:-4]} — **{r['call']}** (rank {r['rank']} of {r['n']}, trend agreement {r['ts'] * 100:.0f}%)\n")
        w(f"- Price {s['c'][r['i']]:g} USDT · expected 7-day range {pct(r['band'][0])} to {pct(r['band'][1])}")
        hist = full["up_hit"] if r["call"] == "UP" else full["dn_hit"]
        w(f"- Historical hit rate for {r['call']} calls: {fmt_rate(hist)}")
        w("- Why:")
        for x in order[:3]:
            w(f"  - {reason(x, r['f'])}")
        if k != "BTCUSDT":
            w(f"  - {'Beat' if rs > 0 else 'Lagged'} BTC by {abs(rs) * 100:.1f} points over 28 days [M]")
        flags = [x for x in (r.get("funding"), "30-day volatility in the top 20% of coins: wide moves likely" if r["vol30"] >= hi_vol else None) if x]
        if flags:
            w("- Risk flags: " + "; ".join(flags))
        flip = "drops out of the top third or its trend agreement falls below 70%" if r["call"] == "UP" else \
            "rises out of the bottom third or its trend agreement climbs above 30%"
        w(f"- Would change if: the coin {flip} at a daily close.\n")

    w("## UP calls\n")
    if not up:
        w("None today.\n")
    for k in up:
        card(k)
    w("## DOWN calls\n")
    if not dn:
        w("None today.\n")
    for k in dn:
        card(k)

    w("## All coins\n")
    w("| Rank | Coin | Call | Trend agreement | 7d | 28d | RSI | Expected 7-day range | Flags |")
    w("|---|---|---|---|---|---|---|---|---|")
    for k in sorted(rows, key=lambda k: rows[k]["rank"]):
        r = rows[k]
        fl = ("funding extreme" if r.get("funding") else "") + (" high vol" if r["vol30"] >= hi_vol else "")
        w(f"| {r['rank']} | {k[:-4]} | {r['call']} | {r['ts'] * 100:.0f}% | {pct(r['f']['mom7'])} | {pct(r['f']['mom28'])} "
          f"| {r['f']['rsi']:.0f} | {pct(r['band'][0])} to {pct(r['band'][1])} | {fl.strip()} |")
    w("")
    w("## Not included yet\n")
    w("- **News and events** (the live news module is phase 2): a hack, listing, unlock or regulatory headline can override any call above.")
    w("- **Token unlocks, on-chain adoption data, ETF flows**: need paid or commercially licensed data (see the research report).")
    w("- No position sizing, stop-losses or trading costs. This scores direction only.\n")
    w("## Sources\n")
    for tag, link in REF.items():
        w(f"- [{tag}] {link}")
    return "\n".join(L) + "\n"


def main():
    syms = candidates()
    if "BTCUSDT" not in syms:
        syms.insert(0, "BTCUSDT")
    coins = {}
    for s in syms:
        k = klines(s)
        if len(k["c"]) >= 60:
            coins[s] = k
    btc = coins["BTCUSDT"]
    dates = [d for d in btc["date"] if d >= OOS_START]
    recs = backtest(coins, dates)
    last_day = btc["date"][-1]
    year_ago = btc["date"][max(0, len(btc["date"]) - 366)]
    full, last12 = summarize(recs), summarize([r for r in recs if r["date"] >= year_ago])

    today = last_day
    rows = score(coins, today)
    for k, r in rows.items():
        c, i = coins[k]["c"], r["i"]
        moves = [c[j + 7] / c[j] - 1 for j in range(max(0, i - 365), i - 6)]
        dec = statistics.quantiles(moves, n=10)
        r["band"] = (dec[0], dec[-1])
        lr = [c[j] / c[j - 1] for j in range(i - 29, i + 1)]
        r["vol30"] = statistics.pstdev([math.log(x) for x in lr]) * 365 ** 0.5
        r["funding"] = funding_flag(k)
    try:
        fng = get("https://api.alternative.me/fng/?limit=1", "fng")["data"][0]
    except Exception:
        fng = None
    end = datetime.fromisoformat(today).toordinal() + HORIZON
    report = write_report(coins, today, rows, full, last12, fng, datetime.fromordinal(end).strftime("%Y-%m-%d"))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{today}.md"), "w") as fh:
        fh.write(report)
    snapshot = {k: {"call": r["call"], "rank": r["rank"], "ts": r["ts"], "close": coins[k]["c"][r["i"]],
                    "features": r["f"], "composite": r["composite"]} for k, r in rows.items()}
    with open(os.path.join(OUT, f"{today}.json"), "w") as fh:  # append-only track record (rule V16)
        json.dump({"date": today, "horizon_days": HORIZON, "calls": snapshot,
                   "backtest_full": full, "backtest_12m": last12}, fh, indent=1)
    print(f"wrote predictions/{today}.md  UP={sum(r['call'] == 'UP' for r in rows.values())} "
          f"DOWN={sum(r['call'] == 'DOWN' for r in rows.values())}  backtest records={len(recs)}")
    for key in ("base_up", "up_hit", "up_beat", "dn_hit", "dn_lag", "top_beat", "bottom_lag"):
        print(f"  {key:10s} full {fmt_rate(full[key])}\n  {'':10s} 12m  {fmt_rate(last12[key])}")


def selftest():
    up = [100 + i for i in range(80)]
    assert rsi_series(up)[-1] == 100.0
    dn = [200 - i for i in range(80)]
    assert rsi_series(dn)[-1] == 0.0

    def series(closes):
        return {"c": closes, "h": [x * 1.01 for x in closes], "l": [x * 0.99 for x in closes], "qv": [1e6] * len(closes),
                "date": [f"d{i:03d}" for i in range(len(closes))], "idx": {f"d{i:03d}": i for i in range(len(closes))},
                "rsi": rsi_series(closes)}
    rng = random.Random(1)
    coins = {f"C{j}USDT": series([100 * (1 + 0.002 * rng.uniform(-1, 1) * i) + rng.uniform(-3, 3) for i in range(80)]) for j in range(10)}
    coins["UPUSDT"] = series([100 * 1.02 ** i for i in range(80)])
    coins["DNUSDT"] = series([100 * 0.98 ** i for i in range(80)])
    rows = score(coins, "d079")
    assert rows["UPUSDT"]["call"] == "UP" and rows["UPUSDT"]["rank"] == 1, rows["UPUSDT"]
    assert rows["DNUSDT"]["call"] == "DOWN" and rows["DNUSDT"]["rank"] == len(rows), rows["DNUSDT"]
    f = features(coins["UPUSDT"], 79)
    assert abs(f["mom7"] - (1.02 ** 7 - 1)) < 1e-9 and f["psma5"] > 0 and f["cci"] > 0
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
