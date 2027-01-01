# Retail Crypto Trading Frameworks Taught by Influencers: Codeable Definitions and Evidence on Predictive Power (12h–7d focus)

Compiled 1 January 2027. Evidence grades used throughout:
- **[PR]** peer-reviewed journal or refereed proceedings
- **[WP]** working paper / preprint (SSRN, arXiv, NBER)
- **[IND]** industry / exchange / market-maker research (not peer reviewed; possible conflicts of interest)
- **[THESIS]** student thesis or student project (not peer reviewed)
- **[ANEC]** vendor blog, TradingView script, media or influencer claim (anecdotal; treat as indicative only)

---

## Q1. For each framework: exact codeable rule set (or where it is too subjective, what objective proxies exist)

### Takeaway
Indicator-based frameworks (MA crosses, RSI/MACD, Bollinger, Ichimoku, VWAP, Donchian/range breakouts) are fully codeable with standard published parameters. Discretionary "structure" frameworks (SMC/ICT, Wyckoff, Elliott Wave, harmonics, classical chart patterns, Fibonacci anchors, hand-drawn trendlines) are only codeable through swing-point (pivot/zigzag) algorithms. Those proxies add a confirmation lag, and a backtest must respect that lag or it leaks future data (see Q4). Event frameworks (listings, unlocks, airdrops) are the easiest to code objectively, because the trigger is a dated, public event.

### Cited Findings
**Standard parameters that sources document**
- Textbook settings for an untuned test: RSI 14 with 30/70 thresholds, MACD 12/26/9, Bollinger 20 periods at 2 standard deviations. Coinpaprika deliberately avoided tuning these, warning that parameter optimisation makes a backtest "describe the past rather than test a claim" [ANEC] — [Coinpaprika](https://coinpaprika.com/education/crypto-indicators-actually-work/)
- Ichimoku: exchange education material describes crypto-adjusted settings of 10/30/60 instead of the classic 9/26/52 to allow for 24/7 trading, and notes that Ichimoku is rarely used alone in crypto [ANEC] — [Bybit Learn](https://www.bybit.com/en/learn/strategies/what-is-ichimoku-cloud-and-how-to-apply-it-to-crypto-trading); [Binance Academy](https://www.binance.com/en/academy/articles/ichimoku-clouds-explained)
- Moving averages as tested academically: Detzel et al. test whether 5-, 10-, 20-, 50- and 100-day SMAs predict Bitcoin returns [PR, 2021] — [Detzel, Liu, Strauss, Zhou & Zhu, Financial Management 50(1):107-137, 2021](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html); [CXO Advisory summary](https://www.cxoadvisory.com/?p=30879)
- Variable Moving Average (VMA) oscillator: compares a short and a long MA, tested on daily data for the 11 most-traded cryptocurrencies, 2016–2018. The 20-day MA was the strongest variant [PR, 2020] — [Grobys, Ahmed & Sapkota, Finance Research Letters 32, 2020](https://ideas.repec.org/a/eee/finlet/v32y2020ics1544612319308852.html); [open-access copy](https://osuva.uwasa.fi/bitstream/10024/11192/2/Osuva_%20Grobys_Ahmed_Sapkota_2020.pdf)
- Donchian trend ensemble (a codeable "breakout of resistance"): go long when the daily close reaches the highest close of the last n days, averaged over several lookbacks. Tested on BTC and on a survivorship-bias-free universe of all coins traded since 2015, with costs tested at 0/10/25/50 bps [WP, 2025] — [Zarattini, Pagani & Barbon, "Catching Crypto Trends", SFI RP 25-80 / SSRN 5209907, May 2025, rev. Oct 2025](https://ideas.repec.org/p/chf/rpseri/rp2580.html); [Concretum summary](https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/); [CXO summary](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/)
- Trading-range breakout (TRB) is one of the seven trend-following rule families tested on daily BTC, July 2010–January 2019 [PR, 2020] — [Gerritsen, Bouri, Ramezanifar & Roubaud, Finance Research Letters 34, 2020](https://ideas.repec.org/a/eee/finlet/v34y2020ics1544612319303770.html)
- Hudson & Urquhart test about 15,000 rules from 5 families on daily BTC, LTC, ETH and XRP [PR, online 2019] — [Annals of Operations Research](https://link.springer.com/article/10.1007/s10479-019-03357-1)

**Pattern and structure detection (how to make subjective patterns objective)**
- Head-and-shoulders can be coded as a recognition algorithm with a filter that removes invalid patterns. One paper does this for US stocks, including the inverse (bottom) pattern. It notes that pattern-profitability studies are rare compared with other rule research [WP, 2014] — [MPRA paper 60825](https://mpra.ub.uni-muenchen.de/60825/1/MPRA_paper_60825.pdf)
- QuantConnect's H&S detector scans a universe daily and scores pattern clarity with correlation and dynamic-time-warping distance against a template [ANEC/code] — [QuantConnect research](https://www.quantconnect.com/research/15603/head-amp-shoulders-ta-pattern-detection/p1)
- One academic study uses a pattern-recognition algorithm to generate hourly signals for five major chart patterns on Mt.Gox BTC data. The abstract page does not name the five patterns [PR, 2025] — [Rink, Financial Innovation 11, 2025](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)
- Pine Script pivot-based pattern indicators (H&S from pivot points with adjustable sensitivity) are the usual retail implementation [ANEC] — [TradingView article](https://fr.tradingview.com/chart/AVGO/aGqH8YAi-How-to-Identify-a-Head-and-Shoulders-Pattern-on-TradingView)
- Elliott Wave is described even by its educators as "a subjective form of technical analysis" where interpretations vary [ANEC] — [Cointelegraph explainer](https://cointelegraph.com/news/what-is-elliott-wave-theory-and-how-to-use-it-in-crypto). One academic attempt to automate it, "ElliottAgents", combines retrieval-augmented generation and deep reinforcement learning to detect waves in stocks and crypto [PR, MDPI Applied Sciences 2024] — [MDPI](https://mdpi.com/2076-3417/14/24/11897)
- The usual harmonic patterns (Gartley, butterfly, bat, crab) are defined by Fibonacci ratio constraints between swing legs. One student project tests them on US stocks, FX and crypto [THESIS] — [HKUST project](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/trading_harmonic_patterns/trading_harmonic_patterns.pdf)
- One author built a placebo-controlled test for fair value gaps (FVG): it compares real FVG zones with size-matched zones placed where no gap occurred. This is the right objective design for SMC "imbalance" claims [ANEC] — [TradingView "FVG Statistics with Placebo Control"](https://in.tradingview.com/script/Kbq3WncE-Fair-Value-Gap-FVG-Statistics-with-Placebo-Control/)

**Rotation and event frameworks**
- "Altseason" thresholds differ by source. One common definition is 75% of the top-100 altcoins outperforming BTC over 90 days; another is a 0–100 cycle signal. A fall in BTC dominance does not by itself mean altseason, because part of the share loss can flow into stablecoins [ANEC] — [KuCoin blog](https://www.kucoin.com/blog/bitcoin-dominance-vs-altseason-what-happens-once-btc-stabilizes-at-around-60k)
- Influencer usage example: Rekt Capital argued that the "real Altseason" would begin once BTC dominance rejects from 71%, a chart heuristic rather than a tested rule [ANEC] — [Cointelegraph](https://cointelegraph.com/news/altseason-ended-2024-bitcoin-dominance-71-before-returns)
- Token-unlock events can be coded precisely. Keyrock split vesting schedules into discrete events (cliffs and each linear tranche) and bucketed them by size as a share of total supply: Nano <0.1%, Micro 0.1–0.5%, Small 0.5–1%, Medium 1–5%, Large 5–10%, Huge >10%. It also tagged the recipient type (team, investor, ecosystem, community) and measured prices from −30 to +30 days, normalised to ETH [IND, Dec 2024] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)

### Inferences
These are the analyst's proposed operationalisations, not taken from any single source. Where a framework needs swing points, define them with a fractal pivot: a bar is a swing high if its high is the maximum of the `L` bars on each side. It is **only known L bars later** (see Q4).

| Framework | Proposed codeable rule (parameters) | How influencers typically use it for direction [ANEC, convention] | Subjectivity |
|---|---|---|---|
| **SMC/ICT – Break of Structure (BOS) / Change of Character (CHoCH)** | Confirmed swing highs/lows with pivot length L (e.g., 3–5 on 1h–4h). BOS-up = close > last confirmed swing high while trend state is up; CHoCH = first close beyond the opposite swing (trend flip) | BOS = continuation bias; CHoCH = reversal bias | Medium: codeable, but results are sensitive to L and the timeframe |
| **SMC – Order Block (OB)** | Last opposite-colour candle before a displacement move that causes a BOS. Displacement = candle range > k·ATR(14), k≈1.5–2. Zone = that candle's high–low (or open–low). Long on the first retest of a bullish OB | Price "returns to mitigate" the institutional OB, then continues | High: many variants (body vs wick, which candle) |
| **SMC – Fair Value Gap (FVG)** | Three-candle pattern. Bullish FVG if low[t] > high[t−2]; zone = [high[t−2], low[t]]. Optional min size ≥ x·ATR. Signal = first touch back into the zone | Gaps "get filled" and act as support or resistance | Low: fully codeable |
| **SMC – Liquidity sweep / stop hunt** | Bar's high > prior confirmed swing high (or equal-highs cluster within ε) **and** close < that level (wick through, close back inside) → short bias; mirror for lows | Sweep of highs/lows = smart money grabbed liquidity; expect reversal | Low–medium |
| **Wyckoff accumulation/distribution** | No canonical code. Proxy: trading range (Donchian width/ATR below a percentile for N bars) after a downtrend, then a "spring" (sweep below the range low with a close back inside, as above) and a breakout above the range high on volume > mean + 2σ | Spring/upthrust + "sign of strength" = markup/markdown ahead | High: phase labels are discretionary |
| **Elliott Wave** | No objective definition. Proxy: zigzag pivots (reversal threshold X% or k·ATR), then test hard rules (wave 2 does not retrace >100% of wave 1; wave 3 is not the shortest; wave 4 does not overlap wave 1). Any matching count gives a directional forecast | Count "wave 3/5 targets" via Fibonacci extensions | Very high: multiple valid counts; the wave degree is arbitrary |
| **Fibonacci retracement/extension** | Anchor to the last confirmed zigzag swing (low→high). Levels = high − r·(high − low), r ∈ {0.382, 0.5, 0.618, 0.786}; extensions 1.272/1.618. Signal = touch plus a reversal candle at the level | "Golden pocket" 0.618–0.65 buy zone; 1.618 target | Medium: anchors are subjective; zigzag fixes them but lags |
| **Classical patterns (H&S, triangles, flags)** | Zigzag/kernel-smoothed extrema. H&S = 5 alternating extrema, head > both shoulders, shoulders within ±x% of each other, neckline from the two troughs; signal on a close through the neckline. Triangle = converging regression lines through ≥2 highs and ≥2 lows. Flag = a pole (return > k·ATR over n bars) followed by a low-slope channel; signal on breakout | Breakout direction, with measured-move target = pattern height | Medium |
| **Support/resistance and trendline breakouts** | S/R = N-day highest high/lowest low (Donchian) or pivot clusters. Trendline = line through the last two confirmed swing lows. Signal = close beyond it, optional volume filter | Breakout = trend start; "retest" entry | Low with Donchian; medium with hand-drawn lines |
| **RSI/MACD divergence** | Bearish divergence: price makes a higher confirmed swing high while RSI(14) at the two pivots makes a lower high (optionally RSI > 70 at the first pivot). MACD version uses the MACD histogram or line at the pivots. Bullish = mirror | Divergence = momentum exhaustion → reversal | Low–medium (pivot lag) |
| **Moving-average crosses** | Golden cross: SMA50 crosses above SMA200 (daily); death cross: the reverse. EMA ribbon: EMAs 8/13/21/34/55 in ascending order = uptrend. Faster variants: EMA 9/21 on 4h | Crosses = regime change; ribbon order = trend filter | None |
| **Bollinger squeeze** | Bandwidth = (Upper−Lower)/Middle with BB(20,2). Squeeze = bandwidth at a 6-month low, or BB inside Keltner(20, 1.5·ATR). Trade the close outside the band after the squeeze | Low volatility precedes an explosive move; breakout direction is taken as the signal | None |
| **Volume profile / VWAP** | Anchored VWAP from a session or swing start = Σ(p·v)/Σv. Volume profile = volume histogram by price bins over a window; POC = max bin; value area = 70% of volume. Signals: reclaim/loss of VWAP, POC, value-area high/low | Price above VWAP/POC = bullish control; value-area edges as S/R | Low |
| **Ichimoku** | Tenkan = (HH9+LL9)/2; Kijun = (HH26+LL26)/2; Senkou A = (Tenkan+Kijun)/2 shifted +26; Senkou B = (HH52+LL52)/2 shifted +26; Chikou = close shifted −26 (crypto variant 10/30/60). Long = close > cloud, Tenkan > Kijun, Chikou > price of 26 bars ago | "Above the cloud = bullish"; TK cross | None (Chikou must not be used as a live signal: it plots the current close 26 bars back, so it only looks forward in historical display) |
| **Harmonic patterns** | XABCD zigzag legs with ratio windows. Example Gartley: AB = 0.618·XA (±tol), BC = 0.382–0.886·AB, CD = 1.27–1.618·BC, D ≈ 0.786·XA. Signal at D | "Potential reversal zone" at D | Medium (tolerance choice drives results) |
| **BTC dominance / altseason rotation** | BTC.D = BTC mcap/total mcap. Altseason index = % of top-100 non-stable alts beating BTC over 90d. Rotation rule: long an alt basket when BTC.D < its n-day MA and BTC trend is up | Falling dominance + rising BTC = "alts next" | Low (data available) |
| **Exchange listings** | Event t0 = official announcement timestamp (Coinbase/Binance/Upbit). Measure returns t0→t0+12h/24h/72h/7d versus BTC. Rule: buy at announcement (only if tradeable elsewhere), exit ≤ 1–5 days | "Coinbase/Binance effect" pump | None |
| **Launchpool / airdrop** | Event = spot listing time of a launchpool/airdropped token. Rule: short or avoid from t0 to t0+14–90d (mean reversion of the listing premium) | Farm and sell on listing | None |
| **Token unlocks** | Event = scheduled unlock (Token Unlocks/CryptoRank calendars), with size as % of supply and recipient type. Rule: avoid or short from t−30 to t0 for Large/Huge team or investor unlocks; re-enter around t+14 | "Sell the unlock" | None |

- Proposed unified engineering approach: implement one shared `confirmed_pivots(L)` / `zigzag(threshold)` module. Then SMC, Wyckoff, Elliott, Fibonacci, harmonics, classical patterns and divergences all become feature generators that fire only on the confirmation bar. That makes them testable against placebo zones, following the same logic as the FVG placebo script above.

### Gaps
- No canonical, published, codeable definition exists for ICT/SMC order blocks, Wyckoff phases or Elliott counts. The rule specs above are proposed proxies, not sourced definitions.
- I did not retrieve a primary source giving ICT's own FVG and order-block definitions (ICT material is mostly video); the three-candle FVG definition above is standard practitioner convention, not sourced here.
- The five patterns in Rink (2025) and the exact detection algorithm were not visible on the abstract page.

---

## Q2. What do academic and rigorous independent backtests find about each in crypto (hit rates, returns after costs, out-of-sample decay)?

### Takeaway
The only frameworks with peer-reviewed crypto evidence of predictive power are **trend/breakout rules** (MA, VMA, trading-range/Donchian breakouts, time-series momentum) and some **event effects** (listings, attention). Those rules work mostly on daily-to-weekly horizons, are strongest in older or less liquid samples, and decay markedly out of sample: recent walk-forward work finds roughly buy-and-hold returns with lower drawdown. Counter-trend oscillators (RSI, Bollinger) tend to underperform buy-and-hold on BTC. Tests of SMC/FVG are anecdotal and show **no edge over placebo levels**. Elliott, harmonics, Wyckoff, Fibonacci and Ichimoku have no rigorous crypto evidence: there are only student theses, small MDPI studies or nothing.

### Cited Findings
**Moving averages, VMA, breakouts, trend (best-evidenced class)**
- Hudson & Urquhart: ~15,000 rules across 5 families on BTC/LTC/ETH/XRP find "significant predictability and profitability for each class of technical trading rule in each cryptocurrency". A large proportion survive multiple-hypothesis (data-snooping) corrections, and breakeven transaction costs are well above actual crypto costs [PR, Annals of OR, online 2019] — [Springer](https://link.springer.com/article/10.1007/s10479-019-03357-1); [Hull repository](https://hull-repository.worktribe.com/OutputFile/2639834)
- Detzel et al.: 5- to 100-day MA rules have predictive power for BTC in and out of sample. The working-paper scope is low frequency (roughly 1–20 weeks) [PR, Financial Management 2021; WP 2018] — [RePEc](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html); [CXO Advisory](https://www.cxoadvisory.com/?p=30879)
- Grobys, Ahmed & Sapkota: a VMA rule on the 11 most-traded coins (2016–2018) earns an excess return of **8.76% p.a. excluding Bitcoin**, and the 20-day MA is strongest [PR, FRL 2020] — [RePEc](https://ideas.repec.org/a/eee/finlet/v32y2020ics1544612319308852.html). A companion paper on privacy coins found the VMA strategy worked only for Dash (14.6–18.25% p.a.), and a later paper by the same authors concluded crypto markets are "more efficient than earlier believed" [PR, FRL 35, 2020] — [RePEc](https://ideas.repec.org/a/eee/finlet/v35y2020ics1544612320300829.html); [Osuva copy](https://osuva.uwasa.fi/bitstream/10024/11193/2/Osuva_Ahmed_Grobys_Sapkota_2020.pdf)
- Gerritsen et al.: of seven trend-following indicators on daily BTC (2010–2019), mainly **trading-range breakout** has significant forecasting power [PR, FRL 2020] — [RePEc abstract](https://ideas.repec.org/a/eee/finlet/v34y2020ics1544612319303770.html). Secondary summaries add that TRB's Sharpe ratio was about 0.08, that most rules including TRB showed no edge in calm 2015–2016, and that the study **omits transaction costs** [ANEC summary of PR paper] — [TradingView summary](https://my.tradingview.com/chart/BTCUSD/tK5t6vU6-The-profitability-of-TA-trading-rules-in-the-Bitcoin-market)
- Zarattini, Pagani & Barbon: a Donchian-channel ensemble on BTC and a survivorship-bias-free altcoin universe. A third-party summary of a related long-only ensemble across up to 20 liquid coins reports **18% net CAGR and 11% annualised net alpha vs BTC buy-and-hold (Jan 2015–Mar 2025)**. I could not verify these figures against the paper; no code is released [WP, 2025] — [RePEc](https://ideas.repec.org/p/chf/rpseri/rp2580.html); [CXO Advisory](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/); [Concretum Substack](https://concretumgroup.substack.com/p/concretum-pills-7)
- **Out-of-sample decay, the most recent rigorous test:** Mroziewicz & Ślepaczuk walk-forward-optimised an EMA strategy on BTC intraday data (1–60 min bars, 81 window combinations, 19-month training). Every combination beat buy-and-hold in training, but over the 21-month double out-of-sample period it performed **similarly to buy-and-hold**, with lower drawdown and a higher information ratio. They found similar results on BNB and ETH with parameters fitted on BTC. Fees were set at 0.1% per trade, with a breakeven cost of about 0.4% per trade; a blend with buy-and-hold cut drawdown by about 50% [WP, arXiv Feb 2026] — [arXiv 2602.10785](https://arxiv.org/abs/2602.10785)
- Liu & Tsyvinski: of 155 candidate factors, only time-series momentum and investor attention robustly predict crypto returns. For BTC, a 1 SD rise in this week's Google searches predicts a **+1.84% return next week**; the momentum effect is weaker for ETH than for BTC and XRP [PR, Review of Financial Studies 34(6), 2021; NBER WP 2018] — [NBER w24877](https://nber.org/papers/w24877); [SSRN](https://papers.ssrn.com/abstract=3226806)
- Thesis-level evidence: Bakker tested 3,312 intraday rules on 5-min BTC/USD and reports numerous rules stay profitable after data-snooping and cost adjustment [THESIS, Erasmus 2017] — [Erasmus thesis](https://thesis.eur.nl/pub/41546/Bakker.pdf). A Glasgow PhD thesis found most rules (especially MA) beat buy-and-hold but warns this "may come from data-snooping bias" [THESIS, 2021] — [Glasgow thesis](https://theses.gla.ac.uk/82986/1/2021WeiMingzhePhD.pdf)

**RSI / MACD / Bollinger (counter-trend oscillators)**
- Summaries of Gerritsen et al. report that counter-trend indicators, including RSI and Bollinger Bands, "generally underperformed" buy-and-hold on BTC and sometimes had negative Sharpe ratios (costs excluded) [ANEC summary of PR] — [TradingView summary](https://www.tradingview.com/ideas/technicaltradingrules)
- A 2022/23 paper backtesting RSI on a model of a real crypto exchange concluded RSI as a momentum indicator "carries high risk" in that market [PR, PMC-indexed] — [PMC9920669](https://pmc.ncbi.nlm.nih.gov/articles/PMC9920669/)
- Theses from Wits and UCLouvain claim RSI/BB rules beat buy-and-hold after costs; their cost assumptions were not visible [THESIS] — [Wits](https://wiredspace.wits.ac.za/bitstreams/daebe561-6830-4ff5-9e0f-2a052156eef5/download); [UCLouvain](https://thesis.dial.uclouvain.be/bitstreams/f4ca3a0d-0584-4805-982c-05aa525ca120/download)
- I found no rigorous crypto study of **RSI/MACD divergence** specifically (see Gaps).

**Classical chart patterns**
- Rink: on Mt.Gox transaction data (April 2011–September 2013; 1.4M trades, 45,000+ traders), algorithmically detected buy signals from five chart patterns coincide with **>53% abnormal trading volume**. Trades placed during signal periods earn significantly higher returns, and pattern users trade more and have right-skewed returns. The author frames this as a feature of an early, less efficient, unregulated market, and the abstract reports no out-of-sample forecast test [PR, Financial Innovation 2025] — [RePEc](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)
- I found no peer-reviewed study testing H&S, triangle or flag profitability on modern (post-2017) crypto data. Crypto H&S claims come from exchange blogs without systematic tests [ANEC] — [KuCoin blog](https://www.kucoin.com/blog/th-xploring-the-popular-head-and-shoulders-crypto-pattern)

**Fibonacci**
- A Financial Innovation (2022) study tests Fibonacci retracements alongside price-crossover rules on energy cryptocurrencies and US energy stocks. It finds that Fibonacci retracements capture energy-stock price changes better than crypto, though the Fibonacci strategy beat naive buy-and-hold [PR, 2022] — [PMC8752186](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186); [RePEc](https://ideas.repec.org/a/spr/fininn/v8y2022i1d10.1186_s40854-021-00311-8.html)
- A student backtest on Vanguard ETFs found Fibonacci-retracement trading "significantly underperforming" passive investing [THESIS] — [HKUST](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf)
- Secondary summary of large stock backtests: 38%, 50% and 62% retracements were no likelier than any other retracement value (citing Malkiel) [secondary] — [Wikipedia: Fibonacci retracement](https://www.wikipedia.org/wiki/Fibonacci_retracement)

**Ichimoku**
- A Mahidol master's thesis on hourly BTC found Ichimoku produced **negative returns**, though smaller losses than buy-and-hold over its sample [THESIS, 2022] — [Mahidol](https://archive.cm.mahidol.ac.th/bitstream/123456789/4703/1/TP%20FM.021%202565.pdf)
- An MDPI *Mathematics* paper comparing single indicators with multi-indicator systems on crypto daily bars found Ichimoku the best stand-alone indicator, and that adding indicators did not necessarily help [PR, MDPI 2022] — [mirror of Mathematics 10(12):2037](https://p.gyb.elementfx.com/2227-7390/10/12/2037/epub)
- HKUST student report backtesting Ichimoku on BTC and ETH; conclusion not retrieved [THESIS, 2021] — [HKUST](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/ichimoku_cloud_strategy/ichimoku_cloud_strategy.pdf)

**Elliott Wave and harmonics**
- "ElliottAgents" (RAG + deep RL Elliott detection) was evaluated on stocks and crypto; the accessible snippets gave no usable accuracy or return numbers [PR, MDPI Applied Sciences 2024] — [MDPI](https://mdpi.com/2076-3417/14/24/11897)
- The harmonics student project reports the bullish crab had "high accuracy" predicting reversals in up-trending markets, pooled across stocks, FX and crypto [THESIS] — [HKUST](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/trading_harmonic_patterns/trading_harmonic_patterns.pdf)
- A widely shared claim that Elliott Wave is "statistically sound" has no verifiable methodology [ANEC] — [Medium/BTCsx](https://medium.com/@BTCsx/can-elliott-waves-really-predict-the-price-of-bitcoin-970ca430c7ff)

**SMC / ICT (FVG, order blocks)**
- ForexTester (EURUSD 1h, about 264,541 gaps): 94.9% of FVGs filled within a month, but a control level was touched nearly as often (86.4% vs 81.9% for the gap). The authors concluded "the measured curve lies on top of the chance curve" from 1:1 to 1:5 R:R. This is FX, not crypto [ANEC, vendor] — [ForexTester](https://forextester.com/blog/fair-value-gap-backtest/)
- Placebo-controlled FVG script: across 3 asset classes, 3 timeframes and 2 periods (14 measurements), FVGs showed **no detectable advantage over size-matched random zones** [ANEC, single author] — [TradingView](https://in.tradingview.com/script/Kbq3WncE-Fair-Value-Gap-FVG-Statistics-with-Placebo-Control/)
- A secondhand report of another study (about 282,000 gaps) found a retest entry lost about 0.2R per trade before costs; the underlying study is unverified [ANEC] — [MENAFN/DailyForex](https://menafn.com/1112173575/Fair-Value-Gap-FVG-Trading-Strategy-And-Backtests)
- An FVG strategy on the Nasdaq 15-minute chart returned +38% over 10 years vs +527% buy-and-hold [ANEC] — [Backtrex](https://backtrex.com/en/backtests/ict-fair-value-gap-nasdaq). An order-block + FVG Pine strategy reports profit factors of 1.09–1.61, and its author concedes forward tests trail backtests by 15–25% [ANEC] — [dev.to](https://dev.to/isabelle_dubuis_d858453d7/ict-order-block-fvg-strategy-in-pine-script-v5-backtest-results-full-code-l5c)

**BTC dominance / altseason**
- Lead-lag: a Tokyo Tech study on 1-minute data finds lagged BTC returns help predict altcoin returns (linked to trade count/liquidity), and an ML strategy on BTC's prior returns beat buy-and-hold. The authors note that the efficiency evidence is divided and needs verification [WP/repository] — [Tokyo Tech T2R2](https://t2r2.star.titech.ac.jp/rrws/file/CTT100941776/ATD100000413/)
- A CryptoBriefing analysis claims that falling dominance plus a falling BTC price preceded strong 30-day alt returns, but concedes the data is "misleading", skewed by the 2017 altseason [ANEC] — [CryptoBriefing](https://cryptobriefing.com/bitcoin-provides-spectacular-altcoin-return-on-investment/?rand=2020)
- I found no peer-reviewed out-of-sample test of dominance-based rotation (see Gaps).

**Influencer signals themselves**
- Merkley, Piorkowski & Williams studied about 36,000 tweets by 180 crypto influencers over the two years to December 2022. Tweets coincide with positive short-term returns followed by **significant negative longer-horizon returns**. The reversal is strongest for self-described experts, small caps, high-follower accounts, and positive-sentiment or buy-recommendation tweets; coverage notes returns shrink over about 5 days and turn into losses [PR, Review of Accounting Studies 29(3), 2024] — [RePEc](https://ideas.repec.org/a/spr/reaccs/v29y2024i3d10.1007_s11142-024-09838-4.html); [Kelley blog](https://blog.kelley.iu.edu/?p=4898); [Forklog](https://forklog.com/en/study-reveals-crypto-influencers-recommendations-lead-to-losses/)
- YouTube: a Nottingham Trent study of 231 channels (about 46,000 videos) found crypto YouTubers move price and volume of lower-value coins only in the very short term [PR/press release 2023] — [Phys.org](https://phys.org/news/2023-03-youtube-crypto-shown-short-term-impact.pdf)

### Inferences
- The evidence ranks roughly: (1) trend/breakout/time-series momentum (peer-reviewed, data-snooping-robust in older samples, decaying recently); (2) event effects; (3) counter-trend oscillators (negative to null); (4) discretionary structure frameworks (no rigorous positive evidence; the best-controlled SMC test is a null).
- Much of the "TA works in crypto" literature uses 2010–2019 data, when BTC was less liquid and less institutional. The 2026 walk-forward result is consistent with the edge having been partly arbitraged away, or partly being in-sample overfitting. Treat trend rules as a **risk and drawdown overlay**, not an alpha engine.
- Rink (2025) suggests chart patterns may have had **self-fulfilling volume effects** in early retail-dominated markets. This supports using pattern signals as *crowd-behaviour features* (expected retail flow), not as standalone predictors.
- The influencer literature implies a contrarian use: an influencer "buy" call on a small cap is, on average, a short-horizon fade signal after the initial pop.

### Gaps
- Full-text numbers (hit rates, net returns by rule) for Hudson & Urquhart, Detzel et al. and Gerritsen et al. were not retrieved; only abstracts and summaries were used.
- Corbet, Eraslan, Lucey & Sensoy (FRL 2019) "The effectiveness of technical trading rules in cryptocurrency markets" was located but its findings were not verified — [Bilkent repository](https://repository.bilkent.edu.tr/items/dc8e15f8-5083-44db-8f69-5bb278a8d093)
- No rigorous crypto evidence found for: Wyckoff, Elliott Wave (numbers), harmonics on crypto alone, RSI/MACD divergence, Bollinger squeeze breakouts, EMA ribbons, volume profile/POC, anchored VWAP, triangles and flags on modern data, or order blocks and liquidity sweeps on crypto.
- The Zarattini et al. headline performance figures are second-hand and could not be checked against the paper.

---

## Q3. Which have documented positive evidence at short horizons (12h–7d) versus none?

### Takeaway
At 12h–7d the best-documented effects are **not chart frameworks**. They are microstructure and event effects:
- **Short-term reversal in illiquid coins and momentum in large liquid coins** (daily)
- **Volume-conditioned reversal**
- **Attention/time-series momentum** (weekly)
- **Exchange-listing announcement jumps** (day 0–5, fading after)
- **Pre-unlock drift** (negative, from −30d to the event)
- **Post-airdrop/listing decay**
- **Influencer-pump reversal**

Of the classic TA tools, only trend/breakout rules have peer-reviewed support, and mostly at daily-to-multi-week horizons.

### Cited Findings
**Positive or actionable evidence at short horizons**
- **Daily reversal vs momentum by liquidity:** across more than 3,600 coins, coins with a low previous-day return significantly outperform those with a high one (short-term reversal), driven by illiquidity. The **largest, most tradeable coins show daily momentum instead** [PR, IRFA 78, 2021] — [Zaremba, Bilgin, Long, Mercik & Szczygielski](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)
- **Volume × lagged return:** reversal (liquidity-provision) returns are concentrated in low-activity pairs, and the interaction of lagged returns and volume significantly predicts returns (USD pairs on multiple centralised exchanges, March 2017–March 2022) [PR, Journal of Banking & Finance 142, 2022] — [Bianchi, Babiak & Dickerson](https://econpapers.repec.org/RePEc:eee:jbfina:v:142:y:2022:i:c:s0378426622001418); [Riksbank WP](https://www.riksbank.se/globalassets/media/rapporter/working-papers/2022/no.-413-trading-volume-and-liquidity-provision-in-cryptocurreny-markets.pdf). A press release cites 342% annualised risk-adjusted net return for a conditional reversal strategy; treat this with caution [press] — [Warwick Business School](https://www.wbs.ac.uk/news/why-are-cryptocurrency-prices-so-volatile/)
- **Weekly contrarian:** short-term contrarian portfolios clearly dominate momentum and benchmarks in the top-100 coins. The reported information ratios are implausibly large and should be checked [PR, Physica A 523, 2019] — [Kość, Sakowski & Ślepaczuk](https://econpapers.repec.org/RePEc:eee:phsmap:v:523:y:2019:i:c:p:691-701); [WP version](https://www.wne.uw.edu.pl/files/2615/2405/6484/WNE_WP268.pdf). Other weekly-data studies conflict: large momentum payoffs in 2014–2020 versus insignificant results in 2013–2019, so there is no consensus — [Southampton](https://eprints.soton.ac.uk/434719/1/Momentum_trading_in_cryptocurrencies_Short_term_returns_and_diversification_benefits.pdf)
- **Attention (1 week):** a +1 SD rise in Google searches predicts +1.84% BTC return the following week, and time-series momentum is significant [PR, RFS 2021] — [NBER](https://nber.org/papers/w24877)
- **Exchange listings (day 0–5):** positive abnormal returns around announcements on both Coinbase and Binance, significantly larger on Coinbase ("certification effect"). Across 80 exchanges, more regulated venues give higher initial returns, and Binance listings of tokens funded by its own venture arm have weaker fundamentals [PR, AFT 2025 / SSRN 4715718] — [Li, Luo, Wang & Wei](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html). A presentation version reports average first-day announcement returns of **32.8% (Coinbase) vs 22.7% (Binance)** — [Li slides, Loyola](https://loyola.edu/_media/sellinger-business/documents/academics/departments/finance/wealth-management-conference/speakers/J_Li.pdf)
- Messari (April 2021): 28 Coinbase listings averaged a **+91% gain over 5 days**, but the range ran from −32% to +645% and the average was about 29% excluding outliers [IND] — [CoinDesk](https://www.coindesk.com/markets/2021/04/07/coinbase-effect-means-average-91-token-price-gain-in-5-days-messari-says/)
- The "Binance effect" (Ren & Heinrich): the average maximum price within 30 days was 73% above the first-listing-day price, with bull-market listings performing better. The headline figure (41%) differs from the 73% quoted, so the metric definitions are unclear [IND] — [Yahoo/CoinDesk](https://malaysia.news.yahoo.com/binance-effect-means-41-price-173526978.html)
- Blockworks found tokens struggle to hold Coinbase/Binance listing bumps over time [IND/media] — [Blockworks](https://blockworks.com/news/major-exchange-listings-coinbase-binance)
- **Token unlocks (−30d to +14d):** Keyrock studied 16,000+ unlock events across 40 tokens (Dec 2024):
  - Declines typically begin **about 30 days before** large unlocks and accelerate in the final week; prices generally stabilise within about 14 days after.
  - Headline claim: 90% of unlocks create negative pressure.
  - By recipient: **team unlocks are worst** (about −25%); investor unlocks (106 events) bring slow, small declines; **ecosystem-development unlocks are positive** (+1.18% average).
  - Linear schedules are less disruptive than cliffs, and beyond 7 days the size–impact correlation weakens.
  - Caveats: no statistical tests, ETH-normalised only, sample period undisclosed, and Keyrock (a market maker) sells hedging services [IND] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/); [CryptoSlate](https://cryptoslate.com/90-of-token-unlocks-drive-prices-down-declines-begin-a-month-ahead/)
- **Airdrops (post-listing decay):**
  - Keyrock (2024, 62 airdrops on 6 chains): 88.7% of tokens were lower after 90 days, with most of the move in the first days; no BNB-chain airdrop had a positive outcome [IND] — [DL News](https://dlnews.com/articles/snapshot/keyrock-study-says-most-token-airdrops-crash-after-launch/); [DappRadar](https://dappradar.com/blog/88-of-airdropped-tokens-lose-value-within-3-month)
  - Hashed (31 airdrops, 2020–2022): the median token was about 36% below its day-1 price at day 100, and 74% traded below launch [IND] — [Hashed/Medium](https://medium.com/hashed-official/we-need-to-rethink-airdrops-next-cycle-730706f963a7)
  - CoinGecko (top-50 airdrops, data to February 2024): 16 peaked between day 2 and day 14, and 27 peaked after more than 2 weeks, linked to favourable markets [IND] — [CoinGecko Research](https://www.coingecko.com/research/publications/when-to-sell-airdrops)
- **Influencer pumps (0–5d):** an initial positive return, then reversal within about 5 days, strongest in small caps [PR, RAS 2024] — [RePEc](https://ideas.repec.org/a/spr/reaccs/v29y2024i3d10.1007_s11142-024-09838-4.html); [Forklog](https://forklog.com/en/study-reveals-crypto-influencers-recommendations-lead-to-losses/). YouTube effects on small coins are very short-lived [2023] — [Phys.org](https://phys.org/news/2023-03-youtube-crypto-shown-short-term-impact.pdf)
- **BTC→alt lead-lag (intraday):** lagged BTC returns predict altcoin returns at 1-minute frequency [WP] — [Tokyo Tech](https://t2r2.star.titech.ac.jp/rrws/file/CTT100941776/ATD100000413/)
- **Intraday TA (5-min BTC):** some rules survive data-snooping and cost adjustment in a 2017 thesis [THESIS] — [Erasmus](https://thesis.eur.nl/pub/41546/Bakker.pdf). More recent EMA walk-forward tests at 1–60 min show out-of-sample performance only in line with buy-and-hold [WP, 2026] — [arXiv 2602.10785](https://arxiv.org/abs/2602.10785)

**No documented positive evidence found (at any horizon, in rigorous crypto studies)**
- SMC/ICT order blocks, FVGs and liquidity sweeps: the placebo test is null and the FX control test is null [ANEC] — [TradingView placebo](https://in.tradingview.com/script/Kbq3WncE-Fair-Value-Gap-FVG-Statistics-with-Placebo-Control/); [ForexTester](https://forextester.com/blog/fair-value-gap-backtest/)
- Wyckoff, Elliott Wave, harmonics, Fibonacci levels as special prices, Bollinger squeezes, EMA ribbons, volume profile/VWAP, RSI/MACD divergence and BTC-dominance rotation: none found (see Q2 Gaps).
- Binance Launchpool-specific studies: none found.

### Inferences
- For a 12h–7d model, the highest-value features from this catalogue are:
  1. Liquidity-conditioned short-term reversal/momentum (sign flips by size/liquidity)
  2. Return × volume interactions
  3. Attention proxies (search, social volume) with a fade-the-hype component for small caps
  4. An event calendar: listing announcements (long the first hours/days, expect decay after day ~5); unlock schedule (negative drift from t−30d, worst for team/investor cliffs of Large/Huge size); airdrop/launchpool listing dates (negative drift over weeks)
  5. Trend state (Donchian/MA) as a regime filter
- The chart-structure frameworks (SMC, Wyckoff, Elliott, harmonics, Fibonacci) are best used, if at all, as **crowd-positioning features**: where retail stops and limit orders cluster, which is where liquidity sweeps happen. Their value should be tested against placebo levels rather than assumed.
- Listing-effect trading is constrained in practice: the announcement jump happens within minutes, so capturing it requires listening to exchange announcement feeds. A 12h+ model should mostly model the **post-announcement drift or reversal**, which the sources suggest is negative beyond a few days.

### Gaps
- No rigorous, event-study-grade (with statistical tests) public research was found on token unlocks or airdrops; all are industry studies with undisclosed samples.
- The post-listing 7-day and 30-day drift/reversal magnitudes from Li et al. were not available in the extended abstract; the full SSRN paper 4715718 is needed.
- No study found on Binance Launchpool/HODLer-airdrop token returns or on Upbit listing effects.
- The Kość et al. information ratios and the WBS 342% figure look implausibly large and were not verified against full texts.

---

## Q4. Known pitfalls: look-ahead bias in pattern detection, repainting indicators, data-snooping

### Takeaway
The biggest threats to any backtest of these frameworks are:
1. **Pivot/zigzag look-ahead**: swing points are drawn at the swing bar but are only knowable L bars later.
2. **Higher-timeframe repainting**: `request.security` without offset or lookahead discipline.
3. **Data-snooping** across thousands of parameter and rule combinations.
4. **Omitted or understated costs.**
5. **Survivorship bias** in altcoin universes.
6. **In-sample periods from an older, less efficient market.**

Each is documented in the sources below.

### Cited Findings
- **Pivot look-ahead:** a pivot of length N can only be confirmed N bars after the pivot bar, but chart history draws the signal at the pivot bar. One author reports that filling at the exact swing price "nearly doubled" the measured premium versus filling at the confirmation bar. The fix is to reference pivots only on the confirmation bar [ANEC] — [TradingView "Hindsight Gap – swing levels"](https://in.tradingview.com/script/ohmCeQvb-hindsight-gap-swing-levels/); [TradingView "Repainting Statistics: Displayed vs Tradeable Win Rate"](https://de.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/)
- **Higher-timeframe data:** TradingView documents that the non-repainting pattern for `request.security()` pairs `barmerge.lookahead_on` with a one-bar `[1]` offset. `lookahead_on` without the offset leaks future data into history; `lookahead_off` without the offset lets the realtime bar see the still-forming higher-timeframe bar [vendor docs] — [Pine Script v5 docs: Repainting](https://br.tradingview.com/pine-script-docs/en/v5/concepts/Repainting.html); [TradingView HTF EMA repaint demo](https://www.tradingview.com/script/1L0Y2OyR-Repaint-Demo-Higher-Timeframe-EMA-Both-Ways/)
- TradingView states repainting "is not a bug" but reflects differences between historical and real-time bar data, so backtests need forward/real-time validation [vendor support] — [TradingView support](https://ru.tradingview.com/support/solutions/43000478429/); [CrossTrade blog](https://crosstrade.io/blog/pine-script-repainting)
- **Data-snooping:** Hudson & Urquhart apply multiple-hypothesis corrections to ~15,000 rules. Many survive in their 2010s sample [PR] — [Springer](https://link.springer.com/article/10.1007/s10479-019-03357-1). Others argue MA profitability "may come from data-snooping bias" [THESIS] — [Glasgow thesis](https://theses.gla.ac.uk/82986/1/2021WeiMingzhePhD.pdf)
- **Walk-forward decay:** in-sample, all 81 EMA window combinations beat buy-and-hold; in double out-of-sample they only matched it [WP, 2026] — [arXiv 2602.10785](https://arxiv.org/abs/2602.10785)
- **Costs:** the breakeven cost for the intraday EMA strategy was about 0.4% per trade, and many prior studies overlook fees and slippage [WP, 2026] — [arXiv 2602.10785](https://arxiv.org/abs/2602.10785). Gerritsen et al. omit transaction costs [summary] — [TradingView summary](https://my.tradingview.com/chart/BTCUSD/tK5t6vU6-The-profitability-of-TA-trading-rules-in-the-Bitcoin-market). Zarattini et al. tested 0/10/25/50 bps [WP] — [CXO](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/)
- **Parameter tuning:** optimising parameters makes a backtest "describe the past rather than test a claim" [ANEC] — [Coinpaprika](https://coinpaprika.com/education/crypto-indicators-actually-work/)
- **Backtest vs forward gap:** an SMC Pine strategy author reports forward tests trail backtests by 15–25% [ANEC] — [dev.to](https://dev.to/isabelle_dubuis_d858453d7/ict-order-block-fvg-strategy-in-pine-script-v5-backtest-results-full-code-l5c)
- **Missing control group:** FVG fill rates look impressive (94.9% within a month) until compared with random control levels (86.4% vs 81.9% touch) [ANEC] — [ForexTester](https://forextester.com/blog/fair-value-gap-backtest/)
- **Survivorship bias:** Zarattini et al. explicitly use a survivorship-bias-free universe of all coins traded since 2015, implying that naive current-top-N altcoin backtests are biased [WP] — [Concretum](https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/)
- **Regime and sample dependence:** rules showing an edge in 2010–2019 BTC showed none in calm 2015–2016 [summary of PR] — [TradingView summary](https://my.tradingview.com/chart/BTCUSD/tK5t6vU6-The-profitability-of-TA-trading-rules-in-the-Bitcoin-market). Grobys et al.'s own follow-up concluded markets were "more efficient than earlier believed" [PR] — [RePEc](https://ideas.repec.org/a/eee/finlet/v35y2020ics1544612320300829.html). Rink's positive pattern evidence is from the 2011–2013 Mt.Gox era [PR] — [RePEc](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)
- **Benchmarking of event studies:** Keyrock normalises only against ETH, which it calls imperfect, and reports no statistical tests. The Messari Coinbase average (91%) drops to about 29% without outliers [IND] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/); [CoinDesk](https://www.coindesk.com/markets/2021/04/07/coinbase-effect-means-average-91-token-price-gain-in-5-days-messari-says/)

### Inferences
Recommended backtest guardrails for the project, derived from the above:
1. Compute every pivot/zigzag/pattern feature with an explicit confirmation delay, and timestamp signals at the confirmation bar close. Enter at the next bar open.
2. Never use Ichimoku Chikou or forward-shifted cloud values as contemporaneous features. Use the cloud value plotted *for* bar t, which is computed from data up to t−26; never use future-shifted values.
3. Pull higher-timeframe features only from fully closed bars (the `[1]` offset equivalent).
4. Model fees plus slippage at ≥10–25 bps round trip for majors and more for small caps, and report the breakeven cost.
5. Use walk-forward, double out-of-sample, and multiple-testing control (White's Reality Check / Hansen SPA / FDR) when sweeping parameters.
6. For SMC/FVG/S-R zones, always compare against placebo zones of matched size and placement.
7. Use point-in-time, survivorship-free coin universes, including delisted coins.
8. For event studies, use market-model abnormal returns against BTC or a total-market index, with clustered standard errors, and report medians as well as means, since outliers dominate listing and airdrop averages.
9. Treat influencer-derived signals as potential contrarian indicators for small caps.

### Gaps
- No source quantified how much published crypto TA performance shrinks after correcting pivot look-ahead across a large sample; the "nearly doubled" figure comes from one script author.
- No crypto-specific study quantifying repainting or look-ahead bias in popular TradingView community indicators was found.
