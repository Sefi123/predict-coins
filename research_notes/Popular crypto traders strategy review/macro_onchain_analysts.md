# Prediction Frameworks of Influential Crypto Macro, Liquidity, On-Chain and Derivatives Analysts (as of 1 Jan 2027)

Evidence labels: **[DEF]** vendor or official definition · **[CLAIM]** the analyst's own or promotional claim · **[IND]** vendor or industry research · **[PR]** peer-reviewed · **[WP]** working paper or preprint · **[NEWS]** secondary coverage (often aggregators, so lower reliability).

**Market context used to grade the calls (all [NEWS] unless noted):**
- 2025: BTC made an all-time high above $126k in Oct 2025 — [BIT Knowledge Hub, 16 Aug 2026](https://www.bit.com/knowledge-hub/global-m2-decoupling).
- 2026 path:
  - The 2026 yearly high was ~$96.9k on 14 Jan. BTC was ~$74k in Feb and ~$62.8k in Aug — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).
  - It was ~$83.1k around Oct 2026 — [FinanceFeeds](https://financefeeds.com/one-year-after-cryptos-19-billion-liquidation-bitcoin-sits-near-83100-and-leverage-is-creeping-back/).
  - The low was reportedly $40,782 on 5 Dec 2026, with ~$44.7k–48.3k in the last week of Dec. 2026 is BTC's first back-to-back annual loss, roughly −43% to −50% depending on the reference price — [CoinCodex](https://coincodex.com/article/97593/bitcoin-price-faces-first-back-to-back-annual-losses-in-its-history-as-2026-dashes-hopes/); [Crypto Briefing](https://cryptobriefing.com/bitcoin-first-consecutive-annual-losses/).
  - Drivers cited for the fall: war, rate hikes and cryptography (quantum) fears — [Crypto Briefing/Decrypt](https://cryptobriefing.com/bitcoin-loses-nearly-half-value-2026/).
  - The late-Dec figures are from aggregators, and no official 31 Dec close was confirmed.

## Q1. What exactly are the signature models and indicators, with formulas, claimed horizons and key calls?

### Takeaway
The analysts fall into three camps:
- **Quantity-of-liquidity macro models** (Hayes net liquidity, Pal's global M2 "Everything Code", Alden's global-liquidity correlation) claim multi-month horizons.
- **UTXO cost-basis on-chain models** (Glassnode/Checkmate MVRV, realized price, SOPR, STH/LTH; Woo's capital-flow models; PlanB's stock-to-flow) are cycle and regime tools.
- **Flow and positioning signals** (CryptoQuant Coinbase premium and exchange flows; funding, OI and liquidations; ETF flows) are the only family that operates at hours to days.

Definitions for the on-chain and derivatives metrics are precise and published by vendors. The macro constructs ("global M2", "net liquidity") are practitioner composites with no official definition.

### Cited Findings

**Arthur Hayes (Maelstrom CIO; Substack/Medium essays) — US dollar liquidity**
- [CLAIM/NEWS] Framework: net liquidity = Fed total balance sheet − Treasury General Account (TGA) − Reverse Repo (RRP). He treats rising net liquidity as bullish for risk assets, and he has said he would not buy BTC while it is falling. This is a paraphrase, because his own formula text was not retrieved — [CryptoNews](https://cryptonews.com/news/arthur-hayes-net-liquidity-bitcoin-strategy/).
- [CLAIM/NEWS] In 2025–26 he widened the inputs beyond the Fed balance sheet:
  - Fed Reserve Management Purchases (RMP, "stealth QE") — [Cointelegraph](https://cointelegraph.com/news/arthur-hayes-new-fed-liquidity-rmp-money-printing).
  - Standing Repo Facility usage (he flagged $34B of bank borrowing on 1 Dec 2026) — [Crypto Briefing](https://cryptobriefing.com/arthur-hayes-banks-34-billion-fed-repo).
  - Treasury buybacks — [Stocktwits, Aug 2026](https://stocktwits.com/news-articles/markets/cryptocurrency/arthur-hayes-says-back-up-the-truck-and-buy-crypto-treasury-buybacks/cZYknRTRJ8p).
  - Bank lending, mortgage rates and defence spending — [Yahoo Finance](https://finance.yahoo.com/news/arthur-hayes-dollar-liquidity-drive-093318832.html).
- [CLAIM/NEWS] **Jan 2026 call ("Frowny Cloud" essay):** BTC's weak 2025 was a liquidity problem (BTC −14.4% vs gold +44.4% in 2025), and BTC would make new highs in 2026. Reports of his target conflict ("$500k by end-2026" vs "~$110k, possibly higher"). Maelstrom was reported "almost fully risk-on", with MSTR, Metaplanet and ZEC as levered liquidity bets — [FX Leaders](https://www.fxleaders.com/news/2026/01/15/arthur-hayes-sees-bitcoin-hitting-500000-in-2026-on-dollar-liquidity-surge/); [Cryptonomist](https://en.cryptonomist.ch/2026/01/15/arthur-hayes-2026-bitcoin-liquidity/).
- [NEWS] **Apr 2026 ("No Trade Zone"):** more cautious. He warned of a possible further selloff before any recovery — [Bitcoin.com News](https://news.bitcoin.com/arthur-hayes-warns-bitcoin-may-stall-until-liquidity-returns/).
- [NEWS] **Dec 2026 essay** (reposted; the original was not retrieved, and the fetch returned 403): the Fed restarted RMP purchases in December after halting them in the summer. He says liquidity tailwinds may last until the end of March 2027 — [TechFlow repost](https://techflowpost.com/en-US/article/36182/santa-baby). **Claimed horizon: months (one quarter to a year).**

**Raoul Pal (Real Vision / Global Macro Investor) — "Everything Code", global M2, "Banana Zone"**
- [CLAIM/NEWS] The Everything Code says global liquidity is the main driver of asset prices. The business cycle repeats as liquidity is expanded to debase currency and roll over debt. The "Banana Zone" is the parabolic late phase of a cycle — [AirdropAlert profile (opinionated)](https://airdropalert.com/blogs/who-is-raoul-pal-guide/); [Benzinga](https://benzinga.com/z/38845073).
- [NEWS] Calls:
  - Mar 2025: phase two of the Banana Zone in Apr–Jun 2025, with the bull run extending into 2026 — [Daily Hodl](https://dailyhodl.com/2025/03/02/raoul-pal-predicts-second-phase-of-the-banana-zone-sees-crypto-bull-run-extending-to-2026/amp).
  - Reported Jan 2026: the cycle was extended from 4 to 5 years, with the peak moved to mid-2026. Dec 2025: a "final low" was likely in. Targets of $250k and later $450k, neither reached — [AirdropAlert](https://airdropalert.com/blogs/who-is-raoul-pal-guide/); [CryptoRank](https://cryptorank.io/news/feed/88628-liquidity-wave-crypto-bull-run-2026-raoul-pal).
- **Lag:** Practitioners popularized fixed offsets of about 50 days (MartyParty) up to 10–12 weeks. BIT's own test finds a central lag of about 2 months, ranging 1–3 months, and widening from 1–2 months (early 2024) to 2–3 months (late 2025) — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).

**Lyn Alden (Lyn Alden Investment Strategy) — global liquidity**
- [IND] Sept 2024 study, run by Sam Callahan under Alden's guidance, using global M2 from May 2013 to Jul 2024:
  - Level correlation of BTC with global M2 was 0.94.
  - BTC moved in the same direction as global M2 in **83% of 12-month periods** and **74% of 6-month periods** (gold: 68.1%).
  - Average rolling correlation was only **0.51 (12-month)** and **0.36 (6-month)**.
  - The study notes breakdowns around Mt. Gox and the Terra/credit contagion.
  - Sources: [Benzinga](https://benzinga.com/z/41030248); [CryptoSlate](https://cryptoslate.com/bitcoins-correlation-with-global-liquidity-outshines-gold-and-stocks/); [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset).
- **Claimed horizon: 6–12 months, directional.** Alden presents liquidity as the largest driver, not the only one.

**"Global M2" construction (used by Pal, Alden and others)**
- [IND] Global M2 is not an official statistic; no central bank, the IMF or the BIS publishes it. It is a private composite, usually US + China + Eurozone + Japan (sometimes the UK and others) converted to USD. CrossBorder Capital (Michael Howell) and BGeometrics are widely cited builders. Because the inputs are in local currency and converted at spot rates, the USD composite moves with the dollar as well as with money growth — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).

**Willy Woo (on-chain analyst; originator of NVT)**
- [DEF] NVT ratio = market cap / on-chain transaction volume. It is credited to Woo and framed as a "P/E for blockchains" — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary); [Glassnode docs: NVT](https://docs.glassnode.com/guides-and-tutorials/metric-guides/nvt/nvt-ratio).
- [NEWS] 2026 framework: a proprietary capital-flow ("liquidity into BTC") indicator, which had shown consistent outflows since Nov 2025, plus on-chain bottom models. His stated reasoning was falling liquidity relative to price since Jan 2025 — [ForkLog](https://forklog.com/en/willy-woo-doubts-bitcoin-reversal-by-year-end/); [ingenieur.de](https://www.ingenieur.de/technik/fachbereiche/ittk/bitcoin-prognose-500k-in-2026-willy-woo-winkt-ab-die-rallye-hat-ein-ablaufdatum-ab-wann-wirds-bearish/).
- [NEWS] Calls:
  - Jan 2026: a short-lived Q1 rally inside a bearish longer-term structure — [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-price-willy-woo-ether-crypto-price-xrp-clarity-act-trade-secrets).
  - Late Mar 2026: on-chain models pointed to a **bottom at $46k–$54k**, with the bear trend most likely ending in **Q4 2026** and bullish momentum in H1 2027 — [ForkLog](https://forklog.com/en/willy-woo-doubts-bitcoin-reversal-by-year-end/).
  - Feb 2026: a ~$45k "typical bear-market bottom", and $16k as a worst-case scenario — [U.Today](https://u.today/bitcoins-worst-case-bearish-scenario-by-willy-woo-btc-could-fall-to-16000).

**PlanB — stock-to-flow (S2F)**
- [DEF/IND] SF = above-ground stock / annual new issuance. After the Apr 2024 halving (block subsidy 6.25 → 3.125 BTC), SF is about 120. The 2019 model is a log-log regression of market cap on SF, R² ≈ 0.95. The S2FX variant (multi-asset, segmented) reported R² of 99.7% — [Spark post-mortem, 28 Nov 2026](https://www.spark.money/research/bitcoin-stock-to-flow-model-post-mortem).
- [CLAIM] For the 2024–2028 cycle, S2F implies an average of ~$500k (range $250k–$1M). PlanB maintains the model is not broken — [Spark](https://www.spark.money/research/bitcoin-stock-to-flow-model-post-mortem); [CriptoNoticias](https://www.criptonoticias.com/mercados/modelo-stock-to-flow-precio-bitcoin/).
- **Claimed horizon: a halving cycle (about 4 years).**

**Glassnode analysts / Checkmate (Checkonchain) — UTXO cost-basis models**
- [DEF] **MVRV** = market cap / realized cap. **Realized cap** values each coin at the price when it last moved, and **realized price** = realized cap / circulating supply. **NUPL** = (market cap − realized cap) / market cap — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary); [Glassnode on-chain glossary](https://docs.glassnode.com/guides-and-tutorials/on-chain-concepts/on-chain-glossary).
- [DEF] **MVRV-Z score** = (market cap − realized cap) / standard deviation(market cap). Glassnode's page gives no lookback window for the standard deviation and no numeric thresholds, only "historically indicated market top/bottom" — [Glassnode docs](https://docs.glassnode.com/further-information/metric-guides/mvrv/mvrv-z-score).
- [DEF] **SOPR** = realized USD value of spent outputs / USD value when those outputs were created. 1.0 is break-even and "often acts as support/resistance" — [Glassnode docs: SOPR](https://docs.glassnode.com/guides-and-tutorials/metric-guides/sopr/sopr-spent-output-profit-ratio); [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary).
- [DEF] **LTH/STH split** at 155 days of coin age. Glassnode documents both a hard cut-off and a logistic weighting centred at 155 days. STH-SOPR and aSOPR discard outputs younger than 1 hour — [Glassnode Insights](https://insights.glassnode.com/sth-lth-sopr-mvrv); [Glassnode docs: LTH/STH supply](https://docs.glassnode.com/guides-and-tutorials/metric-guides/long-and-short-term-holder-supply/supply-held-by-long-and-short-term-holders); [Glassnode docs: LTH-SOPR](https://docs.glassnode.com/guides-and-tutorials/metric-guides/sopr/lth-sopr).
- [DEF] **Puell multiple** = daily USD value of coin issuance / its 365-day moving average. Glassnode cites >4 for historical tops and <1 for miner stress — [Glassnode docs: Puell](https://docs.glassnode.com/guides-and-tutorials/metric-guides/coin-issuance/puell-multiple).
- [IND] Cost-basis levels used as support and resistance in 2026 weeklies: True Market Mean, STH cost basis and realized price, with LTH loss realization as a capitulation gauge. Snapshots:
  - Wk 05: TMM ~$80.2k acted as resistance, realized price ~$55.8k as the floor — [Glassnode Wk 05](https://research.glassnode.com/the-week-onchain-week-05-2026/).
  - Wk 18: price broke above TMM $78.2k and STH cost basis $79.1k — [Wk 18](https://research.glassnode.com/the-week-onchain-week-18-2026/?amp=&amp=).
  - Wk 22: "The Rally That Wasn't". STH cost basis $76.4k fell below TMM, a structure last seen in Jan 2022 — [Wk 22](https://research.glassnode.com/the-week-onchain-week-22-2026/).
  - Wk 27: "Bottom Building in Progress". The LTH share of realized losses rose from 15% to 43% — [Wk 27](https://research.glassnode.com/the-week-onchain-week-27-2026/).
  - Wk 39: price ~8% above TMM $77.2k, with STH cost basis at $73.3k — [Wk 39](https://research.glassnode.com/the-week-onchain-week-39-2026/).
  - The week/date metadata in search results was inconsistent, so the timing is approximate.

**Ki Young Ju / CryptoQuant — exchange flows, Coinbase premium, cycle calls**
- [DEF/IND] The **Coinbase Premium Index** measures the gap between Coinbase BTC/USD and Binance BTC/USDT, as a proxy for US (institutional) demand. Negative means US selling pressure. CryptoQuant itself says a negative reading signals weaker US demand, not an imminent crash — [CryptoQuant QuickTake](https://cryptoquant.com/insights/quicktake/6a1ba1fcacd5dd4820d913fe-Coinbase-Premium-Index-Institutional-Sellers-Not-Buyers-Have-Been-Driving-This-M); [crypto.news explainer](https://crypto.news/what-is-the-coinbase-premium-index/).
- [DEF] Other CryptoQuant definitions:
  - **Estimated Leverage Ratio** = exchange open interest / exchange coin reserve — [CryptoQuant docs](https://docs.cryptoquant.com/data-guide/market/estimated-leverage-ratio.md).
  - **Fund Flow Ratio** = share of on-chain volume involving exchanges — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary).
- [NEWS] **Apr 2025 call** (some outlets date a similar post to 5 Mar): "bull cycle is over", with bearish or sideways action for 6–12 months. His stated basis was liquidity drying up (realized-cap and flow indicators). He said he would admit he was wrong above $100k. After BTC passed $100k in May 2025 he apologized, saying he had ignored the institutional shift. In Jul 2025 he declared the four-year cycle theory "dead" as BTC hit ~$123k — [crypto.news](https://crypto.news/cryptoquant-ceo-admits-he-was-wrong-about-bitcoin-bull-cycle/); [The Crypto Basic, May 2025](https://thecryptobasic.com/2025/05/09/cryptoquant-ceo-admits-he-was-wrong-in-saying-bitcoin-bull-run-is-over-amid-push-above-100k/); [The Crypto Basic, Jul 2025](https://thecryptobasic.com/2025/07/25/cryptoquant-ceo-says-the-bitcoin-cycle-theory-is-dead-heres-why/); [AMBCrypto](https://ambcrypto.com/bitcoins-bull-cycle-is-over-warns-cryptoquant-ceo-as-liquidity-dries-up/).

**Derivatives and ETF-flow analysts (CoinGlass-style dashboards; funding, OI, liquidation maps)**
- [IND] Leverage build-up preceded the largest liquidation on record:
  - Going into 10 Oct 2025 OI was near record highs with crowded longs. More than $19B was liquidated on 10–11 Oct 2025 (~$16.7B from longs), and total perp OI fell from $217B to $123B (−43%) — [CoinDesk Research/CoinGlass](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto).
  - BTC OI was ~3.7% of market cap just before the crash and had rebuilt to ~3.2% a year later — [FinanceFeeds](https://financefeeds.com/one-year-after-cryptos-19-billion-liquidation-bitcoin-sits-near-83100-and-leverage-is-creeping-back/).
- [IND/NEWS] ETF flows: US spot BTC ETFs had their first net-outflow year in 2026, about −$6.95B to −$7.45B depending on the cut-off date — [CoinCodex](https://coincodex.com/article/97593/bitcoin-price-faces-first-back-to-back-annual-losses-in-its-history-as-2026-dashes-hopes/).

### Inferences
- Every macro figure here (Hayes, Pal, Alden) frames liquidity as a *quantity* (balance sheets, M2). None of the definitions includes the *price* of money (real yields, term premium, dollar strength, oil). That omission matters for 2026 (see Q3).
- Glassnode's cost-basis levels (TMM, STH cost basis, realized price) are the most precisely specified and the most reproducible of all these frameworks. They give levels (support and resistance), not forecasts.
- Despite the "Premium Index" label, the Coinbase readings reported in $ terms (e.g. "−167.8") are most likely the **Coinbase Premium Gap** in USD. The percentage index reads like −0.2. A model must pick one and normalize it.

### Gaps
- Hayes's own wording and weights for net liquidity (e.g. whether he adds RMP or SRF explicitly) could not be retrieved. His Substack and the TechFlow repost were not fetched (403).
- PlanB's exact regression coefficients (commonly quoted as ln(market cap) ≈ 3.3·ln(SF) + 14.6 from his Mar 2019 Medium post) were **not verified** this session. The Spark post-mortem omits them.
- Pal's specific lag (often cited as 10–12 weeks) and his ISM / debt-refinancing components of the Everything Code were not confirmed from a primary Real Vision or GMI source.
- No primary Checkonchain (Checkmate) document was retrieved. Attributing specific models such as True Market Mean / Active Investor Price to him personally, rather than to Glassnode, is unconfirmed.
- Woo's capital-flow indicator has no public formula (it is proprietary and was only described in coverage).

## Q2. What data is needed for each indicator, is it free, and at what frequency?

### Takeaway
All of the macro inputs are free: FRED publishes the Fed balance sheet, TGA, RRP and US M2 at weekly or daily frequency. Global M2 needs a DIY composite of central-bank M2 series plus FX, with monthly non-US data. The UTXO family (realized cap, MVRV, SOPR, LTH/STH) can be computed free from a self-run Bitcoin node at block or daily resolution. Exchange flows, the Coinbase premium inputs, funding, OI and liquidations need exchange APIs or paid vendors. Funding, OI and premium data are available hourly or faster.

### Cited Findings
- [DEF] FRED series (titles verified by fetching the FRED pages, 1 Jan 2027):
  - **WALCL**: Fed total assets, "Wednesday Level" (weekly) — [FRED WALCL](https://fred.stlouisfed.org/series/WALCL).
  - **WTREGEN**: US Treasury General Account, "Week Average" — [FRED WTREGEN](https://fred.stlouisfed.org/series/WTREGEN).
  - **RRPONTSYD**: overnight reverse repo, Treasury securities sold by the Fed — [FRED RRPONTSYD](https://fred.stlouisfed.org/series/RRPONTSYD).
  - **WM2NS**: US M2, weekly — [FRED WM2NS](https://fred.stlouisfed.org/series/WM2NS).
- [IND] Global M2 is a private composite of US, China, Eurozone, Japan (± UK) M2 converted to USD. Different builders (CrossBorder Capital, BGeometrics) give different lines — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).
- [IND] Realized cap, SOPR, CDD and LTH/STH metrics can be computed from a self-run BTC node, which avoids licensing. Exchange-flow metrics need **labelled exchange addresses**, which is the proprietary, licensed part — from the adjacent on-chain notes (`Crypto price prediction factors/onchain_and_tokenomics.md`), citing [Glassnode docs](https://docs.glassnode.com/guides-and-tutorials/on-chain-concepts/on-chain-glossary) and [CryptoQuant pricing](https://cryptoquant.com/pricing).
- [DEF] Coinbase premium inputs are the Coinbase BTC/USD and Binance BTC/USDT prices. Both exchanges offer public market-data APIs, so the gap can be recomputed at minute or hour frequency — [crypto.news explainer](https://crypto.news/what-is-the-coinbase-premium-index/).
- [DEF] Estimated Leverage Ratio needs exchange OI plus the exchange coin reserve. The reserve is a labelled on-chain series, so it is vendor data — [CryptoQuant docs](https://docs.cryptoquant.com/data-guide/market/estimated-leverage-ratio.md).
- [IND] Vendor OI and liquidation figures differ by coverage and window. For the same 10 Oct 2025 event, one measure shows −43% and a Kaiko-based one −$36.71B (−25%) — [CoinDesk/CoinGlass](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto); [Amberdata/Kaiko](https://blog.amberdata.io/how-3.21b-vanished-in-60-seconds-october-2025-crypto-crash-explained-through-7-charts).

### Inferences
- Net liquidity = WALCL − WTREGEN − RRPONTSYD mixes a Wednesday level, a weekly average and a daily series. Sample all three on Wednesdays to avoid look-ahead. The result is effectively a **weekly** feature, so it cannot move a 12-hour forecast except around release days (H.4.1 on Thursdays).
- Non-US M2 is monthly and published with a lag of several weeks. A "global M2 with N-week lag" feature is therefore partly stale data plus live FX, and much of its intra-month movement is the dollar.
- For the project, the best cost/value split:
  - Free FRED macro (weekly regime features).
  - Self-computed or free-tier UTXO metrics (daily regime features).
  - Exchange-API funding, OI, basis and Coinbase/Binance spread (hourly features).
  - Paid vendor data only for labelled exchange flows.

### Gaps
- Free-tier resolution and limits for Glassnode, CryptoQuant and CoinGlass as of Jan 2027 were not re-verified in this session. See the adjacent data-source notes.
- The RRPONTSYD frequency (daily) is inferred from FRED's "D" suffix convention. The FRED page title does not state it.

## Q3. What is the evidence on predictive power, including hits and misses through 2024–2026?

### Takeaway
The 2024–2026 record is poor for every headline macro or model-based *price-target* framework:
- S2F missed its ~$500k cycle average by a wide margin.
- Hayes's and Pal's 2026 liquidity-driven bull calls failed; BTC roughly halved.
- Global-M2 correlation flipped sign (about −0.93 on a 90-day-shifted basis by late Dec 2026).
- Ki Young Ju's Apr 2025 "bull cycle over" call was wrong for six months, right in the end-state, and then reversed at the wrong time.

Peer-reviewed tests find valuation and scarcity models (S2F, Metcalfe) fit in-sample but fail out-of-sample. Cost-basis on-chain features have modest next-day direction value, and derivatives features mostly add nothing to 24-hour direction, apart from extreme negative funding.

### Cited Findings

**Macro / liquidity**
- [IND] Global-M2 ↔ BTC breakdown:
  - Change-based correlations are low: ~0.04 same-month, ~0.5 at a 1–2 month lag (Jan 2022–Jan 2026). Level correlation (0.86–0.94) mostly reflects two trending series.
  - Rebased to Jan 2024, by Sep 2025 M2 was at 144.9 vs BTC at 85. In Q4 2025 global M2 was +12% YoY while BTC was −12%.
  - Regression R² fell from 0.71–0.90 (2022) to ~0.59 (Feb 2026). Model-implied fair value was ~$136k vs actual ~$74k in Feb 2026, and the residual z-score went from +1.48 (Jan 2025) to −1.31 (Feb 2026).
  - Explanations offered: ETF outflows, unwinding of leveraged treasury companies, competing tokenized-RWA yield ($339.7B by Aug 2026) and a rising cost of money (oil +~40%).
  - Source: [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).
- [NEWS] BTC's correlation with global M2 shifted forward 90 days reached **−0.9309 for the week ending 27 Dec 2026**, the lowest since Nov 2017 — [KuCoin News](https://www.kucoin.com/news/flash/bitcoin-s-correlation-with-global-m2-hits-0-9309-lowest-since-2017); [CryptoSlate](https://cryptoslate.com/bitcoin-is-moving-almost-perfectly-against-a-liquidity-signal-traders-use-to-predict-rallies/).
- [IND] Even in Alden's supportive 2013–2024 sample, the average rolling correlation was only 0.36 (6-month) to 0.51 (12-month). The 83% hit rate is *directional over 12 months* — [Benzinga](https://benzinga.com/z/41030248).
- [NEWS/grade] Hayes's Jan 2026 call for new 2026 highs (targets reported from ~$110k to $500k) **missed**. The 2026 high was ~$96.9k in January and the low ~$40.8k in December — [FX Leaders](https://www.fxleaders.com/news/2026/01/15/arthur-hayes-sees-bitcoin-hitting-500000-in-2026-on-dollar-liquidity-surge/); [CoinCodex](https://coincodex.com/article/97593/bitcoin-price-faces-first-back-to-back-annual-losses-in-its-history-as-2026-dashes-hopes/).
  - His Aug 2026 "back up the truck" call came with BTC in the ~$60k–80k zone, ahead of a Q4 drop to ~$40.8k — [Stocktwits](https://stocktwits.com/news-articles/markets/cryptocurrency/arthur-hayes-says-back-up-the-truck-and-buy-crypto-treasury-buybacks/cZYknRTRJ8p).
  - His Apr 2026 caution ("No Trade Zone") was directionally correct — [Bitcoin.com News](https://news.bitcoin.com/arthur-hayes-warns-bitcoin-may-stall-until-liquidity-returns/).
  - Hayes's explanation of 2025, "Bitcoin didn't fail, liquidity did", is his own rationalization — [HokaNews](https://www.hokanews.com/2026/01/arthur-hayes-breaks-it-down-bitcoin.html).
- [NEWS/grade] Pal's "Banana Zone" extension into 2026 and his $250k/$450k targets **missed**. Critics point to moving goalposts (a 4-year cycle, then 5-year; "banana zone now", then "in June"). That critique comes from a single opinionated, unsourced blog — [AirdropAlert](https://airdropalert.com/blogs/who-is-raoul-pal-guide/).
- [WP/IND] No primary study rigorously testing Fed net liquidity (WALCL − TGA − RRP) against BTC was found, here or in the adjacent macro notes (`Crypto price prediction factors/macro_crossasset_regulatory.md`).

**On-chain cycle models**
- [PR] A 2024 JRFM paper finds S2F and Metcalfe's law explain BTC returns **in-sample** but have "limited to no ability to predict" returns **out-of-sample**. A blend of weak out-of-sample predictors still produced a useful tactical allocation — [JRFM 17(10):443](https://ideas.repec.org/a/gam/jjrfmx/v17y2024i10p443-d1490211.html).
- [WP] A May 2026 survey of peer-reviewed BTC prediction work says no peer-reviewed study has shown robust superiority over a naive baseline across regimes. It says daily predictability exists but does not extend to hourly or monthly horizons, may not survive costs, and that S2F failed formal out-of-sample tests — [Baquero, arXiv 2606.00071](https://arxiv.org/abs/2606.00071).
- [IND/grade] **S2F track record:**
  - 2020 cycle: S2F's ~$55k was roughly right (peak ~$69k, Nov 2021), but S2FX's ~$288k missed by 76%.
  - The price first broke below the band on 18 Jun 2022 (<$19k vs a model value of ~$67k).
  - 2024 cycle: the ~$500k average vs an actual peak of ~$126k (Oct 2025) is roughly 75% short, and end-2026 is ~$45–50k.
  - Critiques: spurious regression of trending series, a two-cycle sample, no demand variables, and Buterin's "false sense of certainty" (Jun 2022).
  - Sources: [Spark](https://www.spark.money/research/bitcoin-stock-to-flow-model-post-mortem); [BeInCrypto](https://beincrypto.com/bitcoin-price-models-institutional-demand); [FXStreet](https://fxstreet.com/cryptocurrencies/news/vitalik-buterin-believes-bitcoin-stock-to-flow-model-is-false-for-this-reason-202206211146).
  - Sources conflict on the 2024-cycle peak: Spark's table says ~$112k (May 2025), BIT says >$126k (Oct 2025). The Oct 2025 ATH is the better-supported figure.
- [PR] Dubey & Enke (2025, *Machine Learning with Applications* 20:100674) tested CNN-LSTM/TCN models for **next-day** BTC direction. Realized-value and unrealized-value on-chain features (the MVRV/NUPL/SOPR family) had the highest predictive power — [DOAJ](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa) (via adjacent notes).
- [IND] Glassnode "Systematic Feature Discovery" (11 Sep 2025):
  - Setup: 1,600 metrics, 2-feature shallow trees, an uptrend-detection label, selection on 2017–2023 and hold-out on 2024–2025, scored by net return after costs vs buy-and-hold.
  - Top features: MVRV by age (1–3 months), SOPR by age (1–3 months), STH-NUPL, realized cap by PnL bucket, activity retention.
  - Optimal context windows were **800–1,200 days**. Performance declined through 2017–2023, which the author links to rising efficiency.
  - No out-of-sample Sharpe or return numbers are given in the text. This is vendor research and not independent.
  - Source: [Glassnode Research](https://research.glassnode.com/systematic-feature-discovery-for-digital-assets/).
- [IND/grade] Glassnode's 2026 cost-basis reads were good at framing levels but gave false "recovery" signals:
  - The Wk 18 reclaim of TMM/STH cost basis (~$78–79k) failed within weeks (Wk 22 "The Rally That Wasn't").
  - Wk 27 said "Bottom Building".
  - Wk 39 had price back above TMM ($77.2k), followed by a fall to ~$40.8k by 5 Dec.
  - Sources: [Wk 18](https://research.glassnode.com/the-week-onchain-week-18-2026/?amp=&amp=); [Wk 22](https://research.glassnode.com/the-week-onchain-week-22-2026/); [Wk 27](https://research.glassnode.com/the-week-onchain-week-27-2026/); [Wk 39](https://research.glassnode.com/the-week-onchain-week-39-2026/).
- [NEWS/grade] **Woo:**
  - He was correctly bearish from Jan 2025 / Q1 2026.
  - His Mar 2026 bottom range of $46k–54k was **breached** (~$40.8k low on 5 Dec 2026, ~11% below the range's low end), as was his ~$45k "typical bottom". His $16k worst case was not reached.
  - His "bear ends Q4 2026" timing is still open.
  - Sources: [ForkLog](https://forklog.com/en/willy-woo-doubts-bitcoin-reversal-by-year-end/); [U.Today](https://u.today/bitcoins-worst-case-bearish-scenario-by-willy-woo-btc-could-fall-to-16000); [CoinCodex](https://coincodex.com/article/97593/bitcoin-price-faces-first-back-to-back-annual-losses-in-its-history-as-2026-dashes-hopes/).
- [NEWS/grade] **Ki Young Ju:** the Apr 2025 "bull cycle over" call (BTC ~$80k–85k) was followed by +50% to the Oct 2025 ATH, and he apologized. His Jul 2025 "cycle theory is dead" call came roughly 3 months before the cycle peak and the 2026 bear — [crypto.news](https://crypto.news/cryptoquant-ceo-admits-he-was-wrong-about-bitcoin-bull-cycle/); [The Crypto Basic](https://thecryptobasic.com/2025/07/25/cryptoquant-ceo-says-the-bitcoin-cycle-theory-is-dead-heres-why/).

**Flow and derivatives signals**
- [IND/NEWS] The Coinbase premium was deeply negative through the 2026 bear:
  - −167.8 in Feb 2026, the lowest since Dec 2024 — [CoinPaprika](https://coinpaprika.com/news/coinbase-premium-drops-167-yearly-low-february-2026/).
  - A record 48-day negative streak (date not confirmed) — [Stocktwits](https://stocktwits.com/news-articles/markets/cryptocurrency/coinbase-bitcoin-premium-negative-record-streak/cZmL9HzR7kL).
  - Near a 1-year low (−0.2037) on 31 Oct 2026, ahead of the Nov–Dec leg down — [CryptoQuant QuickTake](https://cryptoquant.com/insights/quicktake/6b0ad6b44ed18f3ea192c11c).
- [WP] Out-of-sample null result: forecasting the sign of 24-hour BTC returns hourly (25 features, 20 learners, 2023–2026 out-of-sample frozen in advance), adding funding, OI change, long/short and taker ratios gave **no significant improvement in any of 10 tests**. "Funding-rate, ETH and open-interest data add nothing" — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1) (via adjacent derivatives notes).
- [WP, journal of uncertain quality] **Extreme negative funding** (bottom decile of the prior 180 days, ranked ex ante) on Binance BTCUSDT from Sep 2019 to Aug 2026 is followed by an average **+0.506% 24-hour return**. Extreme positive funding shows no comparable effect — [Memon et al. 2026, AIJMR](https://www.aijmr.com/research-paper.php?id=1493).
- [WP/IND] ETF flows:
  - About **+53 bp same-day per $100M net inflow**, with a 10-day cumulative impact roughly double because flows persist — [SSRN 6592830](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830).
  - Flows correlate 0.54 with the *past* 5 days of returns vs 0.03 with the *next* 5 days, so they mostly follow price — [DWF Labs via BigGo](https://finance.biggo.com/news/0a251ec3-8a07-49e6-ac84-7a7a8f25aade).
- [IND] Record OI and crowded longs before 10 Oct 2025 preceded a >$19B liquidation. The trigger was exogenous (a US 100% tariff on Chinese imports), so leverage set the *size* of the move, not its *timing* — [CoinDesk Research](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto); [Bitcoin.com](https://news.bitcoin.com/learning-insights/crypto-liquidation-cascades-explained/).

### Inferences
- The consistent 2025–26 failure mode is **quantity-of-money models ignoring the price of money and flow composition**. M2 and central-bank balance sheets rose while real yields, oil and ETF outflows dominated. A model using only M2 or net liquidity would have been maximally long into a 50% drawdown.
- Analysts with *conditional, invalidation-based* calls (Ki Young Ju's "wrong above $100k", Woo's explicit ranges) are gradeable. Those who extend timelines (Pal) or reframe after the fact (Hayes on 2025, PlanB on S2F) are not. Weight the former more when sourcing signals.
- Cost-basis levels (realized price, STH cost basis, TMM) were reliable *reference levels* in 2026 but unreliable *reversal signals*. Reclaims failed repeatedly. Use them as regime and state features, with the direction left to price/flow confirmation.

### Gaps
- No independent, systematic scorecard of these analysts' calls (hit rate across all public calls) was found. The grades above are per-call, from news coverage.
- The headline out-of-sample numbers from Glassnode's feature-discovery study sit in a figure that was not extractable.
- The Kaiko/Amberdata OI figure (−$36.71B / −25%) was taken from the adjacent derivatives notes and not re-fetched this session.
- The exact dates of the 48-day Coinbase-premium negative streak and of Hayes's "back up the truck" essay (reported Aug 2026) were not confirmed.

## Q4. Which of these are useful for 12-hour to 7-day horizons, and which only for multi-month cycle timing?

### Takeaway
Only the flow and positioning family has evidence or mechanics at a 12-hour to 7-day horizon:
- funding extremes (especially extreme negative funding),
- OI/leverage build-ups (crash size and risk),
- the Coinbase premium and the Coinbase–Binance spread,
- ETF flows (same-day impact and persistence),
- exchange netflows.

SOPR and STH-cost-basis crosses have some next-day value as *features*. Net liquidity, global M2, MVRV-Z, NUPL, Puell and S2F are weekly-to-cycle regime variables. At best they set the prior or the position size, and they should never be fired as short-horizon triggers.

### Cited Findings
- [WP] Daily BTC predictability exists, but it does not extend to hourly or monthly horizons and may not survive transaction costs — [Baquero 2026](https://arxiv.org/abs/2606.00071).
- [PR] Realized-value and unrealized-value on-chain features (MVRV/NUPL/SOPR family) carried the most signal for **next-day** direction in deep-learning models — [Dubey & Enke 2025](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa).
- [IND] Glassnode's best on-chain features needed **800–1,200-day** context windows for uptrend detection, which is a slow, regime-scale signal — [Glassnode Research](https://research.glassnode.com/systematic-feature-discovery-for-digital-assets/).
- [IND] Lags and horizons for the macro signals:
  - Global-M2 lead ≈ 1–3 months, and unstable — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling).
  - Alden's directional hit rate is defined over 6- to 12-month windows — [Benzinga](https://benzinga.com/z/41030248).
  - Hayes frames liquidity tailwinds by the quarter (e.g. "until end of March 2027") — [TechFlow repost](https://techflowpost.com/en-US/article/36182/santa-baby).
- [WP] Evidence for the flow signals:
  - Extreme negative funding: +0.5% average over the next 24 hours — [AIJMR](https://www.aijmr.com/research-paper.php?id=1493).
  - ETF flows: ~53 bp same-day per $100M, with persistence over ~10 days — [SSRN 6592830](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830).
  - Generic funding, OI and taker features add nothing to 24-hour direction — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1).
- [IND] CryptoQuant: a negative Coinbase premium signals weaker US demand, "not an imminent crash", and recoveries can begin while it is still negative — [CryptoQuant QuickTake](https://cryptoquant.com/insights/quicktake/6a1ba1fcacd5dd4820d913fe-Coinbase-Premium-Index-Institutional-Sellers-Not-Buyers-Have-Been-Driving-This-M).

### Inferences
Proposed horizon map for the project's feature set:

| Signal (analyst) | Native frequency | 12h–7d use | Multi-month use |
|---|---|---|---|
| Funding extremes, OI/mcap, ELR, liquidation clusters (derivatives analysts, CryptoQuant) | 1h–8h | **Yes**: squeeze and crash-risk conditioning; extreme negative funding tilts long | Leverage regime |
| Coinbase premium / gap (CryptoQuant, Ki Young Ju) | minutes–1h | **Yes**: persistence filter for US-session demand; weak alone | US demand regime |
| ETF net flows (ETF-flow trackers) | daily | **Yes**: same/next-day impact, ~10-day persistence; mostly follows price | Institutional-demand regime |
| Exchange netflow / whale deposits (CryptoQuant) | hourly–daily | Conditional: needs labelled addresses; noisy due to arbitrage | Supply trend |
| STH cost basis, STH-SOPR, TMM crosses (Glassnode/Checkmate) | daily | Partial: next-day feature and level map; reclaims failed often in 2026 | **Yes**: bull/bear regime |
| MVRV-Z, NUPL, LTH-SOPR, Puell, realized price (Glassnode) | daily | No | **Yes**: over- or undervaluation zones (thresholds should be learned) |
| Net liquidity WALCL−TGA−RRP (Hayes) | weekly | No, except around Thursday H.4.1 / TGA shocks | Prior and sizing; combine with real yields and the dollar |
| Global M2 with an N-week lag (Pal, Alden) | monthly + FX | No | Weak prior only; the relationship broke in 2025–26 |
| Stock-to-flow (PlanB) | per halving | No | **No**: failed out-of-sample; exclude |

- Practical rule: macro and cycle variables set a *regime prior* (long-only, neutral or defensive, and position size). The 12-hour to 7-day direction comes from flows and positioning. Any single analyst's price target should be treated as sentiment data, not as a model input.

### Gaps
- No rigorous out-of-sample test at the 12-hour to 7-day horizon was found for the Coinbase premium, exchange netflow or STH cost-basis crosses specifically. The project will need to backtest these itself.
- No evidence was found on whether Hayes-style net-liquidity *changes* (week-over-week ΔTGA, ΔRRP) have short-horizon predictive content around release or settlement dates.
