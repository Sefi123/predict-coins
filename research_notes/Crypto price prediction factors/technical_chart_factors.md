# Technical / Chart (Price-and-Volume) Factors for Crypto Direction Prediction

Research date: 30 Dec 2026. Evidence labels used on every item: **[PR]** peer-reviewed journal; **[WP]** working paper / arXiv preprint (not peer reviewed); **[IND]** industry research (vendor); **[DOC]** official API or pricing documentation; **[PRAC]** practitioner reference or belief (no predictive evidence implied). Sample periods are given so older findings can be dated. None of this is investment advice. It is requirements research for building a model.

## 1. Which indicators matter, and how is each one calculated?

### Takeaway
The indicators that hold up in crypto all measure **trend or momentum**: where price sits relative to its moving averages, RSI, stochastic %K, CCI and MACD, using lookbacks of 1 to 4 weeks. In the largest peer-reviewed test, coins with *high* RSI and stochastic readings went on to outperform. So in cross-sectional crypto data these oscillators behave as momentum signals, not "overbought, about to fall" signals. Volume-average and volatility indicators were mostly not significant on their own.

### Cited Findings
**Trend (moving averages, crossovers, ADX)**
- SMA(n) = average of the last n closes. The JFQA trend-factor study uses 3-, 5-, 10-, 20-, 50-, 100- and 200-day SMAs, each scaled by the current close (SMA/P) so the signal is stationary and comparable across coins **[PR]** — [Fieberg, Liedtke, Poddig, Walker & Zaremba, JFQA 60(7), 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Results from the same paper (value-weighted quintile sorts, weekly rebalancing, Apr 2015–May 2022, 3,244 coins). Coins trading well *above* their 20-day SMA outperformed. The 20-day SMA/P high-minus-low spread was −3.13%/week (t = −3.80). The 5-day was −2.90%/week (t = −3.35) and the 50-day −2.49%/week. The 3-day (−0.89, t = −1.11), 100-day (−0.96) and 200-day (+0.04, t = 0.05) were **not** significant **[PR]** — [Fieberg et al. 2025, Table 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Detzel, Liu, Strauss, Zhou & Zhu report that "ratios of prices to their moving averages forecast daily Bitcoin returns in and out of sample". Strategies built on these ratios beat buy-and-hold on alpha and Sharpe ratio. The working-paper version used 5-, 10-, 20-, 50- and 100-day MAs **[PR]** — [Financial Management 50(1):107–137, 2021, abstract](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html); MA lengths per [search summary of 2018 WP](https://econbiz.de/Record/learning-and-predictability-via-technical-analysis-evidence-from-bitcoin-and-stocks-with-hard-to-value-fundamentals-detzel-andrew/10012191207)
- MACD = EMA(12) − EMA(26) of daily closes, expressed as a percentage of the fast EMA (which makes it equivalent to the PPO). Signal line = EMA(9) of MACD. Cross-sectionally, MACD high-minus-low earned 2.16%/week (t = 2.50). This becomes insignificant after controlling for the Liu-Tsyvinski-Wu factors (0.85, t = 1.17), meaning it overlaps with ordinary momentum **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- ADX (Wilder, 14 periods), step by step:
  - +DM = H_t − H_{t−1} if that is greater than L_{t−1} − L_t and positive, else 0. −DM is the mirror image.
  - Smooth TR, +DM and −DM with Wilder's method. +DI = 100·sm(+DM)/sm(TR), and likewise for −DI.
  - DX = 100·|+DI − −DI| / (+DI + −DI). ADX = Wilder average of DX.
  - Wilder's reading: ADX > 25 = strong trend, < 20 = no trend. Direction comes from comparing +DI with −DI.
  - About 150 bars are needed before values stabilise **[PRAC]** — [StockCharts ChartSchool: ADX](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/average-directional-index-adx)
- An EMA crossover (6/95-day, grid-searched) and MACD(17/21/15) with an ADX(13) > 25 filter were tested on BTC out of sample from 10 Jan to 31 Dec 2024. They returned 26.07% and 35.45%, against 42.51% for buy-and-hold. Both trailed buy-and-hold after a 0.1% fee. No significance tests were reported **[WP]** — [Islas Anguiano & García-Medina, arXiv 2511.00665, Nov 2025](https://arxiv.org/html/2511.00665v1)

**Momentum oscillators (RSI, stochastic, ROC, CCI)**
- RSI is built from the ratio of average gains to average losses over the preceding 14 days. Stochastic %K places the current price within its 14-day range, and %D is a 3-day MA of %K. StochRSI is (RSI − min RSI over 14 days) / range of RSI. CCI compares the current price's average deviation to a moving average **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Cross-sectional results, all as weekly high-minus-low spreads:
  - RSI: +3.52%/week (t = 5.41), with an LTW-adjusted alpha of 2.09% (t = 3.87).
  - Stochastic %K: +3.96% (t = 5.73). %D: +2.89% (t = 4.06).
  - CCI: +3.80% (t = 5.03).
  - StochRSI: +1.30% (t = 1.78), not significant.
  - High readings predicted *higher* returns, which is momentum behaviour, not mean reversion **[PR]** — [Fieberg et al. 2025, Table 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Rate of change / past return (momentum) is defined as r(t−k → t). Liu-Tsyvinski-Wu test 1-, 2-, 3-, 4-, 8-, 16-, 50- and 100-week lookbacks **[PR]** — [Liu, Tsyvinski & Wu, J. Finance 77(2), 2022 (NBER WP 25882 text)](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)

**Volatility (Bollinger, ATR, realized volatility)**
- Bollinger bands: middle = 20-day SMA, upper/lower = middle ± 2 standard deviations of closes. Bandwidth = (upper − lower)/middle; a small bandwidth means low volatility. In CTREND's variable-importance analysis the price-scaled middle band (boll_mid), CCI and MACD scored highest **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- True Range = max(H − L, |H − C_{t−1}|, |L − C_{t−1}|). ATR(14) = [(prior ATR × 13) + TR]/14, seeded with the average of the first 14 TRs. ATR% = ATR/close × 100 **[PRAC]** — [StockCharts ChartSchool: ATR](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/average-true-range-atr-and-average-true-range-percent-atrp)
- Realized volatility (RETVOL) = standard deviation of daily returns in the formation week. LTW also define skewness, kurtosis, MAXRET (largest daily return), beta, idiosyncratic volatility and Amihud illiquidity **[PR]** — [LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)

**Volume (OBV, VWAP, volume averages, money flow)**
- OBV: add the bar's volume if the close is up, subtract it if down, leave unchanged if flat. Practitioners claim rising OBV or OBV divergences come before price moves (Granville's theory that "volume precedes price") **[PRAC]** — [StockCharts ChartSchool: OBV](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/on-balance-volume-obv)
- VWAP = Σ(typical price × volume)/Σ volume, where typical price = (H+L+C)/3, reset each session. It is used as an intraday trend and value reference **[PRAC]** — [StockCharts ChartSchool: VWAP](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/volume-weighted-average-price-vwap)
- Volume SMAs (3–200 days of dollar volume, divided by current volume), volume MACD and Chaikin money flow were tested cross-sectionally. Most high-minus-low spreads were insignificant: Chaikin +1.12%/week (t = 1.68), 3-day volume SMA −0.21 (t = −0.34). Volume MACD was 2.01 (t = 2.38) but lost significance after the LTW factors **[PR]** — [Fieberg et al. 2025, Table 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Low dollar volume (PRCVOL) predicted higher returns: −3.2%/week high-minus-low, t = −2.02. This is mostly a size effect and is absorbed by the size factor **[PR]** — [LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)

**Support/resistance, chart patterns, multiple timeframes**
- Corbet et al. tested "trading range break-out" rules (support/resistance) and moving-average oscillators on high-frequency BTC data. They found "significant support for the moving average strategies". A variable-length MA did best, with buy signals beating sell signals **[PR]** — [Corbet, Eraslan, Lucey & Sensoy, Finance Research Letters 31:32–37, 2019](https://econpapers.repec.org/RePEc:eee:finlet:v:31:y:2019:i:c:p:32-37)
- Chart patterns: Rink studied Mt.Gox trades (more than 1.4M trades by more than 45k traders, Apr 2011–Sep 2013). Buy signals from five algorithmically detected chart patterns coincided with abnormal volume up more than 53%. Trades placed during signal periods earned higher returns. The paper frames this as evidence from an early, less efficient market **[PR]** — [Rink, Financial Innovation 11, 2025](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)

### Inferences
- Engineer MA features as **ratios** (P/SMA, or SMA/P), not raw crossovers. The ratio form is what the strongest crypto evidence uses (Detzel et al.; Fieberg et al.; the log-MA ratio in Wei et al., see Q3).
- Treat RSI, stochastic and CCI as **trend-strength features**, not contrarian triggers. A product rule like "RSI > 70 ⇒ predict down" contradicts the cross-sectional evidence above.
- Formulas not sourced above, all standard conventions: EMA_t = α·P_t + (1−α)·EMA_{t−1} with α = 2/(n+1); RSI = 100 − 100/(1+RS); ROC = (P_t/P_{t−n} − 1)·100. A volume spike is best defined as a z-score of log volume against its own trailing 20–30-bar mean. That last definition is a design suggestion, not a tested factor.

### Gaps
- I found no peer-reviewed crypto study that tests **classical named chart patterns** (head-and-shoulders, triangles, flags) out of sample on modern (post-2017) data. Rink 2025 uses 2011–2013 data, and its abstract does not name the five patterns.
- I found no academic evidence on **multi-timeframe confirmation** (for example, requiring daily and 4-hour trends to agree). It should be treated as practitioner belief until it is backtested.
- I found no crypto-specific evidence on **volume profile** or **OBV** alone as predictors. In the JFQA tests the volume-type indicators (volume SMAs, Chaikin) were weak.

## 2. What does academic research say about predicting crypto returns from past prices?

### Takeaway
The core findings come from top peer-reviewed journals:
- **Short-horizon momentum (1–4 weeks)** works both across coins and over time for BTC, ETH and XRP.
- It **reverses after roughly a month**, and the reversal is driven by past losers.
- **Daily reversal** shows up in illiquid coins, while the largest coins show daily momentum.
- Momentum at 8 weeks and longer is not significant.

### Cited Findings
- **Liu, Tsyvinski & Wu (J. Finance 2022)** **[PR]**:
  - Sample: 1,707 coins from CoinMarketCap with market cap above $1M, 2014–2018. Coins passing the filters grew from 109 in 2014 to 1,583 in 2018.
  - Weekly long-short momentum returns: 1-week 2.7%, 2-week 3.3%, 3-week 4.1%, 4-week 2.5%.
  - Size (small minus large) earned about 3–4%/week.
  - A 3-factor model (market, size, momentum) prices all nine significant strategies.
  - **Not significant:** 8-, 16-, 50- and 100-week momentum, beta, idiosyncratic volatility, return volatility, skewness, kurtosis, maximum daily return, Amihud illiquidity and age.
  - Momentum was concentrated in the larger coins: 4.2%/week (significant) above median size versus 0.6%/week (insignificant) below.
  - Results were virtually unchanged when strategies shorted Bitcoin instead of the loser quintile.
  - Source: [LTW WP text](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf); [J. Finance 77(2):1133–1177 record](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177)
- **Liu & Tsyvinski (RFS 2021)**: a "strong time-series momentum effect" at daily and weekly frequencies for Bitcoin, Ethereum and Ripple. Proxies for investor attention also strongly forecast returns. Crypto returns are exposed to crypto network factors but not to production factors or standard stock-market factors **[PR]** — [RFS 34(6):2689–2727 record](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html); [search summary of NBER w24877](https://nber.org/papers/w24877)
- **Fieberg et al. (JFQA 2025)**, the "CTREND" factor **[PR]**:
  - Method: 28 technical signals (oscillators, MAs, volume and volatility indicators) combined by machine learning (forecast combination with elastic net) into one trend signal.
  - Data: 3,244 coins, Apr 2015–May 2022.
  - Results: the long-short portfolio earned **3.87%/week** and beat the LTW momentum factor (CMOM), which it renders insignificant. It still earned 3.26%/week in the most recent years.
  - Net of 30/40 bp costs it earned 2.90%/week (t = 3.89) to 2.35%/week (t = 3.16), depending on the assumed cost rate. The break-even cost was 1.41%.
  - Restricted to the largest 100 coins it still earned 1.90–2.45%/week. Abnormal returns persist for holding periods up to 4 weeks.
  - Source: [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- **Dobrynskaya (J. Alternative Investments 2023)**: about 2,000 coins, 2014–2020. Cross-sectional momentum holds up to 2–4 weeks, then a significant reversal sets in beyond about 1 month, driven mainly by past losers. The switch happens much faster than in equities. The momentum effect peaks with 2-week formation, holding and rebalancing periods **[PR]** — [HSE record](https://publications.hse.ru/en/articles/811744977); [HSE news summary](https://www.hse.ru/en/news/research/559533243.html)
- **Bianchi & Babiak (IRFA 2021)**: more than 3,600 coins, daily data. Coins with low prior-day returns significantly outperform coins with high prior-day returns (daily reversal). The effect comes from illiquidity: "the handful of largest and most tradeable coins" show **daily momentum** instead **[PR]** — [Int. Review of Financial Analysis 78, 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)
- **Bianchi, Babiak & Dickerson (J. Banking & Finance 2022)**: pairs traded against USD on several centralised exchanges, Mar 2017–Mar 2022. Short-term reversal returns, read as the reward for providing liquidity, are concentrated in pairs with lower market activity **[PR]** — [JBF 142, 106547](https://econpapers.repec.org/RePEc:eee:jbfina:v:142:y:2022:i:c:s0378426622001418)
- **Han, Kang & Ryu (WP)**: under realistic implementation assumptions, the evidence for time-series momentum is strong but the evidence for cross-sectional momentum is weak. The LTW 3-factor model cannot explain time-series momentum. Coins "tend to move in tandem following the movement of Bitcoin" **[WP]** — [AUT conference PDF (abstract seen via search; full text returned 403)](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)
- **Contrary evidence:** Grobys & Sapkota (143 coins, 2014–2018) found no strong evidence of time-series momentum, and some strategies had negative payoffs. A 2025 follow-up found momentum returns after July 2020 negative and statistically insignificant **[PR]** — [Economics Letters 180:6–10, 2019](https://ideas.repec.org/a/eee/ecolet/v180y2019icp6-10.html); [Springer 2025 follow-up (search snippet)](https://link.springer.com/article/10.1007/s11408-025-00474-9)
- **Technical trading rules on BTC and majors:**
  - Hudson & Urquhart tested almost 15,000 rules (14,919 per a later review) from five rule classes on two Bitcoin markets plus three other coins (LTC, XRP, ETH). They report significant predictability and profitability that survives several multiple-hypothesis procedures, with higher risk-adjusted returns than buy-and-hold **[PR]** — [Annals of Operations Research 297:191–220, 2021](https://ideas.repec.org/a/spr/annopr/v297y2021i1d10.1007_s10479-019-03357-1.html)
  - Detzel et al. 2021 (Q1) and Corbet et al. 2019 (Q1) support MA-based rules **[PR]**.

### Inferences
- These are the horizons with academic support for a model that predicts direction over days to weeks:
  - 1-day: reversal for illiquid coins, momentum for the large caps.
  - 1–4 weeks: momentum or trend.
  - More than 4–6 weeks: reversal or nothing.
  The model should let the sign of a feature depend on liquidity and horizon. It should not hard-code a single sign.
- Much of the strongest evidence is **cross-sectional**: it ranks coins against each other. For a product that answers "which coin will go up", relative ranking such as "top quintile on trend score" is closer to what has actually been tested than absolute up/down calls on a single coin.
- Several samples end in 2018–2022. Fieberg et al. show some decline over time, and the post-2020 follow-up to Grobys & Sapkota finds momentum insignificant. Effects should be re-estimated on 2023–2026 data before anyone relies on them.

### Gaps
- I could not retrieve exact time-series momentum coefficients from Liu & Tsyvinski (RFS full text paywalled; NBER returned 403).
- I could not verify Han, Kang & Ryu's sample period, cost assumptions or numbers.
- I found no peer-reviewed study that covers 2023–2026, the period after the spot ETFs launched, specifically for momentum or reversal.

## 3. Which signals have shown robust out-of-sample value, and which are folklore? (data-snooping)

### Takeaway
Two kinds of signal hold up best under data-snooping corrections: **short-lookback price-to-moving-average ratios** and **aggregated trend/momentum composites**. Most of the thousands of individual rules do not survive out of sample. Classical chart patterns, multi-timeframe "confirmation" and volume-profile levels have little or no modern out-of-sample evidence in crypto.

### Cited Findings
- Sullivan, Timmermann & White introduced White's Reality Check bootstrap to correct for data-snooping across a universe of technical rules, using 100 years of DJIA data. Later work, cited in that literature, finds technical rules lost predictive power for major US indices after the mid-1980s. Hansen (2005) improved the test with the Superior Predictive Ability (SPA) test **[PR]** — [J. Finance 54(5):1647–1691, 1999](https://econpapers.repec.org/RePEc:bla:jfinan:v:54:y:1999:i:5:p:1647-1691)
- **Wei, Kyriakou, Sermpinis & Stasinakis (IJFE 2024)** **[PR]**:
  - Universe: 12 coins (BTC, ETH, XRP, DASH, ADA, AVAX, BNB, DOGE, DOT, LTC, LUNA, SOL); 7,846 technical rules, 5 log-MA ratios and 59 fundamental factors.
  - Method: Lucky Factors and Hansen SPA tests, with Binance average transaction costs.
  - Samples: in-sample windows start 8 Aug 2015; out-of-sample windows run to 5 Mar 2022.
  - Finding: only a small set of rules (mostly MAs and filter rules) are genuinely predictive in sample. Only the **short-term log moving-average ratio** and the **Hashrate Index** show genuine in-sample *and* out-of-sample profitability. The authors say the findings "question the value of both technical and fundamental analysis on cryptocurrencies".
  - Source: [Wei et al., Int. J. Finance & Economics 29(4):4073–4104](https://eprints.gla.ac.uk/302711/1/302711.pdf)
- Detzel et al.: price/MA ratios forecast daily BTC returns "in and out of sample" **[PR]** — [Financial Management 2021](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html)
- Fieberg et al.: combining many signals by forecast combination shrinks each slope, which they say is "less likely to be subject to overfitting". They report a robustness analysis of "nonstandard errors" across methodological choices **[PR]** — [JFQA 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- Hudson & Urquhart report that predictability survives multiple-hypothesis (family-wise error rate and false discovery rate) corrections **[PR]** — [Annals OR 2021](https://ideas.repec.org/a/spr/annopr/v297y2021i1d10.1007_s10479-019-03357-1.html). A secondary search summary claimed this study finds **no out-of-sample predictability for Bitcoin**, while predictability remained in other coins. I could not verify this against the full text (paywall / 403): [search result pointing to Springer page](https://link.springer.com/article/10.1007/s10479-019-03357-1)
- In a 2024 out-of-sample BTC test, simple EMA-crossover and MACD+ADX rules underperformed buy-and-hold **[WP]** — [arXiv 2511.00665](https://arxiv.org/html/2511.00665v1)
- At 15-minute horizons, directional mean reversion appeared in 90% of 183 Binance pairs, against 2.7% of 187 US stocks and ETFs, strictly out of sample and in every coin-year since 2021. But the gross edge peaks near **1.3 bp per trade against a 5 bp round-trip cost**, so it is detectable but not tradeable. The AUC gain is only about 2–3 points **[WP]** — [Kitron & Wengrowicz, arXiv 2608.21888, Aug 2026](https://arxiv.org/pdf/2608.21888)

### Inferences
- Robust enough to use as core features (evidence-weighted):
  - P/SMA ratios with lookbacks of 5–50 days.
  - 1–4-week past returns (momentum).
  - RSI, stochastic and CCI read as trend strength.
  - A combined trend composite.
  - Daily reversal, but only for illiquid coins.
- Weak or folklore, so not to be used as standalone reasons in user-facing explanations:
  - Named chart patterns.
  - Fixed RSI 30/70 contrarian thresholds.
  - Long (200-day) MA "golden/death cross" taken alone. The 200-day SMA/P is insignificant cross-sectionally.
  - OBV divergences.
  - Multi-timeframe confirmation.
- The product's own validation should copy the literature's safeguards: walk-forward out-of-sample testing, transaction costs (about 10–40 bp per side), a correction for the number of rules or features tried (SPA or Reality Check style), and liquidity filters (for example, the top 100 coins).

### Gaps
- I found no study that tests the specific "explanations" a retail product would show (such as "bullish MACD crossover on the 4h chart") as point-in-time directional forecasts with calibrated probabilities.
- The exact out-of-sample BTC result in Hudson & Urquhart is unverified (see above).

## 4. How do these signals differ between BTC/ETH and small-cap altcoins?

### Takeaway
Momentum and trend effects are **stronger and more tradeable in large, liquid coins**. Reversal and "size" effects live in illiquid small caps. Small caps have inflated volume, wash trading and pump-and-dump activity, so their volume-based signals are unreliable unless volume is sourced from trusted venues.

### Cited Findings
- LTW momentum earned 4.2%/week (significant) for above-median-size coins and 0.6%/week (insignificant) below median **[PR]** — [LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)
- Daily reversal comes from illiquidity. The largest, most tradeable coins show daily momentum **[PR]** — [Bianchi & Babiak, IRFA 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html). Reversal (liquidity-provision) returns are concentrated in pairs with lower activity **[PR]** — [Bianchi, Babiak & Dickerson, JBF 2022](https://econpapers.repec.org/RePEc:eee:jbfina:v:142:y:2022:i:c:s0378426622001418)
- The CTREND signal "is ubiquitous in even the largest and most liquid coins". Its top-100-only version earns 1.90–2.45%/week **[PR]** — [Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)
- **Wash trading** (Cong, Li, Tang & Yang, Management Science 69(11), 2023) **[PR]**:
  - Systematic statistical and behavioural tests on 29 exchanges.
  - Wash trading on unregulated exchanges averaged **over 70% of reported volume**; none was found on regulated exchanges.
  - The co-author's estimate is over $1 trillion a month in fake volume.
  - Source: [NBER w30783](https://nber.org/papers/w30783); [Cornell summary](https://business.cornell.edu/news/2021/04/27/cryptocurrency/)
- Bitwise's March 2019 SEC presentation estimated that about 95% of reported BTC spot volume was fake and that only about 10 exchanges reported real volume. Critics (Nomics) say the result was over-extrapolated beyond BTC. This is **2019 data and dated** **[IND]** — [The Block, 2019](https://theblock.co/news/ecosystems/2019-03-22-bitwise-nearly-95-of-reported-bitcoin-trading-volume-are-artificially-created-by-unregulated-exchanges-16958); [SEC comment file](https://sec.gov/comments/sr-nysearca-2019-01/srnysearca201901-183710.htm); [CoinDesk on criticism](https://www.coindesk.com/markets/2019/05/01/digging-deeper-on-crypto-exchange-data-and-transparency/)
- Kaiko dropped 2% order-book depth (still shown by CoinGecko/CMC) because it is "more frequently gamed" by artificial volume **[IND]** — [Kaiko: Understanding CEX liquidity data](https://www.kaiko.com/resources/understanding-centralized-exchange-liquidity-data)
- **Pump-and-dump schemes** **[WP/PR]** (2018–2019 data, dated):
  - About 952 pumps on Discord and 2,469 on Telegram were identified over six months in 2018.
  - The organisers' returns from obscured pumps declined over time.
  - Sources: [Hamrick et al., SSRN 3303365](https://discovery.ucl.ac.uk/10133232/1/SSRN-id3303365%20%281%29.pdf); predictable pump targets could yield returns of up to about 60–80% in simulated strategies, per [Xu & Livshits, arXiv 1811.10109](https://arxiv.org/pdf/1811.10109) (figures from search snippets)
- Kaiko reports that just 8 exchanges account for more than 90% of global market depth **[IND]** — [Kaiko research (search summary)](https://research.kaiko.com/insights/centralized-exchange-liquidity)

### Inferences
- The universe should be split into liquidity tiers, for example BTC/ETH, the top 2–50 and the long tail, each with its own feature signs and confidence. Long-tail predictions should carry explicit "low-liquidity / manipulation risk" flags.
- Volume features should come from a whitelist of regulated or high-trust venues, or from vendor "trusted volume" or depth metrics. Aggregator-reported 24h volume should not be used for small caps.
- Sudden volume spikes plus price jumps in small caps are as likely to be pumps as genuine breakouts. In this segment they belong in a risk or anomaly flag, not a bullish signal.

### Gaps
- I found no 2025–2026 academic estimate of wash-trading share. Cong et al.'s data are from 2019–2020.
- I found no study quantifying how technical-signal accuracy differs between ETH and BTC specifically.

## 5. Relative strength vs BTC, BTC dominance and altcoin-season indices

### Takeaway
These are **descriptive regime indicators**, not validated predictors. Bitcoin dominance is BTC market cap ÷ total crypto market cap. The Altcoin Season Index measures how many of the top 50 (or top 100) coins beat BTC over 90 days. Both look backward, and their readings depend on how the denominator is defined.

### Cited Findings
- BTC dominance = BTC market cap ÷ global crypto market cap × 100 **[PRAC]** — [CoinGecko Learn: BTC dominance](https://www.coingecko.com/learn/what-is-btc-dominance). CoinGecko's `/global` endpoint returns `market_cap_percentage` (share by coin), `total_market_cap`, `total_volume`, 24h changes and an optional `fear_and_greed_index` **[DOC]** — [CoinGecko API: /global](https://docs.coingecko.com/reference/crypto-global)
- Stablecoins sit in the denominator, so a rotation into USDT/USDC lowers BTC dominance without any money flowing into altcoins. "Ex-stablecoin" dominance variants exist. Providers give different numbers because they track different coin sets: one late-2026 comparison had CoinPaprika at 57.21%, CoinGecko 59.36% and CMC 60.00% **[PRAC]** — [search summary across CoinGecko / TradingView / comparison sources](https://www.coingecko.com/en/charts/bitcoin-dominance)
- Blockchaincenter Altcoin Season Index **[PRAC]** — [blockchaincenter.net](https://www.blockchaincenter.net/en/altcoin-season-index/):
  - Definition: "If 75% of the Top 50 coins performed better than Bitcoin over the last season (90 days) it is Altcoin Season."
  - Exclusions: stablecoins and asset-backed tokens (WBTC, stETH and similar). Tokenized real-world assets were also excluded from 25 Nov 2026.
  - Bands: ≤25 = Bitcoin Season, ≥75 = Altcoin Season.
  - Reading on 30 Dec 2026: **47**, "not Altcoin Season".
- CoinMarketCap's Altcoin Season Index uses the top 100 coins with the same 75/25 thresholds, so it can differ from Blockchaincenter's on the same day **[PRAC]** — [CMC Altcoin Season Index](https://coinmarketcap.com/charts/altcoin-season-index/) (methodology per search summary; page not fetched)
- Relative-to-BTC evidence: long-short results were "virtually" unchanged when strategies shorted BTC instead of the loser quintile. In effect, outperforming BTC was the testable bet **[PR]** — [LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf). Altcoins "tend to move in tandem following the movement of Bitcoin" **[WP]** — [Han, Kang & Ryu](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)

### Inferences
- Relative strength vs BTC can be computed as RS_i,k = (1 + r_i,k)/(1 + r_BTC,k) − 1 over a k-day window, or as momentum of the coin/BTC price ratio. Given the cross-sectional momentum evidence, RS over 1–4 weeks is a reasonable momentum feature for altcoins.
- Dominance and the altseason index are best used as **regime/context features**, or as filters that decide whether to favour BTC or alts. Their 90-day windows overlap with momentum features, so they partly duplicate momentum. Stablecoin-adjusted dominance should be computed in-house from `/global` data.

### Gaps
- I found no peer-reviewed study showing that BTC dominance or altseason readings predict future altcoin-versus-BTC returns out of sample.

## 6. Market microstructure from exchange data (order book imbalance, spread, taker flow, CVD)

### Takeaway
Order-flow imbalance, spread and depth predict returns over **seconds to minutes**. The edge is small relative to costs and decays within hours. For a product forecasting hours to weeks, these are better used as liquidity, risk and confidence features than as direction signals.

### Cited Findings
- Bieganowski & Ślepaczuk **[WP]** — [arXiv 2602.00776, Jan 2026](https://arxiv.org/html/2602.00776v1):
  - Data: 1-second Binance Futures order books and trades for BTC, LTC, ETC, ENJ and ROSE, Jan 2022–Oct 2025, predicting the 3-second mid-price return.
  - The same top features dominated across all assets: order-flow imbalance (monotone effect, with concavity at the extremes), spread-to-mid and buy/sell VWAP-to-mid deviations. Wider spreads came with weaker predictability.
  - Taker backtests were significant only for ETC, ENJ and ROSE. Latency was not modelled, so the results are an upper bound.
- In the 15-minute reversal study, reversal "concentrates after moves driven by aggressive taker flow and grows with flow intensity". Order-book depth consumed by a move "conditions nothing". The edge does not cover costs **[WP]** — [Kitron & Wengrowicz, arXiv 2608.21888](https://arxiv.org/pdf/2608.21888)
- Relative taker imbalance (B − S)/(B + S) is suggested over raw USD imbalance. The authors argue cross-venue trade-flow imbalance should also predict returns, given volume fragmentation across 14 BTC markets **[WP]** — [arXiv 2108.09750](https://arxiv.org/pdf/2108.09750) (via search summary)
- Order-flow imbalances Granger-cause BTC returns more often than the reverse, and are useful for nowcasting crash risk **[PR]** — [Review of Quantitative Finance and Accounting (Springer) s11156-023-01148-1](https://link.springer.com/article/10.1007/s11156-023-01148-1) (via search summary)
- Bitcoin option order imbalance has little predictive power for next-interval spot returns but does predict volatility **[WP]** — [arXiv 2109.02776](https://arxiv.org/pdf/2109.02776) (via search summary)
- Kaiko's definitions **[IND]** — [Kaiko: Understanding CEX liquidity data](https://www.kaiko.com/resources/understanding-centralized-exchange-liquidity-data):
  - Depth = "the sum of limit orders a certain percentage away from the mid-price". Kaiko uses ±0.1% (relevant to high-frequency trading) and ±1% (relevant to longer-term holders).
  - Spread = best ask − best bid.
  - Slippage = expected execution cost for a hypothetical order size.
  - Kaiko takes two order-book snapshots per minute and notes that spreads can stay tight while the book behind them is thin, per [Kaiko research (search summary)](https://research.kaiko.com/insights/centralized-exchange-liquidity).
- Taker flow straight from candles: Binance klines include "taker buy base asset volume", "taker buy quote asset volume" and "number of trades". The aggTrades feed includes an `m` (buyer-is-maker) flag **[DOC]** — [Binance Spot market-data endpoints](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints)

### Inferences
- Derived definitions, not separately sourced:
  - Taker-sell volume = volume − taker-buy volume.
  - Taker buy ratio = taker-buy / volume.
  - CVD (cumulative volume delta) = running sum of (taker-buy − taker-sell). This can be computed from Binance kline fields without order-book data.
  - Order-book imbalance at level k = (Σbid_size − Σask_size)/(Σbid_size + Σask_size) within ±x% of mid.
- For hour-to-week forecasts, likely uses are:
  - Down-weighting predictions when ±1% depth is thin or spreads are wide.
  - Treating extreme 15-minute to 1-hour taker imbalance as a short-term reversal or exhaustion risk flag.
  - Using CVD divergence as a supporting, not primary, explanation.

### Gaps
- I found no peer-reviewed study linking order-book imbalance or CVD to returns at **daily-to-weekly** horizons in crypto.
- I found no vendor research (Glassnode, Coin Metrics) with out-of-sample tests of CVD or taker-ratio metrics. I did not search those sites in depth.

## 7. Where to get OHLCV and order-book data (exchanges, aggregators, libraries)

### Takeaway
Exchange APIs (Binance, Bybit, Coinbase, Kraken, OKX) give free, high-resolution OHLCV, trades and order books, but each has its own pagination and history limits. Aggregators (CoinGecko, CoinMarketCap) add market caps and dominance on tiered paid plans. CoinDesk Data retired its free tier in May 2026. Kaiko is enterprise-priced. TradingView's terms forbid using its data in products.

### Cited Findings
**Exchanges** **[DOC]**
- **Binance (spot):**
  - `/api/v3/klines`: weight 2, max 1,000 candles per request, intervals 1s, 1m … 1M. Fields: OHLCV, quote volume, number of trades, taker-buy base and quote volume. — [Binance market-data endpoints](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints)
  - `/api/v3/depth`: up to 7,500 levels, weight 5–500 depending on the limit. aggTrades: weight 4. historicalTrades: weight 25. — [same page](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints)
  - Request weight limit: **6,000 per minute per IP** since 25 Aug 2023 (was 1,200). Read the live value from `/api/v3/exchangeInfo`. — [Binance announcement](https://www.binance.com/en/support/announcement/binance-spot-api-to-increase-request-weight-limits-9820396bf54644c39e666b4780622846)
  - Limits apply per IP. Exceeding them returns HTTP 429; repeat offences bring HTTP 418 bans lasting 2 minutes to 3 days. — [Binance limits](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/limits)
  - Bulk history portal: [data.binance.vision](https://data.binance.vision/). The page content did not describe coverage (see Gaps).
- **Coinbase:**
  - Exchange API public REST: 10 requests/s per IP, bursts to 15. — [Coinbase Exchange rate limits](https://docs.cdp.coinbase.com/exchange/rest-api/rate-limits)
  - Advanced Trade candles: max 350 per request. — [Get public product candles](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/public/get-public-product-candles)
  - Exchange API candles: max 300. — [Exchange get product candles](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles)
  - Advanced Trade REST was raised to 30 requests/s per IP in Jul 2023 (may be outdated). — [Advanced Trade changelog](https://docs.cloud.coinbase.com/advanced-trade/docs/changelog) (via search summary)
- **Kraken:** OHLC intervals 1, 5, 15, 30, 60, 240, 1440, 10080 and 21600 minutes. Only the last **720** candles are returned: "Older data cannot be retrieved, regardless of the value of `since`." — [Kraken Get OHLC](https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/)
- **Bybit v5:** kline for spot, linear and inverse markets. Intervals 1m to monthly, max **1,000** candles per request (default 200), newest first. Fields: OHLC, volume, turnover. — [Bybit kline](https://bybit-exchange.github.io/docs/v5/market/kline)
- **OKX v5:** the documentation site could not be fetched (DNS failure from this environment). Not verified.

**Aggregators and vendors** **[DOC] / [IND]**
- **CoinGecko API** — [pricing](https://www.coingecko.com/en/api/pricing):

  | Plan | Price | Calls / month | Rate limit | History (daily / hourly) | Licence |
  |---|---|---|---|---|---|
  | Demo | $0 | 10k | 100/min | 1 year / 3 months | Attribution required |
  | Basic | $35/mo ($29 billed yearly) | 100k | 300/min | 2 years / 1 year | Commercial |
  | Analyst | $129/mo | 500k | 500/min | 13 years (from 2013) / 2 years | Commercial |
  | Lite | $499/mo | 2M | 500/min | from 2013 / 4 years | Commercial |
  | Pro | $999/mo | 5M | 1,000/min | from 2013 / from 2018 | Commercial |
  | Enterprise | Custom | Custom | Custom | — | Redistribution, white-label |

  Paid plans below Enterprise must display "Data provided by CoinGecko" and may not resell. One-minute data is Enterprise-only (the page is inconsistent on 5-minute data).
- **CoinMarketCap API** — [pricing](https://coinmarketcap.com/api/pricing/):

  | Plan | Price | Credits / month | Rate limit | Historical quotes (daily) |
  |---|---|---|---|---|
  | Basic | Free | 15k | 50/min | ~1 year |
  | Builder | $29/mo | 150k | 300/min | ~3 years |
  | Startup | $79/mo | 450k | 600/min | from 2010 |
  | Growth | $299/mo | 2M | 750/min | from 2010 |
  | Professional | $699/mo | 5M | 1,200/min | from 2010 |
  | Enterprise | Custom | — | 1,600+/min | from 2010 |

  The FAQ says Basic through Professional include commercial use. The Builder plan is labelled "personal projects" in one place, which is inconsistent. The column mapping and which plans include OHLCV were unclear on the page.
- **CoinDesk Data (formerly CryptoCompare):** "As of May 21, 2026, we will be retiring our free API tier and accounts without a subscription will no longer have API access" (post dated 17 Apr 2026). The paid pricing page now redirects to sales contact. — [CoinDesk Data blog](https://data.coindesk.com/blogs/changes-to-coindesk-data-indices-api-free-tier-access)
- **Kaiko:** no public price list; pricing is a licence (monthly or yearly) or usage-based. Third-party estimates run about $9.5k–$55k a year, averaging about $28.5k. — [Vendr](https://www.vendr.com/buyer-guides/kaiko) (via search summary)
  - Tick-level order-book REST history is a rolling 1 month. Raw order-book snapshots go back to 2014. — [Kaiko docs (via search summary)](https://docs.kaiko.com/explore-our-data/our-delivery-methods/subscription-channel-availability)
  - Historical Kaiko-powered data is also sold via Deutsche Börse. — [Deutsche Börse data shop](https://mds.deutsche-boerse.com/mds-en/historical-data/deutsche-boerse-data-shop/digital-assets)

**Libraries and charting** **[DOC]**
- **CCXT:** MIT-licensed unified exchange library for JS/TS, Python, C#, PHP, Go, Java and Rust. It supports "100+" (README list: 106) exchanges. — [CCXT GitHub](https://github.com/ccxt/ccxt)
- **TradingView:** the terms prohibit automated data collection ("scripts, APIs, screen scraping, or bots") and "creating products or services based on TradingView content" or market data. — [TradingView ban-policy article](https://www.tradingview.com/support/solutions/43000674726-why-is-my-account-banned-due-to-suspicious-activity/); [TradingView policies](https://in.tradingview.com/policies) (via search summary)

### Inferences
- A pragmatic stack:
  - Binance and Bybit klines (with the taker-buy field) for price, volume and taker flow.
  - Coinbase and Kraken as regulated-venue cross-checks against wash-traded volume.
  - CoinGecko Analyst or Lite for market caps, dominance and long daily history. The attribution requirement applies.
  - CCXT as the connector layer.
- Kraken's 720-candle cap means Kraken history must be collected continuously, or taken from trade-level or bulk downloads.
- TradingView can only serve as a visual reference for humans, not as a data source for the product. Its charting libraries were not researched here.

### Gaps
- OKX rate limits and candle-history limits are unverified (site unreachable).
- The coverage of data.binance.vision (spot/futures, kline/trade granularity, start dates) and its terms were not readable from the page. The linked GitHub repository `binance-public-data` was not checked.
- I did not verify whether exchange API terms (Binance, Bybit, Coinbase, Kraken) allow redistributing derived signals or raw data commercially. This needs legal review of each exchange's API terms.
- Kaiko's and CoinDesk Data's actual 2026 prices are not public. The figures above are third-party estimates only.
