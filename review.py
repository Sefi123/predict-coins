#!/usr/bin/env python3
"""Hourly data: best trading hours and single-formula tests.

    python3 review.py fetch              download hourly candles + funding history (cached in data/hist)
    python3 review.py timing             hour-of-day / session / weekday statistics
    python3 review.py formulas 0 12      test every formula at run hours 00 and 12 UTC
    python3 review.py build 0 12         pick formulas on 2023-24, test the composite on 2025-26 -> model12h.json
    python3 review.py timing-plan        live model at every hour x holding time (1-24h) on spot -> timing.json
    python3 review.py pumps 0 12         what happened after pump-like spikes (+15% in 24h on 3x volume)
Output: reports/tests/<name>.md
Method: discovery 2023-01-01..2024-12-31, validation 2025-01-01..latest. A formula passes only with
|t| >= 3 in discovery (Harvey-Liu-Zhu hurdle) and the same sign with |t| >= 2 in validation.
"""
import bisect, json, math, os, statistics, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from predict import FUT, SPOT, ROOT, candidates, get, rsi_series

HOUR, DAY = 3600 * 1000, 24 * 3600 * 1000
START = int(datetime(2022, 10, 1, tzinfo=timezone.utc).timestamp() * 1000)  # warm-up before 2023
EVAL_START = int(datetime(2023, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
DISC_END = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
UNIVERSE = 40
TESTS = os.path.join(ROOT, "reports", "tests")
fmean, pstdev = statistics.fmean, statistics.pstdev


# ---------------------------------------------------------------- data

def hourly(sym, start=START):
    """All closed 1h candles since `start` (on the START + k*1000h grid, so cached pages are reused) as dict of lists."""
    rows = []
    while True:
        done = start + 1000 * HOUR < time.time() * 1000 - HOUR
        name = f"h_{sym}_{start}" + ("" if done else f"_{int(time.time() * 1000) // HOUR}")  # live page: refetch each hour
        page = get(f"{SPOT}/klines?symbol={sym}&interval=1h&startTime={start}&limit=1000", name, permanent=done)
        rows += page
        if len(page) < 1000:
            break
        start = page[-1][0] + HOUR
    rows = [k for k in rows if k[6] < time.time() * 1000]
    s = {"t": [k[0] for k in rows]}
    for key, col in (("o", 1), ("h", 2), ("l", 3), ("c", 4), ("qv", 7), ("tb", 10)):
        s[key] = [float(k[col]) for k in rows]
    s["idx"] = {t: i for i, t in enumerate(s["t"])}
    return s


def funding(sym):
    """(time, rate) funding history since START; [] if the coin has no USDT perpetual."""
    out, start = [], START
    while True:
        done = start + 1000 * 8 * HOUR < time.time() * 1000 - 8 * HOUR
        try:
            page = get(f"{FUT}/fundingRate?symbol={sym}&startTime={start}&limit=1000",
                       f"fh_{sym}_{start}" + ("" if done else f"_{int(time.time() * 1000) // HOUR}"), permanent=done)
        except Exception:
            return out
        out += [(x["fundingTime"], float(x["fundingRate"])) for x in page]
        if len(page) < 1000:
            return out
        start = page[-1]["fundingTime"] + 1


def listed(sym):
    """Open time of the coin's first Binance daily candle (its listing date)."""
    return get(f"{SPOT}/klines?symbol={sym}&interval=1d&startTime=0&limit=1", f"listed_{sym}", permanent=True)[0][0]


def load(syms, start=START, with_funding=True):
    with ThreadPoolExecutor(8) as ex:  # ~400 requests x weight 2 per run: far under Binance's 6000 weight/min
        hs = list(ex.map(lambda s: hourly(s, start), syms))
        fs = list(ex.map(funding, syms)) if with_funding else [[] for _ in syms]
        ls = list(ex.map(listed, syms))
    coins = {}
    for s, h, f, lt in zip(syms, hs, fs, ls):
        h["listed"] = lt
        if len(h["c"]) <= 24 * 60:
            continue
        h["ft"], h["fr"] = [x[0] for x in f], [x[1] for x in f]
        h["pq"] = prefix(h["qv"])
        prep(h)
        coins[s] = h
    return coins


def prefix(xs):
    p = [0.0]
    for x in xs:
        p.append(p[-1] + x)
    return p


def ema(xs, n):
    a, out, e = 2 / (n + 1), [], xs[0]
    for x in xs:
        e = a * x + (1 - a) * e
        out.append(e)
    return out


def prep(b):
    """Recursive indicators need the whole series once."""
    b["rsi"] = rsi_series(b["c"])
    line = [x - y for x, y in zip(ema(b["c"], 12), ema(b["c"], 26))]
    b["macdh"] = [x - y for x, y in zip(line, ema(line, 9))]
    b["ema147"] = ema(b["c"], 147)


def daily_bars(h, run_hour):
    """24h bars that close at run_hour UTC each day; map close-time -> bar index."""
    d = {k: [] for k in ("o", "h", "l", "c", "qv", "tb")}
    d["T"] = []
    for e in range(23, len(h["t"])):
        T = h["t"][e] + HOUR
        if T % DAY != run_hour * HOUR:
            continue
        d["o"].append(h["o"][e - 23]); d["c"].append(h["c"][e])
        d["h"].append(max(h["h"][e - 23:e + 1])); d["l"].append(min(h["l"][e - 23:e + 1]))
        d["qv"].append(sum(h["qv"][e - 23:e + 1])); d["tb"].append(sum(h["tb"][e - 23:e + 1]))
        d["T"].append(T)
    d["idx"] = {T: k for k, T in enumerate(d["T"])}
    prep(d)
    return d


def universe(coins, T):
    """Top coins by 30-day quote volume using only bars closed by T; stablecoin-like excluded."""
    rows = []
    for s, c in coins.items():
        i = c["idx"].get(T - HOUR)
        if i is None or i < 24 * 60:
            continue
        w = c["c"][i - 719:i + 1:24]
        if pstdev(w) / fmean(w) < 0.005:
            continue
        rows.append((c["pq"][i + 1] - c["pq"][i - 719], s, i))
    rows.sort(reverse=True)
    return {s: i for _, s, i in rows[:UNIVERSE]}


# ---------------------------------------------------------------- stats helpers

def tstat(xs):
    if len(xs) < 3 or pstdev(xs) == 0:
        return 0.0
    return fmean(xs) / (statistics.stdev(xs) / math.sqrt(len(xs)))


def ranks(xs):
    order = sorted(range(len(xs)), key=xs.__getitem__)
    r, i = [0.0] * len(xs), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(a, b):
    if len(a) < 8:
        return None
    try:
        return statistics.correlation(ranks(a), ranks(b))
    except statistics.StatisticsError:
        return None


def pkt(h):
    return f"{(h + 5) % 24:02d}:00"


def write(name, text):
    os.makedirs(TESTS, exist_ok=True)
    with open(os.path.join(TESTS, name + ".md"), "w") as fh:
        fh.write(text)
    print(f"wrote reports/tests/{name}.md")


# ---------------------------------------------------------------- timing

def timing(coins):
    btc = coins["BTCUSDT"]
    end = btc["t"][-1] // DAY * DAY  # last complete UTC day
    periods = {"2023–24": (EVAL_START, DISC_END), "2025–26": (DISC_END, end)}
    S = {}
    for p, (a, b) in periods.items():
        hr_btc, hr_uni, hr_abs, hr_vol = ({h: [] for h in range(24)} for _ in range(4))
        sess = {k: {"btc": [], "uni": []} for k in ("Asia 00–08", "Europe 08–13", "US 13–21", "Late 21–24")}
        dow, dow_vol = {d: [] for d in range(7)}, {d: [] for d in range(7)}
        for D in range(a, b, DAY):
            U = universe(coins, D)
            if not U:
                continue
            day_btc, day_uni, vols = [], [], []
            for h in range(24):
                t = D + h * HOUR
                i = btc["idx"].get(t)
                rb = btc["c"][i] / btc["o"][i] - 1 if i is not None else 0.0
                rs, v = [], 0.0
                for s in U:
                    j = coins[s]["idx"].get(t)
                    if j is not None:
                        rs.append(coins[s]["c"][j] / coins[s]["o"][j] - 1)
                        v += coins[s]["qv"][j]
                ru = fmean(rs) if rs else 0.0
                hr_btc[h].append(rb); hr_uni[h].append(ru); hr_abs[h].append(abs(rb))
                day_btc.append(rb); day_uni.append(ru); vols.append(v)
            tot = sum(vols) or 1
            for h in range(24):
                hr_vol[h].append(vols[h] / tot)
            for name, (lo, hi) in zip(sess, ((0, 8), (8, 13), (13, 21), (21, 24))):
                sess[name]["btc"].append(math.prod(1 + r for r in day_btc[lo:hi]) - 1)
                sess[name]["uni"].append(math.prod(1 + r for r in day_uni[lo:hi]) - 1)
            wd = datetime.fromtimestamp(D / 1000, timezone.utc).weekday()
            dow[wd].append(math.prod(1 + r for r in day_btc) - 1)
            dow_vol[wd].append(tot)
        S[p] = dict(hr_btc=hr_btc, hr_uni=hr_uni, hr_abs=hr_abs, hr_vol=hr_vol, sess=sess, dow=dow, dow_vol=dow_vol,
                    days=len(hr_vol[0]))

    P = list(periods)
    bp = lambda xs: f"{fmean(xs) * 1e4:+.1f} ({tstat(xs):+.1f})"
    L = ["# Trading-time statistics (Binance, UTC)\n",
         f"Data: hourly candles, BTC and an equal-weighted basket of the {UNIVERSE} most-traded coins (re-picked daily). "
         f"Periods: {P[0]} ({S[P[0]]['days']} days) and {P[1]} ({S[P[1]]['days']} days). Cells: mean return in basis points "
         "(1 bp = 0.01%) with t-statistic in brackets; |t| ≥ 3 in both periods with the same sign = stable effect.\n",
         "## By hour of day\n",
         f"| UTC | Pakistan | BTC {P[0]} | BTC {P[1]} | Basket {P[0]} | Basket {P[1]} | BTC avg move (bp) | Volume share | Stable? |",
         "|---|---|---|---|---|---|---|---|---|"]
    for h in range(24):
        tb = [tstat(S[p]["hr_btc"][h]) for p in P]
        tu = [tstat(S[p]["hr_uni"][h]) for p in P]
        stable = [n for n, t in (("BTC", tb), ("basket", tu)) if abs(t[0]) >= 3 and abs(t[1]) >= 3 and t[0] * t[1] > 0]
        L.append(f"| {h:02d}:00 | {pkt(h)} | {bp(S[P[0]]['hr_btc'][h])} | {bp(S[P[1]]['hr_btc'][h])} | "
                 f"{bp(S[P[0]]['hr_uni'][h])} | {bp(S[P[1]]['hr_uni'][h])} | "
                 f"{fmean(S[P[0]]['hr_abs'][h] + S[P[1]]['hr_abs'][h]) * 1e4:.0f} | "
                 f"{fmean(S[P[0]]['hr_vol'][h] + S[P[1]]['hr_vol'][h]) * 100:.1f}% | {', '.join(stable) or '—'} |")
    L += ["", "## By session\n", f"| Session (UTC) | BTC {P[0]} | BTC {P[1]} | Basket {P[0]} | Basket {P[1]} | % of days BTC up |",
          "|---|---|---|---|---|---|"]
    for name in S[P[0]]["sess"]:
        allb = S[P[0]]["sess"][name]["btc"] + S[P[1]]["sess"][name]["btc"]
        L.append(f"| {name} | {bp(S[P[0]]['sess'][name]['btc'])} | {bp(S[P[1]]['sess'][name]['btc'])} | "
                 f"{bp(S[P[0]]['sess'][name]['uni'])} | {bp(S[P[1]]['sess'][name]['uni'])} | {sum(r > 0 for r in allb) / len(allb) * 100:.1f}% |")
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    L += ["", "## By weekday (BTC, 00:00–24:00 UTC)\n", f"| Day | BTC {P[0]} | BTC {P[1]} | Relative volume |", "|---|---|---|---|"]
    allv = [v for p in P for d in range(7) for v in S[p]["dow_vol"][d]]
    for d in range(7):
        rv = fmean(S[P[0]]["dow_vol"][d] + S[P[1]]["dow_vol"][d]) / fmean(allv)
        L.append(f"| {names[d]} | {bp(S[P[0]]['dow'][d])} | {bp(S[P[1]]['dow'][d])} | {rv:.2f}× |")
    write("Trading times", "\n".join(L) + "\n")


# ---------------------------------------------------------------- formulas

FORMULAS = {  # name: plain-text definition (n = bars; D = daily bars, H = hourly bars)
    "roc{n}": "Return over n bars: C_t / C_{t-n} - 1",
    "psma{n}": "Price vs n-bar simple average: C_t / SMA_n - 1",
    "rsi14": "Wilder RSI(14) = 100 - 100/(1 + avg gain / avg loss)",
    "stoch14": "Stochastic %K(14) = 100·(C - min L_14)/(max H_14 - min L_14)  (Williams %R = %K - 100, same ranking)",
    "cci20": "CCI(20) = (TP - SMA_20(TP)) / (0.015 · mean |TP - SMA_20(TP)|), TP = (H+L+C)/3",
    "z20": "Bollinger z-score = (C - SMA_20)/SD_20  (%B = z/4 + 0.5, same ranking)",
    "bbw20": "Bollinger bandwidth = 4·SD_20 / SMA_20",
    "macdh": "MACD histogram / price: (EMA12 - EMA26 - EMA9(EMA12 - EMA26)) / C",
    "donch20": "Donchian position = (C - min L_20)/(max H_20 - min L_20)",
    "dmi14": "Directional movement = (Σ+DM_14 - Σ-DM_14) / ΣTR_14",
    "mfi14": "Money Flow Index(14) = 100 - 100/(1 + Σ up-flow / Σ down-flow), flow = quote volume",
    "obv20": "OBV change = Σ sign(C_j - C_{j-1})·V_j / ΣV_j over 20 bars",
    "cmf20": "Chaikin money flow = Σ((C-L)-(H-C))/(H-L)·V / ΣV over 20 bars",
    "taker{n}": "Taker buy share - 0.5 = Σ taker-buy quote volume / Σ quote volume - 0.5 over n bars",
    "volz20": "Volume surprise = ln(V_t / mean V over previous 20 bars)",
    "rv20": "Realised volatility = SD of log returns over 20 bars",
    "max20": "MAX (lottery) = largest single-bar return in last 20 bars",
    "skew20": "Skewness of bar returns over 20 bars",
    "amihud20": "Amihud illiquidity = mean(|r_j| / V_j) over 20 bars",
    "tstat20": "Trend t-statistic = OLS slope of ln C on time over 20 bars / its standard error",
    "fund_last": "Latest perpetual funding rate at or before t",
    "fund_avg7d": "Mean funding rate over the last 7 days",
    "fund_pct180": "Percentile of latest funding within its last 180 days",
    "fng": "Fear & Greed index, previous day's value (market-wide; BTC test only)",
    # methods popular traders teach (reports/Popular crypto traders strategy review.md); objective versions of each
    "ichi": "Ichimoku (9/26/52): distance above the top (or below the bottom) of the cloud drawn 26 bars ago, / C; 0 inside",
    "brk55": "Turtle / range breakout: C / highest high of the previous 55 bars - 1",
    "fvg": "Smart Money fair-value gaps: unfilled bullish gaps (L_j > H_{j-2}) minus unfilled bearish (H_j < L_{j-2}) in the last 24 bars",
    "fib": "Fibonacci golden pocket: +1..0 as price nears the 61.8% pullback of a 20-bar up-swing (support), -1..0 near the 61.8% bounce of a down-swing (resistance)",
    "div14": "RSI divergence: -1 if price makes a 14-bar high but RSI does not (bearish), +1 if a 14-bar low but RSI does not (bullish)",
    "liqwick": "Liquidation wick: (lower wick - upper wick) / range of the last bar, only when volume >= e^1 x its 20-bar average",
    "supvol": "Support touch with volume: 1 if price is in the bottom 15% of its 20-bar range and volume >= 2x its 20-bar average",
    "bmsb": "Bull-market support band: C / max(SMA140, EMA147) daily (= 20-week SMA / 21-week EMA) - 1",
    "gcross": "Golden/death cross: SMA50 / SMA200 - 1 on daily bars",
    "age": "Coin age: ln(1 + days since Binance listing), capped at 365 days (listing/airdrop decay)",
    "beta30": "Beta to BTC over 30 daily returns (BTC-dominance / altseason rotation exposure)",
}


def feats(b, k, kind):
    """All price/volume formulas on bar series b at bar k (uses bars <= k only)."""
    c, h, l, v, tb = b["c"], b["h"], b["l"], b["qv"], b["tb"]
    if k < 60:
        return None
    f = {}
    for n in ((1, 3, 7, 14, 28) if kind == "D" else (1, 4, 12, 24)):
        f[f"roc{n}"] = c[k] / c[k - n] - 1
    for n in ((5, 10, 20, 50) if kind == "D" else (12, 24, 72)):
        f[f"psma{n}"] = c[k] / fmean(c[k - n + 1:k + 1]) - 1
    f["rsi14"] = b["rsi"][k]
    lo, hi = min(l[k - 13:k + 1]), max(h[k - 13:k + 1])
    f["stoch14"] = 50.0 if hi == lo else 100 * (c[k] - lo) / (hi - lo)
    tp = [(h[j] + l[j] + c[j]) / 3 for j in range(k - 19, k + 1)]
    m = fmean(tp)
    md = fmean([abs(x - m) for x in tp])
    f["cci20"] = 0.0 if md == 0 else (tp[-1] - m) / (0.015 * md)
    w = c[k - 19:k + 1]
    m, sd = fmean(w), pstdev(w)
    f["z20"], f["bbw20"] = (0.0 if sd == 0 else (c[k] - m) / sd), 4 * sd / m
    f["macdh"] = b["macdh"][k] / c[k]
    lo, hi = min(l[k - 19:k + 1]), max(h[k - 19:k + 1])
    f["donch20"] = 0.5 if hi == lo else (c[k] - lo) / (hi - lo)
    pdm = mdm = tr = up_f = dn_f = 0.0
    for j in range(k - 13, k + 1):
        up, dn = h[j] - h[j - 1], l[j - 1] - l[j]
        pdm += up if up > dn and up > 0 else 0
        mdm += dn if dn > up and dn > 0 else 0
        tr += max(h[j] - l[j], abs(h[j] - c[j - 1]), abs(l[j] - c[j - 1]))
        tpj, tpp = (h[j] + l[j] + c[j]) / 3, (h[j - 1] + l[j - 1] + c[j - 1]) / 3
        up_f += v[j] if tpj > tpp else 0
        dn_f += v[j] if tpj < tpp else 0
    f["dmi14"] = 0.0 if tr == 0 else (pdm - mdm) / tr
    f["mfi14"] = 100.0 if dn_f == 0 else 100 - 100 / (1 + up_f / dn_f)
    vs = sum(v[k - 19:k + 1]) or 1
    f["obv20"] = sum((1 if c[j] > c[j - 1] else -1 if c[j] < c[j - 1] else 0) * v[j] for j in range(k - 19, k + 1)) / vs
    f["cmf20"] = sum((((c[j] - l[j]) - (h[j] - c[j])) / (h[j] - l[j]) if h[j] > l[j] else 0) * v[j] for j in range(k - 19, k + 1)) / vs
    for n in ((1, 7) if kind == "D" else (4, 24)):
        f[f"taker{n}"] = sum(tb[k - n + 1:k + 1]) / (sum(v[k - n + 1:k + 1]) or 1) - 0.5
    f["volz20"] = math.log((v[k] or 1) / (fmean(v[k - 20:k]) or 1))
    r = [c[j] / c[j - 1] - 1 for j in range(k - 19, k + 1)]
    lr = [math.log(x + 1) for x in r]
    f["rv20"], f["max20"] = pstdev(lr), max(r)
    s = pstdev(r)
    f["skew20"] = 0.0 if s == 0 else fmean([(x - fmean(r)) ** 3 for x in r]) / s ** 3
    f["amihud20"] = fmean([abs(x) / (v[j] or 1) for x, j in zip(r, range(k - 19, k + 1))])
    y = [math.log(x) for x in w]
    xbar, ybar = 9.5, fmean(y)
    sxx = sum((i - xbar) ** 2 for i in range(20))
    slope = sum((i - xbar) * (yy - ybar) for i, yy in enumerate(y)) / sxx
    resid = sum((yy - ybar - slope * (i - xbar)) ** 2 for i, yy in enumerate(y)) / 18
    f["tstat20"] = 0.0 if resid == 0 else slope / math.sqrt(resid / sxx)
    # ---- methods popular traders teach (see FORMULAS for definitions)
    o, rs = b["o"], b["rsi"]
    if k >= 78:
        mid = lambda n, e: (max(h[e - n + 1:e + 1]) + min(l[e - n + 1:e + 1])) / 2
        e = k - 26
        sa, sb = (mid(9, e) + mid(26, e)) / 2, mid(52, e)
        top, bot = max(sa, sb), min(sa, sb)
        f["ichi"] = (c[k] - top) / c[k] if c[k] > top else (c[k] - bot) / c[k] if c[k] < bot else 0.0
    f["brk55"] = c[k] / max(h[k - 55:k]) - 1
    fvg, lo_after, hi_after = 0, math.inf, -math.inf
    for j in range(k, k - 24, -1):  # a gap is unfilled if no later bar traded back into it
        fvg += (l[j] > h[j - 2] and lo_after > h[j - 2]) - (h[j] < l[j - 2] and hi_after < l[j - 2])
        lo_after, hi_after = min(lo_after, l[j]), max(hi_after, h[j])
    f["fvg"] = float(fvg)
    hs, ls_ = h[k - 19:k + 1], l[k - 19:k + 1]
    up_swing = hs.index(max(hs)) > ls_.index(min(ls_))
    near = max(0.0, 1 - abs(f["donch20"] - (0.382 if up_swing else 0.618)) / 0.05)
    f["fib"] = near if up_swing else -near
    f["div14"] = (-1.0 if c[k] >= max(c[k - 14:k]) and rs[k] < max(rs[k - 14:k]) else
                  1.0 if c[k] <= min(c[k - 14:k]) and rs[k] > min(rs[k - 14:k]) else 0.0)
    rng = h[k] - l[k]
    wick = 0.0 if rng == 0 else ((min(o[k], c[k]) - l[k]) - (h[k] - max(o[k], c[k]))) / rng
    f["liqwick"] = wick if f["volz20"] >= 1 else 0.0
    f["supvol"] = 1.0 if f["donch20"] <= 0.15 and f["volz20"] >= math.log(2) else 0.0
    if kind == "D" and k >= 147:
        f["bmsb"] = c[k] / max(fmean(c[k - 139:k + 1]), b["ema147"][k]) - 1
    if kind == "D" and k >= 200:
        f["gcross"] = fmean(c[k - 49:k + 1]) / fmean(c[k - 199:k + 1]) - 1
    return f


def fund_feats(c, T):
    j = bisect.bisect_right(c["ft"], T) - 1
    if j < 0 or c["ft"][j] < T - 2 * DAY:
        return {}
    last = c["fr"][j]
    a7, a180 = bisect.bisect_right(c["ft"], T - 7 * DAY), bisect.bisect_right(c["ft"], T - 180 * DAY)
    w7, w180 = c["fr"][a7:j + 1], c["fr"][a180:j + 1]
    return {"fund_last": last, "fund_avg7d": fmean(w7) if w7 else last,
            "fund_pct180": sum(x <= last for x in w180) / len(w180)}


def fng_history():
    try:
        return {int(x["timestamp"]) * 1000: float(x["value"])
                for x in get("https://api.alternative.me/fng/?limit=0", "fng_all")["data"]}
    except Exception:
        return {}


def coin_features(c, i, T, dbar, fng=None, btc=None):
    """Every formula for one coin at close time T (bar i closes at T). None if history is too short.
    btc: BTC's daily bars for the same run hour (for beta)."""
    fd = feats(dbar, dbar["idx"][T], "D") if T in dbar["idx"] else None
    fh = feats(c, i, "H")
    if fd is None or fh is None:
        return None
    f = {f"D·{k}": v for k, v in fd.items()} | {f"H·{k}": v for k, v in fh.items()}
    f |= {f"F·{k}": v for k, v in fund_feats(c, T).items()}
    if c.get("listed"):
        f["D·age"] = math.log1p(min(365.0, max(0.0, (T - c["listed"]) / DAY)))
    k, kb = dbar["idx"][T], btc["idx"].get(T, -1) if btc else -1
    if kb >= 31:
        rc = [dbar["c"][k - j] / dbar["c"][k - j - 1] - 1 for j in range(30)]
        rb = [btc["c"][kb - j] / btc["c"][kb - j - 1] - 1 for j in range(30)]
        vb = statistics.variance(rb)
        f["D·beta30"] = statistics.covariance(rc, rb) / vb if vb else 1.0
    prev = (T // DAY - 1) * DAY  # yesterday's index: today's may not be published yet at T
    if fng and prev in fng:
        f["M·fng"] = fng[prev]
    return f


def observations(coins, run_hours, fwd=(("12h", 12), ("7d", 168))):
    """Yield (T, period, horizons, {sym: (features, forward returns)}) at every run since 2023.
    fwd: (name, hours) forward windows; a "7d" window is scored only once a week (non-overlapping)."""
    fng = fng_history()
    dbars = {(s, H): daily_bars(c, H) for s, c in coins.items() for H in run_hours}
    for T in range(EVAL_START, coins["BTCUSDT"]["t"][-1] + HOUR, HOUR):
        H = T % DAY // HOUR
        if H not in run_hours:
            continue
        rows = {}
        for s, i in universe(coins, T).items():
            c, fw = coins[s], {}
            for hz, n in fwd:
                j = c["idx"].get(T - HOUR + n * HOUR)
                if j is not None:
                    fw[hz] = c["c"][j] / c["c"][i] - 1
            f = coin_features(c, i, T, dbars[(s, H)], fng if s == "BTCUSDT" else None, dbars[("BTCUSDT", H)]) if fw else None
            if f:
                rows[s] = (f, fw)
        horizons = [hz for hz, _ in fwd if hz != "7d"] + (
            ["7d"] if "7d" in dict(fwd) and H == run_hours[0] and (T - EVAL_START) // DAY % 7 == 0 else [])
        yield T, "disc" if T < DISC_END else "val", horizons, rows


def formulas(coins, run_hours):
    xs_ic, ts_pairs = {}, {}
    for T, period, horizons, rows in observations(coins, run_hours):
        for hz in horizons:
            have = {s: r for s, r in rows.items() if hz in r[1]}
            if len(have) < 10:
                continue
            names = set().union(*(r[0] for r in have.values()))
            for name in names:
                if name.startswith("M·"):
                    continue
                pairs = [(r[0][name], r[1][hz]) for r in have.values() if name in r[0]]
                ic = spearman([p[0] for p in pairs], [p[1] for p in pairs])
                if ic is not None:
                    xs_ic.setdefault((name, hz, period), []).append(ic)
            if "BTCUSDT" in have:
                for name, val in have["BTCUSDT"][0].items():
                    ts_pairs.setdefault((name, hz, period), []).append((val, have["BTCUSDT"][1][hz]))
    return xs_ic, ts_pairs


def verdict(td, tv):
    if abs(td) >= 3 and abs(tv) >= 2 and td * tv > 0:
        return "**PASS**"
    if abs(td) >= 3:
        return "failed validation"
    return "—"


def report_formulas(xs_ic, ts_pairs, run_hours):
    names = sorted({k[0] for k in xs_ic} | {k[0] for k in ts_pairs})
    trials = len({(k[0], k[1]) for k in xs_ic}) + len({(k[0], k[1]) for k in ts_pairs})
    L = ["# Formula tests\n",
         f"Run hours: {', '.join(f'{h:02d}:00 UTC ({pkt(h)} PKT)' for h in run_hours)}. Prefix D· = formula on 24-hour bars "
         "closing at the run hour, H· = on 1-hour bars, F· = perpetual funding, M· = market-wide. "
         f"Discovery 2023-01-01 → 2024-12-31, validation 2025-01-01 → latest. {trials} formula-horizon tests in total, so "
         "about 5% would look 'significant' at |t| ≥ 2 by chance; a PASS needs |t| ≥ 3 in discovery and the same sign with "
         "|t| ≥ 2 in validation.\n",
         "## A. Which coins beat the others (cross-sectional rank IC)\n",
         "IC = Spearman rank correlation between the formula and the next return across the coin basket, averaged over runs. "
         "Positive IC: high values beat the basket. 12h tests use both daily runs (non-overlapping); 7d tests use one run every 7 days.\n",
         "| Formula | 12h IC disc (t) | 12h IC val (t) | 12h verdict | 7d IC disc (t) | 7d IC val (t) | 7d verdict |",
         "|---|---|---|---|---|---|---|"]
    passed = []
    for n in names:
        cells, row_ok = [], False
        for hz in ("12h", "7d"):
            d, v = xs_ic.get((n, hz, "disc"), []), xs_ic.get((n, hz, "val"), [])
            if not d:
                cells += ["", "", ""]
                continue
            td, tv = tstat(d), tstat(v)
            vd = verdict(td, tv)
            if vd == "**PASS**":
                passed.append(("XS", n, hz, fmean(d), fmean(v)))
            cells += [f"{fmean(d):+.3f} ({td:+.1f})", f"{fmean(v):+.3f} ({tv:+.1f})" if v else "", vd]
        if any(cells):
            L.append(f"| {n} | " + " | ".join(cells) + " |")
    L += ["", "## B. Whether BTC goes up or down (time-series rank correlation)\n",
          "Spearman correlation over time between BTC's formula value and BTC's next return; t = ρ·√((n-2)/(1-ρ²)).\n",
          "| Formula | 12h ρ disc (t) | 12h ρ val (t) | 12h verdict | 7d ρ disc (t) | 7d ρ val (t) | 7d verdict |",
          "|---|---|---|---|---|---|---|"]
    for n in names:
        cells = []
        for hz in ("12h", "7d"):
            res = []
            for per in ("disc", "val"):
                p = ts_pairs.get((n, hz, per), [])
                rho = spearman([x[0] for x in p], [x[1] for x in p]) if p else None
                res.append((rho, 0.0 if rho is None or abs(rho) >= 1 else rho * math.sqrt((len(p) - 2) / (1 - rho * rho))))
            if res[0][0] is None:
                cells += ["", "", ""]
                continue
            vd = verdict(res[0][1], res[1][1])
            if vd == "**PASS**":
                passed.append(("BTC", n, hz, res[0][0], res[1][0]))
            cells += [f"{res[0][0]:+.3f} ({res[0][1]:+.1f})",
                      f"{res[1][0]:+.3f} ({res[1][1]:+.1f})" if res[1][0] is not None else "", vd]
        if any(cells):
            L.append(f"| {n} | " + " | ".join(cells) + " |")
    L += ["", "## Formula definitions\n"]
    L += [f"- **{k}**: {v}" for k, v in FORMULAS.items()]
    L += ["", "## Passed\n"]
    L += [f"- {t} {n} {hz}: IC/ρ {d:+.3f} discovery, {v:+.3f} validation" for t, n, hz, d, v in passed] or ["None."]
    write("Formula tests", "\n".join(L) + "\n")
    with open(os.path.join(TESTS, "passed.json"), "w") as fh:
        json.dump({"run_hours": run_hours, "trials": trials, "passed": passed}, fh, indent=1)
    return passed


TOPK, COST_BP = 5, 10  # coins per side; taker fee per trade in basis points (Binance spot standard)


def composite(feats_by_sym, model):
    """Equal-weight average of sign-aligned, capped cross-sectional z-scores. Returns {sym: (score, {formula: contribution})}."""
    contrib = {s: {} for s in feats_by_sym}
    for name, sign in model.items():
        vals = {s: f[name] for s, f in feats_by_sym.items() if name in f}
        if len(vals) < 5:
            continue
        mu, sd = fmean(vals.values()), pstdev(vals.values()) or 1.0
        for s, v in vals.items():
            contrib[s][name] = sign * max(-3.0, min(3.0, (v - mu) / sd))
    return {s: (fmean(c.values()) if c else 0.0, c) for s, c in contrib.items()}


def evaluate(runs):
    """runs: [(T, [(sym, score, fwd)])] -> hit rates and spreads for top/bottom TOPK."""
    from predict import rate
    recs, ics, spreads, tops = [], [], [], []
    for T, xs in runs:
        xs = sorted(xs, key=lambda x: -x[1])
        med = statistics.median(x[2] for x in xs)
        ic = spearman([x[1] for x in xs], [x[2] for x in xs])
        if ic is not None:
            ics.append(ic)
        top, bot = xs[:TOPK], xs[-TOPK:]
        spreads.append(fmean(x[2] for x in top) - fmean(x[2] for x in bot))
        tops.append(fmean(x[2] for x in top) - fmean(x[2] for x in xs))
        for k, (s, sc, fw) in enumerate(xs):
            recs.append({"date": T, "ret": fw, "beat": fw > med,
                         "bucket": "top" if k < TOPK else "bottom" if k >= len(xs) - TOPK else "mid"})
    top = [r for r in recs if r["bucket"] == "top"]
    bot = [r for r in recs if r["bucket"] == "bottom"]
    return {"runs": len(runs), "ic": fmean(ics), "ic_t": tstat(ics),
            "spread_bp": fmean(spreads) * 1e4, "spread_t": tstat(spreads), "top_excess_bp": fmean(tops) * 1e4,
            "top_beat": rate(top, lambda r: r["beat"]), "bot_lag": rate(bot, lambda r: not r["beat"]),
            "base_up": rate(recs, lambda r: r["ret"] > 0), "top_up": rate(top, lambda r: r["ret"] > 0),
            "bot_down": rate(bot, lambda r: r["ret"] < 0)}


def build(coins, run_hours):
    """Pick formulas on discovery only, then score the composite on validation (true out-of-sample)."""
    xs, ts = formulas(coins, run_hours)
    report_formulas(xs, ts, run_hours)
    model = {n: (1 if fmean(v) > 0 else -1) for (n, hz, per), v in xs.items()  # F· needs futures data the live run doesn't fetch
             if hz == "12h" and per == "disc" and abs(tstat(v)) >= 3 and not n.startswith("F·")}
    runs = {"disc": [], "val": []}
    for T, period, _, rows in observations(coins, run_hours):
        have = {s: f for s, (f, fw) in rows.items() if "12h" in fw}
        if len(have) < 10:
            continue
        sc = composite(have, model)
        runs[period].append((T, [(s, sc[s][0], rows[s][1]["12h"]) for s in have]))
    res = {p: evaluate(r) for p, r in runs.items()}
    res |= {f"val_{H:02d}": evaluate([r for r in runs["val"] if r[0] % DAY // HOUR == H]) for H in run_hours}
    pct = lambda r: f"{r['rate'] * 100:.1f}% ({r['lo'] * 100:.0f}–{r['hi'] * 100:.0f}%)"
    L = ["# Twice-daily model: selection and out-of-sample test\n",
         f"Formulas chosen using **2023–24 only** (|t| ≥ 3 at the 12h cross-sectional test): {len(model)}. "
         "Sign = direction of their discovery IC (−1 means high values lagged). The composite is the equal-weight average "
         "of their sign-aligned z-scores; it is ranked across the basket at each run.\n",
         "| Formula | Sign |", "|---|---|"] + [f"| {n} | {'+1' if s > 0 else '−1'} |" for n, s in sorted(model.items())] + [
         "", f"## Results (top/bottom {TOPK} of the basket, 12 hours ahead)\n",
         "| Measure | 2023–24 (used to choose) | 2025–26 (out-of-sample) |", "|---|---|---|",
         f"| Runs | {res['disc']['runs']} | {res['val']['runs']} |",
         f"| Rank IC (t) | {res['disc']['ic']:+.3f} ({res['disc']['ic_t']:+.1f}) | {res['val']['ic']:+.3f} ({res['val']['ic_t']:+.1f}) |",
         f"| Top {TOPK} beat the median coin | {pct(res['disc']['top_beat'])} | {pct(res['val']['top_beat'])} |",
         f"| Bottom {TOPK} lagged the median coin | {pct(res['disc']['bot_lag'])} | {pct(res['val']['bot_lag'])} |",
         f"| Any coin rose (baseline) | {pct(res['disc']['base_up'])} | {pct(res['val']['base_up'])} |",
         f"| Top {TOPK} rose | {pct(res['disc']['top_up'])} | {pct(res['val']['top_up'])} |",
         f"| Bottom {TOPK} fell | {pct(res['disc']['bot_down'])} | {pct(res['val']['bot_down'])} |",
         f"| Top minus bottom, per 12h (t) | {res['disc']['spread_bp']:+.1f} bp ({res['disc']['spread_t']:+.1f}) | {res['val']['spread_bp']:+.1f} bp ({res['val']['spread_t']:+.1f}) |",
         f"| Top {TOPK} minus basket average, per 12h | {res['disc']['top_excess_bp']:+.1f} bp | {res['val']['top_excess_bp']:+.1f} bp |",
         "", "## Which daily run did better (2025–26 only)\n",
         "| Run | Rank IC (t) | Top 5 beat median | Bottom 5 fell (baseline: any coin fell) | Top − bottom per 12h |", "|---|---|---|---|---|"] + [
         f"| {H:02d}:00 UTC ({pkt(H)} PKT) | {r['ic']:+.3f} ({r['ic_t']:+.1f}) | {pct(r['top_beat'])} | {pct(r['bot_down'])} "
         f"(base {100 - r['base_up']['rate'] * 100:.1f}%) | {r['spread_bp']:+.1f} bp |"
         for H in run_hours for r in [res[f"val_{H:02d}"]]] + [
         "", f"**Costs:** at {COST_BP} bp per trade, buying and later selling a coin costs ~{2 * COST_BP} bp, and a long-top/short-bottom "
         f"switch every 12h costs up to ~{4 * COST_BP} bp. Compare those with the per-12h edges above before treating any of this as tradable.\n"]
    write("Twice-daily model", "\n".join(L) + "\n")
    with open(os.path.join(TESTS, "model12h.json"), "w") as fh:
        json.dump({"run_hours": run_hours, "topk": TOPK, "model": model, "results": res,
                   "built": datetime.now(timezone.utc).isoformat()}, fh, indent=1)
    return res


HOLDS, SPOT_FEE = (1, 2, 4, 6, 8, 12, 24), 0.002  # holding times tested (hours); Binance spot taker, buy + sell


def timing_plan(coins):
    """Spot timing of the live model: every hour of the day x holding time, for its top and bottom TOPK coins.
    Aggregates only (n, sums), so 24 run hours over 4 years fit in memory."""
    model = json.load(open(os.path.join(TESTS, "model12h.json")))["model"]
    fwd = tuple((f"{n}h", n) for n in HOLDS)
    agg = {}  # (period, hour, hold, side) -> [n, sum r, sum excess, sum excess^2, rose, beat median]
    for T, period, _, rows in observations(coins, list(range(24)), fwd):
        if len(rows) < 10:
            continue
        sc = composite({s: r[0] for s, r in rows.items()}, model)
        order = sorted(rows, key=lambda s: -sc[s][0])
        up, dn, H = set(order[:TOPK]), set(order[-TOPK:]), T % DAY // HOUR
        for hz, _ in fwd:
            xs = [(s, rows[s][1][hz]) for s in order if hz in rows[s][1]]
            if len(xs) < 10:
                continue
            mu, med = fmean(x[1] for x in xs), statistics.median(x[1] for x in xs)
            for s, r in xs:
                for side in ("all",) + (("up",) if s in up else ("down",) if s in dn else ()):
                    a = agg.setdefault((period, H, hz, side), [0, 0.0, 0.0, 0.0, 0, 0])
                    a[0] += 1; a[1] += r; a[2] += r - mu; a[3] += (r - mu) ** 2; a[4] += r > 0; a[5] += r > med
    def stats(keys):
        n, sr, se, se2, rose, beat = (sum(agg[k][i] for k in keys) for i in range(6))
        if not n:
            return None
        me = se / n
        sd = math.sqrt(max(se2 / n - me * me, 0.0))
        return {"n": n, "ret": sr / n, "excess": me, "t": me / sd * math.sqrt(n) if sd else 0.0, "rose": rose / n, "beat": beat / n}
    out = {"holds": {}, "hours": {}}
    for per in ("disc", "val"):
        for hz, _ in fwd:
            for side in ("up", "down", "all"):
                out["holds"].setdefault(hz, {}).setdefault(per, {})[side] = stats([k for k in agg if k[0] == per and k[2] == hz and k[3] == side])
                for H in range(24):
                    out["hours"].setdefault(str(H), {}).setdefault(hz, {}).setdefault(per, {})[side] = stats([(per, H, hz, side)] if (per, H, hz, side) in agg else [])
    with open(os.path.join(TESTS, "timing.json"), "w") as fh:
        json.dump(out | {"fee": SPOT_FEE, "topk": TOPK, "built": datetime.now(timezone.utc).isoformat()}, fh, indent=1)
    P = lambda per: "2023–24" if per == "disc" else "2025–26"
    L = ["# Spot timing: when to enter and how long to hold\n",
         f"The live 12h model scored at **every hour of the day**, its top {TOPK} (buy candidates) and bottom {TOPK} (avoid) followed for "
         f"{', '.join(f'{n}h' for n in HOLDS)} on Binance **spot** closes. Excess = coin return minus the basket average over the same window. "
         f"Net = return minus {SPOT_FEE:.1%} spot fees (0.1% to buy + 0.1% to sell). Windows from consecutive hours overlap, so t overstates certainty.\n",
         "## Holding time (all entry hours pooled)\n",
         "| Hold | Period | Buy picks: avg return | net of fees | vs basket (t) | rose | beat median | Avoid picks: fell | avg return | Any coin rose |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for hz, _ in fwd:
        for per in ("disc", "val"):
            u, d, a = (out["holds"][hz][per][x] for x in ("up", "down", "all"))
            if not (u and d and a):
                continue
            L.append(f"| {hz} | {P(per)} | {u['ret'] * 100:+.2f}% | {(u['ret'] - SPOT_FEE) * 100:+.2f}% | {u['excess'] * 100:+.2f}% ({u['t']:+.1f}) | "
                     f"{u['rose']:.1%} | {u['beat']:.1%} | {1 - d['rose']:.1%} | {d['ret'] * 100:+.2f}% | {a['rose']:.1%} |")
    L += ["", "## Entry hour (12h hold)\n", "| Entry (UTC / PKT) | Period | Buy picks vs basket (t) | Buy picks rose | Any coin rose | Avoid picks fell |", "|---|---|---|---|---|---|"]
    for H in range(24):
        for per in ("disc", "val"):
            u, d, a = (out["hours"][str(H)]["12h"][per][x] for x in ("up", "down", "all"))
            if u and d and a:
                L.append(f"| {H:02d}:00 / {pkt(H)} | {P(per)} | {u['excess'] * 100:+.2f}% ({u['t']:+.1f}) | {u['rose']:.1%} | {a['rose']:.1%} | {1 - d['rose']:.1%} |")
    write("Spot timing", "\n".join(L) + "\n")
    return out


PUMP_MOVE, PUMP_VOL = 0.15, math.log(3)  # up >= 15% in 24h on >= 3x the 20-day average daily volume


def is_pump(f):
    return f.get("D·roc1", 0) >= PUMP_MOVE and f.get("D·volz20", 0) >= PUMP_VOL


def pumps(coins, run_hours):
    """Event study of pump-like spikes (the footprint of influencer / Telegram pumps): return vs the basket median after."""
    ev = {}
    for T, period, _, rows in observations(coins, run_hours):
        for hz in ("12h", "7d"):
            have = {s: r for s, r in rows.items() if hz in r[1]}
            if len(have) < 10:
                continue
            med = statistics.median(r[1][hz] for r in have.values())
            for s, (f, fw) in have.items():
                if is_pump(f):
                    ev.setdefault((hz, period), []).append((s, T, fw[hz] - med, fw[hz]))
    L = ["# Pump-like spikes: what happened next\n",
         f"Event: a coin in the basket up ≥ {PUMP_MOVE:.0%} over the last 24h on ≥ 3× its 20-day average daily volume, at a 00:00 "
         "or 12:00 UTC run. Excess = the coin's return minus the basket median over the same window. 7-day windows from "
         "consecutive runs overlap, so their t-statistics overstate certainty.\n",
         "| Window | Period | Events (coins) | Mean excess | t | Lagged the median | Fell |", "|---|---|---|---|---|---|---|"]
    for (hz, per), xs in sorted(ev.items()):
        ex = [x[2] for x in xs]
        L.append(f"| {hz} | {'2023–24' if per == 'disc' else '2025–26'} | {len(xs)} ({len({x[0] for x in xs})}) | "
                 f"{fmean(ex) * 100:+.2f}% | {tstat(ex):+.1f} | {sum(e < 0 for e in ex) / len(ex):.0%} | "
                 f"{sum(x[3] < 0 for x in xs) / len(xs):.0%} |")
    write("Pump spikes", "\n".join(L) + "\n")
    return ev


def selftest():
    assert ranks([3, 1, 2, 2]) == [3.0, 0.0, 1.5, 1.5]
    assert abs(spearman(list(range(10)), [x * x for x in range(10)]) - 1) < 1e-12
    up = {"c": [100 * 1.01 ** i for i in range(80)], "qv": [1e6] * 80, "tb": [6e5] * 80}
    up["h"], up["l"], up["o"] = [x * 1.005 for x in up["c"]], [x * 0.995 for x in up["c"]], [x / 1.01 for x in up["c"]]
    prep(up)
    f = feats(up, 79, "D")
    assert f["roc7"] > 0 and f["psma20"] > 0 and f["tstat20"] > 100 and abs(f["taker1"] - 0.1) < 1e-9
    assert f["brk55"] > 0 and f["ichi"] > 0 and f["fvg"] == 24 and f["div14"] == 0 and f["fib"] == 0 and "bmsb" not in f
    flat = {"c": [100.0] * 80, "o": [100.0] * 80, "h": [100.5] * 80, "l": [99.5] * 80, "qv": [1e6] * 80, "tb": [5e5] * 80}
    for j in range(77, 80):  # jump 20%: bars 77 and 78 leave bullish gaps over bars 75 and 76
        flat["c"][j], flat["o"][j], flat["h"][j], flat["l"][j] = 120.0, 120.0, 120.6, 119.4
    prep(flat)
    assert feats(flat, 79, "D")["fvg"] == 2 and feats(flat, 76, "D")["fvg"] == 0
    flat["l"][79] = 100.0  # the last bar trades back down into both gaps: filled
    assert feats(flat, 79, "D")["fvg"] == 0
    assert f["obv20"] == 1.0 and f["macdh"] is not None and verdict(3.5, 2.1) == "**PASS**" and verdict(3.5, -2.5) == "failed validation"
    assert is_pump({"D·roc1": 0.2, "D·volz20": 1.2}) and not is_pump({"D·roc1": 0.2, "D·volz20": 0.5}) and not is_pump({})
    sc = composite({"A": {"x": 1.0}, "B": {"x": 2.0}, "C": {"x": 3.0}, "D": {"x": 4.0}, "E": {"x": 5.0}}, {"x": -1})
    assert sc["A"][0] > 0 > sc["E"][0] and abs(sum(v[0] for v in sc.values())) < 1e-9
    print("selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "--selftest":
        sys.exit(selftest())
    t0 = time.time()
    coins = load(candidates())
    print(f"{len(coins)} coins, {sum(len(c['c']) for c in coins.values()):,} hourly candles, "
          f"{sum(len(c['ft']) for c in coins.values()):,} funding points ({time.time() - t0:.0f}s)")
    if cmd == "timing":
        timing(coins)
    elif cmd == "formulas":
        hours = [int(x) for x in sys.argv[2:]] or [0, 12]
        xs, ts = formulas(coins, hours)
        for p in report_formulas(xs, ts, hours):
            print("PASS", p)
    elif cmd == "timing-plan":
        timing_plan(coins)
    elif cmd == "pumps":
        pumps(coins, [int(x) for x in sys.argv[2:]] or [0, 12])
    elif cmd == "build":
        res = build(coins, [int(x) for x in sys.argv[2:]] or [0, 12])
        print(json.dumps({p: {k: v for k, v in r.items() if not isinstance(v, dict)} for p, r in res.items()}, indent=1))
    print(f"done in {time.time() - t0:.0f}s")
