# Formula Catalogue for Crypto Price-Direction Prediction (gap-fill to "Crypto price prediction factors")

Research date: 30 Dec 2026. This is requirements research for building a model, not investment advice.

**Evidence labels:** **[PR]** peer-reviewed journal; **[WP]** working paper / arXiv / SSRN / thesis (not peer reviewed); **[IND]** industry or vendor research; **[PRAC]** practitioner definition or belief (a definition page, not predictive evidence); **[DOC]** official documentation; **[STD]** standard textbook definition written out by the researcher and not re-fetched in this pass (verify against the linked definition page before coding). Items whose data ends before 2024 are marked *(older)*.

**Data tags** (product data = Binance OHLCV klines incl. taker-buy volume, Binance perp funding, Fear & Greed):
- `{OHLCV}` computable from Binance klines (open, high, low, close, base volume, quote volume, number of trades).
- `{TAKER}` needs the kline taker-buy base/quote volume fields (in product data).
- `{XS}` needs a cross-section of coins at each time step (computable from the Binance universe).
- `{MCAP}` needs market cap or circulating supply. **Not in product data** (CoinGecko/CMC).
- `{TRADES}` needs tick trades or order-book snapshots. **Not in product data.**

**Horizons used below:** "12h" = the twice-daily product horizon; "7d" = the weekly horizon.

**Already covered in the earlier pass. Not re-researched here, only referenced:**
- SMA/price ratios, RSI, Stochastic, CCI, MACD-as-PPO, the ADX formula, ATR, basic Bollinger, OBV, basic VWAP, 1–4-week momentum and daily reversal: `Crypto price prediction factors/technical_chart_factors.md` §1–3.
- Taker ratio and CVD definitions, and microstructure evidence: same file, §6.
- Funding extremes, basis/carry, long/short and taker ratios: `derivatives_and_flows.md` §1, §4, §5, §9.
- Model families, realistic accuracy, purged CV, calibration, DSR/PBO references: `modelling_and_validation.md` Q1–Q5.

---

## 1. Indicator formulas not yet covered, and their crypto evidence

### Takeaway
Almost every indicator on the list is a re-parameterisation of three underlying quantities:
- **position in recent range**: Williams %R, Bollinger %B, z-score, Donchian position, and the already-covered stochastic and CCI;
- **trend slope**: MACD histogram, EMA cross, regression slope or t-stat, Ichimoku, Parabolic SAR;
- **volume-weighted flow**: MFI, CMF, A/D, Force Index.

Crypto evidence is strong only for the trend family, and only when it is read as *momentum* over 1–4 weeks (see CTREND in the earlier notes). Breakout (Donchian-type) rules have some support on BTC. Contrarian band rules (Bollinger, z-score) do worse than buy-and-hold.

At the **12-hour session** level there is a statistically significant BTC/ETH *reversal*. It does not survive 2 bp costs or a data-snooping test, so sign conventions must differ by horizon. Most of the remaining indicators (Keltner, Parabolic SAR, Heikin-Ashi, Aroon, Force Index, MFI, Williams %R on its own) have **no crypto-specific out-of-sample evidence** that I could find.

### Cited Findings

**Trend and channel family**
- **MACD histogram** `{OHLCV}` — **[PRAC]** definition per [StockCharts: MACD Histogram](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/macd-histogram).
  - Formula: `MACD = EMA12(C) − EMA26(C)`; `Signal = EMA9(MACD)`; `Histogram = MACD − Signal`.
  - What it measures: acceleration of trend. Its horizon is the same as MACD's.
  - Evidence: the cross-sectional evidence exists only for MACD itself, scaled as a % of price. High-minus-low +2.16%/week (t = 2.50), insignificant after the Liu-Tsyvinski-Wu factors **[PR]** — [Fieberg et al., JFQA 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747) (from the earlier note). I found no crypto test of the histogram or of signal-line crossovers as a separate predictor.
- **EMA crossover** `{OHLCV}` — **[STD]**.
  - Formula: `EMA_t = α·C_t + (1−α)·EMA_{t−1}` with `α = 2/(n+1)`. Discrete signal `s_t = sign(EMA_fast − EMA_slow)`. Continuous form (equivalent to PPO): `(EMA_fast/EMA_slow − 1)`.
  - Evidence: a 6/95-day EMA cross grid-searched on BTC trailed buy-and-hold out of sample in 2024 **[WP]** — [arXiv 2511.00665](https://arxiv.org/html/2511.00665v1).
  - Gerritsen, Bouri, Ramezanifar & Roubaud applied **seven trend-following indicators** to BTC **[PR]** — [Finance Research Letters 34:101263, 2020](https://ideas.repec.org/a/eee/finlet/v34y2020ics1544612319303770.html); [Utrecht record](https://research-portal.uu.nl/en/publications/the-profitability-of-technical-trading-rules-in-the-bitcoin-marke/) *(older)*.
- **Donchian / price-channel breakout ("trading range breakout")** `{OHLCV}` — **[PRAC]** definition per [StockCharts: Price Channels](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/price-channels).
  - Formula: `Upper_n = max(H_{t−n} … H_{t−1})`, `Lower_n = min(L_{t−n} … L_{t−1})`, `Mid = (Upper_n + Lower_n)/2`. Long signal if `C_t > Upper_n`; exit or short if `C_t < Lower_n`.
  - Continuous feature: `pos = (C_t − Lower_n)/(Upper_n − Lower_n)`.
  - Evidence: in Gerritsen et al. the **trading-range-breakout rule did best and "consistently" gave higher Sharpe ratios than buy-and-hold** on BTC. This comes from a secondary summary of the paper, which also notes **no transaction costs** — [TradingView summary of Gerritsen et al.](https://my.tradingview.com/chart/BTCUSD/tK5t6vU6-The-profitability-of-TA-trading-rules-in-the-Bitcoin-market); the original is [FRL 2020](https://ideas.repec.org/a/eee/finlet/v34y2020ics1544612319303770.html) **[PR, via secondary summary]**.
  - Corbet et al. 2019 and Hudson & Urquhart 2021 also include range-breakout or support/resistance rules (see the earlier note) **[PR]** — [Corbet et al. FRL 2019](https://econpapers.repec.org/RePEc:eee:finlet:v:31:y:2019:i:c:p:32-37); [Hudson & Urquhart, Annals of OR 2021](https://ideas.repec.org/a/spr/annopr/v297y2021i1d10.1007_s10479-019-03357-1.html).
- **Keltner Channels** `{OHLCV}` — **[PRAC]** per [StockCharts: Keltner Channels](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/keltner-channels).
  - Formula (StockCharts variant): `Middle = EMA20(C)`, `Upper = EMA20 + 2·ATR10`, `Lower = EMA20 − 2·ATR10`. ATR is defined in the earlier note.
  - Feature: `(C − Middle)/ATR10`, which is an ATR-scaled distance from trend.
  - Evidence: no crypto study found.
- **Ichimoku** `{OHLCV}` — **[PRAC]** per [StockCharts: Ichimoku Cloud](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/ichimoku-cloud).
  - Formulas:
    - `Tenkan = (HH9 + LL9)/2`
    - `Kijun = (HH26 + LL26)/2`
    - `SenkouA = (Tenkan + Kijun)/2`, plotted 26 periods ahead
    - `SenkouB = (HH52 + LL52)/2`, plotted 26 ahead
    - `Chikou = C`, plotted 26 periods back
    - `HHn` / `LLn` = highest high / lowest low of the last n bars.
  - Evidence:
    - A student project on BTC/ETH concluded the cloud strategy's usefulness is "questionable" **[WP]** — [HKUST report](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/ichimoku_cloud_strategy/ichimoku_cloud_strategy.pdf).
    - A Thai master's thesis found Ichimoku lost money on hourly BTC data but beat buy-and-hold on daily data (search summary only) **[WP]** — [Mahidol thesis](https://archive.cm.mahidol.ac.th/bitstream/123456789/4703/1/TP%20FM.021%202565.pdf).
- **Parabolic SAR** `{OHLCV}` — **[PRAC]** per [StockCharts: Parabolic SAR](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/parabolic-sar).
  - Formula: `SAR_{t+1} = SAR_t + AF·(EP − SAR_t)`. EP is the extreme point of the current trend (highest high in an uptrend). `AF` starts at 0.02, rises by 0.02 at each new EP, and is capped at 0.20. The SAR flips side when price crosses it.
  - Evidence: no crypto study found.
- **Aroon** `{OHLCV}` — **[PRAC]** per [StockCharts: Aroon](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/aroon).
  - Formula: `AroonUp = 100·(n − bars since n-period high)/n`; `AroonDown` uses the low; n = 25 by convention.
  - Evidence: none found.

**Oscillator family**
- **Williams %R** `{OHLCV}` — **[PRAC]** per [StockCharts: Williams %R](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/williams-r).
  - Formula: `%R = (HH14 − C)/(HH14 − LL14) × (−100)`, ranging from −100 to 0.
  - Evidence: inherited from stochastic %K (see Inferences). Stochastic %K high-minus-low was +3.96%/week (t = 5.73), with *high* readings predicting *higher* returns **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747).
- **Bollinger %B and BandWidth** `{OHLCV}` — **[PRAC]** per [StockCharts: %B](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/b-indicator) and [StockCharts: BandWidth](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/bollinger-bandwidth).
  - Formulas: `M = SMA20(C)`, `U = M + 2·σ20(C)`, `L = M − 2·σ20(C)`. `%B = (C − L)/(U − L)`. `BandWidth = (U − L)/M` (StockCharts shows it ×100).
  - Evidence:
    - Gerritsen et al. found **counter-trend indicators including Bollinger Bands generally underperformed buy-and-hold** on BTC (secondary summary) **[PR via secondary]** — [TradingView summary](https://my.tradingview.com/chart/BTCUSD/tK5t6vU6-The-profitability-of-TA-trading-rules-in-the-Bitcoin-market).
    - The price-scaled middle band was among CTREND's most important inputs, which is a *trend* reading **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747).

**Volume and money-flow family**
- **Money Flow Index (MFI)** `{OHLCV}` — **[PRAC]** per [StockCharts: MFI](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/money-flow-index-mfi).
  - Formula:
    - `TP = (H + L + C)/3`; `RawMF = TP·V`.
    - The flow is *positive* if `TP_t > TP_{t−1}` and *negative* if `TP_t < TP_{t−1}`.
    - `MFR = Σ14 positive / Σ14 negative`; `MFI = 100 − 100/(1 + MFR)`.
  - Evidence: no crypto-specific test found.
- **Chaikin Money Flow (CMF)** and the **Accumulation/Distribution line** `{OHLCV}` — **[PRAC]** per [StockCharts: CMF](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/chaikin-money-flow-cmf) and [StockCharts: A/D line](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/accumulation-distribution-line).
  - Formulas: `MFM = ((C − L) − (H − C))/(H − L)`; `MFV = MFM·V`; `CMF20 = Σ20 MFV / Σ20 V`; `ADL_t = ADL_{t−1} + MFV_t`.
  - Evidence: Chaikin cross-sectional high-minus-low +1.12%/week, t = 1.68, **not significant** **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747).
- **Force Index** `{OHLCV}` — **[PRAC]** per [StockCharts: Force Index](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/force-index).
  - Formula: `FI1 = (C_t − C_{t−1})·V_t`; `FI13 = EMA13(FI1)`.
  - Evidence: none found.
- **VWAP deviation** `{OHLCV}` — **[PRAC]** per [StockCharts: VWAP](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/volume-weighted-average-price-vwap).
  - Formula: `VWAP = Σ(TP·V)/ΣV` from a session anchor. Deviation: `C/VWAP − 1`.
  - Binance klines carry "quote asset volume" next to base volume **[DOC]** — [Binance market-data endpoints](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints).
  - Evidence: VWAP-to-mid deviation matters only at second-level horizons **[WP]** — [arXiv 2602.00776](https://arxiv.org/html/2602.00776v1) (earlier note).

**Statistical trend and persistence family**
- **Linear-regression slope, R² and trend t-statistic** `{OHLCV}` — **[PRAC]** per [StockCharts: Slope](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/slope) and [StockCharts: R²](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/linear-regression-r2).
  - Trend-scanning version: regress log price on time over window L and use `t = b̂/SE(b̂)` **[DOC]** — [mlfinpy trend_scanning source](https://mlfinpy.readthedocs.io/en/latest/_modules/mlfinpy/labeling/trend_scanning.html).
  - Trend scanning (López de Prado) picks the window with the largest |t|. Its sign gives direction, and a minimum-|t| threshold gives labels {−1, 0, +1} **[PRAC/DOC]** — [mql5 article](https://www.mql5.com/en/articles/19253); [random-docs](https://random-docs.readthedocs.io/en/latest/implementations/labeling_trend_scanning.html).
  - Note: trend scanning is a **labelling** method that looks forward. Only the backward-looking t-stat can be used as a feature.
  - Evidence: no crypto study of the slope or t-stat as a predictor was found.
- **Hurst exponent (rescaled range)** `{OHLCV}` — the R/S formula is **[STD]** (see Inferences). H > 0.5 indicates persistence (trending); H < 0.5 indicates anti-persistence (mean reversion).
  - **BTC's Hurst exponent drifted toward ~0.5 (efficiency) as liquidity rose after 2013** **[WP]** — [Takaishi & Adachi, arXiv 1902.09253](https://arxiv.org/pdf/1902.09253) *(older)*.
  - One dynamic study finds BTC persistent until 2014 and near 0.5 afterwards (search summary) **[WP]** — [arXiv 1709.08090](https://arxiv.org/pdf/1709.08090) *(older)*.
  - Hurst-based long/short/hold signals for BTC/ETH were *parameter-optimised in back-tests*. I saw no separate out-of-sample period **[WP]** — [Preprints.org 202507.1974](https://www.preprints.org/manuscript/202507.1974).
  - A persistence-based BTC forecast was about 20% off the realised value **[WP]** — [arXiv 1707.03746](https://arxiv.org/pdf/1707.03746v1) *(older)*.
  - A walk-forward methods paper warns that repeated optimisation on "out-of-sample" data, or no OOS phase at all, is common in such back-tests **[WP]** — [arXiv 2602.10785](https://arxiv.org/pdf/2602.10785v1).

**Mean-reversion family (z-score and pairs)**
- **Z-score mean reversion** `{OHLCV}` — **[STD]** formula (see Inferences).
  - Single-asset evidence:
    - Contrarian band rules underperform on BTC (Gerritsen, above).
    - Daily reversal exists only in illiquid coins; the largest coins show daily momentum **[PR]** — [Bianchi & Babiak, IRFA 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html).
    - 15-minute reversal: about 1.3 bp gross edge against 5 bp round-trip cost **[WP]** — [arXiv 2608.21888](https://arxiv.org/pdf/2608.21888).
- **Pairs z-score (distance and cointegration methods)** `{OHLCV}{XS}` **[PR]** — [Fil & Kristoufek, IEEE Access 2020](https://doaj.org/article/8fbfa5ffeaae44a5a4c635f23f5ca05c); [IEEE Xplore](https://ieeexplore.ieee.org/document/9200323) *(older)*.
  - Setup: 26 liquid Binance coins at 5-minute, 1-hour and daily frequencies. The strategies "underperform classical benchmarks".
  - A secondary summary reports the daily distance method at about **−0.07%/month** versus about **11.61%/month** at 5 minutes.

**12-hour (twice-daily) session evidence. Directly relevant to the product cadence.**
- Wu & Pinsky, *J. Risk & Financial Management* 19(9):692, 2026 **[PR]** — [MDPI](https://www.mdpi.com/1911-8074/19/9/692):
  - **Design:** each UTC day is split into two **12-hour sessions**, and all 12 possible start hours are tested. Data: Kraken hourly BTC/ETH, 2016–2025, 3,652 days.
  - **Test statistic:** `Δ = E[r_t | r_{t−1} < 0] − E[r_t | r_{t−1} > 0]`, where r is the 12-hour session return. Δ > 0 means reversal. Inference uses a stationary block bootstrap (5,000 replications, expected block 7 days) with Holm-adjusted p-values.
  - **Results:**
    - BTC night-session reversal: **23.89 bp** (95% CI 8.33–40.16, Holm p = 0.003), using day 08:00–20:00 UTC and night 20:00–08:00 UTC.
    - BTC daytime reversal: **27.71 bp** (Holm p = 0.002).
    - ETH daytime reversal: **42.79 bp** (p < 0.001), using day 05:00–17:00 UTC.
    - ETH unconditional night mean: **+24.15 bp**.
    - BTC night reversal was not significant in 2016–2020 but was significant in 2021–2025.
  - **But:**
    - Strategy-minus-buy-and-hold differentials had 95% CIs containing zero.
    - BTC's edge fell from 4.24 to 0.14 bp/day at a **2 bp** cost. Break-even costs were about 2.1 bp (BTC) and 5.6 bp (ETH).
    - The Hansen SPA test did not reject "no superior rule" (p = 0.656–0.996).
    - BTC's training-optimal rule *lost 29.1%* in the 2021–2025 holdout.
    - The authors call the cutoff results "boundary sensitivity, not a stable economic optimum."
- In Bitcoin intraday time-series momentum, the **first half-hour return positively predicts the last half-hour return**, with sessions defined by volume. The authors attribute this to liquidity provision **[PR]** — [Shen & Urquhart et al., Reading record](https://centaur.reading.ac.uk/100181); [Birmingham record](https://research.birmingham.ac.uk/en/publications/bitcoin-intraday-time-series-momentum/).
- Wen, Bouri, Xu & Zhao 2022 (*NAJEF*) test intraday momentum versus reversal in crypto. I retrieved the title and metadata only **[PR]** — [EconBiz record](https://www.econbiz.de/Record/intraday-return-predictability-in-the-cryptocurrency-markets-momentum-reversal-or-both/10013534113).

### Inferences
- **Algebraic identities** (worth enforcing in the feature store so redundant features are not tested as if they were independent):
  - `Williams %R = %K − 100` when both use the same n, because `%K = (C − LL)/(HH − LL)·100`. So %R carries exactly the CTREND stochastic evidence. In a rank or tree model it adds **zero** information beyond %K.
  - `%B = 0.5 + z/(2k)`, where `z = (C − SMA_n)/σ_n` and k is the band multiplier. %B *is* a price z-score.
  - The Donchian position, %K, %R, %B and z-score all measure "where is price in its recent range". The EMA cross, MACD/PPO, regression slope, Tenkan/Kijun position and P/SMA all measure "trend slope".
  - Recommendation: one or two representatives per family, chosen by in-house IC with the multiple-testing correction in §5.
- **Sign depends on horizon** (synthesising Fieberg 2025, Bianchi & Babiak 2021, Wu & Pinsky 2026 and Kitron 2026):
  - Range-position and trend features act as **momentum** at 1–4 weeks across coins.
  - They act as **reversal** at the 12-hour session level for BTC/ETH, and at 15 minutes.
  - So for the 12h product horizon, the model must learn the sign from data. A hard-coded "overbought ⇒ down" or "breakout ⇒ up" rule contradicts one horizon or the other.
- **Exact bar VWAP from Binance (derivation, not a published method).** `bar VWAP = quoteAssetVolume / baseVolume` is the exact trade-weighted average price of that bar. So a rolling or anchored VWAP is `Σ quoteVolume / Σ baseVolume` over the window. That is more accurate than the typical-price approximation and needs no trade data.
- **Formulas written from standard conventions [STD]:**
  - **Heikin-Ashi:** `HA_C = (O+H+L+C)/4`; `HA_O = (HA_O_{t−1} + HA_C_{t−1})/2`; `HA_H = max(H, HA_O, HA_C)`; `HA_L = min(L, HA_O, HA_C)`. It is a lagged smoothing of OHLC and adds no new information beyond its inputs. Any "HA candle colour" feature is a smoothed-momentum sign.
  - **Hurst by R/S:** for a block of n returns, `Y_k = Σ_{i≤k}(r_i − r̄)`, `R = max_k Y_k − min_k Y_k`, `S = std(r)`. Then regress `log(mean R/S)` on `log n` across several n; the slope is H. It needs hundreds of observations per estimate, so it suits a **regime feature** (for example rolling 30–90 days of hourly returns), not a 12h trigger.
  - **Z-score:** `z_t = (ln C_t − mean_n(ln C)) / std_n(ln C)`.
  - **Trend t-stat:** `b̂ = Σ(t − t̄)(y_t − ȳ)/Σ(t − t̄)²` with `y = ln C`, and `SE(b̂) = sqrt( [Σ e_t²/(n−2)] / Σ(t − t̄)² )`. Residuals are autocorrelated, so this t is inflated. Use it as a ranking feature, not as a significance test.
  - **Bollinger "squeeze":** BandWidth at a multi-month low, as defined by Bollinger and practitioners. The "TTM squeeze" variant has Bollinger bands inside Keltner channels. No crypto evidence was found for either, so treat them as **[PRAC]** volatility-regime flags. They are not direction signals.
- **Implementation hazards:**
  - Donchian bands must exclude the current bar, or a breakout can never trigger and the feature leaks.
  - Ichimoku's Chikou is the close plotted *backwards*. As a feature at time t it must compare `C_t` with `C_{t−26}`, never use a future close.
  - Wilder-smoothed indicators (ADX, RSI, ATR) need a warm-up period, roughly 150 bars for ADX per the earlier note.
- **Lookbacks for a 12h horizon on 1h bars** (a design suggestion, not tested): about 12, 24, 72 and 168 bars. These are roughly the 12h, 1-day, 3-day and 7-day analogues of the 3–20-day windows tested in the literature.

### Gaps
- I found no crypto study that tests the MACD histogram, Keltner, Parabolic SAR, Heikin-Ashi, Aroon, Force Index, MFI or Williams %R as standalone predictors at any horizon.
- I could not read the exact Gerritsen et al. 2020 numbers (full text paywalled). The "TRB best / Bollinger worst, no costs" summary is secondary.
- The Wen et al. 2022 NAJEF findings, and the Shen & Urquhart effect sizes and sample period, were not retrieved.
- No crypto evidence was found for Bollinger squeeze or Keltner-squeeze breakouts.

---

## 2. Cross-sectional anomaly formulas tested in crypto

### Takeaway
Only **market, size and 1–4-week momentum** are robust in the largest study (Liu, Tsyvinski & Wu, JF 2022). Every other anomaly has its own published crypto premium in later papers, but those conflict with LTW's null results and sometimes with each other: MAX, idiosyncratic volatility, Amihud illiquidity and downside beta. The **MAX sign itself is disputed**: two papers find high-MAX coins *outperform* ("MAX momentum"), and one finds they *underperform*.

All of these need a cross-section of coins. **Size and turnover need market cap or circulating supply, which is not in product data.** MAX, IVOL, beta, downside beta, skewness and Amihud can be computed from Binance klines.

### Cited Findings
- **LTW baseline (JF 2022)** **[PR]** *(older sample, 2014–2018)*. Not significant: beta, idiosyncratic volatility, return volatility, skewness, kurtosis, maximum daily return, Amihud illiquidity and age. Significant: market, size (≈3–4%/week) and momentum. Low dollar volume predicted higher returns (−3.2%/week high-minus-low, t = −2.02), mostly a size effect — [LTW WP text](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf); [JF record](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177) (from the earlier note).
- **MAX (lottery) effect** `{OHLCV}{XS}`:
  - **Original definition:** the stock's maximum daily return over the prior month. High-MAX stocks underperformed the next month in US equities (Bali, Cakici & Whitelaw 2011, as summarised by) — [Li, Urquhart, Wang & Zhang record](https://research.birmingham.ac.uk/en/publications/max-momentum-in-cryptocurrency-markets/).
  - **Li, Urquhart, Wang & Zhang, IRFA 77:101829 (2021)** **[PR]**: uses weekly returns. "Cryptocurrencies with the highest extreme returns in the previous month **outperform**" those with the smallest. The result is robust to holding period, MAX measure and sample filters. The authors attribute it to lottery-like positive skewness — [IDEAS](https://ideas.repec.org/a/eee/finana/v77y2021ics1057521921001630.html); [Birmingham record](https://research.birmingham.ac.uk/en/publications/max-momentum-in-cryptocurrency-markets/).
  - **Özdamar, Akdeniz & Şensoy, Financial Innovation 7:1–27 (2021)** **[PR]**: MAX (highest daily return in the prior month) is **positively** and significantly related to expected returns. Highest-minus-lowest MAX decile: **+3.03%/week raw, +1.99%/week risk-adjusted**. The result is robust to size, price, momentum, short-term reversal, liquidity, volatility, skewness and investor sentiment — [Bilkent repository abstract](https://repository.bilkent.edu.tr/items/78167f5c-d3e2-4f07-b4bc-5e8a3ed0b2c0/full).
  - An earlier search summary claimed this paper found a *negative* effect. The abstract says **positive**, and I have used the abstract.
  - **Yadav, Studies in Economics and Finance (2025)** **[PR]**: hourly MAX measures on the top-100 coins. "MAX is the true effect", but here a one-standard-deviation rise in MAX corresponds to a **0.043% decline** in subsequent returns (from the search summary) — [IDEAS](https://ideas.repec.org/a/eme/sefpps/sef-07-2024-0461.html).
  - **Grobys & Junttila, J. Int. Financial Markets, Institutions & Money 71 (2021)** **[PR]**: described as the first study of lottery-like demand in crypto. It uses MAX on 20 coins, and the authors call for more scrutiny. I could not verify the *sign* — [JYX record](https://jyx.jyu.fi/jyx/Record/jyx_123456789_74624); [Univ. Vaasa news](https://www.uwasa.fi/en/newshub/news/new-study-detects-lottery-behavior-cryptocurrency-markets).
- **Idiosyncratic volatility (IVOL)** `{OHLCV}{XS}`:
  - **Zhang & Li, Research in Int. Business & Finance 54 (2020)** **[PR]**: using portfolio sorts and Fama-MacBeth regressions, IVOL is **positively** related to expected crypto returns. There is no evidence of a time-series (intertemporal) IVOL–return relation (abstract) — [IDEAS](https://ideas.repec.org/a/eee/riibaf/v54y2020ics0275531920301926.html) *(older)*.
  - LTW find it insignificant (above), so the two conflict.
  - Changes in investor base (subreddit followers) are positively associated with crypto IVOL **[WP]** — [arXiv 2211.13274](https://arxiv.org/abs/2211.13274).
- **Beta and downside beta** `{OHLCV}{XS}`:
  - Plain CAPM beta is insignificant in LTW (above).
  - **Zhang, Li, Xiong & Wang, J. Banking & Finance 133 (2021)** **[PR]**: a "positive cross-sectional relation between downside risk and future returns" in both portfolio sorts and coin-level regressions — [IDEAS citations page](https://ideas.repec.org/r/eee/jbfina/v133y2021ics0378426621002053.html).
  - **Dobrynskaya, IRFA 91 (2024)** **[PR]**: with about 1,700 coins, higher downside-risk exposure is associated with higher average returns — [IDEAS](https://ideas.repec.Org/a/eee/finana/v91y2024ics1057521923004635.html); [HSE WP version](https://wp.hse.ru/data/2020/09/16/1583081932/79FE2020.pdf).
- **Amihud illiquidity** `{OHLCV}{XS}`:
  - Definition: the average daily ratio of absolute return to dollar volume. Amihud (2002) found ILLIQ positively priced in NYSE stocks, 1964–1997 **[PR]** — [Amihud 2002 PDF](https://www.cis.upenn.edu/~mkearns/finread/amihud.pdf) *(older)*.
  - **Zhang & Li, Int. J. Finance & Economics 28(1):472–492 (2023)** **[PR]**: liquidity is **negatively** related to crypto returns, meaning illiquid coins earn more. The result is robust to alternative liquidity measures and size screens. There is **no** significant intertemporal relation for the three leading coins — [IDEAS](https://ideas.repec.org/a/wly/ijfiec/v28y2023i1p472-492.html).
  - Illiquidity is most profitable among past *losers* (momentum × illiquidity double sorts) **[WP]** — [arXiv 1904.00890](https://arxiv.org/pdf/1904.00890) *(older)*.
  - Another study of about 1,160 coins reports an illiquidity premium not explained by size (search summary; attribution not verified) **[WP]** — [arXiv 2306.15807](https://arxiv.org/pdf/2306.15807).
  - LTW find Amihud insignificant (above).
- **Volume and turnover:**
  - Dollar volume (`{OHLCV}`): see LTW's PRCVOL above.
  - Volume-SMA ratios were insignificant cross-sectionally **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747).
  - Turnover = volume ÷ circulating supply, which needs `{MCAP}`.
- **Skewness:** insignificant in LTW (above). The MAX-momentum paper explains its result through positive skewness (above).
- **Size** `{MCAP}`: about 3–4%/week in LTW. Survivorship bias significantly inflates the size premium in survivor-only samples **[WP]** — [St. Gallen repository](https://alexandria.unisg.ch/handle/20.500.14171/108037) (from the earlier modelling note).
- **Perpetual-futures cross-section (for altcoin ranking):** a two-factor model (log-basis plus a price-volume factor) explains all 63 significant strategies among 170 perp predictors **[WP]** — [SSRN 6365329](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6365329) (from the earlier note). Basis needs dated futures prices, but funding `{FUND}` is a perp proxy.

### Inferences
- **Formulas [STD]**, for daily returns `r_{i,d}` over a formation window W, with the market return `m_d` taken as a value- or volume-weighted index of the universe:
  - `MAX1_i = max_{d∈W} r_{i,d}`; `MAX5_i` = mean of the 5 largest daily returns. W = the previous month in Li et al. and Özdamar et al.
  - `β_i`: the OLS slope of `r_{i,d}` on `m_d`.
  - `IVOL_i = std(ε_{i,d})` from `r_{i,d} = a + β·m_d + ε` (or the LTW 3-factor version).
  - Downside beta: `β⁻_i = cov(r_i, m | m < μ_m) / var(m | m < μ_m)`.
  - Skewness: the sample third standardised moment of `r_{i,d}` over W.
  - Amihud: `ILLIQ_i = (1/|W|)·Σ_{d∈W} |r_{i,d}| / DollarVol_{i,d}`, with `DollarVol` = the Binance kline **quote asset volume** in USDT.
- **Computability with product data.**
  - Binance klines suffice for MAX, beta, IVOL, downside beta, skewness, Amihud and dollar volume. The market index can be weighted by quote volume, or BTC can serve as the market proxy; LTW report results "virtually unchanged" when shorting BTC instead of losers.
  - Size and turnover need CoinGecko/CMC supply data.
  - Binance-only volume avoids the 70%+ wash-trading problem of unregulated venues, but it covers only Binance-listed coins. That is itself a survivorship-sensitive universe.
- **Conflicting signs (MAX, IVOL, Amihud).** These are best treated as candidate features in a cross-sectional rank model (§4 Fama-MacBeth or GBDT ranking), with the sign learned in-house on 2023–2026 data. Each should be kept only if it clears the §5 multiple-testing hurdle (t > 3).
- **Horizon fit.** All of these were tested at **weekly** rebalancing, which suits the 7d product horizon. None was tested at 12h, except Yadav's hourly MAX.
- **Explanation text.** The product should not say "lottery coin, expect a drop" or "expect a pop" as settled fact, because the published signs disagree.

### Gaps
- LTW's exact variable definitions (estimation windows for BETA, IDIOVOL and ILLIQ) could not be extracted: the PDF was not machine-readable in this environment.
- Missing details: sample periods and effect sizes for Zhang & Li (2020, 2023) and Zhang, Li, Xiong & Wang (2021) (abstracts only); the sign and size in Grobys & Junttila 2021; the full Yadav 2025 design.
- I found no 2023–2026 (post-ETF) replication of any of these anomalies.

---

## 3. Order-flow formulas computable from candles

### Takeaway
Binance klines provide the exact aggressor split (taker-buy volume), so taker ratio, imbalance, CVD and VPIN-style toxicity can be computed **without trade data or classification algorithms**.

The evidence says:
- **Taker and derivatives positioning features add nothing to 24-hour BTC direction** in a rigorous out-of-sample test.
- Hourly, daily and 5-day order imbalance (in BTC options) **does not predict returns** but **does predict volatility**.
- The only multi-hour return predictability found is **order flow at quarter-hour boundaries** on Binance perps (working paper), with gross edges too small for fees.
- VPIN is a **volatility/toxicity** gauge, and its validity is disputed.

So at 12h and 7d, order flow is best used for **volatility, risk and confidence** features, not as a direction driver.

### Cited Findings
- **Kline fields** **[DOC]**: Binance klines include "taker buy base asset volume", "taker buy quote asset volume" and "number of trades" — [Binance market-data endpoints](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints) (from the earlier note).
- **No out-of-sample lift at 24h** **[WP]**: adding taker ratios, funding, OI and long/short ratios gave no significant improvement in any of 10 model-period tests on 2023–2026 data. Best OOS accuracy was ≤51.4%. The 1–4-hour AUC of about 0.54–0.56 came from short-term reversal — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1) (from the earlier note).
- **Order imbalance predicts volatility, not returns** **[WP]**: in BTC options, order imbalance over hourly, daily or 5-day intervals has no predictive power for returns but does predict implied and realised volatility — [arXiv 2109.02776](https://arxiv.org/pdf/2109.02776).
- **Quarter-hour boundary effect** **[WP]**: Binance USDT-margined perps show sharp intrahour periodicity in volume and volatility. Order imbalance in **quarter-hour boundary windows** shows medium-horizon predictability (cumulative returns over the following several hours). Baseline and one-minute-boundary imbalance show little. The effect is reported as not driven by funding settlements — [arXiv 2607.09426](https://arxiv.org/pdf/2607.09426); [IDEAS record](https://ideas.repec.org/p/arx/papers/2607.09426.html). Secondary coverage of a related analysis (six Binance futures, Jan 2021–Oct 2024) reports an average gross **0.51 bp per trade, too small to cover fees** **[IND]** — [CryptoSlate](https://cryptoslate.com/the-invisible-opening-bell-inside-cryptos-endless-trading-day/).
- **Reversal after taker-driven moves** **[WP]**: 15-minute reversal concentrates after moves driven by aggressive taker flow — [arXiv 2608.21888](https://arxiv.org/pdf/2608.21888) (from the earlier note).
- **Informed-trading imbalance (concurrent, not predictive)** **[PR]**: sell-dominated informed trading coincided with lower *concurrent* BTC returns — [Wang & Liu, Applied Economics 53(28), 2021](https://ideas.repec.org/a/taf/applec/v53y2021i28p3223-3233.html).
- **VPIN, original** **[PR]**: Easley, López de Prado & O'Hara estimate toxicity from volume imbalance and trade intensity in volume time, using "bulk volume classification". VPIN is "a useful indicator of short-term, toxicity-induced volatility" (E-mini and similar futures) — [RFS 25(5):1457–1493, 2012](https://ideas.repec.org/a/oup/rfinst/v25y2012i5p1457-1493.html); [SSRN 1695596](https://papers.ssrn.com/abstract=1695596) *(older)*.
- **VPIN, critique** **[WP]**: Andersen & Bondarenko find bulk volume classification inferior to a tick rule and conclude VPIN is not suitable for capturing toxicity — [CREATES RP 2013-43](https://repec.econ.au.dk/repec/creates/rp/13/rp13_43.pdf); [CREATES RP 2011-50](https://repec.econ.au.dk/repec/creates/rp/11/rp11_50.pdf) *(older)*.
- **VPIN in crypto:**
  - Kitvanitphasu et al. (2025) study VPIN and BTC price jumps. I saw only a secondary citation and could not verify the findings **[PR?]** — cited in [MDPI JRFM 19(1):59](https://www.mdpi.com/1911-8074/19/1/59).
  - Easley, O'Hara, Yang & Zhang (SSRN 4814346, Apr 2024 draft) use machine learning to test whether standard microstructure measures predict crypto market dynamics, Jan 2021–Jul 2023. The search snippet says results changed little during the crypto winter. I could not extract the specific results **[WP]** — [Cornell PDF](https://stoye.economics.cornell.edu/docs/Easley_ssrn-4814346.pdf).
  - A Substack analysis across three exchanges uses VPIN > 0.7 as "toxic" and finds clustering around large moves **[PRAC]** — [The Microstructure Lab](https://themicrostructurelab.substack.com/p/toxic-flow-segmentation-measuring).
- **Second-level microstructure** **[WP]**: order-flow imbalance is the top predictor of the 3-second mid-price return on Binance Futures, but taker back-tests were significant only for three small coins — [arXiv 2602.00776](https://arxiv.org/html/2602.00776v1) (from the earlier note).

### Inferences
**Formulas from kline fields (derived; [STD] where not in the docs).** Per bar: `V` = base volume, `B` = taker-buy base volume, `S = V − B`, `Q` = quote volume, `Qb` = taker-buy quote volume, `N` = number of trades.
- Taker buy ratio: `TBR = B/V`, in [0, 1].
- Signed imbalance: `TI = (B − S)/(B + S) = 2·TBR − 1`, in [−1, 1]. The earlier-note source recommends the relative rather than the absolute form.
- Cumulative volume delta: `CVD_t = Σ_{τ≤t} (B_τ − S_τ)`. For features use a windowed, normalised version: `nCVD_n = Σ_n (B − S) / Σ_n V`.
- CVD–price divergence over n bars: `sign(ΔC_n) ≠ sign(Σ_n(B − S))`. Or more usefully, the residual of regressing `r_n` on `nCVD_n`: price change "not explained" by flow.
- Dollar flow: `Qb − (Q − Qb)`.
- Average trade size: `Q/N`. Trade intensity: `N` relative to its own trailing mean, as a z-score of `ln N`.
- Kyle-lambda proxy (price impact per unit of signed flow): the OLS slope λ in `r_bar = a + λ·(Qb − (Q − Qb)) + e` over a rolling window. Higher λ means a thinner market.
- VPIN with exact classification:
  1. Choose a bucket size `Vb`, for example daily volume / 50.
  2. Fill buckets sequentially with 1-minute klines, splitting a bar across buckets pro rata.
  3. For each bucket τ, `OI_τ = |S_τ − B_τ|`.
  4. `VPIN = Σ_{τ=1..n} OI_τ / (n·Vb)`, for example n = 50.
  - Bulk volume classification is only needed when the taker split is missing: `B = V·Φ(ΔP/σ_ΔP)`.
  - Because Binance gives the true taker side, the classification critique (Andersen & Bondarenko) largely does not apply. The "toxicity ⇒ volatility" claim still needs in-house validation.

**Where order flow fits in the product:**
- Use VPIN, λ, trade intensity and |TI| as **volatility and confidence features**. For example, widen the "flat" band or lower confidence when toxicity is high.
- Treat extreme short-window TI as a **reversal/exhaustion flag** at 1–4 hours. This is consistent with the reversal-driven AUC in arXiv 2612.18797 and the taker-flow-conditioned reversal in arXiv 2608.21888.
- Do not use flow as a headline 12h or 7d direction reason without in-house IC evidence.
- The quarter-hour result implies that **prediction timestamps should avoid :00/:15/:30/:45 boundary artefacts** (for example, compute features on bars closed a few minutes after the boundary, consistently). It also implies that the time-of-day choice for the twice-daily run is a tested hyper-parameter (see §5 on multiple testing).

### Gaps
- I found no peer-reviewed study testing **kline taker-buy ratio or CVD** against 12h or daily spot returns across many coins.
- The Easley et al. 2024 crypto microstructure results and Kitvanitphasu et al. 2025 were not readable or verifiable here.
- The quarter-hour paper's exact horizon, effect size and cost analysis were not read in full (only the abstract and summaries).

---

## 4. Statistical/ML model formulas used to combine signals

### Takeaway
For **direction**, the defensible stack is regularised **logistic regression** (baseline) followed by **gradient-boosted trees**. For the cross-section (7d "which coin"), use a **Fama-MacBeth / linear factor** or rank model. Honest out-of-sample accuracy is about 52–55% daily, and ≤51.4% at 24h for BTC in the strictest test.

For **volatility** (confidence bands and position sizing, not direction), **HAR-RV beats GARCH** in several crypto studies. GARCH fits are fragile on BTC.

**HMM regimes** have one Bayesian study showing better one-step forecasts with 4 states (no cost test). AR/ARIMA and zero-shot foundation models do not beat naive baselines. I found no crypto out-of-sample evidence for **Kalman** trend filters.

### Cited Findings
- **Logistic regression and GBDT (direction):**
  - Daily multi-coin direction: 52.9–54.1% average accuracy, and 57.5–59.5% on the 10% most confident predictions **[PR]** — [Jaquart, Köpke & Weinhardt 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54).
  - At 1–60 minutes, RNNs and gradient-boosting classifiers were "best suited" **[PR]** — [Jaquart et al. 2021](https://publikationen.bibliothek.kit.edu/1000150665).
  - 20 learners × 25 features at the 24h BTC horizon: ≤51.4% OOS **[WP]** — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1).
  - After fixing leakage, complex ML no longer beat logistic regression (general, not crypto) **[PR]** — [Kapoor & Narayanan](https://arxiv.org/pdf/2207.07048) (all from the earlier modelling note).
- **Elastic-net forecast combination (CTREND)** **[PR]**: 28 technical signals combined via forecast combination with elastic net. 3.87%/week long-short, 2.35–2.90%/week net of costs — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747).
- **Fama-MacBeth cross-sectional regressions** are the standard test in the crypto anomaly papers above: Zhang & Li (IVOL, Amihud) and Özdamar et al. (weekly cross-sectional regressions) **[PR]** — [Zhang & Li 2020](https://ideas.repec.org/a/eee/riibaf/v54y2020ics0275531920301926.html); [Zhang & Li 2023](https://ideas.repec.org/a/wly/ijfiec/v28y2023i1p472-492.html); [Özdamar et al. 2021](https://repository.bilkent.edu.tr/items/78167f5c-d3e2-4f07-b4bc-5e8a3ed0b2c0/full).
- **AR / ARIMA and naive baselines:**
  - ARIMA was best for ETH in one study (61.17% accuracy), but a review warns that many models "lag", meaning they echo the previous price **[PR]** — [John et al., Forecasting 2024](https://www.mdpi.com/2571-9394/6/3/34).
  - "Naive models consistently outperform" ML/DL on BTC, ETH, LTC, BNB and XRP **[PR conf/WP]** — [arXiv 2502.09079](https://arxiv.org/abs/2502.09079).
  - Every time-series foundation-model family had higher 1h MAE than persistence on BTC, 2018–2025 **[WP]** — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609) (earlier note).
- **GARCH:**
  - Katsiampa found AR(1)-CGARCH(1,1) the best goodness of fit for BTC (data Jul 2010–Oct 2016) **[PR]** — [Economics Letters 158:3–6, 2017](https://ideas.repec.org/a/eee/ecolet/v158y2017icp3-6.html); [accepted manuscript](https://shura.shu.ac.uk/16526/1/Katsiampa-VolatilityEstimationforBitcoin%28AM%29.pdf) *(older)*.
  - A replication found partly different results and concluded the six GARCH-type models "seem not to be appropriate" for BTC returns **[PR]** — [Charles & Darné 2019](https://hal-audencia.archives-ouvertes.fr/hal-01941102v1) *(older)*.
- **HAR-RV:**
  - With a Model Confidence Set and rolling 399-day windows, **GARCH models are inferior to HAR** for 1-day-ahead BTC realised volatility. Best BTC relative error was 29.51% (sample 2018–2021) **[PR]** — [Aganin et al., HSE Economic Journal 2023](https://ej.hse.ru/article/view/29162); [IDEAS](https://ideas.repec.org/a/hig/ecohse/202313.html).
  - HARQ-F-J (HAR with realised quarticity, jumps and structural breaks) gave the best 1-day OOS volatility forecast. The linked file is an R&R manuscript; I did not verify the journal version **[WP/accepted manuscript]** — [Shen, Urquhart & Wang 2020](https://centaur.reading.ac.uk/87932/1/R%26R_Forecasting%20the%20Volatility%20of%20Bitcoin_complete.pdf).
  - HAR-based models reach R²_oos ≈ 0.77, while GARCH is often negative **[WP]** — [arXiv 2507.22409](https://arxiv.org/pdf/2507.22409).
  - Adding jumps and leverage to HAR improves BTC-futures RV forecasts **[PR]** — [Springer s40745-024-00517-4](https://link.springer.com/article/10.1007/s40745-024-00517-4).
  - Range-based estimators inside HAR for five major coins **[WP]** — [Univ. Vaasa thesis, Dec 2025](https://osuva.uwasa.fi/bitstreams/32b9c1cb-3d0a-46d5-8223-07e0f9be8f40/download).
- **Hidden Markov / regime models:**
  - 9 HMM variants and 3 single-regime models were compared out of sample on BTC, ETH and XRP. The **4-state non-homogeneous HMM** had the best one-step forecasts for all three, with significant gains over single-regime models.
  - The most frequent BTC state was a bear regime (negative mean, high volatility) **[WP→PR]** — [Koki, Leonardos & Piliouras, arXiv 2011.03741](https://arxiv.org/abs/2011.03741); a later review notes the published version — [Digital Finance 2023 review](https://link.springer.com/article/10.1007/s42521-023-00085-x).
  - Markov-switching models show volatility clustering, jumps and asymmetric transitions in BTC **[WP]** — [MPRA 90682](https://mpra.ub.uni-muenchen.de/90682/1/MPRA_paper_90682.pdf) *(older)*.
- **Kalman filter:** no crypto out-of-sample evidence found in this pass (see Gaps).

### Inferences
**Formulas [STD], written so they can be implemented directly.**
- **Logistic regression:** `p_t = P(r_{t→t+h} > c) = 1/(1 + exp(−(β0 + β'x_t)))`.
  - Fit by maximising `Σ[y log p + (1−y) log(1−p)] − λ(α‖β‖₁ + (1−α)‖β‖²/2)`, which is elastic net.
  - Set the threshold c to costs plus a flat band, for a 3-class {up, flat, down} setup via multinomial logit.
  - Coefficients on standardised features give direct "reason" weights.
- **Gradient-boosted trees** (LightGBM/XGBoost/CatBoost): `F_M(x) = F_0 + Σ_{m=1..M} ν·h_m(x)`. Each tree `h_m` is fit to the negative gradient of log-loss, `y − p_{m−1}(x)`.
  - Key regularisers: learning rate ν, depth, minimum leaf size, subsampling, early stopping on a *chronological* validation fold.
  - Use TreeSHAP for per-prediction reasons (see the earlier note).
- **Cross-sectional rank model / Fama-MacBeth (7d "which coin"):**
  1. Each week t, run the cross-section `r_{i,t+1} = a_t + b_t'·z_{i,t} + e_{i,t}`, where z are rank-normalised characteristics in [−0.5, 0.5].
  2. Average the slopes: `b̄ = (1/T)Σ b_t`, with `t(b̄) = b̄ / (sd(b_t)/√T)`. Use Newey-West standard errors when the holding period overlaps.
  3. The forecast is `ŝ_{i,t} = b̄'·z_{i,t}`. Rank coins by ŝ and report the top and bottom groups.
- **AR(p):** `r_t = c + Σ_{k=1..p} φ_k r_{t−k} + ε_t`. The Wu & Pinsky 12h sign-reversal is an AR(1)-type effect with φ₁ < 0 on session returns. It is a **baseline**, not a product model.
- **GARCH(1,1):** `r_t = μ + ε_t`, `ε_t = σ_t z_t`, `σ²_t = ω + α ε²_{t−1} + β σ²_{t−1}`, with `ω > 0`, `α, β ≥ 0`, `α + β < 1`. Use Student-t `z_t` for crypto fat tails. It predicts **volatility**, not direction.
- **HAR-RV** (Corsi-style, adapted to a 24/7 market):
  - `RV_d = Σ_{j} r²_{d,j}` over intraday returns, for example 288 five-minute or 24 one-hour Binance kline log returns.
  - `RV^(w)_d = (1/7)Σ_{k=0..6} RV_{d−k}`; `RV^(m)_d = (1/30)Σ_{k=0..29} RV_{d−k}`. Crypto trades 7 days, so use 7 and 30, not the equity 5 and 22.
  - `RV_{d+1} = β0 + β_d RV_d + β_w RV^(w)_d + β_m RV^(m)_d + ε`. Estimate by OLS, preferably on `log RV`.
  - For 12h, the same structure works on 12h RV blocks.
- **Range-based variance (only OHLC needed):**
  - Parkinson: `σ²_P = (ln(H/L))² / (4 ln 2)`.
  - Garman-Klass: `σ²_GK = 0.5(ln(H/L))² − (2 ln 2 − 1)(ln(C/O))²`.
  - These can replace RV when only daily or 12h bars are stored.
- **HMM:** K hidden states with transition matrix `A_ij = P(s_t = j | s_{t−1} = i)` and emissions `r_t | s_t = k ~ N(μ_k, σ²_k)`.
  - Fit by Baum-Welch (EM). Filter with the forward algorithm, `α_t(k) ∝ N(r_t; μ_k, σ_k)·Σ_i α_{t−1}(i)A_ik`.
  - Direction probability: `P(r_{t+1} > 0) = Σ_k [Σ_i α_t(i)A_ik]·Φ(μ_k/σ_k)`.
  - Use the filtered (not smoothed) state probabilities as **regime features** to avoid look-ahead. Smoothed probabilities use future data.
- **Kalman local-linear-trend:**
  - State `x_t = [level_t, slope_t]'`, `x_t = F x_{t−1} + w_t` with `F = [[1, 1], [0, 1]]`, `w ~ N(0, Q)`. Observation `y_t = ln C_t = [1, 0]·x_t + v_t`, `v ~ N(0, R)`.
  - Predict: `x̂⁻ = F x̂`, `P⁻ = F P F' + Q`. Update: `K = P⁻H'(H P⁻ H' + R)⁻¹`, `x̂ = x̂⁻ + K(y − H x̂⁻)`, `P = (I − K H)P⁻`.
  - Feature: `slope_t / sqrt(P_slope,t)`, a filtered trend t-stat. The Q/R ratio plays the role of the MA length, so tune it like a lookback (and count it as a trial in §5).
- **Recommended combination for this product:**
  - 12h per-coin direction: regularised logistic baseline, then GBDT on 1h-bar features, calibrated.
  - 7d: cross-sectional rank model (Fama-MacBeth slopes or LightGBM ranker) on CTREND-style trend features, MAX/IVOL/Amihud candidates and funding percentiles.
  - Volatility: HAR-RV supplies the denominator for "flat" bands, triple-barrier widths and confidence.
  - Regime context: HMM state probabilities and Fear & Greed level/percentile.

### Gaps
- No crypto study evaluating a **Kalman-filter trend** feature out of sample was found. The formula above is a standard local-linear-trend model.
- The HMM evidence is one research group and one-step-ahead. It does not test 12h/7d horizons or costs.
- No head-to-head of logistic regression vs GBDT on identical crypto 12h data was found.

---

## 5. Signal evaluation formulas the product should use

### Takeaway
Every candidate formula should pass a fixed protocol:
1. **Rank IC** (cross-section) or **hit rate versus a matched base rate** (per coin), with **block-bootstrap** confidence intervals because crypto returns and overlapping horizons are autocorrelated.
2. **Diebold-Mariano** versus a naive baseline.
3. **Brier / log-loss** for probabilities.
4. **Deflated Sharpe** for any back-test.
5. A **multiple-testing** correction across all formulas tried: Holm (family-wise error rate) or Benjamini-Hochberg (false discovery rate), plus the Harvey-Liu-Zhu **t > 3** hurdle.

The Wu & Pinsky 12h study is a worked crypto example of steps 1, 2 and 5 (bootstrap, Holm, SPA) killing an apparently significant pattern.

### Cited Findings
- **Information coefficient (IC):** the per-period correlation between factor values and subsequent returns. Spearman rank IC is preferred because it captures monotonic relations and is robust to outliers. Practitioner benchmarks for equity factors are about 0.05–0.15 **[PRAC]** — [Interactive Brokers Campus: IC with Alphalens](https://www.interactivebrokers.com/campus/ibkr-quant-news/real-factor-alpha-how-to-measure-it-with-information-coefficient-and-alphalens-in-python/); [Machine Learning for Algorithmic Trading excerpt](https://m.appbook.qq.com/read/1036697987/31).
- **Stationary block bootstrap** **[PR]**: resample blocks of random, geometrically distributed length so the pseudo-series stays stationary. Used for standard errors and confidence intervals of weakly dependent series — [Politis & Romano, JASA 89(428):1303–1313, 1994](https://gnosis.library.ucy.ac.cy/handle/7/57533) *(older)*. A crypto application: 5,000 replications, expected block 7 days, Holm-adjusted **[PR]** — [Wu & Pinsky 2026](https://www.mdpi.com/1911-8074/19/9/692).
- **Diebold-Mariano** **[PR]**:
  - A test of equal predictive accuracy of two forecasts. It allows non-quadratic loss and serially or contemporaneously correlated, non-Gaussian errors — [JBES 13(3):253–263, 1995](https://econpapers.repec.org/RePEc:bes:jnlbes:v:13:y:1995:i:3:p:253-63); [NBER t0169](https://nber.org/papers/t0169) *(older)*.
  - Diebold's own caution: the test was designed for comparing **forecasts**, not **models** **[WP]** — [NBER w18391](https://www.nber.org/papers/w18391).
- **Brier score / log loss** are strictly proper scoring rules. A lower Brier does not necessarily mean better calibration **[DOC]** — [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html) (earlier note).
- **Deflated Sharpe Ratio (DSR)** **[PR]**: corrects the Sharpe ratio for selection bias across many trials and for non-normal returns — [Bailey & López de Prado, SSRN 2460551](https://papers.ssrn.com/abstract=2460551) *(older)*. The Probability of Backtest Overfitting (PBO, via CSCV) is in [SSRN 2326253](https://papers.ssrn.com/abstract=2326253) *(older)*.
- **Harvey, Liu & Zhu** **[PR]**: given hundreds of factors tested, the usual t > 2.0 is too lenient. A new factor should clear **t > 3.0**, and "most claimed research findings in financial economics are likely false" — [RFS 29(1):5–68, 2016](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html); [NBER w20592](https://nber.org/papers/w20592). The same logic applied to back-test Sharpe ratios ("haircut Sharpe") **[PR]** — [Harvey & Liu, Backtesting](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF).
- **Benjamini-Hochberg** **[PR]**: controls the expected proportion of false rejections (FDR) and is proven for independent tests. Benjamini-Yekutieli extends it to dependent tests — [JRSS-B 57(1):289–300, 1995](https://academic.oup.com/jrsssb/article/57/1/289/7035855); [Wikipedia: FDR](https://en.wikipedia.org/wiki/False_discovery_rate) *(older)*.
- **Holm** **[PR]**: a sequentially rejective Bonferroni procedure that controls the family-wise error rate — Scand. J. Statistics 6:65–70, 1979, per [Wikipedia: Holm–Bonferroni](https://en.wikipedia.org/wiki/Holm%E2%80%93Bonferroni_method) *(older)*.
- **Reality Check / SPA:** White's Reality Check and Hansen's SPA test the best of many rules against a benchmark **[PR]** — [Sullivan, Timmermann & White 1999](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691) (earlier note). In crypto, SPA did not reject "no superior rule" for 12h session rules (p = 0.656–0.996) **[PR]** — [Wu & Pinsky 2026](https://www.mdpi.com/1911-8074/19/9/692).

### Inferences
**Formulas [STD], unless a source is given above.**
- **Rank IC:** `IC_t = SpearmanCorr( score_{i,t}, r_{i,t→t+h} )` across coins i. Then `ICIR = mean(IC)/sd(IC)`, and `t = mean(IC)/(sd(IC)/√T)`.
  - When h exceeds the rebalance step (for example a 7d horizon evaluated daily), use Newey-West with lag h−1, or block-bootstrap the IC series.
  - The fundamental law (Grinold & Kahn) gives `IR ≈ IC·√(breadth)`, so a small IC across many coins and twice-daily bets can still matter. This is a textbook relation; costs reduce it.
- **Hit rate against the right base rate.** Per coin, `hit = (1/N)Σ 1[sign(pred) = sign(r)]`.
  - The naive null is not 50%. For a predictor that calls "up" with frequency q when the up base rate is π, the random-match null is `p0 = π·q + (1−π)(1−q)`.
  - z-test: `z = (hit − p0)/sqrt(p0(1−p0)/N)` for independent calls. Otherwise bootstrap the paired series with the stationary bootstrap.
  - Also report **balanced accuracy** `(TPR + TNR)/2` and **AUC**.
- **Sample size needed.** Detecting 52% against 50% (two-sided α = 0.05, power 0.8) needs `N ≈ (1.96 + 0.84)²·0.25 / 0.02² ≈ 4,900` *independent* calls.
  - Twice-daily on one coin gives about 730 calls a year, so roughly 6.7 years for one coin.
  - Cross-coin calls are highly correlated through BTC, so they add far less than N×coins.
  - Hence: pool via cross-sectional IC, and do not claim per-coin skill from months of data.
- **Diebold-Mariano:**
  - `d_t = L(e¹_t) − L(e²_t)`, using log-loss, Brier or squared error.
  - `DM = d̄ / sqrt( (γ̂_0 + 2Σ_{k=1}^{h−1} γ̂_k)/T )`, where `γ̂_k` is the autocovariance of d. It is ~N(0,1) under the null.
  - Small-sample (Harvey-Leybourne-Newbold) factor: `DM* = DM·sqrt( (T + 1 − 2h + h(h−1)/T)/T )`, compared against t(T−1).
  - Baselines: persistence / always-majority-class, buy-and-hold, and simple 1–4-week momentum.
- **Probability scores:**
  - `Brier = (1/N)Σ (p_i − o_i)²`.
  - Brier skill score versus climatology: `BSS = 1 − Brier/(ō(1−ō))`, where ō is the realised up-rate. BSS > 0 means better than always forecasting the base rate.
  - `LogLoss = −(1/N)Σ[o log p + (1−o) log(1−p)]`.
  - Reliability diagram: observed up-rate per probability bin (earlier note).
- **Deflated Sharpe Ratio (Bailey & López de Prado 2014)**, with `SR̂` the per-period (non-annualised) Sharpe of the selected strategy, T the number of returns, γ̂3 the skewness and γ̂4 the kurtosis (not excess):
  - `PSR(SR*) = Φ( (SR̂ − SR*)·sqrt(T − 1) / sqrt(1 − γ̂3·SR̂ + ((γ̂4 − 1)/4)·SR̂²) )`.
  - `SR0 = sqrt(Var[SR̂_n])·( (1 − γ)·Φ⁻¹(1 − 1/N) + γ·Φ⁻¹(1 − 1/(N·e)) )`, where N = number of independent trials, Var[SR̂_n] = the variance of Sharpe across trials, and γ ≈ 0.5772 (Euler-Mascheroni).
  - `DSR = PSR(SR0)`. Require DSR > 0.95.
  - This needs a **complete trial log**: every formula, parameter and start hour tried.
- **Multiple-testing corrections** across M candidate formulas, each with p-value p_k:
  - Bonferroni: reject if `p_k ≤ α/M`.
  - **Holm:** sort ascending `p_(1) ≤ … ≤ p_(M)`. Reject `p_(k)` while `p_(k) ≤ α/(M − k + 1)`, and stop at the first failure.
  - **Benjamini-Hochberg:** find the largest k with `p_(k) ≤ k·α/M` and reject 1..k. For correlated indicators, use **Benjamini-Yekutieli** (replace α with `α/Σ_{j=1..M} 1/j`).
  - HLZ practical rule: a new formula's IC or Fama-MacBeth t-stat must exceed **3.0**.
  - Suggested policy: Holm for anything shown to users as a "reason", BH/BY for screening the research pool.
- **Counting trials.** Choosing the twice-daily run times is itself a search; Wu & Pinsky searched 12 start hours. The chosen schedule therefore enters the trial count (M, N) for DSR, Holm and SPA.

### Gaps
- No crypto-specific source was found on typical cross-sectional rank-IC levels for 12h or 7d horizons. The 0.05–0.15 benchmark is an equity practitioner heuristic.
- The DSR and Harvey-Leybourne-Newbold formulas are written from the standard references and were not re-fetched (the SSRN and JBES full texts were not opened). Verify constants before coding.

---

## 6. Position and sizing formulas often confused with prediction

### Takeaway
**Kelly**, **volatility targeting** and **ATR/Chandelier stops** take a forecast (or a volatility estimate) as **input**. They decide *how much* or *when to exit*, never *which direction*.
- Kelly needs a calibrated probability and a payoff ratio.
- Vol targeting scales exposure by inverse forecast volatility.
- Stops set exit levels.

They belong in the product's risk-display layer, labelled as risk tools, never as reasons for an up or down call. This is requirements research, not trading advice.

### Cited Findings
- **Kelly criterion** **[PR]**: a gambler with information about outcomes can grow capital at a rate equal to the channel's information rate. The maximised growth rate equals Shannon's transmission rate — [Kelly 1956 (reproduced PDF)](https://homepage.sns.it/marmi/esameIUE/kelly.pdf); [Nokia Bell Labs record](https://nokia.com/bell-labs/publications-and-media/publications/a-new-interpretation-of-information-rate) *(older)*.
- **Volatility-managed portfolios** **[PR]**:
  - Scaling monthly factor returns by the **inverse of prior-month realised variance** reduces risk when variance was recently high. Applied to market, value, momentum and other factors, and to the currency carry trade — [Moreira & Muir, JF 72(4):1611–1644, 2017](https://econpapers.repec.org/RePEc:nbr:nberwo:22208); [NBER w22208](https://www.nber.org/papers/w22208) *(older)*.
  - Applying volatility scaling to bitcoin raised the Sharpe ratio by "around 40 Sharpe points … irrespective of the … half-life" of the volatility estimate (Harvey et al. 2018 methodology) **[IND]** — [Man Group: Crypto – too hot to handle?](https://www.man.com/insights/crypto-too-hot-to-handle).
  - A blog claims volatility-managed crypto portfolios had more than 3× the Sharpe of equal weight on a small sample **[PRAC]** — [Medium/Coinmonks](https://medium.com/coinmonks/whats-vol-got-to-do-with-it-886b57c2d762).
- **ATR and Chandelier exit** **[PRAC]**:
  - ATR definition: see the earlier note — [StockCharts ATR](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/average-true-range-atr-and-average-true-range-percent-atrp).
  - Chandelier exit: a volatility-based trailing stop from the highest high (long) or lowest low (short) minus or plus a multiple of ATR — [StockCharts: Chandelier Exit](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/chandelier-exit).

### Inferences
**Formulas [STD].**
- **Kelly, binary bet:** `f* = p − (1 − p)/b`, where p is the calibrated win probability and b is the net odds (average win ÷ average loss).
  - Continuous, single asset: `f* ≈ (μ − r_f)/σ²`. Multi-asset: `f* = Σ⁻¹(μ − r_f)`.
  - Practitioners use fractional Kelly (for example ½), because f* is very sensitive to errors in p and μ.
  - With honest crypto accuracies of p ≈ 0.52–0.55 and b ≈ 1, f* is only 0.04–0.10, *before* costs and estimation error. This is a useful sanity check for any UI that shows "suggested allocation".
- **Volatility targeting:** `w_t = min(L_max, σ_target / σ̂_{t+1|t})`, with `σ̂` from HAR-RV or EWMA (§4). Moreira-Muir use `w_t = c / σ̂²_t` (variance) instead.
  - It changes risk-adjusted returns because volatility and future returns are weakly related. It says nothing about the sign of the next return.
- **ATR stops:** `Stop_long = Entry − k·ATR_n`. `Chandelier_long = HH_22 − 3·ATR_22`; `Chandelier_short = LL_22 + 3·ATR_22`. These are StockCharts' default parameters as commonly cited; verify on the page.
  - The same ATR multiple can define **triple-barrier label** widths (see the earlier modelling note). That is a legitimate *labelling* use, not a forecast.
- **Product implication:** the "reason" for a prediction must come from §1–§4 features with §5 evidence. Kelly fraction, vol-target weight and stop distance can be shown as "risk context" with a clear "not a prediction" label. In the UK/EU, showing personal sizing may move the product toward regulated advice (earlier modelling note, Q9).

### Gaps
- No peer-reviewed crypto-specific study of volatility-managed portfolios was retrieved. The Man Group figure is industry research and the Medium post is anecdotal.
- No crypto evidence on Kelly-sized versus fixed-fraction performance was found.
